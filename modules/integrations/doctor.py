'''
doctor.py — one-shot health check for every integration.

    python -m modules.integrations.doctor

Two modes:

    python -m modules.integrations.doctor              # full, detailed report
    python -m modules.integrations.doctor --preflight  # compact GATE + exit code

The detailed report always exits 0 (it's a report).  The ``--preflight`` gate
exits 0 only when the project is actually ready for *live* operation (a runnable
Python, LinkedIn credentials and a drivable browser); otherwise it exits 1 so it
can guard a launch script:

    python -m modules.integrations.doctor --preflight && python runAiBot.py
'''

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

from .config import REPO_ROOT, integration_config
from . import playwright_runner, supabase_store


def _check(label: str, ok: bool, detail: str = "") -> str:
    mark = "✓" if ok else "•"
    return f" {mark}  {label:<28} {detail}"


def report() -> str:
    lines = ["Auto Job Applier — integration doctor", "=" * 44]

    # 1. playwright-cli
    pw = playwright_runner.PlaywrightRunner()
    lines.append("[playwright-cli]  browser automation")
    lines.append(_check("CLI reachable", pw.available(),
                        pw.cli_js or "playwright-cli on PATH"))
    lines.append(_check("node present", bool(shutil.which("node"))))
    lines.append(_check("skill installed",
                        (REPO_ROOT / ".claude/skills/playwright-cli").exists()))

    # 2. supabase
    lines.append("[supabase]  cloud application history")
    lines.append(_check("SUPABASE_URL/KEY set", integration_config.supabase_enabled,
                        integration_config.supabase_url or "(export to enable)"))
    lines.append(_check("schema file", (REPO_ROOT / "modules/integrations/supabase_schema.sql").exists()))
    lines.append(_check("normalizer self-test", _safe(supabase_store.self_test)))
    for name in ("supabase", "supabase-postgres-best-practices"):
        lines.append(_check(f"skill: {name}", (REPO_ROOT / f".claude/skills/{name}").exists()))

    # 3. context7
    lines.append("[context7]  live library docs (agent MCP)")
    lines.append(_check("repo .mcp.json", (REPO_ROOT / ".mcp.json").exists()))
    lines.append(_check("skill: context7-mcp", (REPO_ROOT / ".claude/skills/context7-mcp").exists()))
    lines.append(_check("CONTEXT7_API_KEY", bool(integration_config.context7_api_key),
                        "(optional — higher rate limits)"))

    # 4. skillui
    theme = REPO_ROOT / "static/skillui_linkedin_theme.css"
    artifact = REPO_ROOT / "modules/integrations/skillui/linkedin-design/DESIGN.md"
    linked = _templates_linked()
    lines.append("[skillui]  LinkedIn-native dashboard theme")
    lines.append(_check("theme stylesheet", theme.exists(), str(theme.relative_to(REPO_ROOT)) if theme.exists() else ""))
    lines.append(_check("linked in templates", linked))
    lines.append(_check("LinkedIn design artifact", artifact.exists()))

    # 5. strix
    lines.append("[strix]  autonomous pentest (needs Docker + LLM key)")
    lines.append(_check("scan script", (REPO_ROOT / "security/strix_scan.sh").exists()))
    lines.append(_check("docker running", _docker_up()))
    lines.append(_check("strix CLI", bool(shutil.which("strix"))))
    for name in ("penetration-testing-with-strix", "managed-pentesting-with-strix"):
        lines.append(_check(f"skill: {name}", (REPO_ROOT / f".claude/skills/{name}").exists()))

    return "\n".join(lines)


def _safe(fn) -> bool:
    try:
        return bool(fn())
    except Exception:
        return False


def _templates_linked() -> bool:
    needle = "skillui_linkedin_theme.css"
    for tpl in ("templates/control_panel.html", "templates/index.html"):
        p = REPO_ROOT / tpl
        if not p.exists() or needle not in p.read_text(encoding="utf-8", errors="ignore"):
            return False
    return True


def _docker_up() -> bool:
    if not shutil.which("docker"):
        return False
    try:
        return subprocess.run(["docker", "info"], capture_output=True, timeout=5).returncode == 0
    except Exception:
        return False


# ---------------------------------------------------------------------------
# Preflight GATE — the go/no-go check before enabling live operation.
# Each row resolves to one of: "ok" (✅), "warn" (⚠), "fail" (❌).
# ---------------------------------------------------------------------------
_MARK = {"ok": "✅", "warn": "⚠", "fail": "❌"}


def _secret(name: str, env_key: str = "") -> str:
    '''Read a value from env or config/secrets.py. Never returns None; never logged.'''
    if env_key:
        v = os.environ.get(env_key)
        if v:
            return str(v)
    try:
        from config import secrets  # type: ignore
        v = getattr(secrets, name, None)
        return "" if v in (None, "") else str(v)
    except Exception:
        return ""


_PLACEHOLDERS = {
    "", "your-email@gmail.com", "your-password", "username", "password",
    "your-api-key", "sk-xxx", "gsk_xxx", "example@example.com",
}


def _runnable_python() -> tuple[str, str]:
    '''Is there an interpreter that can actually run the bot (>=3.10 + pyautogui)?'''
    if sys.version_info >= (3, 10):
        try:
            import pyautogui  # noqa: F401
            return "ok", f"this interpreter (Python {platform.python_version()})"
        except Exception:
            pass
    venv = REPO_ROOT / ".venv" / "bin" / "python"
    if venv.exists():
        full = subprocess.run([str(venv), "-c", "import pyautogui,sys;print('%d.%d'%sys.version_info[:2])"],
                              capture_output=True, text=True)
        if full.returncode == 0:
            return "ok", f".venv (Python {full.stdout.strip()}, deps installed)"
        bare = subprocess.run([str(venv), "-c", "import sys;print('%d.%d'%sys.version_info[:2])"],
                              capture_output=True, text=True)
        if bare.returncode == 0 and tuple(int(x) for x in bare.stdout.strip().split(".")) >= (3, 10):
            return "warn", f".venv (Python {bare.stdout.strip()}) present but some deps missing"
    return "fail", f"need Python 3.10+ (current is {platform.python_version()})"


def _credentials_status() -> tuple[str, str]:
    u = _secret("username", "LINKEDIN_USERNAME")
    p = _secret("password", "LINKEDIN_PASSWORD")
    have = u and u not in _PLACEHOLDERS and p and p not in _PLACEHOLDERS
    if not have:
        return "fail", "set username + password in config/secrets.py"
    use_ai = _secret("use_AI").strip().lower() in ("true", "1", "yes")
    if use_ai:
        k = _secret("llm_api_key", "LLM_API_KEY")
        if not (k and k not in _PLACEHOLDERS):
            return "warn", "LinkedIn creds set, but use_AI=True and llm_api_key is missing"
    return "ok", "LinkedIn username + password set"


def _chrome_present() -> bool:
    if sys.platform == "darwin" and Path("/Applications/Google Chrome.app").exists():
        return True
    return bool(shutil.which("google-chrome") or shutil.which("chromium") or
                shutil.which("chrome") or shutil.which("google-chrome-stable"))


def _pw_daemon_base() -> Path:
    home = Path.home()
    if sys.platform == "darwin":
        return home / "Library" / "Caches" / "ms-playwright" / "daemon"
    if sys.platform.startswith("linux"):
        return Path(os.environ.get("XDG_CACHE_HOME", str(home / ".cache"))) / "ms-playwright" / "daemon"
    return Path(os.environ.get("LOCALAPPDATA", str(home / "AppData" / "Local"))) / "ms-playwright" / "daemon"


def _persisted_pw_session(name: str) -> bool:
    '''True if playwright-cli has a saved user-data dir / session file for `name`.'''
    base = _pw_daemon_base()
    if not base.exists():
        return False
    try:
        for wd in base.iterdir():
            if not wd.is_dir():
                continue
            for f in wd.iterdir():
                if f.name == f"{name}.session" or f.name.startswith(f"ud-{name}-"):
                    return True
    except Exception:
        pass
    return False


def _selenium_available() -> bool:
    venv = REPO_ROOT / ".venv" / "bin" / "python"
    if venv.exists():
        try:
            return subprocess.run([str(venv), "-c", "import selenium"],
                                  capture_output=True).returncode == 0
        except Exception:
            return False
    try:
        import selenium  # noqa: F401
        return True
    except Exception:
        return False


def _browser_status() -> tuple[str, str]:
    chrome = _chrome_present()
    pw = playwright_runner.PlaywrightRunner().available()
    selenium_ok = _selenium_available()
    if not chrome and not pw:
        return "fail", "no Chrome and no Playwright browser available"
    if chrome and (selenium_ok or pw):
        if _persisted_pw_session(integration_config.playwright_session):
            return "ok", f"Chrome + driver ready; saved Playwright session '{integration_config.playwright_session}'"
        return "ok", "Chrome + driver ready (login happens on first run)"
    if chrome:
        return "warn", "Chrome present; browser driver not confirmed"
    return "warn", "Playwright available; Chrome not detected"


def _playwright_status() -> tuple[str, str]:
    pw = playwright_runner.PlaywrightRunner()
    if pw.available():
        return "ok", pw.cli_js or "playwright-cli on PATH"
    return "warn", "playwright-cli not reachable (npm i in ../playwright-cli)"


def _optional_status(enabled: bool, ready_detail: str, todo_detail: str) -> tuple[str, str]:
    return ("ok", ready_detail) if enabled else ("warn", todo_detail)


def preflight_rows() -> list[tuple[str, str, str]]:
    '''The compact go/no-go table (label, status, detail).'''
    rows: list[tuple[str, str, str]] = []
    rows.append(("Runtime (py3.10+)", *_runnable_python()))
    rows.append(("Credentials", *_credentials_status()))
    rows.append(("Browser session", *_browser_status()))
    rows.append(("Playwright", *_playwright_status()))
    rows.append(("Supabase", *_optional_status(
        integration_config.supabase_enabled,
        "SUPABASE_URL/KEY set", "optional — export SUPABASE_URL/KEY to sync history")))
    rows.append(("Context7", *_optional_status(
        (REPO_ROOT / ".mcp.json").exists(),
        "MCP registered", "optional — agent MCP for live docs")))
    rows.append(("Strix", *_optional_status(
        _docker_up() and bool(shutil.which("strix")),
        "Docker + strix ready", "optional — needs Docker + Python3.12 + LLM key")))
    return rows


def preflight() -> bool:
    '''
    True when the project is ready for LIVE operation.
    Gate = a runnable Python AND LinkedIn credentials AND a drivable browser.
    The optional integrations (Supabase/Context7/Strix) never block.
    '''
    status = {label: st for label, st, _ in preflight_rows()}
    blockers = ("Runtime (py3.10+)", "Credentials", "Browser session")
    return all(status.get(b) != "fail" for b in blockers) and status.get("Credentials") == "ok"


def preflight_report() -> tuple[str, bool]:
    rows = preflight_rows()
    ready = preflight()
    lines = ["PREFLIGHT — live-operation gate", "=" * 44]
    for label, st, detail in rows:
        lines.append(f" {_MARK[st]}  {label:<18} {detail}")
    lines.append("-" * 44)
    if ready:
        lines.append(" VERDICT: ✅ READY — safe to start a (supervised) live run.")
    else:
        missing = [l for l, s, _ in rows if s == "fail" and l in
                   ("Runtime (py3.10+)", "Credentials", "Browser session")]
        lines.append(f" VERDICT: ❌ NOT READY — resolve: {', '.join(missing) or 'see rows above'}")
    return "\n".join(lines), ready


if __name__ == "__main__":
    if "--preflight" in sys.argv:
        text, ready = preflight_report()
        print(text)
        sys.exit(0 if ready else 1)
    print(report())
    print()
    print(preflight_report()[0])

