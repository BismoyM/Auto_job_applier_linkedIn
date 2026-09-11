# INTEGRATIONS

This project has been wired to work with five companion tools. Everything is
**additive and non-breaking** — with nothing configured, the bot behaves exactly
as it always did. Run a one-shot health check any time:

```bash
python -m modules.integrations.doctor              # full, detailed report
python -m modules.integrations.doctor --preflight  # go/no-go GATE (+ exit code)
```

| Tool | Role here | Status without setup |
|---|---|---|
| **playwright-cli** | Persistent-session browser automation (Selenium alternative) | Ready (bundled) |
| **Supabase** | Cloud-synced application history (mirrors the CSV logs) | Silent no-op |
| **context7** | Live, version-accurate docs for the LangChain/LangGraph AI code | Agent-side MCP |
| **skillui** | LinkedIn-native (Artdeco) theme for the dashboard | Active (theme applied) |
| **Strix** | Autonomous pentest of the Flask dashboard | Preflight-gated |

---

## 0. Making it runnable + going live (preflight gate)

The upstream bot needs **Python 3.10+** and imports `pyautogui`. On a stock
Python 3.9 machine it won't even import. Set up a dedicated interpreter once:

```bash
# macOS (Homebrew). Any Python >= 3.10 works.
/opt/homebrew/bin/python3.12 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt   # pyautogui ships wheels on 3.12
```

Then gate every live run behind the preflight check and launch supervised:

```bash
./run_supervised.sh --check     # preflight only (Runtime + Credentials + Browser)
./run_supervised.sh             # preflight, then launch the REAL supervised bot
```

`run_supervised.sh` refuses to start unless the preflight verdict is **READY**.
The shipped config keeps a human in the loop — `pause_before_submit = True` and
`pause_at_failed_question = True` — so a Chrome window opens, logs into your real
LinkedIn, and **pauses for you to approve every submission**. Be at the keyboard.

Prove the whole pipeline first, safely, with **zero** real LinkedIn traffic:

```bash
python -m modules.integrations.acceptance_test
```

It walks search → discovery → scoring → filtering → application → submission →
Supabase persistence → failure persistence → Playwright session recovery →
security scan → no-duplicate, using synthetic jobs, a temp CSV history and a
local **mock PostgREST** server (so it can assert the cloud payload matches the
local CSV row). All 8 stages pass offline.

---

## 1. playwright-cli — browser automation

A token-efficient Python wrapper around Microsoft's `playwright-cli` lives at
`modules/integrations/playwright_runner.py`. It gives you **named, persistent
browser sessions** (log in to LinkedIn once, reuse cookies every run),
ref-based snapshots instead of brittle XPaths, and built-in screenshots.

```bash
# Proof it works end-to-end (serves the dashboard locally, drives it, screenshots):
python -m modules.integrations.playwright_demo
# -> logs/screenshots/playwright_demo.png
```

```python
from modules.integrations.playwright_runner import PlaywrightRunner
pw = PlaywrightRunner(session="jobapplier", headed=True)
pw.open("https://www.linkedin.com/feed/")
ref = pw.find("Search"); pw.click(ref); pw.type("python developer"); pw.press("Enter")
pw.screenshot("logs/screenshots/search.png")
pw.close()
```

Each method mirrors a Selenium call (see the docstring) so migrating
`runAiBot.py` off `undetected-chromedriver` can be done incrementally. The agent
skill is installed at `.claude/skills/playwright-cli`.

## 2. Supabase — cloud application history

`modules/integrations/supabase_store.py` mirrors every applied/failed job into
Postgres via Supabase's REST endpoint (stdlib `urllib` — no new dependency).
It's hooked into `submitted_jobs()` and `failed_job()` in `runAiBot.py` and is a
**no-op until you configure credentials**.

```bash
# 1. Apply the schema (Supabase Studio SQL editor, or the Supabase MCP server):
#    modules/integrations/supabase_schema.sql
# 2. Enable the mirror:
export SUPABASE_URL="https://<project>.supabase.co"
export SUPABASE_KEY="<service_role or anon key with insert rights>"
```

Tables: `applied_jobs` (upserted on `job_id`) and `failed_jobs`, plus an
`applied_jobs_daily` analytics view. The Supabase agent skills are installed at
`.claude/skills/supabase*` so your coding agent knows the schema and Postgres
best practices.

## 3. context7 — live docs for the AI pipeline

Registered as an MCP server so the agent building the LangChain/LangGraph
question-answer pipeline always pulls current API docs (no hallucinated APIs).

- Repo config: `.mcp.json` (context7 via `npx @upstash/context7-mcp`, Supabase MCP via HTTP).
- User/Copilot config: `~/.copilot/mcp-config.json` (created for you).
- Agent skill: `.claude/skills/context7-mcp`.
- Optional: `export CONTEXT7_API_KEY=<key>` for higher rate limits.

Verified: the MCP server boots and exposes `resolve-library-id` + `query-docs`.
The actual doc fetch needs outbound network to `context7.com`.

## 4. skillui — LinkedIn-native dashboard

The dashboard now wears LinkedIn's own design language. Tokens were extracted by
skillui straight from LinkedIn's Artdeco system:

```bash
skillui --url https://www.linkedin.com --name linkedin
```

- Full extracted skill: `modules/integrations/skillui/linkedin-design/`
  (DESIGN.md, tokens, fonts, homepage screenshot).
- Applied theme: `static/skillui_linkedin_theme.css`, linked from
  `templates/control_panel.html` and `templates/index.html`.
- Signature touches: warm `#f4f2ee` page, Artdeco brand blue `#0a66c2`
  (hover `#004182`), LinkedIn green `#057642`, fully-rounded pill buttons, and a
  dark-mode variant.

## 5. Strix — security scan the dashboard

Before exposing the Flask control panel anywhere, scan it with Strix. See
[`security/README.md`](security/README.md).

```bash
security/strix_scan.sh --preflight   # checks Docker + Strix + LLM key
security/strix_scan.sh               # boots dashboard, DAST + SAST, writes strix_runs/
```

Strix runs its agents in Docker and drives an LLM, so it needs Docker + a
`STRIX_LLM`/`LLM_API_KEY`. No Docker? The installed `managed-pentesting-with-strix`
skill drives the managed cloud with zero local infra.

---

### Files added/changed

```
run_supervised.sh                          # preflight-gated supervised launcher
.venv/                                      # Python 3.12 virtualenv (gitignored)
.mcp.json                                  # context7 + supabase MCP (repo-level)
.claude/skills/…                           # playwright, supabase, context7, strix skills
static/skillui_linkedin_theme.css          # LinkedIn Artdeco theme
security/strix_scan.sh, security/README.md # pentest runner + docs
modules/integrations/                       # config, playwright_runner, supabase_store,
                                            #   supabase_schema.sql, skillui/, demo,
                                            #   doctor (+ --preflight gate), acceptance_test
runAiBot.py                                 # + guarded supabase mirror (additive)
templates/*.html                            # + <link> to the skillui theme
~/.copilot/mcp-config.json                  # agent-level MCP registration
```
