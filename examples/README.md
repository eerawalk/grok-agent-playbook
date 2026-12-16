# Examples

Sanitized, copyable starting points. Nothing here is a live config, a real
portfolio, or a recommendation; every value is a placeholder or fictional.

| File | What it is | How to use it |
|---|---|---|
| [mcp-servers.example.json](mcp-servers.example.json) | MCP server config shape: one filesystem server scoped to a single folder, one API server reading its key from the environment | Copy to your tool's config location as a `*.local.json` file (git-ignored), replace `./vault-example` with your vault path, set the real key in your environment, never in the file |
| [../templates/kill_triggers.example.json](../templates/kill_triggers.example.json) | Kill-trigger file schema with fictional tickers (`EXMPL`, `DEMO`) | Copy next to your watchlist, replace names and thresholds with your own measurable lines |

## Rules these examples follow

1. **Secrets stay out of git.** Real configs are `*.local.json` or live in a
   permissions-locked config directory; the committed file shows only the
   shape, with `${ENV_VAR}` placeholders.
2. **Scope the filesystem server to one folder.** An agent that can read the
   whole disk can also read the folder with your keys in it. Point it at the
   vault, nothing wider.
3. **Fictional data is labelled fictional.** Example tickers, prices and
   thresholds say so in the file, so nobody mistakes them for a live book.
4. **The validator enforces 1 and 3.** `python3 scripts/validate_playbook.py`
   fails on token-shaped strings anywhere in the repo and on MCP example env
   values that are not placeholders.
