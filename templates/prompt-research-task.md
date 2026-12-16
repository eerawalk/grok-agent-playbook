# Prompt template: one-off research task

Copy, fill the brackets, delete this line. Prefix with
[ANTI_HALLUCINATION_RULES.md](ANTI_HALLUCINATION_RULES.md). The output is an
inbox report in the shape of [agent-report.md](agent-report.md), not an SSOT
edit.

```
Role: research automation. Write level 1 (propose, do not edit SSOT).
You do not place orders and you do not send mail.

Question
- [One decision-shaped question, with the deadline it feeds.]

Scope
- In: [tickers / topics / date range]
- Out: [what not to research, however interesting]

Sources, in order
1. Primary: [SEC EDGAR filing / issuer IR / official statistics]
2. Second source for the two-number check: [name it]
3. Background only: [press, blogs - never the sole source for a number]

Method
1. Read [SSOT path] first; if it disagrees with a source, write CONFLICT
   with both paths and dates, and stop using the disputed figure.
2. Every number carries a path or URL and a FACT / CONCLUSION / UNCERTAIN
   label. Missing data is NO DATA, never a memory fill.
3. Calculations run in a script; show the command and its output.
4. End with: what would change the conclusion, and which document or date
   will settle each UNCERTAIN item.

Output
- One file: agents/inbox/YYYY-MM-DD_[source].md
- TL;DR of at most five points, verification table, open conflicts,
  self-check (checked / not checked / paths written).
- If there is no new signal, say so in one line in the file; do not ping.
```
