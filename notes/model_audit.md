# VTech V3 model audit

**Audit date:** 28 July 2026  
**Audited workbook:** `model/VTech_Valuation_2026-07-28_v3.xlsx`  
**Verdict:** **READY WITH CAVEATS**

The workbook is suitable as a research-grade valuation range and watchlist decision tool. It is not a precise intrinsic-value certificate or an automatic trading rule.

## Audited outputs

| Case | Workbook value | Independent rederivation | Difference | Result |
|---|---:|---:|---:|---|
| Downside | HK$33.661645 | HK$33.661645 | < HK$0.000001 | PASS |
| Base | HK$56.469797 | HK$56.469797 | < HK$0.000001 | PASS |
| Upside | HK$78.575846 | HK$78.575846 | < HK$0.000001 | PASS |

The approved final-dividend cash was independently rederived as US$91.28068776m, producing pro-forma cash of US$172.71931224m. Both amounts tie to the workbook.

## Formula and scenario controls

- Exported-workbook formula-error scan: **0 matches**
- Historical ELP + TEL + CMS revenue ties to group revenue in all eight years: **PASS**
- Final-dividend cash and pro-forma cash bridge: **PASS**
- Live scenario selector changed the displayed revenue, free cash flow, working capital and cover-page valuation for Downside, Base and Upside: **PASS**
- 9.5% WACC / 1.5% terminal-growth sensitivity cell ties to the base DCF: **PASS**
- Terminal growth is below WACC in all cases: **PASS**
- Lease policy is internally consistent: lease principal is deducted as operating reinvestment and lease liabilities are not subtracted again: **PASS**
- AI education revenue and explicit option value are zero: **PASS**

## Independent recalculation

The DCF was rederived outside the workbook from product revenue, margins, taxes, depreciation and amortization, capital expenditure, lease principal, component working capital, mid-year discount factors, terminal value and the equity-value bridge.

The exported workbook was also opened and recalculated by LibreOffice Calc in a temporary QA copy. The recalculated downside, base and upside values remained HK$33.661645, HK$56.469797 and HK$78.575846, all model checks retained their expected status, and the recalculated copy contained no formula-error cells.

## Visual review

All 12 V3 model sheets and all 6 research-pack sheets were rendered and inspected.

Issues detected and corrected before finalization:

1. The first forecast change in working capital initially referenced the historical change rather than the FY2026 ending balance.
2. The selected-scenario display initially overlapped the workbook subtitle band.
3. Forecast inventory and receivable days initially inherited percentage formatting.
4. DCF EBIT and formula-derived per-share outputs initially had inappropriate display formats.

The final sheet visuals are retained under `model/visual/`.

## Remaining caveats

| Caveat | Severity | Treatment |
|---|---|---|
| HK$50.95 is a delayed secondary-provider price | Medium | Refresh before a transaction |
| WACC and operating-cash reserve are analyst assumptions | Medium | Explicit cases and sensitivity tables |
| Product-line margins and platform economics are not disclosed | Medium | Consolidated margin forecast; no platform premium |
| No dependable current consensus bridge is retained | Medium | No consensus comparison |
| FY2027 working-capital normalization remains uncertain | High forecast risk | Component schedule and downside case |
| AI education product and economics are not disclosed | High thesis risk | US$0 in all core cases |

## Audit conclusion

V3 corrects the decision-critical V2 defects: scenario linkage, sensitivity timing, historical free cash flow, working-capital architecture, tangible-asset roll-forward, ex-dividend cash, lease policy and AI valuation discipline.

The model is mathematically and mechanically reliable for its stated purpose. The investment conclusion remains a **watchlist at approximately HK$50.95**, with a research first-buy range near **HK$39–42** if the operating thesis is still intact.

## Close confirmation (31 July 2026)

Independent re-check on close day: DCF ties again; live quote ~HK$51.65 still WAIT (MoS ~8.5%). Base WC stress roughly HK$55.5–57.5. Project closed — no further work.
