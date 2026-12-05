# Change management

Agents are useful at drafting and implementing. They are dangerous when they "just fix" a live system. This page is the brake.

## The sequence

Every system or vault change that is not a routine, pre-approved write follows the same four steps:

1. **Backup.** Copy the target files (and, for broader work, a dated archive of the vault or the repo) before any edit. Record the backup path in the plan.
2. **Plan.** A short written plan: goal, files in scope, files out of scope, risks, how you will verify, and a rollback path. Protected files are named explicitly.
3. **Human OK.** Wait for an explicit approval of **that** plan. A general "keep the system healthy" request is not approval. A declined or expired approval is final.
4. **Implement.** A coding agent (or the human) applies the approved diff only. Then run the stated verification (lint, tests, a sample of numbers) and write a self-check.

Do not start step 4 in the same turn as step 2 "to save time."

## Git

- No commit and no push without an explicit request.
- In the setup this playbook is drawn from, **push happens only from the Windows PC**. The always-on host never pushes.
- Do not amend, force-push, or skip hooks unless the human asked for that exact action and you have said what it would overwrite.

## File-sync conflicts

When a sync tool leaves a `*.sync-conflict-*` (or a same-folder "conflict" copy) next to a live file:

1. The unsuffixed file stays in place. That is the current vault file.
2. Move the conflict copy into `archive/sync-conflicts-YYYY-MM-DD/`, keeping the relative path. Do not delete it in the working tree. Do not edit it "in place" to force a merge.
3. If the contents differ in a way that matters, write `CONFLICT` with both paths and dates, and leave the choice to the human. Identical copies can be archived without a ping.
4. If a conflict copy exists and the clean file does not, do not guess. Report it, then restore the conflict copy as SSOT only after the human agrees.

A read-only audit script should be runnable at any time. A night or morning health job can run that audit and stay silent when the count is zero.

Do not touch the sync tool's own version folder (for example Syncthing `.stversions`). That is a separate version mechanism.

## Secrets and protected files

- Do not read or write `.env`, key files, or permission-locked config directories.
- Principles, the human's open decision note, and live net-worth generators change only after an explicit OK. Prefer running a generator over rewriting its output by hand.
- Do not invent balances or allocations. No source = `UNVERIFIED`.
- Do not delete notes; move them to the archive and keep the path.

## Mail, messages, and money

- Mail and chat go out only after the human approves. The agent prepares a draft.
- The human places every broker order and every transfer. The agent may prepare a card, a limit, and a checklist.
- "I already approved a similar change last month" is not approval for this one.

## Rollback

Name the backup in the plan so rollback is a copy back, not a reconstruction from memory. After a failed implement, restore from that backup, then stop and report.
