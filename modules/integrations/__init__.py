'''
Integration layer for the Auto Job Applier.

Wires four external tools into the project:

  * playwright_runner  -> Microsoft `playwright-cli` (token-efficient, persistent
                          browser sessions; a modern replacement for Selenium).
  * supabase_store     -> Cloud-synced application history (replaces / mirrors the
                          local CSV logs) via Supabase PostgREST.
  * context7           -> Live, version-accurate library docs for the LangChain /
                          LangGraph AI pipeline (agent-side MCP + skill wiring).
  * skillui            -> Design-system extraction used to theme the Flask
                          control-panel dashboard.

Every integration is designed to be *additive and non-breaking*: if a tool,
binary or credential is missing the project keeps working exactly as before.
'''

from .config import integration_config  # noqa: F401
