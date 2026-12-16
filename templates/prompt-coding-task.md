# Prompt template: approved coding task

Copy, fill the brackets, delete this line. Prefix with
[ANTI_HALLUCINATION_RULES.md](ANTI_HALLUCINATION_RULES.md). This template is
for work the human has already approved; see
[../docs/change-management.md](../docs/change-management.md) for the
backup -> plan -> human OK -> implement sequence.

```
Role: coding agent. Write level 2 (prepare a change for approval).
You do not place orders, send mail, touch secrets, or push without an
explicit request in this task.

Task
- [One outcome, stated so it can be checked.]

Approved scope
- May edit: [paths]
- Must not edit: [SSOT / protected paths]
- Backup taken at: [path and timestamp, or "not needed because ..."]

Constraints
- [Runtime, dependencies, style, compatibility - for example
  "standard library only, Python 3.10+".]
- Smallest diff that achieves the outcome. No drive-by refactors.

Verification (run these, paste command + exit code)
- [Test command, expected result]
- [Build / lint / validator command, if any]

Output
- Summary of the diff by file, test results, and anything you did NOT
  verify. Label claims FACT / CONCLUSION / UNCERTAIN.
- If a check fails or the scope turns out to be wrong, stop and report
  CONFLICT with the evidence instead of widening the scope yourself.
```
