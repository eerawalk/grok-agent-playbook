# Agent report template

Save research output as `agents/inbox/YYYY-MM-DD_<source>.md`. The inbox holds facts and questions, not commands. The consumer is the chief-of-staff routine; it reads, samples numbers, and (only when needed) moves conclusions into SSOT after the human agrees.

```md
# <Title> - YYYY-MM-DD

> Role: <routine or one-off>. Facts only. Zero orders. Zero SSOT edits unless the task says otherwise.
> Run time (timezone): YYYY-MM-DD HH:MM <zone>
> Snapshot used (FACT, path and timestamp), or NO DATA if missing.

## Summary of signals

1. ...
2. ...
3. ...

## Verification table

| Company (or item) | Threshold / kill trigger | Filing or live result | PASS / WATCH / FAIL / CRASH | Source URL or path |
|---|---|---|---|---|
| EXAMPLE only - EXMPL | Gross margin below 50% for 2 quarters | Q3 GM 51.2% (one quarter) | WATCH | https://www.sec.gov/... |

## Open conflicts

- CONFLICT - <what disagrees>: path A (date) vs path B (date). No silent merge.

## Facts, conclusions, uncertainties

- FACT - <statement> (path or URL).
- CONCLUSION - <statement, derived from the facts above>.
- UNCERTAIN - <what is still open, and which document will close it>.

## Self-check

- Checked: files opened, scripts run (command + exit code), primary sources queried.
- Not checked / limits: ...
- Compliance: wrote only this inbox file (or list every path you wrote). No orders. No sends.
```

Keep a short TL;DR of three to five points at the top of long reports, and sources at the bottom if you add a longer appendix.
