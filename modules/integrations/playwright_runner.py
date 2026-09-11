'''
playwright_runner.py
--------------------
A thin, token-efficient Python wrapper around Microsoft's `playwright-cli`.

Why this exists
===============
The classic bot drives Chrome through Selenium / undetected-chromedriver (see
`modules/open_chrome.py`).  `playwright-cli` gives us:

  * Persistent, named sessions  -> log in to LinkedIn once, reuse the cookies on
    every later run (`-s=<session>`), no re-login, no CAPTCHA storms.
  * Ref-based snapshots (`e12`) -> stable element handles instead of brittle
    XPaths, so form-filling survives LinkedIn's frequent DOM churn.
  * Built-in screenshots        -> proof-of-submission artefacts for every apply.
  * Headless by default, `--headed` when you want to watch.

This wrapper shells out to the CLI (one process per action) so it needs **no**
Python Playwright dependency and works on the repo's Python 3.9 runtime.  Each
method mirrors a Selenium call to make migration mechanical:

    Selenium                              playwright_runner
    ------------------------------------  ----------------------------------
    driver.get(url)                       pw.goto(url)
    driver.find_element(...).click()      ref = pw.find(text); pw.click(ref)
    element.send_keys(text)               pw.fill(ref, text)
    ActionChains(...).send_keys(k)        pw.press(key)
    driver.save_screenshot(path)          pw.screenshot(path)
    driver.quit()                         pw.close()
'''

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import List, Optional

from .config import integration_config


class PlaywrightCliError(RuntimeError):
    '''Raised when a playwright-cli invocation exits non-zero.'''


class PlaywrightRunner:
    '''
    Persistent-session browser driver backed by `playwright-cli`.

    Example
    -------
    >>> pw = PlaywrightRunner(session="jobapplier", headed=True)
    >>> pw.open("https://www.linkedin.com/feed/")
    >>> ref = pw.find("Search")            # locate by visible text
    >>> pw.click(ref)
    >>> pw.type("python developer")
    >>> pw.press("Enter")
    >>> pw.screenshot("logs/screenshots/search.png")
    >>> pw.close()
    '''

    def __init__(self, session: Optional[str] = None,
                 headed: Optional[bool] = None,
                 cli_js: Optional[str] = None,
                 timeout: int = 120) -> None:
        self.session = session or integration_config.playwright_session
        self.headed = integration_config.playwright_headed if headed is None else headed
        self.cli_js = cli_js or integration_config.playwright_cli_js
        self.timeout = timeout
        self._node = shutil.which("node")
        self._cli_bin = shutil.which("playwright-cli")

    # -- availability ---------------------------------------------------------
    def available(self) -> bool:
        '''True if we can actually invoke the CLI in this environment.'''
        if self.cli_js and self._node:
            return True
        return bool(self._cli_bin)

    def _base_cmd(self) -> List[str]:
        if self.cli_js and self._node:
            cmd = [self._node, self.cli_js]
        elif self._cli_bin:
            cmd = [self._cli_bin]
        else:
            raise PlaywrightCliError(
                "playwright-cli not found. Install it with "
                "`npm install -g @playwright/cli@latest`, or set "
                "PLAYWRIGHT_CLI_JS to the path of playwright-cli.js."
            )
        cmd.append(f"-s={self.session}")
        return cmd

    def _run(self, *args: str, check: bool = True) -> str:
        cmd = self._base_cmd() + list(args)
        env = dict(os.environ, NO_UPDATE_NOTIFIER="1")
        proc = subprocess.run(
            cmd, capture_output=True, text=True, timeout=self.timeout, env=env,
        )
        out = (proc.stdout or "") + (proc.stderr or "")
        if check and proc.returncode != 0:
            raise PlaywrightCliError(
                f"`{' '.join(args)}` failed (exit {proc.returncode}):\n{out.strip()}"
            )
        return out.strip()

    # -- core actions ---------------------------------------------------------
    def open(self, url: Optional[str] = None) -> str:
        args = ["open"]
        if self.headed:
            args.append("--headed")
        if url:
            args.append(url)
        return self._run(*args)

    def goto(self, url: str) -> str:
        return self._run("goto", url)

    def snapshot(self, target: Optional[str] = None) -> str:
        return self._run("snapshot", *( [target] if target else [] ))

    def find(self, text: str) -> str:
        '''Search the page snapshot for `text`, returning the raw match block.'''
        return self._run("find", text)

    def click(self, target: str, button: Optional[str] = None) -> str:
        return self._run("click", target, *( [button] if button else [] ))

    def fill(self, target: str, text: str) -> str:
        return self._run("fill", target, text)

    def type(self, text: str) -> str:
        return self._run("type", text)

    def press(self, key: str) -> str:
        return self._run("press", key)

    def select(self, target: str, value: str) -> str:
        return self._run("select", target, value)

    def check(self, target: str) -> str:
        return self._run("check", target)

    def uncheck(self, target: str) -> str:
        return self._run("uncheck", target)

    def upload(self, *files: str) -> str:
        return self._run("upload", *files)

    def eval(self, func: str, target: Optional[str] = None) -> str:
        return self._run("eval", func, *( [target] if target else [] ))

    def screenshot(self, path: Optional[str] = None) -> str:
        '''
        Capture a screenshot. `playwright-cli` writes screenshots into its
        `.playwright-cli/` working dir; when `path` is given we copy the newest
        PNG there so callers get a stable, predictable location.
        '''
        out = self._run("screenshot")
        if path:
            newest = self._newest_artifact(".png")
            if newest:
                dest = Path(path)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(newest, dest)
                return str(dest)
        return out

    def close(self) -> str:
        return self._run("close", check=False)

    # -- helpers --------------------------------------------------------------
    def _newest_artifact(self, suffix: str) -> Optional[Path]:
        art_dir = Path.cwd() / ".playwright-cli"
        if not art_dir.exists():
            return None
        files = sorted(art_dir.glob(f"*{suffix}"), key=lambda p: p.stat().st_mtime)
        return files[-1] if files else None


def diagnostics() -> str:
    '''Human-readable readiness report, safe to print in the control panel.'''
    pw = PlaywrightRunner()
    info = {
        "available": pw.available(),
        "node": bool(pw._node),
        "cli_js": pw.cli_js,
        "cli_on_path": bool(pw._cli_bin),
        "session": pw.session,
        "headed": pw.headed,
    }
    return json.dumps(info, indent=2)
