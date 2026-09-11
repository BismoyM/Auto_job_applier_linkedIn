#!/usr/bin/env bash
#
# run_supervised.sh — the safe way to start a LIVE LinkedIn apply run.
#
# It gates the launch behind the integration preflight (Runtime + Credentials +
# Browser), then starts the bot with the project's Python 3.12 virtualenv.
#
# IMPORTANT — this opens Chrome, logs into your REAL LinkedIn and applies to real
# jobs.  With the shipped config it is *supervised*:
#   * pause_before_submit = True     -> it pauses for you to approve every submit
#   * pause_at_failed_question = True -> it pauses when it needs help on a question
# So you must be at the keyboard.  Ctrl-C in this terminal to stop at any time.
#
# Usage:
#   ./run_supervised.sh            # preflight, then launch the supervised run
#   ./run_supervised.sh --check    # only run the preflight gate, don't launch
#
set -euo pipefail
cd "$(dirname "$0")"

PY_SYS="$(command -v python3 || true)"
VENV_PY="./.venv/bin/python"

echo "== Auto Job Applier :: supervised launch =="
echo

# 1) Preflight gate ---------------------------------------------------------
if ! "${PY_SYS:-python3}" -m modules.integrations.doctor --preflight; then
  echo
  echo "❌ Preflight failed — resolve the blockers above before running live."
  echo "   (Common fix: create the venv & install deps — see INTEGRATIONS.md)"
  exit 1
fi

if [[ "${1:-}" == "--check" ]]; then
  echo
  echo "✅ Preflight only (--check): not launching."
  exit 0
fi

# 2) Confirm the runnable interpreter --------------------------------------
if [[ ! -x "$VENV_PY" ]]; then
  echo "❌ ${VENV_PY} not found. Set up the environment first:"
  echo "   /opt/homebrew/bin/python3.12 -m venv .venv"
  echo "   ./.venv/bin/python -m pip install -r requirements.txt"
  exit 1
fi

echo
echo "✅ Preflight passed."
echo "→ Launching with $($VENV_PY --version)."
echo "→ A Chrome window will open and log into your LinkedIn."
echo "→ Approve each application in the 'pause before submit' dialog."
echo "→ Press Ctrl-C here to stop at any time."
echo
sleep 2

# 3) Launch the real (supervised) bot --------------------------------------
exec "$VENV_PY" runAiBot.py
