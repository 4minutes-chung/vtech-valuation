# VTech Holdings (0303.HK)

Valuation of the existing business. As-of 28 July 2026, reworked 2 August 2026.

## Don't buy it here

| | |
|---|---|
| Price | HK$50.95 |
| Base value | **HK$54.28** |
| Margin of safety | **6.1%** |
| Downside / Upside | HK$31.68 / HK$76.53 |
| First buy | **under HK$40.7** (25% MoS; 30% at HK$38.0) |
| AI education | US$0 |

Six percent is not a margin of safety, it's rounding. Two of the model's own
assumptions — terminal growth and required return — each move the value by more
than the entire gap to the price. There is no position here worth taking.

The reason to own VTech is not AI. The company has not disclosed an AI education
product, its revenue, or its economics, so it is worth zero until it isn't. The
reason to own VTech is that you are buying an unlevered toy manufacturer with
US$264m of cash, a 12× multiple and an 8.2% trailing yield — at a discount. At
HK$51 there is no discount, and that yield was covered 0.5× last year.

## What has to be true for the base case

FY2027 revenue grows ~1.8% and gross margin drops to 31.8% on the material costs
management has already warned about. Past FY2027 it is a 1–1.5% grower at an
8.2% EBIT margin. That is not heroic, and it is still only worth HK$54.

Note what the base case does **not** require: the US$79m that went into
inventory last year does not come back out. Net working capital runs 266.2 →
267.5 over the six years and FY2027 puts a further US$19m *in*. The release is
upside, not an assumption — which is also why "inventory does not normalise" is
a soft falsifier rather than a thesis-breaker.

## What actually kills it

**The dividend.** VTech declared US$134m for FY2026 and generated US$70m of
post-lease free cash flow — 0.5× cover. Cash fell from US$336m to US$264m. On
the eight-year average free cash flow of US$176m the dividend is covered 1.3×,
so this is a bad-year problem rather than a structural one, but it only resolves
if the inventory build reverses. If the dividend is held through another year
like FY2026, the balance sheet stops being the reason to be interested.

**The required return.** At HK$50.95 the market is demanding 10.1%. The model
argues 9.5%. The whole disagreement is 60 basis points on a discount rate — not
a view about LeapFrog.

## Falsifiers

- ELP declines despite the LeapMove rollout
- CMS stays structurally below FY2025 with no margin offset
- Gross margin below 30.5% without a recovery path
- Inventory does not normalise and the dividend is held anyway

Next evidence: FY2027 interim results, November 2026.

## The repo

```
README.md                      this
docs/valuation.md              the long version — reasoning, sources, model review
src/inputs.py                  every number, with the filing it came from
src/dcf.py                     the model
src/build_workbook.py          renders model/…_v4.xlsx from src/dcf.py
tests/test_dcf.py              29 tests; the first three reproduce the v3 workbook exactly
model/…_v4.xlsx                generated output — do not edit, rebuild it
model/…_v3.xlsx                the 28 July workbook, frozen
model/visual/                  PNG renders of the v3 sheets, frozen
notes/                         the 28 July research record, frozen
sources/                       annual reports (not committed — see sources/README.md)
```

```bash
python -m pytest tests -q          # 29 passed
cd src && python build_workbook.py # regenerate the workbook
```

The Excel file is a rendering, not the model. It contains no formulas. If a
number in it looks wrong, fix `src/` and rebuild — the workbook cannot drift
from the model because it is written from it.

## Why v4 differs from the 28 July workbook

| | HK$/share | |
|---|---:|---|
| v3 as published | 56.47 | |
| Charge interest on lease liabilities | 54.08 | −2.39 |
| Tax EBIT less lease interest at the reported 19.6% | 53.80 | −0.28 |
| Charge terminal reinvestment at a 30% return on capital | 52.76 | −1.04 |
| Value as of the 28 July price date, not 31 March | **54.28** | +1.51 |

v3 was arithmetically clean — this model reproduces all three of its cases to
six decimal places — but it treated leases as operating while never charging the
interest on them, taxed at a rate below the one the company actually reported,
capitalised a terminal cash flow carrying almost no reinvestment, and discounted
to 31 March while comparing against a 28 July price. The last one runs the other
way and is included anyway. `docs/valuation.md` §5 and
`notes/deep_review_2026-08-02.md` have the detail.
