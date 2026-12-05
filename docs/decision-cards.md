# Decision cards, tracks, debate, and kill triggers

No purchase and no sale without a written decision card. A price opportunity does not waive the card. Agents do not place orders. The human places limit / GTC orders only (never a market order, in the process this playbook is drawn from).

The thesis on the card follows this shape:

> I own X because [mechanism]. I will see it in [metric]. Thesis breaks when [threshold].

## Tracks A, B, and G (pattern)

Every candidate must pass **one** of three tracks. Narrative, insider buys, or 13F accumulation can raise priority in the queue; they do not lower the hurdle. Figures are verified in a 10-K / 10-Q and in a second source. Yields here are free-cash-flow (FCF) yield **after** stock-based compensation (SBC), which is the same lens as [fcf-screener](https://github.com/eerawalk/fcf-screener).

The percentage floors below are the **example** hurdles used in the setup this playbook is drawn from. Set your own numbers in your principles file.

| Track | Idea | Example entry gate | Extra bar |
|---|---|---|---|
| A - deep value (default) | Pay a high cash yield | FCF yield after SBC at least 5.5% (trailing) | A tighter GTC trigger at a still-higher yield (7% is the example) |
| B - quality at a fair price | Pay up only if quality is strict | FCF yield after SBC at least 3.5% (4% preferred) | **All** of: ROIC above 20%, a durable moat, FCF growth above 10% / year, net debt / FCF below 3x, not an income trap (payout below 60%) |
| G - high-growth quality | A small sleeve for faster growers | Expected weighted NET return in home currency at least a high hurdle (12% per year is the example, set as a premium over the safe-leg yield) | **All** of: revenue growth above 20% year-over-year for two verified years; FCF above 0 (or a clear breakeven inside 4 quarters) and gross margin above 50%; net debt / EBITDA below 1.5x; share dilution from SBC below 4% / year |

Track G is capped as a **sleeve** (example: at most 15% of equities, 2-3 slots). It does not borrow Track B's lower yield floor. Expected NET return in home currency, after your own tax and FX assumptions, must beat the yield on the **safe-leg** instrument you actually hold. Do not treat that safe leg as a liability, and do not propose moving it to fund a purchase.

Other binding limits belong in your principles file. Examples used in this pattern: a tech cap and a slightly higher cap if you group tech with a named adjacent cluster; a healthcare cap; a single-name cap (20% of equities is the example); a core book of roughly 8-10 names plus the Track G slots (about 10-13 tickers in total); no leverage, no options, no short selling; no buy inside 7 days of the next earnings date.

Conviction adds on tracks A and B are sized in at least two tranches.

## The debate

A single "pros and cons" memo is not a debate. Bull and bear run as **isolated** analyses (separate sessions or separate agents). Neither sees the other's text until a short response round.

```
1. FACTS  ->  2. BULL  --+
                         +-->  4. RESPONSE ROUND  ->  5. JUDGE  ->  6. CARD  ->  7. JOURNAL
          ->  3. BEAR  --+                                         |
                                                              Human: YES / NO / CHANGE
```

1. **Facts.** Fundamentals, news, sentiment (signal only), valuation at the limit, earnings calendar, and current portfolio-limit room. Every figure is FACT / CONCLUSION / UNCERTAIN, with a path.
2. **Bull.** Three to five numbered arguments. A bull scenario with what must happen. What would prove the bull wrong.
3. **Bear.** Three to five specific ways to lose money (not "the market can fall"). Bear and deep-bear scenarios. Measurable kill triggers. A trigger without a number is not a trigger.
4. **Response.** One short round: bull answers the bear's strongest point, bear answers the bull's. List what remains unresolved and which document will settle it.
5. **Judge.** Scenario table with probabilities and expected NET return in home currency; a hurdle test against the safe-leg yield; a yes/no checklist of principle limits. One `NO` blocks a BUY verdict. The judge does not invent exceptions.
6. **Card.** Verdict, GTC limit, share count (fractional is allowed in this pattern), tranches, exit rules, review date. Template: [templates/decision-card.md](../templates/decision-card.md).
7. **Journal.** One row for every verdict, including WAIT and PASS. Revisit at +6 and +12 months.

Judge verdicts: **BUY** / **WAIT** (with a condition and a return date) / **PASS** / **HOLD** / **SELL**. One sentence of why.

HOLD or WAIT after a routine results check does not need a full debate; a journal line is enough. A new position, an add, a sale, or a high-risk-tier change does need the full flow.

## Kill triggers

Each owned name and each serious watchlist name has a measurable thesis-break line, plus optional crash-drawdown GTC levels, in a JSON file the night watcher can read. The public schema, with **fictional** tickers, is [templates/kill_triggers.example.json](../templates/kill_triggers.example.json).

A trigger is a number you can re-read in a filing or a price series, for example "gross margin below 52% for two consecutive quarters" or "FCF below 600 million USD." When it fires, the verdict is a position review, not an automatic market sell. The human still places or cancels any order.

## Example card fragment (not a recommendation)

**Example only.** Example Co (`EXMPL`) is a fictional issuer used to show the shape of a thesis, not a real security.

> I own EXMPL because it converts a subscription base into rising free cash flow after SBC while keeping net debt negligible. I will see it in trailing FCF after SBC per diluted share, and in gross margin staying above 50%. Thesis breaks when gross margin is below 50% for two consecutive quarters, or when net debt / EBITDA exceeds 1.5x.

A Track A read would then show FCF yield after SBC from two sources, the gap in percentage points, the GTC limit that restores the hurdle, and the judge's expected NET return versus the safe-leg yield.
