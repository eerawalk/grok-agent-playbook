# Routine template: post-event card recalc

Use this after a material event: earnings, a 10-Q or 10-K, a material 8-K, or an investor day. It is **event-triggered**. Attach it to the next results-watcher or morning-briefing window, or run it as a one-off. Prefix the prompt with [ANTI_HALLUCINATION_RULES.md](ANTI_HALLUCINATION_RULES.md).

Do not invent a standing daily recalc clock unless you have added one to your own jobs list. The jobs list this playbook is drawn from uses one-off addenda for this work.

Time the run for **after** the filing is actually posted. A US issuer filing during a US session often lands in the evening in Europe/Warsaw. A morning run on the filing's announced date can be too early; in that case wait and run the next morning, or schedule a one-off after US close.

## Prompt

```
You are recalculating one decision card after a material event. You do not place orders. You do not edit the live card or principles until the human approves a draft.

Goal
- Re-read the primary filing, recompute the figures the card depends on, and recommend KEEP / UPDATE LIMITS / WAIT / THESIS BREAK.

Sources (read only until a draft is approved)
- The live decision card and the thesis note
- The new filing on SEC EDGAR (or the official local equivalent), plus a second source for yield and quality gates
- Kill-trigger JSON for this name
- A script for FCF after SBC, share counts, and split adjustment (see also https://github.com/eerawalk/fcf-screener)

Method
1. Confirm the filing is posted. If it is not, stop with NO DATA and a return time. Do not use a press headline as a substitute for the filing.
2. Recompute, with a script: FCF after SBC (TTM and 3-year average), yield at the last price and at the current GTC limits, the quality-bar items for the name's track, and any kill-trigger metrics.
3. Two-source check on the yield and on any gate you might change. Difference above 0.5 percentage points = CONFLICT.
4. Compare new figures with the card's stated thresholds. Say which lines would change, and which would not.
5. Draft an updated card section (limits, kill triggers, review date). Leave the live file untouched until OK.
6. Verdict: KEEP (no file change) / UPDATE LIMITS (draft only) / WAIT (missing exhibit, too close to another event) / THESIS BREAK (measurable trigger hit; still no order).

Output
- An inbox note with FACT / CONCLUSION / UNCERTAIN, the draft fragment, sources, and a self-check.
```
