# Security scanning with Strix

This folder wires [Strix](https://github.com/usestrix/strix) — an autonomous
AI penetration-testing agent — into the Auto Job Applier so you can scan the
Flask control panel **before exposing it anywhere**.

> ⚠️ The dashboard binds to `127.0.0.1` and handles your LinkedIn credentials.
> It is designed for local use. Scan only targets you are authorized to test —
> your own local dashboard qualifies.

## What gets scanned

`strix_scan.sh` points Strix at two targets at once:

| Target | Type | Why |
|---|---|---|
| `http://127.0.0.1:5000` | DAST (running app) | auth/session model, `/api/run` subprocess launch (command-injection surface), config/log endpoints |
| `./` (repo) | SAST (source) | secret handling in `config/secrets.py` + `user_config.json`, input validation |

## Run it

```bash
# 1. Prereqs (Strix runs its agents in Docker sandboxes and drives an LLM)
#    - Docker running
#    - Strix installed:  curl -sSL https://strix.ai/install | bash
#      (or: pipx install strix-agent — needs Python >= 3.12)
export STRIX_LLM="openai/gpt-5.4"     # any LiteLLM model id
export LLM_API_KEY="<your-key>"

# 2. Check readiness without scanning
security/strix_scan.sh --preflight

# 3. Full run (boots the dashboard if needed, scans, prints artifacts)
security/strix_scan.sh
```

Tunable via env: `STRIX_SCAN_MODE` (`quick`|`standard`|`deep`, default `quick`),
`STRIX_MAX_BUDGET` (USD, default `10`), `STRIX_TARGET_PORT` (default `5000`).

### Exit codes
`0` clean · `1` fatal error · `2` vulnerabilities found · `3` preflight failed.
A `0` only covers what was analyzed — check `run.json` before calling it clean.

### Artifacts
Written to `strix_runs/<run-name>/`:
`penetration_test_report.md`, `vulnerabilities/*.md`, `vulnerabilities.json`,
`findings.sarif` (SARIF 2.1.0), `run.json`.

## No Docker? Use managed mode

If you can't run Docker locally (CI, sandbox, this dev machine), use Strix's
**managed cloud** — no Docker, no LLM key, no local install. The workflow is
captured in the installed skill `managed-pentesting-with-strix` (see
`.claude/skills/`), which drives `app.strix.ai` over REST. Ask your coding
agent: *"run a managed Strix scan of my dashboard using the
managed-pentesting-with-strix skill."*

## Installed Strix skills

Copied into `.claude/skills/` so any coding agent can drive Strix:
`penetration-testing-with-strix`, `managed-pentesting-with-strix`,
`fix-security-vulnerabilities-with-strix`, `ci-security-scanning-with-strix`.
