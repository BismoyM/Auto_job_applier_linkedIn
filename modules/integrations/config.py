'''
Central, dependency-free configuration for all integrations.

Values are resolved in this order (first non-empty wins):
  1. Environment variables (recommended; keeps secrets out of the repo).
  2. Optional `config/secrets.py` attributes (so existing users' setups work).
  3. Built-in defaults.

Nothing here imports heavy libraries or has side effects, so it is safe to
import from anywhere (including at module load time).
'''

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Optional


# Repo root = three levels up from this file: modules/integrations/config.py
REPO_ROOT = Path(__file__).resolve().parents[2]
# The bundled playwright-cli lives next to the job-applier repo by default.
_DEFAULT_PW_CLI = REPO_ROOT.parent / "playwright-cli" / "playwright-cli.js"


def _from_secrets(name: str) -> Optional[str]:
    '''Best-effort read of an attribute from config/secrets.py, never raising.'''
    try:
        from config import secrets  # local import to avoid load-time side effects
        val = getattr(secrets, name, None)
        return str(val) if val not in (None, "") else None
    except Exception:
        return None


def _resolve(env_key: str, secrets_key: Optional[str] = None,
             default: Optional[str] = None) -> Optional[str]:
    val = os.environ.get(env_key)
    if val:
        return val
    if secrets_key:
        val = _from_secrets(secrets_key)
        if val:
            return val
    return default


class IntegrationConfig:
    '''Lazily-resolved settings shared by every integration module.'''

    # --- Supabase (cloud application history) ---
    @property
    def supabase_url(self) -> Optional[str]:
        return _resolve("SUPABASE_URL", "supabase_url")

    @property
    def supabase_key(self) -> Optional[str]:
        # service_role or anon key with insert rights on the two tables.
        return _resolve("SUPABASE_KEY", "supabase_key")

    @property
    def supabase_enabled(self) -> bool:
        return bool(self.supabase_url and self.supabase_key)

    # --- context7 (live docs) ---
    @property
    def context7_api_key(self) -> Optional[str]:
        return _resolve("CONTEXT7_API_KEY", "context7_api_key")

    # --- playwright-cli (browser automation) ---
    @property
    def playwright_cli_js(self) -> Optional[str]:
        # Explicit override first, then the bundled sibling repo.
        val = os.environ.get("PLAYWRIGHT_CLI_JS")
        if val and Path(val).exists():
            return val
        if _DEFAULT_PW_CLI.exists():
            return str(_DEFAULT_PW_CLI)
        return None  # fall back to a `playwright-cli` binary on PATH

    @property
    def playwright_session(self) -> str:
        return os.environ.get("PLAYWRIGHT_SESSION", "jobapplier")

    @property
    def playwright_headed(self) -> bool:
        return os.environ.get("PLAYWRIGHT_HEADED", "").lower() in ("1", "true", "yes")

    def as_dict(self) -> dict[str, Any]:
        '''Redacted snapshot for diagnostics / the control panel.'''
        def mask(v: Optional[str]) -> str:
            if not v:
                return ""
            return v[:4] + "…" + v[-2:] if len(v) > 8 else "set"
        return {
            "supabase_url": self.supabase_url or "",
            "supabase_key": mask(self.supabase_key),
            "supabase_enabled": self.supabase_enabled,
            "context7_api_key": mask(self.context7_api_key),
            "playwright_cli_js": self.playwright_cli_js or "playwright-cli (PATH)",
            "playwright_session": self.playwright_session,
            "playwright_headed": self.playwright_headed,
        }


integration_config = IntegrationConfig()
