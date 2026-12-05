# Architecture

This page describes the moving parts of the playbook as a pattern you can copy. Paths below are **example** vault paths, not a claim about any one machine.

## Roles

| Role | Where it runs | What it is for | What it must not do |
|---|---|---|---|
| Human | - | Approves plans, places every broker order, signs off any send | - |
| Grok Bot | Cloud, with read access to the vault | Chief of staff: routines, inbox review, investment research, red team, operational health | Place orders, send mail, silent-merge conflicts, touch secrets |
| Research automation (Gemini / Antigravity) | Windows PC (and, if you want, the always-on host) | Night and on-demand reports into the inbox: earnings, filings, script output | Edit SSOT files unless a task says so; place orders |
| Coding agent | PC or host, on request | Implement an approved plan as a diff, after a backup | Invent scope, commit or push without approval, run undeclared system changes |
| Always-on host | Small always-on machine | File sync peer, cheap health jobs (lint, conflict audit, calendar refresh), optional fallback backup | Git push; hold the only copy of the vault |
| Windows PC | Local workstation | Night collect, research automations, the human's editor | Be the only copy of the vault |
| Phone | Mobile vault client | Read and light edits; third sync peer | - |

A local chat helper can sit on the always-on host for event-driven notes (for example a receipt photo). Recurring investment work still belongs to Grok Bot, so two systems do not own the same cron.

## The vault

One folder tree is the SSOT. Typical top-level areas (adapt the names):

- `AGENTS.md` - standing rules every tool reads first.
- `invest/` - principles, decision process, jobs list, cards, kill-trigger JSON, net-worth snapshot.
- `agents/inbox/` - reports only. Filename `YYYY-MM-DD_<source>.md`. Inbox holds facts and questions, not commands.
- `dashboard/` - generated snapshots and the night-collect log. Treat live generators as write-restricted.
- `archive/` - retired notes and conflict copies, with the relative path preserved.

A current-state note (short, dated `as-of`) can point to SSOT files. If that note is older than a threshold you set (48 hours is a workable default), ignore it and read the SSOT file itself.

**SSOT wins over memory.** A model recollection, a chat summary, or an old prompt is not a source. When two files disagree, write `CONFLICT`, give both paths and dates, and stop. Do not pick a winner quietly.

## Write levels

Copy this matrix into your own `AGENTS.md` and adjust the names.

| Level | Meaning |
|---:|---|
| 0 | Read and alert only |
| 1 | Propose, do not edit SSOT |
| 2 | Prepare a change for approval (diff, draft, card). Do not send and do not place orders |
| 3 | Money and irreversible actions: human only |

Grok Bot and the research / coding agents operate at levels 0-2 in the areas you assign them. Protected files (principles, the human's open decision note, live net-worth generators) change only after an explicit OK. Do not recreate retired files "because an old doc mentioned them."

## Data inputs

- Broker and cash-account balances: the night-collect snapshot, not a search snippet and not model arithmetic.
- Prices: a scripted quote source (Yahoo chart v8 is one working choice) or a script you maintain. Not a chatbot's memory of a price.
- Fundamentals and filings: SEC EDGAR (company facts / HTML 10-K, 10-Q, 8-K) as the primary US source; a second source (for example a fundamentals site or the issuer IR page) for the two-source check.
- Earnings dates: issuer IR or SEC, refreshed by a script before the weekday watcher. A calendar export without an IR or SEC confirm is `UNVERIFIED`.

Numbers in prose are calculated by a script. The report shows the command and the output.

## Supporting scripts (pattern, not a catalogue)

A `_tools/` (or similar) folder next to the vault is enough. Useful jobs, described generally:

- Refresh prices into the dashboard / watchlist.
- Lint vault wikilinks and basic integrity.
- Audit and archive file-sync conflicts.
- Fetch or refresh an earnings calendar.
- Watch live prices against kill triggers in JSON.
- Run pre-buy gates (two-source yield, limits, earnings blackout).
- Build research tables. The public cousin of that idea is [fcf-screener](https://github.com/eerawalk/fcf-screener).

Secrets live outside the vault (an ignored `.env` or a permissions-locked config directory). Agents do not read or write them.

## Sync

File sync keeps the vault identical on the PC, the always-on host, and the phone. Git, if you use it, is a backup and history tool, not the daily sync fabric. In the setup this playbook is drawn from, **push is done only from the Windows PC, and only after the human asks**. The always-on host never pushes.

Conflict policy is in [change-management.md](change-management.md).
