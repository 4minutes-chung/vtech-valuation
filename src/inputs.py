"""VTech Holdings (0303.HK) — model inputs.

Every number here is either (a) lifted from a company filing, in which case the
`# AR..` comment names it, or (b) an analyst assumption, in which case it sits
under ASSUMPTION and is stressed in `dcf.py`. Nothing is derived here.

Amounts are US$ millions unless the name says otherwise. Fiscal years end
31 March; FY2026 = year ended 31 March 2026.
"""

from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Reported history — AR2020 (FY19/20), AR2022 (FY21/22), AR2024 (FY23/24),
# AR2026 (FY25/26). Each list runs FY2019 -> FY2026.
# ---------------------------------------------------------------------------

YEARS = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]

REVENUE       = [2161.9, 2165.5, 2372.3, 2370.5, 2241.7, 2145.7, 2177.2, 2027.5]
ELP           = [ 914.3,  922.3,  978.5, 1025.5,  891.4,  810.6,  830.0,  782.5]
TEL           = [ 440.2,  400.9,  425.3,  407.3,  378.3,  307.9,  422.1,  414.2]
CMS           = [ 807.4,  842.3,  968.5,  937.7,  972.0, 1027.2,  925.1,  830.8]

GROSS_PROFIT  = [ 636.4,  663.6,  726.6,  669.1,  633.7,  634.9,  686.8,  663.4]
EBIT          = [ 193.2,  219.7,  266.2,  203.8,  180.5,  196.2,  188.7,  171.0]  # = "operating profit"
PBT           = [ 192.3,  212.3,  259.3,  194.6,  168.5,  191.3,  185.4,  166.8]
TAX_CHARGE    = [  21.0,   21.6,   28.4,   21.9,   19.3,   24.7,   28.6,   32.7]
NET_INCOME    = [ 171.3,  190.7,  230.9,  172.7,  149.2,  166.6,  156.8,  134.1]

TANGIBLE_DEP  = [  36.9,   37.8,   36.6,   41.4,   34.7,   33.2,   31.8,   31.6]
ROU_DEP       = [   0.0,   18.5,   21.8,   22.4,   21.1,   21.6,   22.7,   22.6]
AMORTISATION  = [   1.1,    0.9,    0.9,    0.8,    0.7,    0.6,    0.7,    0.7]
# Purchase of tangible assets, PLUS the separately-disclosed advance payments and
# deposits for non-current assets, which are cash capital outflows in the same
# investing section: FY2020 deposit 1.4 (AR2020 note), FY2024 advance payment
# 22.7 (AR2024 cash flow and note 8). Omitting them understates FY2024 capex by
# 70% and flatters that year's free cash flow.
TANGIBLE_CAPEX= [  37.3,   34.6,   48.0,   35.9,   27.9,   55.1,   29.5,   31.3]
PURCHASE_OF_TANGIBLES_ONLY = [37.3, 33.2, 48.0, 35.9, 27.9, 32.4, 29.5, 31.3]  # AR line item
LEASE_PRINCIPAL=[   0.0,   17.1,   19.8,   18.5,   18.8,   19.9,   21.7,   23.0]
LEASE_INTEREST= [   0.0,    5.7,    7.3,    9.1,    7.9,    7.8,    7.1,    6.2]  # finance cost, below EBIT

OPERATING_CF  = [ 249.3,  237.0,  280.3,  139.6,  238.8,  355.2,  225.3,  123.9]  # net, after lease interest and tax
WC_CASH_EFFECT= [  43.5,  -11.5,  -21.2,  -91.8,   34.5,  117.9,    8.4,  -79.4]  # +ve = inflow

CASH          = [ 237.0,  242.5,  343.8,  195.8,  198.5,  322.1,  335.6,  264.0]
INVENTORY     = [ 369.9,  372.6,  414.0,  553.3,  475.5,  348.0,  360.8,  402.9]
DEBTORS       = [ 319.1,  272.1,  318.9,  384.9,  324.3,  283.7,  331.2,  351.8]
CREDITORS     = [ 443.9,  390.8,  461.8,  567.2,  468.5,  418.8,  486.1,  466.8]
PROVISIONS    = [  24.9,   24.2,   26.4,   28.3,   25.6,   23.4,   27.1,   28.3]
COMPANY_NWC   = [ 222.8,  227.9,  251.6,  350.1,  311.3,  195.2,  184.4,  266.2]

TANGIBLE_ASSETS=[  84.3,   76.0,   92.2,   87.3,   74.9,   68.9,   90.3,   94.4]
ROU_ASSETS    = [   0.0,  154.8,  193.1,  180.8,  162.8,  140.9,  123.6,  108.0]
LEASE_LIAB    = [   0.0,  165.2,  206.1,  197.1,  179.9,  158.7,  142.1,  126.8]
EQUITY        = [ 607.0,  601.5,  731.1,  678.8,  634.7,  645.0,  644.4,  647.3]

DPS_US_CENTS  = [  70.0,   68.0,   85.0,   68.0,   61.0,   66.0,   61.0,   53.0]  # declared for the year

# FY2026 working-capital components, at the level the forecast rebuilds them.
# AR2026 balance sheet; trade/other split from the debtors and creditors notes.
FY26_WC = dict(
    inventory=402.9, trade_receivables=257.7, other_debtors=94.1,
    trade_payables=230.7, other_creditors=236.1, provisions=28.3,
    net_benefit_assets=6.6,
)
# Sums to 266.2, which is also the company-defined FY2026 net working capital.

# FY2026 dividend detail — AR2026 note 5 and the July 2026 announcements.
DIVIDEND_INTERIM_PAID = 43.0    # US17.0c declared and paid during FY2026
FINAL_DPS_USD = 0.36            # US36.0c, approved at the 23 July 2026 AGM
DIVIDENDS_PAID_CF = 154.4       # cash-flow line: FY2025 final (111.4) + FY2026 interim (43.0)

# ---------------------------------------------------------------------------
# Market and equity-bridge inputs
# ---------------------------------------------------------------------------

SHARES_ISSUED = 253.557466      # AGM poll result, 23 July 2026
SHARES_DILUTED_WAVG = 253.3     # AR2026 note 6, after Share Award Scheme shares
# Shares held for the Share Award Scheme are deducted from equity, so issued
# shares overstate the claim count by ~0.45m. The same figure divides both the
# dividend cash and the equity value, so the net effect is under 0.2%.
USD_HKD = 7.8418                # rate in the 27 July 2026 final-dividend announcement
CASH_MAR2026 = 264.0            # AR2026
ASSOCIATE_AND_INVESTMENTS = 3.3 # interest in associate 1.4 + investments 1.9
PRICE_HKD = 50.95               # delayed quote, 28 July 2026, ex-dividend. Grade B.
PRICE_HKD_CLOSE_CHECK = 51.65   # live quote on 31 July 2026, recorded at close-out


# ---------------------------------------------------------------------------
# Scenarios
# ---------------------------------------------------------------------------

@dataclass
class Scenario:
    """Six forecast years, FY2027 -> FY2032. One list entry per year."""
    name: str
    elp_growth: list
    tel_growth: list
    cms_growth: list
    gross_margin: list
    ebit_margin: list
    tangible_capex_pct: list      # of revenue
    inventory_days: list          # ending inventory / cost of sales
    receivable_days: list         # ending trade debtors / revenue
    payable_days: list            # ending trade creditors / cost of sales
    other_debtors_pct: list
    other_creditors_pct: list
    provisions_pct: list
    net_benefit_pct: list
    wacc: float
    terminal_growth: float
    operating_cash_reserve: float
    tax_rate: float               # applied to the taxable base chosen in Policy
    # Held flat across scenarios: these are structural, not cyclical.
    da_pct: list = field(default_factory=lambda: [0.027] * 6)
    lease_principal_pct: list = field(default_factory=lambda: [0.011] * 6)


# ASSUMPTION. FY2027 direction follows management's FY2026 results statement:
# group revenue to grow, ELP and TEL up, CMS broadly flat, gross margin down on
# higher material costs. Everything past FY2027 is analyst judgement.
BASE = Scenario(
    name="Base",
    elp_growth=[.03, .02, .015, .015, .01, .01],
    tel_growth=[.03, .02, .015, .015, .01, .01],
    cms_growth=[.00, .01, .015, .015, .015, .01],
    gross_margin=[.318, .318, .320, .321, .322, .322],
    ebit_margin=[.078, .080, .081, .082, .082, .082],
    tangible_capex_pct=[.020, .018, .016, .016, .016, .016],
    inventory_days=[112, 108, 105, 103, 103, 103],
    receivable_days=[46] * 6,
    payable_days=[62] * 6,
    other_debtors_pct=[.045] * 6,
    other_creditors_pct=[.115] * 6,
    provisions_pct=[.014] * 6,
    net_benefit_pct=[.003] * 6,
    wacc=.095,
    terminal_growth=.015,
    operating_cash_reserve=100.0,
    tax_rate=.196,
)

DOWNSIDE = Scenario(
    name="Downside",
    elp_growth=[-.05, -.02, .00, .01, .01, .01],
    tel_growth=[-.04, -.02, .00, .01, .01, .01],
    cms_growth=[-.03, .00, .01, .01, .01, .01],
    gross_margin=[.305, .300, .300, .305, .308, .310],
    ebit_margin=[.065, .063, .065, .068, .070, .070],
    tangible_capex_pct=[.018, .016, .015, .015, .015, .015],
    inventory_days=[120, 120, 115, 112, 110, 108],
    receivable_days=[50] * 6,
    payable_days=[58] * 6,
    other_debtors_pct=[.050] * 6,
    other_creditors_pct=[.110] * 6,
    provisions_pct=[.015] * 6,
    net_benefit_pct=[.003] * 6,
    wacc=.105,
    terminal_growth=.000,
    operating_cash_reserve=150.0,
    tax_rate=.210,
)

UPSIDE = Scenario(
    name="Upside",
    elp_growth=[.07, .05, .04, .03, .025, .02],
    tel_growth=[.06, .04, .03, .025, .02, .02],
    cms_growth=[.03, .03, .025, .02, .02, .02],
    gross_margin=[.322, .328, .330, .332, .332, .332],
    ebit_margin=[.086, .088, .090, .090, .090, .090],
    tangible_capex_pct=[.022, .020, .018, .018, .018, .018],
    inventory_days=[105, 100, 98, 96, 96, 96],
    receivable_days=[44] * 6,
    payable_days=[64] * 6,
    other_debtors_pct=[.043] * 6,
    other_creditors_pct=[.117] * 6,
    provisions_pct=[.013] * 6,
    net_benefit_pct=[.003] * 6,
    wacc=.0875,
    terminal_growth=.020,
    operating_cash_reserve=50.0,
    tax_rate=.190,
)

SCENARIOS = {s.name: s for s in (DOWNSIDE, BASE, UPSIDE)}

# The v3 workbook's tax assumption, kept only so the v3 reproduction test can
# set it. v3 taxed EBIT at these rates; v4 taxes EBIT less lease interest at the
# reported effective rate. See docs/valuation.md §"Tax".
V3_TAX_RATES = {"Downside": .200, "Base": .185, "Upside": .180}

# Lease liability runs at roughly 6.25% of revenue (126.8 / 2027.5 at FY2026)
# and has cost 4.6% a year across FY2024-FY2026. Additions are assumed to match
# principal repayments, so the liability tracks revenue rather than running off.
LEASE_LIABILITY_PCT_REVENUE = 126.8 / 2027.5
LEASE_INTEREST_RATE = 0.046

# The forecast values cash flows as of 31 March 2026, the last balance-sheet
# date: FY2027 sits at a mid-year exponent of 0.5. The price being compared
# against is 28 July 2026, 119 days later, and the equity bridge already sits on
# that date because it deducts the July final dividend. The operating value is
# therefore rolled forward over the stub so all three dates agree. Cash is left
# at face — it earns nothing like the cost of capital.
VALUATION_DATE_STUB_YEARS = 119 / 365
