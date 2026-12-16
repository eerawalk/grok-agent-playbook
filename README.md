# grok-agent-playbook

[![Validate playbook](https://github.com/eerawalk/grok-agent-playbook/actions/workflows/validate.yml/badge.svg)](https://github.com/eerawalk/grok-agent-playbook/actions/workflows/validate.yml)

A public playbook for running a **personal multi-agent system** with [Grok Bot](https://grok.com) as chief of staff, a research automation (Gemini / Antigravity) that writes structured inbox reports, and a coding agent that ships approved changes.

This is a description of a working setup, plus copy-paste templates. It is **not** a hosted product, **not** investment advice, and **not** a dump of anyone's private vault.

Companion research tool: [fcf-screener](https://github.com/eerawalk/fcf-screener) - screen US-listed companies by free-cash-flow yield after stock-based compensation, with share counts adjusted for later splits.

## Quick start

You need Python 3.10+ for the validator (standard library only, offline) and
a folder you are willing to call the vault. No account, API key, or hosted
service is required to try the pattern.

```bash
git clone https://github.com/eerawalk/grok-agent-playbook.git
cd grok-agent-playbook
python3 scripts/validate_playbook.py
python3 -m unittest discover -s tests
```

Then adapt it to your setup, in this order:

1. **Create the vault skeleton** from [docs/architecture.md](docs/architecture.md):
   `AGENTS.md` with the standing rules and write levels, `agents/inbox/` for
   reports, and one SSOT file per topic. Keep secrets outside the vault.
2. **Copy the templates you will actually run** from `templates/` - start
   with [templates/ANTI_HALLUCINATION_RULES.md](templates/ANTI_HALLUCINATION_RULES.md)
   at the top of every prompt and one routine, not all four.
3. **Wire tools with placeholders first.** [examples/mcp-servers.example.json](examples/mcp-servers.example.json)
   shows the config shape; the real file stays local (`*.local.json`,
   git-ignored) with keys read from the environment. Scope any filesystem
   server to the vault folder only.
4. **Dry-run one routine** against yesterday's inbox file and check the two
   sampled numbers yourself before you let it ping you. Silent unless there
   is a signal is the default, not an afterthought.
5. **Re-run the validator** after your edits. It fails on broken relative
   links, unbalanced code fences, invalid JSON examples, non-placeholder
   env values in the MCP example, and token-shaped strings anywhere in the
   repo - the same checks CI runs on every pull request.

## What this system does

- A **Windows PC**, an **always-on host**, and a **phone** share one personal knowledge vault over a file-sync tool (Syncthing).
- A night script on the PC collects broker and cash-account state into a dated JSON snapshot and writes a net-worth note in the vault.
- Research automations on the PC write `YYYY-MM-DD_<source>.md` reports into an agent inbox.
- **Grok Bot routines** (results watcher on weekdays, morning briefing, monthly allocator, and post-event card recalc) read the research file first, then **verify two random numbers** in the original filing (SEC EDGAR for US companies). A mismatch is a `CONFLICT`, not a silent fix.
- Routines **stay silent** when there is no new signal.
- Agents **never place orders** and **never send mail**. The human places every order. Mail exists only as drafts until the human approves a send.
- System changes follow **backup -> plan -> human OK -> coding agent implements**.

## Architecture

```mermaid
flowchart TB
  Human[Human]
  Grok[Grok Bot]
  Research[Gemini / Antigravity]
  Coder[Coding agent]
  PC[Windows PC]
  Host[Always-on host]
  Phone[Phone]
  Vault[Synced vault]
  Data[SEC EDGAR / Yahoo]

  Human -->|"approves, places orders, signs off mail"| Grok
  Grok -->|routines and inbox review| Vault
  Grok -->|verify 2 random numbers| Data
  Research -->|reads filings and prices| Data
  Research -->|inbox reports| Vault
  PC -->|night collect + research jobs| Vault
  Host -->|calendar refresh, lint, conflict audit| Vault
  Vault <-->|file sync| PC
  Vault <-->|file sync| Host
  Vault <-->|file sync| Phone
  Human -->|"OK after backup and plan"| Coder
  Coder -->|approved diffs only| Vault
```

See [docs/architecture.md](docs/architecture.md) for roles, write levels, and the single-source-of-truth (SSOT) rule.

## Standing rules

1. **The human places every order.** Agents propose; they do not click the broker.
2. **Drafts only.** Agents may prepare mail or messages. They do not send.
3. **Silent unless there is a signal.** No "nothing happened" pings.
4. **SSOT wins over memory.** If a note and a model's recollection disagree, the dated file wins. Stale memory is not a source.
5. **Backup first.** No vault or system edit without a backup, a written plan, and an explicit OK.
6. **No buy without a decision card.** A price opportunity does not waive the card, the isolated bull/bear debate, or the judge.
7. **Facts carry a path.** Missing data is `NO DATA` (or `UNVERIFIED`). Inventing a file, a figure, or a function the setup does not have is a bug.
8. **Do not merge file-sync conflicts silently.** Record `CONFLICT` and both paths. Archive the conflict copy; leave the decision to the human.

The anti-hallucination block that starts every agent prompt is in [templates/ANTI_HALLUCINATION_RULES.md](templates/ANTI_HALLUCINATION_RULES.md).

## Docs and templates

| Doc | Topic |
|---|---|
| [docs/architecture.md](docs/architecture.md) | Roles, vault, write levels, SSOT |
| [docs/daily-loop.md](docs/daily-loop.md) | Example weekday and monthly schedule |
| [docs/verification.md](docs/verification.md) | Research-first reads plus two-number verification |
| [docs/decision-cards.md](docs/decision-cards.md) | Tracks A / B / G, debate, judge, kill triggers |
| [docs/change-management.md](docs/change-management.md) | Backup, plan, approval, sync conflicts |

| Template | Use |
|---|---|
| [templates/ANTI_HALLUCINATION_RULES.md](templates/ANTI_HALLUCINATION_RULES.md) | Paste at the top of every prompt |
| [templates/routine-results-watcher.md](templates/routine-results-watcher.md) | Weekday results watcher |
| [templates/routine-morning-briefing.md](templates/routine-morning-briefing.md) | Morning briefing |
| [templates/routine-monthly-allocator.md](templates/routine-monthly-allocator.md) | First-of-month allocator |
| [templates/routine-post-event-recalc.md](templates/routine-post-event-recalc.md) | Card recalc after a filing or print |
| [templates/agent-report.md](templates/agent-report.md) | Inbox report with FACT / CONCLUSION / UNCERTAIN |
| [templates/decision-card.md](templates/decision-card.md) | Decision card |
| [templates/kill_triggers.example.json](templates/kill_triggers.example.json) | Example kill-trigger file (fictional tickers) |
| [templates/prompt-research-task.md](templates/prompt-research-task.md) | One-off research task prompt (write level 1, inbox report out) |
| [templates/prompt-coding-task.md](templates/prompt-coding-task.md) | Approved coding task prompt (write level 2, diff + verification out) |
| [examples/README.md](examples/README.md) | Sanitized examples index: MCP config shape, placeholder and scoping rules |
| [examples/mcp-servers.example.json](examples/mcp-servers.example.json) | MCP server config example (placeholders only, real file stays local) |
| [scripts/validate_playbook.py](scripts/validate_playbook.py) | Offline validator: links, fences, JSON examples, secret shapes |

## Built with Grok

This playbook was written and is maintained with [Grok Build](https://grok.com/builders) and Grok Bot. The architecture, the research-first verification loop, and the templates were extracted from a live personal setup, then rewritten as general patterns with private data removed.

## Contributing and changelog

See [CONTRIBUTING.md](CONTRIBUTING.md) for the ground rules (no private data, patterns not a product, the human stays in charge) and [CHANGELOG.md](CHANGELOG.md) for what changed when. Run `python3 scripts/validate_playbook.py` before opening a pull request.

## License

MIT. Copyright 2026 [eerawalk](https://github.com/eerawalk).
