"""Render the model to Excel.

The workbook is an output, not a source. Nothing is calculated in it — every
figure is written from `dcf.py`, so the two cannot drift. Rebuild with:

    cd Vtech/src && python build_workbook.py

Writes model/VTech_Valuation_2026-08-02_v4.xlsx alongside the frozen v3 file.
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

import dcf
import inputs as I
from dcf import Policy

OUT = Path(__file__).resolve().parents[1] / "model" / "VTech_Valuation_2026-08-02_v4.xlsx"

INK = "1F2933"
RULE = Side(style="thin", color="D5DBE0")
H1 = Font(name="Calibri", size=15, bold=True, color=INK)
SUB = Font(name="Calibri", size=10, italic=True, color="6B7681")
HEAD = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BOLD = Font(name="Calibri", size=10, bold=True, color=INK)
BODY = Font(name="Calibri", size=10, color=INK)
FILL = PatternFill("solid", fgColor="2E4057")
BAND = PatternFill("solid", fgColor="F4F6F8")

NUM, ONE, PCT, MONEY, MULT = "#,##0.0", "#,##0.00", "0.0%", '"HK$"#,##0.00', '0.0"x"'


def sheet(wb, title, subtitle):
    ws = wb.create_sheet(title)
    ws["A1"], ws["A1"].font = title, H1
    ws["A2"], ws["A2"].font = subtitle, SUB
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "A5"
    return ws


def header(ws, row, labels, widths=None):
    for i, lab in enumerate(labels, start=1):
        c = ws.cell(row=row, column=i, value=lab)
        c.font, c.fill = HEAD, FILL
        c.alignment = Alignment(horizontal="right" if i > 1 else "left", wrap_text=True)
    for i, w in enumerate(widths or [], start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


def row(ws, r, label, values, fmt=NUM, bold=False, band=False):
    c = ws.cell(row=r, column=1, value=label)
    c.font = BOLD if bold else BODY
    if band:
        c.fill = BAND
    for i, v in enumerate(values, start=2):
        c = ws.cell(row=r, column=i, value=v)
        c.font, c.border = (BOLD if bold else BODY), Border(top=RULE) if bold else Border()
        c.number_format = fmt if isinstance(v, (int, float)) else "General"
        c.alignment = Alignment(horizontal="right")
        if band:
            c.fill = BAND
    return r + 1


# ---------------------------------------------------------------------------

def summary(wb):
    ws = sheet(wb, "Summary", "Generated from src/dcf.py — no formulas in this workbook")
    v4 = {n: dcf.value_v4(n) for n in ("Downside", "Base", "Upside")}
    v3 = {n: dcf.value_v3(n) for n in ("Downside", "Base", "Upside")}
    b = v4["Base"]

    r = 5
    header(ws, r, ["Decision", "", "", ""], [46, 15, 15, 15]); r += 1
    r = row(ws, r, "Action", ["WAIT / WATCHLIST"])
    r = row(ws, r, "Price used (delayed, 28 Jul 2026, ex-div)", [I.PRICE_HKD], MONEY)
    r = row(ws, r, "Base value per share", [b.hkd_per_share], MONEY, bold=True)
    r = row(ws, r, "Margin of safety at that price", [b.margin_of_safety], PCT)
    r = row(ws, r, "Buy rule", ["25% margin of safety"])
    r = row(ws, r, "First buy (25% margin of safety)", [b.hkd_per_share * .75], MONEY)
    r = row(ws, r, "Buy range (30% margin of safety)", [b.hkd_per_share * .70], MONEY)
    r = row(ws, r, "AI education contribution", [0.0], ONE)

    r += 2
    header(ws, r, ["Case", "v3 (28 Jul)", "v4 (2 Aug)", "Change", "Terminal / EV"]); r += 1
    for n in ("Downside", "Base", "Upside"):
        r = row(ws, r, n, [v3[n].hkd_per_share, v4[n].hkd_per_share,
                           v4[n].hkd_per_share - v3[n].hkd_per_share, None], MONEY,
                bold=(n == "Base"))
        ws.cell(row=r - 1, column=5, value=v4[n].terminal_share).number_format = PCT
        ws.cell(row=r - 1, column=5).alignment = Alignment(horizontal="right")

    r += 2
    header(ws, r, ["Bridge from v3 to v4, base case", "HK$/share", "Change", ""]); r += 1
    prev = None
    for label, pol, tr in BRIDGE_STEPS:
        v = dcf.value(I.BASE, pol, tax_rate=tr).hkd_per_share
        r = row(ws, r, label, [v, None if prev is None else v - prev], MONEY)
        prev = v

    r += 2
    m = dcf.market_multiples()
    header(ws, r, ["What the price implies (FY2026 reported)", "Value", "", ""]); r += 1
    r = row(ws, r, "Market capitalisation (US$m)", [m["market_cap_usd"]])
    r = row(ws, r, "Enterprise value (US$m)", [m["enterprise_value_usd"]])
    r = row(ws, r, "P / E", [m["pe_fy2026"]], MULT)
    r = row(ws, r, "EV / EBIT", [m["ev_ebit_fy2026"]], MULT)
    r = row(ws, r, "Dividend yield", [m["dividend_yield"]], PCT)
    r = row(ws, r, "Free cash flow yield, FY2026", [m["fcf_yield_fy2026"]], PCT)
    r = row(ws, r, "Free cash flow yield, 8-year mean", [m["fcf_yield_8y_mean"]], PCT)
    r = row(ws, r, "Dividend cover, FY2026", [m["dividend_cover_fy2026"]], MULT, bold=True)
    r = row(ws, r, "Dividend cover, 8-year mean free cash flow", [m["dividend_cover_8y_mean"]], MULT)
    r = row(ws, r, "Required return implied by the price", [dcf.implied_wacc("Base", Policy.v4())], PCT)


BRIDGE_STEPS = [
    ("v3 as published", Policy.v3(), I.V3_TAX_RATES["Base"]),
    ("Charge interest on lease liabilities", Policy("ebit", True, "last_fcf"), I.V3_TAX_RATES["Base"]),
    ("Tax EBIT less lease interest at 19.6%", Policy("ebit_less_lease_interest", True, "last_fcf"), None),
    ("Charge terminal reinvestment at 40% ROIC", Policy.v4(), None),
]


def case_sheet(wb, name):
    v = dcf.value_v4(name)
    sc = I.SCENARIOS[name]
    ws = sheet(wb, f"DCF {name}", f"WACC {sc.wacc:.2%} · terminal growth {sc.terminal_growth:.2%} "
                                  f"· operating-cash reserve US$ {sc.operating_cash_reserve:,.0f}m")
    yrs = [y.year for y in v.schedule]
    r = 5
    header(ws, r, ["US$ millions"] + yrs, [42] + [12] * 6); r += 1
    g = lambda f: [f(y) for y in v.schedule]  # noqa: E731
    r = row(ws, r, "Electronic Learning Products", g(lambda y: y.elp))
    r = row(ws, r, "Telecommunication Products", g(lambda y: y.tel))
    r = row(ws, r, "Contract Manufacturing Services", g(lambda y: y.cms))
    r = row(ws, r, "Revenue", g(lambda y: y.revenue), bold=True)
    r = row(ws, r, "Cost of sales", g(lambda y: -y.cost_of_sales))
    r = row(ws, r, "Implied operating-expense ratio", g(lambda y: y.implied_opex_pct), PCT, band=True)
    r = row(ws, r, "EBIT", g(lambda y: y.ebit), bold=True)
    r = row(ws, r, "Interest on lease liabilities", g(lambda y: -y.lease_interest))
    r = row(ws, r, "Tax", g(lambda y: -y.tax))
    r = row(ws, r, "NOPAT", g(lambda y: y.nopat), bold=True)
    r = row(ws, r, "Depreciation and amortisation", g(lambda y: y.da))
    r = row(ws, r, "Tangible capital expenditure", g(lambda y: -y.capex))
    r = row(ws, r, "Lease principal", g(lambda y: -y.lease_principal))
    r = row(ws, r, "Net working capital", g(lambda y: y.nwc))
    r = row(ws, r, "Change in net working capital", g(lambda y: -y.change_in_nwc))
    r = row(ws, r, "Free cash flow to the firm", g(lambda y: y.fcff), bold=True)
    r = row(ws, r, "Discount period (mid-year)", [t + 0.5 for t in range(6)], ONE)
    r = row(ws, r, "Present value", [y.fcff / (1 + sc.wacc) ** (t + .5)
                                     for t, y in enumerate(v.schedule)])
    r += 1
    r = row(ws, r, "Present value of explicit forecast", [v.pv_explicit], bold=True)
    r = row(ws, r, "Present value of terminal value", [v.pv_terminal], bold=True)
    r = row(ws, r, "Terminal value share of enterprise value", [v.terminal_share], PCT)
    r = row(ws, r, "Enterprise value", [v.enterprise_value], bold=True)
    r = row(ws, r, "Pro-forma cash after the July final dividend", [v.pro_forma_cash])
    r = row(ws, r, "Operating-cash reserve", [-sc.operating_cash_reserve])
    r = row(ws, r, "Associate and investments", [I.ASSOCIATE_AND_INVESTMENTS])
    r = row(ws, r, "Equity value", [v.equity_value], bold=True)
    r = row(ws, r, "Shares in issue (m)", [I.SHARES_ISSUED], "#,##0.000")
    r = row(ws, r, "USD / HKD", [I.USD_HKD], "0.0000")
    r = row(ws, r, "Value per share", [v.hkd_per_share], MONEY, bold=True)
    r = row(ws, r, "Margin of safety at HK$50.95", [v.margin_of_safety], PCT)


def sensitivity(wb):
    ws = sheet(wb, "Sensitivity", "Base case, v4 policy. Bold cell is the base assumption set.")
    waccs = [.085, .09, .095, .10, .105]
    growths = [.0, .005, .01, .015, .02]
    r = 5
    header(ws, r, ["Terminal growth \\ WACC"] + [f"{w:.2%}" for w in waccs], [30] + [12] * 5); r += 1
    for g in growths:
        vals = [dcf.value(I.BASE, Policy.v4(), wacc=w, terminal_growth=g).hkd_per_share
                for w in waccs]
        r = row(ws, r, f"{g:.2%}", vals, MONEY, bold=(g == I.BASE.terminal_growth))

    r += 2
    header(ws, r, ["Operating-cash reserve (US$m)", "50", "100", "150", ""]); r += 1
    r = row(ws, r, "Value per share", [dcf.value(I.BASE, Policy.v4(), reserve=x).hkd_per_share
                                       for x in (50, 100, 150)], MONEY)

    r += 2
    header(ws, r, ["Terminal return on invested capital", "Value per share", "", ""]); r += 1
    for roic in (.25, .30, .35, .40, .50):
        p = Policy("ebit_less_lease_interest", True, "roic", roic)
        r = row(ws, r, f"{roic:.0%}" + ("  (base — FY2020-26 median)" if roic == .40 else ""),
                [dcf.value(I.BASE, p).hkd_per_share], MONEY, bold=(roic == .40))

    r += 2
    header(ws, r, ["Entry price", "Margin of safety", "Action", ""]); r += 1
    base = dcf.value_v4("Base").hkd_per_share
    for p in (51.65, 50.95, 45, 42, 40, 38, 35):
        mos = 1 - p / base
        act = "BUY-RANGE" if mos >= .30 else ("FIRST BUY" if mos >= .25 else "WAIT")
        r = row(ws, r, f"HK${p:.2f}", [mos, act], PCT)


def history(wb):
    ws = sheet(wb, "History", "Reported, from the FY2020, FY2022, FY2024 and FY2026 annual reports")
    r = 5
    header(ws, r, ["US$ millions"] + [f"FY{y}" for y in I.YEARS], [40] + [11] * 8); r += 1
    for label, series in [
        ("Revenue", I.REVENUE), ("Electronic Learning Products", I.ELP),
        ("Telecommunication Products", I.TEL), ("Contract Manufacturing Services", I.CMS),
        ("Gross profit", I.GROSS_PROFIT), ("EBIT", I.EBIT), ("Net income", I.NET_INCOME),
        ("Operating cash flow", I.OPERATING_CF), ("Tangible capital expenditure", I.TANGIBLE_CAPEX),
        ("Lease principal", I.LEASE_PRINCIPAL), ("Interest on lease liabilities", I.LEASE_INTEREST),
        ("Post-lease free cash flow", dcf.historical_post_lease_fcf()),
        ("Cash", I.CASH), ("Company-defined net working capital", I.COMPANY_NWC),
    ]:
        r = row(ws, r, label, series, bold=(label == "Post-lease free cash flow"))
    r = row(ws, r, "Gross margin", [g / rev for g, rev in zip(I.GROSS_PROFIT, I.REVENUE)], PCT, band=True)
    r = row(ws, r, "EBIT margin", [e / rev for e, rev in zip(I.EBIT, I.REVENUE)], PCT, band=True)
    r = row(ws, r, "Effective tax rate", [t / p for t, p in zip(I.TAX_CHARGE, I.PBT)], PCT, band=True)
    r = row(ws, r, "Return on invested capital", dcf.historical_roic(), PCT, band=True)
    r = row(ws, r, "Dividend per share (US cents)", I.DPS_US_CENTS, ONE, band=True)


def reconciliation(wb):
    ws = sheet(wb, "Reconciliation", "Two checks the model has to survive")
    r = 5
    header(ws, r, ["1. This model reproduces the v3 workbook", "Model", "Workbook", "Difference"],
           [52, 14, 14, 14]); r += 1
    for n, published in (("Downside", 33.661645), ("Base", 56.469797), ("Upside", 78.575846)):
        got = dcf.value_v3(n).hkd_per_share
        r = row(ws, r, n, [got, published, got - published], "#,##0.000000")

    r += 2
    b = dcf.fy2026_backtest()
    header(ws, r, ["2. FY2026 back-test of the cash-flow construct", "US$m", "", ""]); r += 1
    r = row(ws, r, "v3 construct applied to FY2026 actuals", [b["construct"]])
    r = row(ws, r, "Reported operating cash flow less capex less lease principal", [b["reported"]])
    r = row(ws, r, "Gap", [b["gap"]], bold=True)
    for k, v in b["bridge"].items():
        r = row(ws, r, "   " + k, [v])
    r = row(ws, r, "Unexplained residual", [b["residual"]], bold=True)

    r += 2
    header(ws, r, ["3. Known defects in the v3 workbook", "", "", ""]); r += 1
    for line in [
        "Forecast free cash flow never charged interest on lease liabilities (US$6.2m in FY2026)",
        "Tax was 18.5% of EBIT against a reported FY2026 effective rate of 19.6% under BEPS 2.0",
        "Terminal value capitalised FY2032 cash flow with almost no reinvestment behind it",
        "Decision Tests!A8 held the price as a literal 50.95 rather than a link",
        "Checks!B14 and B15 were the text 'PASS', not live tests",
        "Assumptions!B35 used the number format HK$0.00, whose unescaped H is a date token",
    ]:
        r = row(ws, r, line, [])


def main():
    wb = Workbook()
    wb.remove(wb.active)
    summary(wb)
    for n in ("Base", "Downside", "Upside"):
        case_sheet(wb, n)
    sensitivity(wb)
    history(wb)
    reconciliation(wb)
    OUT.parent.mkdir(exist_ok=True)
    wb.save(OUT)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
