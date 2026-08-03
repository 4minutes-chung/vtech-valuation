# VTech Holdings — valuation

**0303.HK · valuation date 28 July 2026 · model rebuilt 2 August 2026**

Companion to `README.md`, which carries the conclusion. This document carries
the reasoning, the provenance of every input, and the review of what the
28 July workbook got wrong.

Amounts are US$ millions unless stated. Fiscal years end 31 March.
Primary sources are the FY2020, FY2022, FY2024 and FY2026 annual reports in
`sources/`, plus the July 2026 dividend and AGM announcements. Where a number is
an analyst assumption rather than a reported fact, it says so.

---

## 1. What the business is

Three product lines, reported separately, no product-line profitability
disclosure:

| | FY2019 | FY2026 | 7-year CAGR |
|---|---:|---:|---:|
| Electronic Learning Products | 914.3 | 782.5 | −2.2% |
| Telecommunication Products | 440.2 | 414.2 | −0.9% |
| Contract Manufacturing Services | 807.4 | 830.8 | +0.4% |
| **Group revenue** | **2,161.9** | **2,027.5** | **−0.9%** |

This is a mature business in mild secular decline, not a growth company. It
matters for the terminal value assumption in §6 and it is the single most
important fact about the investment.

The balance sheet is the other half of the story: no borrowings, US$264.0m of
cash at March 2026, US$126.8m of lease liabilities, US$647.3m of equity. Returns
on capital are high — a median of 40.1% across FY2020–FY2026 on working capital
plus tangible and right-of-use assets — because the manufacturing base is small
relative to sales. That is why capital expenditure of 1.6–2.0% of revenue is
enough to run it. The forecast settles lower, at 29.3% by FY2032, because the
tax rate is higher than it was in the strong years; that forecast figure, not
the historical median, is what §5 calibrates the terminal reinvestment to.

## 2. Reported history

| FY | Revenue | EBIT | EBIT % | Net income | Operating cash flow | Post-lease FCF | Effective tax |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 2,161.9 | 193.2 | 8.9% | 171.3 | 249.3 | 212.0 | 10.9% |
| 2020 | 2,165.5 | 219.7 | 10.1% | 190.7 | 237.0 | 185.3 | 10.2% |
| 2021 | 2,372.3 | 266.2 | 11.2% | 230.9 | 280.3 | 212.5 | 11.0% |
| 2022 | 2,370.5 | 203.8 | 8.6% | 172.7 | 139.6 | 85.2 | 11.3% |
| 2023 | 2,241.7 | 180.5 | 8.1% | 149.2 | 238.8 | 192.1 | 11.5% |
| 2024 | 2,145.7 | 196.2 | 9.1% | 166.6 | 355.2 | 280.2 | 12.9% |
| 2025 | 2,177.2 | 188.7 | 8.7% | 156.8 | 225.3 | 174.1 | 15.4% |
| 2026 | 2,027.5 | 171.0 | 8.4% | 134.1 | 123.9 | 69.6 | 19.6% |

Post-lease free cash flow is reported operating cash flow less capital
expenditure less the capital element of lease rentals. Two definitional points
that matter in §5. Operating cash flow as reported is already net of tax paid
and of interest on lease liabilities, so this series charges the lease interest
the v3 forecast omitted — though it also *includes* interest received (2.2 in
FY2026), which the forecast excludes because cash is valued in the equity
bridge. And capital expenditure here adds the separately-disclosed advance
payments for non-current assets: US$22.7m in FY2024 (AR2024 cash flow and note
8) and a US$1.4m deposit in FY2020. Both are cash capital outflows and both sit
outside the "purchase of tangible assets" line. Omitting the FY2024 item
overstates that year's free cash flow by US$22.7m.

Two things to read off this table. Free cash flow is violently lumpy: US$85m in
FY2022, US$280m in FY2024, US$70m in FY2026, on an eight-year mean of US$176m.
Any single year, including the most recent one, is a poor guide. And the
effective tax rate has doubled in three years, which is not noise — see §4.

## 3. FY2026 in detail

Revenue fell 6.9% to 2,027.5 and attributable profit fell 14.5% to 134.1. By
line: ELP −5.7% to 782.5, TEL −1.9% to 414.2, CMS −10.2% to 830.8.

Gross margin actually *improved*, to 32.7% from 31.5%. The problem was below
that line and in working capital. Company-defined net working capital rose from
184.4 to 266.2, a cash outflow of 79.4, with ending inventory at 402.9.
Management attributes part of the build to production for first-half FY2027
demand and to US tariffs already reflected in finished goods. That is plausible
and it is also unverifiable, so the downside case assumes it does not reverse.

Cash fell from 335.6 to 264.0 while 154.4 of dividends were paid.

Management guidance for FY2027, from the FY2026 results statement: group revenue
to grow, ELP and TEL up, CMS broadly flat, gross margin down on higher material
costs. The base case follows that direction and no further.

## 4. Forecast

Six explicit years, FY2027–FY2032. All drivers live in `src/inputs.py`.

### Revenue

Base case: ELP and TEL each +3% in FY2027, CMS flat, fading to ~1% by FY2032.
Group revenue reaches 2,207.5 by FY2032 — above FY2019. **The base case already
assumes the seven-year decline reverses**, which should be held in mind when
reading the terminal growth rate in §6.

LeapMove, LeapFrog Academy and any AI education product are not forecast as
separate revenue. VTech discloses no units, no installed base, no attach rate
and no platform margin, so there is nothing to forecast with. See §9.

### Margins

Base gross margin 31.8% in FY2027, consistent with the material-cost warning,
recovering to 32.2%. Base EBIT margin 7.8% rising to 8.2% — below FY2026's 8.4%
and well below the 10–11% of FY2020–FY2021.

Gross margin and EBIT margin are both free parameters, which means the operating
expense ratio they jointly imply is an output nobody sets. It is worth checking:
the base case implies 23.8–24.0% of revenue against FY2026's 24.3%. That is a
mild assumed efficiency gain, and it is disclosed on the `DCF Base` sheet of the
workbook rather than buried.

### Tax

**19.6% of EBIT less lease interest.** This is the reported FY2026 effective
rate (tax charge 32.7 over profit before tax 166.8), and the base was chosen so
that lease interest is deducted once rather than twice.

The rate is not a smoothed historical average on purpose. It went 12.9% → 15.4%
→ 19.6% across FY2024–FY2026, and the FY2026 annual report attributes the jump
to BEPS 2.0 and the 15% global minimum tax in each jurisdiction where the group
operates, recognising US$8.0m of Pillar Two tax for the first time. Cash taxes
paid in FY2026 were lower at 25.0, but that is a timing difference that closes.
Using a pre-BEPS average here would be modelling a regime that no longer exists.

### Reinvestment

- Tangible capital expenditure 2.0% of revenue in FY2027, normalising to 1.6%
- Total depreciation and amortisation 2.7% of revenue (FY2026: 54.9 / 2,027.5)
- Lease principal 1.1% of revenue
- Interest on lease liabilities: 4.6% on a liability held at 6.25% of revenue

Capital expenditure plus lease principal comes to exactly 2.7% — equal to
depreciation. That is deliberate, not an accident, and it means net fixed
reinvestment in the forecast is zero. It is defensible for an asset-light
business at 1–1.5% growth; it is *not* sufficient for the terminal value, which
is why §6 charges reinvestment explicitly.

### Working capital

Rebuilt from ending balances, not from the average-basis turnover days the
company reports:

> NWC = inventory + trade receivables + other debtors − trade payables
> − other creditors − provisions + net employee-benefit balances

The FY2026 opening balance on this definition is 402.9 + 257.7 + 94.1 − 230.7
− 236.1 − 28.3 + 6.6 = **266.2**, which also happens to equal the
company-defined figure. That tie matters: if the opening balance were on a
different definition from the forecast, the first year's movement would be
meaningless. It is tested in `tests/test_dcf.py`.

FY2026 reported inventory turnover of 128 days is an average-balance measure and
is used only as a risk signal. On the ending-balance basis used here, FY2026 was
108 days. The base case starts at 112 — deliberately worse than actual, to hold
some tariff and component-buffer risk — then normalises to 103.

## 5. What the v3 workbook got wrong

The 28 July workbook (`model/VTech_Valuation_2026-07-28_v3.xlsx`) was audited on
28 July and found mechanically sound. It is: this model reproduces all three of
its cases to six decimal places, and `tests/test_dcf.py` asserts that. But that
audit tested arithmetic, not economics. The full review is in
`notes/deep_review_2026-08-02.md`; the three changes that move the number:

### Interest on lease liabilities was never charged

v3 treats leases as operating — the principal is a reinvestment outflow and the
lease liability is not deducted in the equity bridge. That policy only closes if
the interest is charged too, because IFRS 16 puts lease interest *below*
operating profit, and v3's EBIT is operating profit. The interest was therefore
nowhere in the forecast: not in EBIT, not in the cash flow.

Working the algebra, the correct operating-lease free cash flow differs from
v3's by `t·(lease principal − ROU depreciation) − lease interest·(1−t)`. Since
lease principal (23.0) and ROU depreciation (22.6) nearly cancel, it collapses
to the after-tax lease interest. AR2026 reports US$6.2m of it (FY2025: 7.1).

The give-away is that v3's *historical* cross-check series was on the stricter
definition all along — reported operating cash flow is already net of lease
interest. History and forecast were not comparable.

**Effect: −HK$2.39.**

### The tax rate was below the one the company reported

v3 used 18.5% of EBIT against a reported effective rate of 19.6%, in the first
year of a tax regime that only ratchets up. Fixing this alongside the lease
change requires care: 19.6% is computed on profit before tax, which is *already*
after lease interest, so applying it to EBIT while separately deducting lease
interest would double-count. The model taxes `EBIT − lease interest` instead.

**Effect: −HK$0.28.**

### The terminal value carried no reinvestment

v3 capitalises FY2032 free cash flow directly. In that year capital expenditure
plus lease principal exactly equal depreciation, so the only reinvestment left
is the working-capital movement of 2.6 against NOPAT of 147.5 — a reinvestment
rate of 1.8%. At 1.5% perpetual growth that implies a return on *incremental*
capital of roughly 80%, forever. VTech's actual return on invested capital has a
FY2020–FY2026 median of 40.1% and has not exceeded 44.2%.

The model instead charges terminal reinvestment of `g / ROIC` of NOPAT, with
ROIC at the 40.1% median. Using the FY2026 trough figure of 29.3% would be
harsher and, given FY2026 was a weak year on both margin and working capital,
less honest.

The ROIC used is **30%**, which is where the forecast itself settles: the base
case produces 25.4% in FY2027 rising to 29.3% by FY2032 (`dcf.forecast_roic()`).
The FY2020–FY2026 historical median of 40.1% was rejected because it is drawn
partly from years when the effective tax rate was 10–11%, a regime the tax
assumption above explicitly rejects — and because a terminal return the forecast
never reaches is not a terminal return. Including goodwill (36.1) and
intangibles (13.3) in invested capital would pull the historical median to 35.6%
and the answer the same way.

**Effect: −HK$1.04.** Note this correction is not uniformly conservative: in the
upside case, where g = 2.0%, the g/ROIC charge is *smaller* than the FY2032
working-capital drag it replaces, so step (c) raises value by HK$0.24.

### The forecast was discounted to the wrong date

FY2027 sits at a mid-year exponent of 0.5, which places the present value as of
**31 March 2026** — the last balance-sheet date. The price it is compared against
is 28 July, and the equity bridge already sits on that date because it removes
the July final dividend. Three dates, one of them wrong.

The operating value is now rolled forward over the 119-day stub at the cost of
capital. Cash is not rolled: it does not earn 9.5%. This correction runs *in
favour* of the stock and is applied anyway.

**Effect: +HK$1.51.**

### Three mechanical defects, no valuation effect

- `Decision Tests!A8` held the price as a literal `50.95` instead of a link to
  `Assumptions!B35`, so refreshing the price left the entry-price table stale.
- `Checks!B14` and `Checks!B15` are the text string `"PASS"`, not formulas — two
  of eleven rows on the control sheet are assertions, not tests.
- `Assumptions!B35` uses the custom number format `HK$0.00`. `H` is a date token
  in the OOXML grammar and is unescaped, so openpyxl reads the price cell as
  `1900-02-19 22:48`. The stored value is correct and no calculation is
  affected, but a tool-driven re-audit reads the price as a date. Not verified
  in Excel or LibreOffice — neither was available.

### And what v3 got right

Worth recording so nobody "rediscovers" these as bugs:

- **Mid-year discounting of the terminal value at exponent 5.5 is correct.** For
  a perpetuity of mid-year flows beginning at t = 6.5, the present value is
  `[FCF₇/(w−g)] / (1+w)^5.5` — the same exponent as the final explicit year.
  `tests/test_dcf.py` proves it against a 4,000-term brute-force sum.
- The working-capital opening balance ties to the forecast definition.
- One FX rate, sourced from the dividend announcement, used consistently.
- Segment revenue ties to group revenue in all eight years.
- The ex-dividend cash bridge is right, and the pro-forma cash figure of
  172.71931224 is reproduced here to eight decimals.
- AI education is genuinely zero everywhere, not zero in the headline and
  smuggled into a margin.

### The FY2026 back-test

Running the forecast construct over FY2026 actuals gives 56.28 against reported
post-lease free cash flow of 69.60. The gap of −13.32 reconciles with a residual
of −0.02:

| | US$m |
|---|---:|
| Tax at the rate on EBIT vs taxes actually paid (25.0) | −8.5 |
| Working capital: balance movement 81.8 vs cash effect 79.4 | −2.4 |
| **Interest on lease liabilities not charged** | **+6.2** |
| Interest received 2.2 excluded (cash sits in the bridge) | −2.2 |
| Non-cash add-backs: share-based pay 4.1, impairment 2.1, fair value 0.2 | −6.4 |

This is what isolated the lease-interest term. A construct that cannot be
reconciled to reported cash flow line by line should not be trusted with a
terminal value.

## 6. Discount rate and terminal value

| Case | WACC | Terminal growth | Cash reserve |
|---|---:|---:|---:|
| Downside | 10.50% | 0.00% | 150 |
| Base | 9.50% | 1.50% | 100 |
| Upside | 8.75% | 2.00% | 50 |

**These are not three equally-weighted scenarios.** The downside stacks a higher
required return, zero terminal growth, a larger cash reserve, a higher tax rate
*and* worse operating drivers all at once, so HK$30.69 is a compound stress test
rather than a probability-weighted outcome. Its FY2027 free cash flow is US$1.5m
— that is the number to look at, not the per-share value.

The US$90.2m working-capital hit behind it is worth decomposing, because it is
not mostly inventory: inventory 42.0, other creditors 21.9, trade payables 15.7,
receivables 9.0, other debtors 3.2. The downside assumes VTech builds stock
*and* simultaneously loses supplier credit (payable days 62 → 58) and accrual
balances (11.6% → 11.0% of revenue). That compounding is deliberate but it is
the largest undiscussed driver in the case. Read the range as a span of what the
model can produce, not as a distribution.

The WACC is a stated required-return range, not a CAPM output. VTech has no
borrowings, so a weighted cost of capital is a cost of equity by another name,
and building one from a levered beta on a Hong Kong-listed toy manufacturer with
a US-dominated revenue base would be false precision. 9.5% for the base is a
judgement: mature, cyclical, no leverage, high payout, concentrated retail
customers, tariff-exposed.

Terminal growth of 1.5% is the weakest assumption in the model and should be
read against §1 — a business whose revenue has compounded at −0.9% for seven
years, in a forecast that has *already* assumed the decline reverses. It is an
assumption about long-run nominal pricing, not about VTech beating the market.

Terminal value is 63.3% of enterprise value in the base case (60.1% downside,
67.5% upside). That is high in absolute terms and normal for a six-year window.

## 7. Equity bridge

The 28 July price is after the 27 July ex-dividend date, so the March cash
balance cannot be carried across unchanged.

```
final dividend cash  = US$0.36 × 253.557466m shares = 91.28068776
pro-forma cash       = 264.0 − 91.28068776          = 172.71931224
equity value         = EV + pro-forma cash − operating-cash reserve + 3.3
```

The US$100m operating-cash reserve is an analyst assumption, not a
company-disclosed minimum. It is worth HK$1.55 per HK$50m and is sensitised at
50 / 100 / 150. The 3.3 is the interest in an associate (1.4) plus investments
(1.9), per AR2026.

Share count is the 253,557,466 issued shares confirmed at the 23 July 2026 AGM.
AR2026's basic weighted average is 253.1m and diluted 253.3m after shares held
for the Share Award Scheme; the same count divides both the dividend cash and
the equity value, so the net effect is under 0.2%.

## 8. Output

| Case | Value | vs price | Margin of safety | Terminal / EV |
|---|---:|---:|---:|---:|
| Downside | HK$31.68 | −37.8% | — | 60.1% |
| **Base** | **HK$54.28** | **+6.5%** | **6.1%** | 63.0% |
| Upside | HK$76.53 | +50.2% | 33.4% | 67.1% |

Base case: present value of the explicit forecast 620.6, present value of the
terminal value 1,058.4, **model enterprise value 1,678.9**. (Not to be confused
with the enterprise value implied by the market price, US$1,471m — see below.)

*Upside to price* and *margin of safety* are different quantities and the v3
notes quoted both without saying so. Upside is `value/price − 1` = 4.4%; margin
of safety is `1 − price/value` = 4.2%. The buy rule is written against value, so
margin of safety is the one that governs.

### WACC × terminal growth, base case

| g \ WACC | 8.50% | 9.00% | 9.50% | 10.00% | 10.50% |
|---|---:|---:|---:|---:|---:|
| 0.00% | 55.50 | 52.67 | 50.13 | 47.85 | 45.78 |
| 0.50% | 57.18 | 54.10 | 51.36 | 48.91 | 46.71 |
| 1.00% | 59.07 | 55.71 | 52.74 | 50.10 | 47.73 |
| **1.50%** | 61.23 | 57.52 | **54.28** | 51.41 | 48.86 |
| 2.00% | 63.71 | 59.59 | 56.01 | 52.89 | 50.12 |

The price of HK$50.95 sits inside this grid at half a dozen points. **The
valuation does not distinguish between "cheap" and "fair" at any assumption set
a reasonable person would defend.** That, not the 6.1%, is the finding.

### What the price implies

The market-implied required return on the base cash flows is **10.09%**, against
the model's 9.50%. The entire disagreement is 59 basis points on a discount rate.

At HK$50.95, on reported FY2026 numbers: market capitalisation US$1,647m,
**enterprise value implied by the price US$1,471m**, P/E 12.3×, EV/EBIT 8.6×,
dividend yield 8.2%. EV/EBIT is 9.3× if the lease liability is added back, which
is the like-for-like figure against an IFRS 16 EBIT. Free cash flow yield is 4.2%
on FY2026's trough and 10.7% on the eight-year mean.

**Dividend cover is the number to watch.** VTech declared US$134.4m for FY2026
against US$69.6m of post-lease free cash flow — **0.5× cover**. On the eight-year
mean free cash flow of US$176.4m it is 1.3×. So this is a bad-year problem, not
yet a structural one, but it resolves only if the working-capital build reverses.
(The US$154.4m in the FY2026 cash-flow statement is a different quantity — the
FY2025 final plus the FY2026 interim — and should not be compared to FY2026 free
cash flow.)

## 9. AI education: why the value is zero

VTech has the assets that would support an AI education product — the VTech and
LeapFrog brands, global retail distribution, manufacturing, age-graded content,
and platform products that sell additional content. It has not disclosed a
commercial AI education platform, its revenue, its unit economics, or a roadmap.

Standalone products were 87% of FY2026 ELP revenue, implying platform products
of roughly US$102m. LeapFrog Academy subscriptions were described as stable. An
AI-enabled baby monitor launched in Australia in May 2026 — that is
Telecommunication Products, not education.

Pricing an AI premium would require assumptions about unit sales, average
selling price, content attach rate, inference cost per child, moderation and
safety testing, parental-consent architecture, churn, and cannibalisation of
existing products. None of those can be grounded in current disclosure. A DCF
built on them would manufacture precision from a narrative.

The regulatory floor is real and specific. The FTC states that COPPA covers
connected toys and treats a child's recorded voice as personal information.
VTech settled FTC allegations over Kid Connect in 2018. In September 2025 the
FTC acted against robot-toy maker Apitor over a third-party component collecting
children's location data. The EU Toy Safety Regulation 2025/2509 adds conformity
obligations, and AI used as a safety component can trigger higher-risk
classification. None of this makes an AI education product impossible; it makes
privacy-by-design, data minimisation and third-party governance part of the unit
economics before the first unit ships.

**Gate for a non-zero value.** All of: a named product or platform; observable
price, target age, geography and privacy architecture; an adoption proxy from
units, installed base or retailer data; estimable recurring content economics;
disclosure of whether inference is local or cloud and how child data is retained
and deleted; and a mapping into ELP that does not double-count the existing
forecast. Passing the gate permits a probability-weighted forecast. It does not
justify an AI multiple.

Do not build a smart-toy TAM model. A market-size estimate is not evidence of
VTech revenue.

## 10. Limitations

- No product-line operating profit, platform revenue, LeapMove units, installed
  base, content attach rate or AI education revenue is disclosed. The margin
  forecast is consolidated and carries no platform premium.
- The WACC, the operating-cash reserve and every forecast operating driver are
  analyst assumptions.
- No dependable current analyst consensus was available, so there is no
  consensus bridge.
- HK$50.95 is a delayed secondary-provider quote (Grade B). The live quote on
  31 July was HK$51.65, which does not change the conclusion.
- FY2027 working-capital normalisation is the largest single forecast
  uncertainty and management's tariff explanation cannot be verified externally.
- This is a valuation range for internal research. It is not a price target and
  the model's precision is not its accuracy.

Four judgment calls a reasonable reader would argue with, none of which changes
the decision:

1. **Terminal growth of 1.5% exceeds the forecast's own terminal-year growth of
   1.0%** — the perpetuity accelerates just as the explicit period decelerates.
   At g = 0.5–1.0% the base is HK$51.36–52.74 and the margin of safety is 0.9%
   to 3.4%.
2. **The US$100m operating-cash reserve is worth HK$3.09**, more than the entire
   gap to the price. Working capital is already modelled in full, so the reserve
   asserts that US$100m of cash is permanently trapped and worth nothing to a
   shareholder. That is conservatism rather than economics, and it is stacked
   with the WACC across the cases (150 / 100 / 50).
3. **The contracted lease tail is discounted at 9.5%, not at its own 4.6%.**
   AR2026 note 23 gives undiscounted payments of 145.3; at 4.6% that is 126.6,
   reproducing the 126.8 carrying value, and at 9.5% it is 111.2. The gap is
   HK$0.38 after tax. Future renewals are genuinely operating and correctly
   discounted at the cost of capital, so only the contracted portion is
   mispriced.
4. **The terminal reinvestment charge is not uniformly conservative** — see §5.

## 11. Sources

**Company** — FY2020, FY2022, FY2024, FY2026 annual reports (`sources/`);
[FY2026 annual results](https://www.vtech.com/en/press_release/2026/vtech-announces-fy2026-annual-results/);
[final dividend announcement, 27 Jul 2026](https://www.vtech.com/wp-content/uploads/2026/07/e_FinalDividendfortheyearended31March2026_Jul272026.pdf);
[AGM poll results, 23 Jul 2026](https://www.vtech.com/wp-content/uploads/2026/07/E_pollresult20260723.pdf);
[financial calendar](https://www.vtech.com/en/investors/financial-calendar/).

**Regulatory** — [FTC COPPA FAQ](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions);
[FTC 2025 COPPA amendments](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-finalizes-changes-childrens-privacy-rule-limiting-companies-ability-monetize-kids-data);
[FTC v. Apitor, Sep 2025](https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-takes-action-against-robot-toy-maker-allowing-collection-childrens-data-without-parental-consent);
[FTC VTech settlement, Jan 2018](https://www.ftc.gov/news-events/news/press-releases/2018/01/electronic-toy-maker-vtech-settles-ftc-allegations-it-violated-childrens-privacy-law-ftc-act);
[EU Toy Safety Regulation 2025/2509](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025R2509).

**Market** — delayed 28 July 2026 quote from Investing.com. Standardised
secondary provider, medium confidence, refresh before acting.

**Not load-bearing** — Dangol et al. (2026), *Toys that listen, talk, and play*
([arXiv:2604.02629](https://arxiv.org/abs/2604.02629)). Preprint, n=8, used for
caution only and for nothing quantitative.

---

*The 28 July research record is preserved unchanged in `notes/`. This document
supersedes `notes/core_valuation.md` and `notes/ai_optionality.md` for current
purposes; `notes/model_audit.md` and `notes/deep_review_2026-08-02.md` remain the
dated audit trail.*
