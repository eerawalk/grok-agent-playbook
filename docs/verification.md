# Verification: research-first, then two random numbers

The weekday results watcher does not re-scrape the web from scratch every morning. A research automation already ran overnight and wrote a structured inbox file. Grok Bot **starts with that file**, then proves a sample of it against the primary source.

This is cheaper, catches silent drift, and keeps two tools from inventing two different "truths."

## The rule

1. **Research-first.** Open today's inbox report (pattern: `agents/inbox/YYYY-MM-DD_research_results.md`). If the file exists, treat it as the first draft of facts, not as SSOT.
2. **Confirm the night collect actually started.** Read the start line in `dashboard/night_collect.log` for today.
3. **Pick two random numbers** from the report (prices, yields, share counts, margins, dates, thresholds). "Random" means you do not always check the first two rows.
4. **Re-read each number in the primary source** - for US issuers, the SEC EDGAR filing or the SEC company-facts API; for other markets, the official exchange / issuer feed you named in the report. A quote used as a live price is checked in the scripted quote source, not in a search snippet.
5. **Compare.** If both match within the tolerance you set (0.5 percentage points for yields and margins is the tolerance used in the decision process this playbook is drawn from), record `PASS` on the check. If they differ, write `CONFLICT`, both values, both paths or URLs, and stop using the disputed figure.
6. **Speak only if there is a signal.** At most a short list (three bullets is a good cap). No file plus a successful collect start means the research job ran and found no events: stay silent. No file and no collect start means the PC may not have woken: one line to that effect, then a full review if you still need coverage.

Missing source = `UNVERIFIED`. That gate fails. Do not fill the gap from memory.

## What the inbox report must make easy to check

The overnight report should already use the agent-report template: every figure tagged FACT / CONCLUSION / UNCERTAIN, every FACT with a path or URL, a PASS / WATCH / FAIL (or CRASH) column, open conflicts listed, and a self-check of what was and was not opened.

Grok Bot's job is not to rewrite that report. It is to sample it, escalate conflicts, and decide whether the human needs a ping.

## Worked method (fictional numbers)

This block is an **example** only. It is not a live holding and not a recommendation.

Report says: example issuer Example Co (ticker `EXMPL`) printed Q3 revenue of 12.4 billion USD, and operating margin of 18.1%.

- Check 1: open the 8-K exhibit on EDGAR, read the revenue line, confirm 12.4 billion USD. `PASS`.
- Check 2: recompute operating margin from the same exhibit (operating income / revenue). The exhibit implies 17.4%. That is 0.7 percentage points off, above the 0.5-point tolerance. Write `CONFLICT`: report 18.1% vs filing 17.4%, give both URLs, and do not use 18.1% in the ping.

## Tolerance and dates

- Yields, margins, percentages: difference above 0.5 percentage points = `CONFLICT`.
- Money amounts: they must match the filing after a clearly stated unit (USD millions vs billions is a frequent trap).
- Dates: an earnings date is confirmed only from IR or SEC. A third-party calendar is a hint, not a source.
- Share counts and per-share figures: check whether a split landed after the filing date. An unadjusted historic per-share figure over a post-split price is a known failure mode; see [fcf-screener](https://github.com/eerawalk/fcf-screener) for the public split-adjustment method.

## What this rule is not

It is not a substitute for reading a 10-Q before you change a card. Two sampled numbers can PASS and the rest of the report can still be wrong. After a material filing, run the [post-event recalc](../templates/routine-post-event-recalc.md) and re-read the primary document, not only the inbox summary.
