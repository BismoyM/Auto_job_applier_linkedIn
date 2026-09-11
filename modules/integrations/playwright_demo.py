'''
playwright_demo.py
------------------
A fully self-contained, offline proof that the `playwright-cli` integration
works: it serves the project's own control-panel template on 127.0.0.1, drives
it with `PlaywrightRunner`, captures a ref-based snapshot, locates an element by
text, and saves a screenshot.

Run it from the repo root:

    python -m modules.integrations.playwright_demo

Exit code 0 == the browser automation stack is wired up correctly.
'''

from __future__ import annotations

import functools
import http.server
import socketserver
import sys
import threading
from pathlib import Path

from .config import REPO_ROOT
from .playwright_runner import PlaywrightRunner, PlaywrightCliError


def _serve(directory: Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler,
                                directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def main() -> int:
    pw = PlaywrightRunner(session="demo", headed=False)
    if not pw.available():
        print("playwright-cli is not available in this environment.")
        print("Install with: npm install -g @playwright/cli@latest")
        return 2

    httpd, port = _serve(REPO_ROOT / "templates")
    url = f"http://127.0.0.1:{port}/control_panel.html"
    shot = REPO_ROOT / "logs" / "screenshots" / "playwright_demo.png"

    try:
        print(f"1/5  open   -> {url}")
        pw.open(url)

        print("2/5  snapshot (ref-based accessibility tree)")
        snap = pw.snapshot()
        print("     " + "\n     ".join(snap.splitlines()[:6]))

        print("3/5  find   -> 'Auto Job Applier'")
        match = pw.find("Auto Job Applier")
        print("     " + (match.splitlines()[0] if match else "(no match)"))

        print(f"4/5  screenshot -> {shot}")
        saved = pw.screenshot(str(shot))
        print(f"     saved: {saved}")

        print("5/5  close")
        pw.close()
    except PlaywrightCliError as exc:
        print(f"FAILED: {exc}")
        pw.close()
        return 1
    finally:
        httpd.shutdown()

    ok = shot.exists()
    print("\nRESULT:", "PASS ✅" if ok else "FAIL ❌")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
