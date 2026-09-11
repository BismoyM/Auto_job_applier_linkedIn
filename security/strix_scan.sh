#!/usr/bin/env bash
# ===========================================================================
# strix_scan.sh — autonomous security scan of the Auto Job Applier
# ---------------------------------------------------------------------------
# Runs Strix (https://github.com/usestrix/strix) against BOTH:
#   * the running Flask control-panel dashboard (DAST) — it handles LinkedIn
#     credentials, writes user_config.json, and launches the bot via
#     subprocess, so auth/session/command-exec surface is worth testing; and
#   * the repository source tree (SAST).
#
# Strix runs its agents inside Docker sandboxes and drives an LLM, so it needs:
#   1. Docker running.
#   2. A Strix install (CLI on PATH, or Python >=3.12 + pipx/uv).
#   3. STRIX_LLM + LLM_API_KEY exported (any LiteLLM model id).
#
# This script PRE-FLIGHTS all three and prints exactly what's missing instead
# of failing cryptically. Only scan targets you are authorized to test — here
# that's your own locally-bound dashboard, which is fine.
#
# Usage:
#   security/strix_scan.sh                 # preflight, then scan if ready
#   security/strix_scan.sh --preflight     # only check readiness, never scan
#   STRIX_SCAN_MODE=standard security/strix_scan.sh
# ===========================================================================
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

HOST="127.0.0.1"
PORT="${STRIX_TARGET_PORT:-5000}"
URL="http://${HOST}:${PORT}"
SCAN_MODE="${STRIX_SCAN_MODE:-quick}"      # quick | standard | deep
MAX_BUDGET="${STRIX_MAX_BUDGET:-10}"       # USD cap so a run can't run away
PREFLIGHT_ONLY=0
[[ "${1:-}" == "--preflight" ]] && PREFLIGHT_ONLY=1

green(){ printf "\033[32m%b\033[0m\n" "$*"; }
red(){   printf "\033[31m%b\033[0m\n" "$*"; }
yellow(){ printf "\033[33m%b\033[0m\n" "$*"; }

# --- 1. Preflight ----------------------------------------------------------
ready=1

if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
  green "✓ Docker is running"
else
  red   "✗ Docker not available/running — Strix sandboxes need it."
  red   "  Install Docker Desktop and start it, or use managed mode (see security/README.md)."
  ready=0
fi

STRIX_BIN=""
if command -v strix >/dev/null 2>&1; then
  STRIX_BIN="strix"; green "✓ strix CLI found: $(command -v strix)"
elif command -v pipx >/dev/null 2>&1; then
  yellow "• strix not installed but pipx is present — install with: pipx install strix-agent"
  ready=0
else
  py="$(command -v python3.12 || command -v python3 || true)"
  ver="$("$py" -c 'import sys;print("%d.%d"%sys.version_info[:2])' 2>/dev/null || echo '?')"
  red   "✗ strix CLI not found (python is $ver; Strix requires >=3.12)."
  red   "  Install: curl -sSL https://strix.ai/install | bash   (or: pipx install strix-agent)"
  ready=0
fi

if [[ -n "${STRIX_LLM:-}" && -n "${LLM_API_KEY:-}" ]]; then
  green "✓ LLM configured (STRIX_LLM=${STRIX_LLM})"
else
  red   "✗ STRIX_LLM and/or LLM_API_KEY not set."
  red   '  export STRIX_LLM="openai/gpt-5.4"; export LLM_API_KEY="<your-key>"'
  ready=0
fi

if [[ "$ready" -ne 1 ]]; then
  yellow "\nPreflight failed — see missing items above. No scan was started."
  yellow "Tip: for zero-infra scanning use Strix managed mode (skills/managed-pentesting-with-strix)."
  exit 3
fi
green "\nPreflight passed."
[[ "$PREFLIGHT_ONLY" -eq 1 ]] && exit 0

# --- 2. Ensure the dashboard is up ----------------------------------------
started_flask=0
if ! curl -sf "$URL/" >/dev/null 2>&1; then
  yellow "Starting Flask dashboard on $URL ..."
  python3 app.py >/tmp/strix_flask.log 2>&1 &
  FLASK_PID=$!
  started_flask=1
  for _ in $(seq 1 20); do curl -sf "$URL/" >/dev/null 2>&1 && break; sleep 1; done
fi
curl -sf "$URL/" >/dev/null 2>&1 && green "✓ Dashboard reachable at $URL" \
  || { red "✗ Dashboard did not come up (see /tmp/strix_flask.log)"; }

# --- 3. Run the scan -------------------------------------------------------
INSTRUCTION="Security review of a local LinkedIn auto-apply tool. Focus on: \
(1) the Flask control panel's auth/session model (it binds 127.0.0.1 only and \
handles LinkedIn credentials + writes user_config.json), \
(2) command/argument injection via the /api/run endpoint which launches the bot \
through subprocess, \
(3) SSRF/path traversal in config and log endpoints, and \
(4) secrets handling in config/secrets.py and user_config.json. Report with \
concrete remediations."

green "\nLaunching Strix ($SCAN_MODE mode, budget \$$MAX_BUDGET)…"
set -x
"$STRIX_BIN" -n \
  --target "$URL" \
  --target "./" \
  --scan-mode "$SCAN_MODE" \
  --max-budget "$MAX_BUDGET" \
  --instruction "$INSTRUCTION"
code=$?
set +x

# --- 4. Report + cleanup ---------------------------------------------------
green "\nStrix exit code: $code  (0=clean, 1=fatal, 2=vulnerabilities found)"
latest_run="$(ls -td strix_runs/*/ 2>/dev/null | head -1 || true)"
[[ -n "$latest_run" ]] && {
  green "Artifacts: $latest_run"
  ls "$latest_run" 2>/dev/null | sed 's/^/   - /'
}
[[ "$started_flask" -eq 1 && -n "${FLASK_PID:-}" ]] && kill "$FLASK_PID" 2>/dev/null
exit "$code"
