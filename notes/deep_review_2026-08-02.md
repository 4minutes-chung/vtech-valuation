# VTech V3 independent deep review

**Review date:** 2 August 2026
**Reviewed:** `model/VTech_Valuation_2026-07-28_v3.xlsx`, `model/VTech_Research_Pack_2026-07-28.xlsx`, `notes/core_valuation.md`, `notes/model_audit.md`, `sources/vtech_annual_report_2026.pdf`
**Method:** formula-level read of all 12 + 6 sheets; DCF re-implemented in Python from workbook *inputs* only (no workbook outputs read); assumption stress; primary-source tie-out to the FY2026 annual report.
**Verdict:** **DECISION CONFIRMED, BASE VALUE NOT ROBUST.**

> **Superseded, 2 August 2026.** The findings below stand, but the corrections
> were implemented in `src/dcf.py` rather than left as stress cases, and two
> further corrections were added there: terminal reinvestment charged at a 30%
> return on capital (−HK$1.04), and discounting to the 28 July price date rather
> than to 31 March (+HK$1.51 — this one runs in favour of the stock and is
> applied anyway). **The current base case is HK$54.28, not the HK$53.99 quoted
> here.** See `README.md` and `docs/valuation.md` §5. This file is retained as
> the dated record of what the review found in the v3 workbook.

| | |
|---|---|
| Published base | HK$56.47 |
| Base after two definitional corrections | **HK$53.99** |
| Price used | HK$50.95 |
| Margin of safety, corrected | **5.6%** (was 9.8%) |
| Decision | **WAIT / WATCHLIST — unchanged, and better supported** |
| First-buy band | **HK$38–40** (revised down from HK$39–42) |

---

## 1. What the 28 July audit did and did not test

`model_audit.md` is a **mechanical** audit. Every PASS in it is a tie-out, a formula-error scan, or a recalculation-reproducibility check. Re-deriving HK$56.469797 to six decimals proves the arithmetic was re-implemented with the same inputs and the same formulas — it says nothing about whether the formulas express the right economics. This review covers only the layer the first audit did not reach: **cash-flow definition, assumption coherence, and robustness of the decision.**

## 2. Replication (control)

Rebuilt from scenario drivers, FY2026 actuals and the equity bridge, independent of workbook outputs.

| Case | Workbook | Independent rebuild | PV explicit | PV terminal | TV / EV |
|---|---:|---:|---:|---:|---:|
| Downside | HK$33.661645 | HK$33.661645 | 411.6 | 650.8 | 61.3% |
| Base | HK$56.469797 | HK$56.469797 | 634.0 | 1,115.8 | 63.8% |
| Upside | HK$78.575846 | HK$78.575846 | 785.8 | 1,628.9 | 67.5% |

Exact to six decimals in all three cases. The workbook computes what it says it computes.

## 3. Findings

| # | Sev | Finding | Effect on base |
|---|---|---|---:|
| F1 | High | **Forecast FCFF never charges interest on lease liabilities.** AR26 reports US$6.2m (FY2025: US$7.1m), booked below operating profit. The model's EBIT *is* operating profit, so lease interest is nowhere in `NOPAT + D&A − capex − lease principal − ΔNWC`. Under the model's own "leases are operating, liability not deducted in the bridge" policy, the full lease cash cost belongs in FCFF. The historical cross-check series is on the *stricter* definition — reported OCF is already net of lease interest — so history and forecast are not comparable. | **−HK$2.07** |
| F2 | High | **Tax rate sits below the realised rate in the first year of a rising regime.** Model: 18.5% of EBIT. FY2026 effective rate was **19.6%** (32.7 / PBT 166.8), up from 15.4%, with US$8.0m of Pillar Two tax first recognised; AR26 attributes the step-up to BEPS 2.0 global minimum tax of 15% in each jurisdiction. This is structural, not timing — FY2026 cash taxes paid (25.0) are lower but converge upward. On the model's EBIT base the equivalent rate is **19.1%** (32.7 / EBIT 171.0); use that, not 19.6%, or lease interest is deducted twice. | **−HK$0.42** at 19.1%; −HK$1.69 at 21% |
| F3 | High | **Terminal growth carries the decision.** g = 1.5% compounds a recovery the explicit window has *already* assumed — base revenue runs 2,027.5 → 2,207.5 by FY2032, above FY2019 — while the eight-year trend is 2,161.9 → 2,027.5, a −0.9% CAGR. Neither the reversal nor the perpetuity is tested against that trend; beyond the TV/EV share at row 50, the only terminal control is "g < WACC", which is a triviality. The gap over price (HK$5.52) is smaller than the range spanned by defensible g. | g=1.0% −HK$2.19; g=0.5% −HK$4.14; g=0.0% −HK$5.88 |
| F4 | Med | **Base assumes permanent working-capital efficiency better than any recent year.** Terminal inventory 103 days vs 107.8 actual at FY2026 (ending-balance basis) and 128 on the company's average basis. Holding FY2027 ratios flat forever. | **−HK$1.01** |
| F5 | Med | **`Decision Tests!A8` is a hardcoded `50.95`, not a link to `Assumptions!B35`.** Refreshing the price updates Cover, DCF and the WACC-ladder gap row but leaves the top row of the entry-price / margin-of-safety table stale. This is why the 31 July re-check at HK$51.65 had to be done by hand. | — |
| F6 | Med | **Two of eleven rows on the `Checks` sheet are hardcoded text.** `B14` (lease double-count) and `B15` (formula errors) are the literal string `"PASS"`, not formulas. They are assertions carried forward from a prior QA pass, not live controls. | — |
| F7 | Low | **`Assumptions!B35` uses the custom number format `HK$0.00`.** The raw XML stores `t="n"`, `<v>50.95</v>`, so the value is correct and **no calculation is affected**. But `H` is a date/time token in the OOXML number-format grammar and is unescaped here, so the format string is ambiguous: openpyxl types the cell as `datetime(1900, 2, 19, 22, 48)` rather than 50.95, meaning any tool-driven re-audit reads the price as a date. *Not verified in Excel or LibreOffice — neither was available on this machine, so the claim is limited to what openpyxl does.* Fix: `"HK$"0.00`. This class of defect is invisible to a formula-error scan. | — |
| F8 | Low | Share count uses 253.557466m issued (AGM). AR26 basic weighted average is 253.1m and diluted 253.3m after Share Award Scheme shares. Internally consistent — the same count divides the dividend cash and the equity value — so the net effect is <0.2%. | ~−HK$0.10 |

## 4. Assumption stress — base case

Control HK$56.47; price HK$50.95.

| Stress | Value | Δ | MoS |
|---|---:|---:|---:|
| Charge lease interest (F1) | HK$54.40 | −2.07 | 6.3% |
| Tax at 19.1% of EBIT — FY2026-equivalent (F2) | HK$56.05 | −0.42 | 9.1% |
| Tax at 21% of EBIT (further BEPS drift) | HK$54.78 | −1.69 | 7.0% |
| **F1 + F2 — "definitionally corrected base"** | **HK$53.99** | **−2.48** | **5.6%** |
| F1 + tax at 21% | HK$52.77 | −3.70 | 3.4% |
| Terminal g = 1.0% | HK$54.28 | −2.19 | 6.1% |
| Terminal g = 0.5% | HK$52.33 | −4.14 | 2.6% |
| Terminal g = 0.0% | HK$50.59 | −5.88 | −0.7% |
| WC never normalises (FY2027 ratios held) | HK$55.46 | −1.01 | 8.1% |
| EBIT margin flat 7.5% | HK$52.06 | −4.41 | 2.1% |
| EBIT margin flat 8.4% (= FY2026 actual) | HK$58.36 | +1.89 | 12.7% |
| Terminal reinvestment charged at ROIC 30% | HK$55.34 | −1.13 | 7.9% |
| Terminal reinvestment charged at ROIC 20% | HK$54.47 | −2.00 | 6.5% |
| WACC 8.5% | HK$63.97 | +7.50 | 20.4% |
| WACC 10.5% | HK$50.64 | −5.83 | −0.6% |
| **F1 + F2 + g=1.0%** | HK$51.90 | −4.57 | 1.8% |
| **F1 + F2 + g=0.5%** | HK$50.04 | −6.43 | −1.8% |
| **F1 + F2 + g=1.0% + WC flat** | HK$50.90 | −5.57 | −0.1% |

Corrected cases (lease interest charged, tax on the EBIT-equivalent basis): Downside **HK$31.92** (was 33.66) · Base **HK$53.99** (was 56.47) · Upside **HK$75.36** (was 78.58).

**Market-implied WACC** at HK$50.95 with g=1.5%: **10.44%** on published cash flows, **10.02%** on corrected cash flows, against the base assumption of 9.50%. The entire HK$5.52 gap between base value and price is a 50–95bp required-return judgment.

## 5. Verified correct — do not re-litigate

- **Mid-year terminal discounting is right, not a half-year error.** TV is discounted at exponent 5.5, the same as the final explicit year. For a perpetuity of mid-year flows starting at t=6.5, PV = [FCF₇/(w−g)] / (1+w)^5.5. The common "TV must be discounted at t=N" objection does not apply here. Reproduced independently.
- **The first-year ΔNWC anchor is on the same definition as the forecast.** `Working Capital!B23` = 266.2 is built from the same seven components (402.9 + 257.7 + 94.1 − 230.7 − 236.1 − 28.3 + 6.6) and happens to tie to the company-defined FY2026 figure. No apples-to-oranges opening delta.
- **Terminal reinvestment does not manufacture cash flow.** Capex 1.6% + lease principal 1.1% = D&A 2.7% exactly, and tangible capex 1.6% exceeds tangible depreciation 1.55%. Charging explicit steady-state reinvestment costs only HK$1.13–2.00.
- **Terminal value is not dominant.** 61.3% / 63.8% / 67.5% of EV, below the model's own 75% flag.
- **One FX rate.** 7.8418, sourced from the dividend announcement, used at `DCF!46` and once inside each sensitivity formula. No second rate anywhere in either workbook.
- **AI education is genuinely zero.** Revenue build row 17 is 0 across all six forecast years in all three cases; no premium enters through margin or multiple.
- **Segment tie, dividend bridge (US$91.28068776m), pro-forma cash (US$172.71931224m) and scenario linkage** all re-verified from source.
- **The FY2026 back-test gap reconciles exactly.** Model-construct FCFF 56.28 vs reported post-lease FCF 69.60, gap −13.32 = tax proxy −8.5, WC definition −2.4, lease interest **+6.2**, interest received −2.2, non-cash add-backs (SBP 4.1, impairment 2.1, FV 0.2) −6.4. The +6.2 term is F1, isolated.

## 6. Revised conclusion

The base case replicates perfectly and rests on a sound architecture, but **HK$56.47 is a point estimate with roughly ±HK$4 of assumption sensitivity in either direction, and the price sits inside that band.** The report's stated reason for waiting — "only about 11% upside, too small for model error" — understates the case. The defensible statement is:

> **At HK$50.95, base value is not distinguishable from price under any defensible assumption set.** Correcting two definitional items removes 45% of the gap (HK$2.48 of HK$5.52); adding a single further stress — g = 1.0%, or working capital that never normalises — removes essentially all of it.

Consequences for the closed file:

- **WAIT / WATCHLIST stands**, on stronger evidence than the original note gives.
- **First-buy band tightens to HK$38–40.** Against a corrected base of HK$53.99, a 25% margin of safety implies HK$40.5 and 30% implies HK$37.8. The published HK$39–42 band was calibrated to an uncorrected base; its top end delivers only 22.2% MoS on corrected numbers, below the model's own 25% rule.
- **The thesis to monitor is the required return, not the growth story.** The market is pricing ~10.0–10.4%; the model argues 9.5%. Interim evidence that changes cash-conversion risk moves that spread far more than any ELP/TEL growth surprise inside the explicit window.

## 7. Suggested edits if the file is ever reopened

Not applied — this archive is read-only.

1. Add a `Lease interest / revenue` row to `Assumptions` (0.31%, from AR26) and subtract it after tax in `DCF` row 29 / `Operating Model` row 18. Restores definitional parity with the historical series.
2. Raise the base cash-tax proxy to 19.1% of EBIT (= FY2026 tax charge 32.7 / EBIT 171.0, the EBIT-basis equivalent of the reported 19.6% effective rate) and cite the BEPS 2.0 commentary in AR26; note the risk it drifts higher. Do **not** apply 19.6% to EBIT alongside edit 1 — that deducts lease interest twice.
3. Link `Decision Tests!A8` to `Assumptions!$B$35`.
4. Replace the hardcoded `"PASS"` in `Checks!B14:B15` with live tests, or relabel the column as an assertion.
5. Change `Assumptions!B35` number format to `"HK$"0.00`.
6. Add a terminal-growth row to the decision block showing base value at g = 0.0% / 0.5% / 1.0%, alongside the existing reserve sensitivity.
