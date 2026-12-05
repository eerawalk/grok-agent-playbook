# Daily loop (example schedule)

Times below are an **example** in Europe/Warsaw, taken from a live jobs list and then generalized. Copy the shape, not the exact minutes. All routines stay **silent** when there is no new signal, with one exception: a routine whose job is to be a reminder.

## Overnight on the Windows PC

| When (example) | Who | What |
|---|---|---|
| Shortly before collect (example: 03:32) | Task Scheduler | Start the research-automation app if it is not already running. |
| Night window (example: 03:20-05:45, job at 03:33) | Night-collect script | Wake the PC if needed, start a local dashboard, open or reuse a broker browser session, wait for a userscript to write a live-state JSON, then run a vault-sync step that writes a dated net-worth snapshot. Append start / success / failure lines to `dashboard/night_collect.log`. |
| Same night window, weekdays | Research automation | Write `agents/inbox/YYYY-MM-DD_research_results.md` (earnings, filings, kill-trigger watch). Facts only. No SSOT edits. No orders. |
| After sync, optional | Task Scheduler | Local vault backup, then sleep the PC once sync is healthy. |

Flow of a successful collect, paraphrased from a real night log:

1. Log a start line (this is how later routines know the PC actually woke).
2. Ensure the local dashboard server is up.
3. Reuse a warm broker session if a tab is still open; otherwise open a fresh session (cold start, may need a login).
4. Wait for the live-state JSON to refresh.
5. Run any lightweight bookkeeping sync you keep next to the vault.
6. Write or refresh the net-worth snapshot. Log success or a precise error (timeout, missing login, script warning).
7. Leave the dashboard tab ready for the next night.

If the log has **no start line** for today, the morning watcher must not pretend the research job ran. If it has a start line but **no research file**, treat that as "no events, no signal" and stay silent.

## Weekday morning

| When (example) | Who | What |
|---|---|---|
| Before the watcher (example: Mon-Fri 06:05) | Always-on host, zero-token script | Refresh the earnings calendar from primary sources so the watcher does not trust a stale date. |
| Shortly before briefing (example: 07:10) | Always-on host | Vault lint, backup freshness, conflict audit. Silence when healthy. |
| Weekdays 07:30 | Grok Bot - results watcher | Research-first read of today's inbox file, then verify two random numbers in SEC EDGAR (or the local equivalent filing source). Mismatch = `CONFLICT`. At most a short signal (for example three bullets). Details: [verification.md](verification.md) and [templates/routine-results-watcher.md](../templates/routine-results-watcher.md). |
| Daily 07:45 | Grok Bot - morning briefing | Net-worth from the night snapshot (or `NW snapshot stale` if the snapshot is missing - never invent a total), inbox from the last 24 hours, deadlines, mail to draft or flag. Silence when nothing is new. Template: [templates/routine-morning-briefing.md](../templates/routine-morning-briefing.md). |

## Monthly and event-driven

| When (example) | Who | What |
|---|---|---|
| 1st day of the month, morning (example: 09:00) | Grok Bot - allocator | Read principles, the latest snapshot, open cards, and room under sector and single-name caps. Propose where new cash could go. No orders. Template: [templates/routine-monthly-allocator.md](../templates/routine-monthly-allocator.md). |
| After a material event | Grok Bot - post-event recalc | Recalc the decision card after earnings, a 10-Q / 10-K, a material 8-K, or an investor day. This is **event-triggered**, attached to the next watcher or briefing window, or run as a one-off. There is no standing daily "recalc clock" in the jobs list this playbook is drawn from. Template: [templates/routine-post-event-recalc.md](../templates/routine-post-event-recalc.md). |

Optional slots you may add, still silent on success: a weekly vault-health pass, a weekly calendar backup, a weekend research / scout pass if you want one.

## What a "signal" is

A signal is a new fact the human should see: a filing, a breach or near-breach of a kill trigger, a `CONFLICT`, a stale or failed night collect, a deadline, or a card that is waiting for a yes / no / change. "The market moved and nothing in the rules fired" is not a signal.

## Failure behavior

- Night collect did not run, or the log has no fresh start line: do not invent balances. Say the snapshot is stale. The results watcher may fall back to a full manual-style review and say that the PC did not wake.
- Two files conflict: write both paths and stop. Do not merge.
- A delegated job times out: one retry, then stop and one short ping with the task path. No retry loops.
