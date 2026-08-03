"""VTech DCF engine.

Two things live here: a forecast (`project`) and a valuation (`value`). Both are
driven by a `Policy` that names the three modelling choices where the v3
workbook and this model differ, so either version can be reproduced exactly:

    Policy.v3()  -> the 28 July 2026 workbook, to the sixth decimal
    Policy.v4()  -> the corrected model

Amounts are US$ millions; per-share values are HK$.
"""

from __future__ import annotations

from dataclasses import dataclass

import inputs as I

FORECAST_YEARS = [2027, 2028, 2029, 2030, 2031, 2032]


@dataclass(frozen=True)
class Policy:
    """The three places where a defensible model can disagree with itself."""

    tax_base: str            # "ebit" | "ebit_less_lease_interest"
    charge_lease_interest: bool
    terminal: str            # "last_fcf" | "roic"
    terminal_roic: float = 0.30   # only read when terminal == "roic"
    roll_to_price_date: bool = False

    @staticmethod
    def v3() -> "Policy":
        # The workbook taxes EBIT and never charges interest on lease
        # liabilities, then capitalises the final explicit year's free cash flow
        # directly, and values as of 31 March 2026. See docs/valuation.md §5.
        return Policy(tax_base="ebit", charge_lease_interest=False, terminal="last_fcf")

    @staticmethod
    def v4() -> "Policy":
        # Terminal ROIC is the level the forecast itself settles at (FY2032
        # NOPAT over closing working capital plus tangible and right-of-use
        # assets, ~29-30%), not the FY2020-26 historical median of 40%. The
        # median is drawn partly from years with a 10-11% effective tax rate,
        # a regime the tax assumption elsewhere in this model explicitly
        # rejects. A terminal return the forecast never reaches is not a
        # terminal return.
        return Policy(tax_base="ebit_less_lease_interest", charge_lease_interest=True,
                      terminal="roic", terminal_roic=0.30, roll_to_price_date=True)


@dataclass
class Year:
    year: int
    revenue: float
    elp: float
    tel: float
    cms: float
    cost_of_sales: float
    ebit: float
    lease_interest: float
    tax: float
    nopat: float
    da: float
    capex: float
    lease_principal: float
    nwc: float
    change_in_nwc: float
    fcff: float

    @property
    def implied_opex_pct(self) -> float:
        """Diagnostic. Gross margin and EBIT margin are both free parameters, so
        the operating-expense ratio they jointly imply is never looked at."""
        return (self.revenue - self.cost_of_sales - self.ebit) / self.revenue


def opening_nwc() -> float:
    w = I.FY26_WC
    return (w["inventory"] + w["trade_receivables"] + w["other_debtors"]
            - w["trade_payables"] - w["other_creditors"] - w["provisions"]
            + w["net_benefit_assets"])


def project(sc: I.Scenario, policy: Policy, tax_rate: float | None = None) -> list[Year]:
    """Six-year operating forecast. Working capital is built from ending
    balances, not from the average-basis turnover days the company reports."""
    tax_rate = sc.tax_rate if tax_rate is None else tax_rate
    elp, tel, cms = I.ELP[-1], I.TEL[-1], I.CMS[-1]
    prev_nwc = opening_nwc()
    out: list[Year] = []

    for t, year in enumerate(FORECAST_YEARS):
        elp *= 1 + sc.elp_growth[t]
        tel *= 1 + sc.tel_growth[t]
        cms *= 1 + sc.cms_growth[t]
        revenue = elp + tel + cms
        cost_of_sales = revenue * (1 - sc.gross_margin[t])
        ebit = revenue * sc.ebit_margin[t]

        # Leases are treated as operating throughout: the principal is a
        # reinvestment outflow and the liability is not deducted in the bridge.
        # That policy only closes if the interest is charged too, because EBIT
        # is operating profit and IFRS 16 puts lease interest below it.
        lease_interest = (revenue * I.LEASE_LIABILITY_PCT_REVENUE * I.LEASE_INTEREST_RATE
                          if policy.charge_lease_interest else 0.0)

        taxable = ebit - lease_interest if policy.tax_base == "ebit_less_lease_interest" else ebit
        tax = taxable * tax_rate
        nopat = ebit - lease_interest - tax

        da = revenue * sc.da_pct[t]
        capex = revenue * sc.tangible_capex_pct[t]
        lease_principal = revenue * sc.lease_principal_pct[t]

        nwc = (cost_of_sales * sc.inventory_days[t] / 365
               + revenue * sc.receivable_days[t] / 365
               + revenue * sc.other_debtors_pct[t]
               - cost_of_sales * sc.payable_days[t] / 365
               - revenue * sc.other_creditors_pct[t]
               - revenue * sc.provisions_pct[t]
               + revenue * sc.net_benefit_pct[t])
        change_in_nwc = nwc - prev_nwc
        prev_nwc = nwc

        out.append(Year(
            year=year, revenue=revenue, elp=elp, tel=tel, cms=cms,
            cost_of_sales=cost_of_sales, ebit=ebit, lease_interest=lease_interest,
            tax=tax, nopat=nopat, da=da, capex=capex, lease_principal=lease_principal,
            nwc=nwc, change_in_nwc=change_in_nwc,
            fcff=nopat + da - capex - lease_principal - change_in_nwc,
        ))
    return out


def terminal_value(schedule: list[Year], policy: Policy,
                   wacc: float, g: float) -> tuple[float, float]:
    """Returns (terminal value at end of FY2032, the FY2032 cash flow it capitalises).

    "last_fcf" capitalises the final explicit year's free cash flow as-is. That
    is what the v3 workbook does, and in the base case it implies an incremental
    return on capital of roughly 80% forever, because capex plus lease principal
    exactly equal D&A and the only reinvestment left is the change in working
    capital. "roic" instead charges the reinvestment that the assumed growth
    actually requires: g / ROIC of NOPAT.
    """
    last = schedule[-1]
    if policy.terminal == "roic":
        base_flow = last.nopat * (1 - g / policy.terminal_roic)
    else:
        base_flow = last.fcff
    return base_flow * (1 + g) / (wacc - g), base_flow


@dataclass
class Valuation:
    scenario: str
    schedule: list[Year]
    pv_explicit: float
    pv_terminal: float
    enterprise_value: float
    pro_forma_cash: float
    equity_value: float
    usd_per_share: float
    hkd_per_share: float

    @property
    def terminal_share(self) -> float:
        return self.pv_terminal / self.enterprise_value

    @property
    def upside_to_price(self) -> float:
        return self.hkd_per_share / I.PRICE_HKD - 1

    @property
    def margin_of_safety(self) -> float:
        """The buy rule is written against value, not against price. These are
        different numbers and the v3 note quotes both without saying so."""
        return 1 - I.PRICE_HKD / self.hkd_per_share


def value(sc: I.Scenario, policy: Policy, *, wacc: float | None = None,
          terminal_growth: float | None = None, tax_rate: float | None = None,
          reserve: float | None = None) -> Valuation:
    """Mid-year discounting throughout.

    The terminal value is discounted at 5.5 years, the same exponent as the
    final explicit year, and that is correct rather than a half-year error: a
    perpetuity of mid-year flows starting at t=6.5 has present value
    [FCF_7 / (w - g)] / (1 + w)^5.5.
    """
    wacc = sc.wacc if wacc is None else wacc
    g = sc.terminal_growth if terminal_growth is None else terminal_growth
    reserve = sc.operating_cash_reserve if reserve is None else reserve
    if g >= wacc:
        raise ValueError(f"terminal growth {g:.3%} must sit below WACC {wacc:.3%}")

    schedule = project(sc, policy, tax_rate=tax_rate)
    pv_explicit = sum(y.fcff / (1 + wacc) ** (t + 0.5) for t, y in enumerate(schedule))
    tv, _ = terminal_value(schedule, policy, wacc, g)
    pv_terminal = tv / (1 + wacc) ** 5.5

    # The discounting above values the operating business as of 31 March 2026,
    # the last balance-sheet date. The price it is compared against is 28 July,
    # and the bridge below already sits on that date because it removes the July
    # final dividend. Roll the operating value over the 119-day stub so all
    # three agree. Cash is not rolled: it does not earn the cost of capital.
    if policy.roll_to_price_date:
        stub = (1 + wacc) ** I.VALUATION_DATE_STUB_YEARS
        pv_explicit, pv_terminal = pv_explicit * stub, pv_terminal * stub
    ev = pv_explicit + pv_terminal

    # The 28 July price is after the 27 July ex-dividend date, so the March
    # cash balance cannot be carried across unchanged.
    pro_forma_cash = I.CASH_MAR2026 - I.FINAL_DPS_USD * I.SHARES_ISSUED
    equity = ev + pro_forma_cash - reserve + I.ASSOCIATE_AND_INVESTMENTS
    usd_ps = equity / I.SHARES_ISSUED

    return Valuation(
        scenario=sc.name, schedule=schedule, pv_explicit=pv_explicit,
        pv_terminal=pv_terminal, enterprise_value=ev, pro_forma_cash=pro_forma_cash,
        equity_value=equity, usd_per_share=usd_ps, hkd_per_share=usd_ps * I.USD_HKD,
    )


def value_v3(name: str, **kw) -> Valuation:
    """Reproduce the 28 July workbook exactly."""
    return value(I.SCENARIOS[name], Policy.v3(), tax_rate=I.V3_TAX_RATES[name], **kw)


def value_v4(name: str, **kw) -> Valuation:
    return value(I.SCENARIOS[name], Policy.v4(), **kw)


def implied_wacc(name: str, policy: Policy, target_hkd: float = I.PRICE_HKD,
                 tax_rate: float | None = None) -> float:
    """The required return that makes the model agree with the market."""
    sc = I.SCENARIOS[name]
    lo, hi = sc.terminal_growth + 1e-4, 0.40
    for _ in range(200):
        mid = (lo + hi) / 2
        v = value(sc, policy, wacc=mid, tax_rate=tax_rate).hkd_per_share
        lo, hi = (mid, hi) if v > target_hkd else (lo, mid)
    return mid


# ---------------------------------------------------------------------------
# Cross-checks against reported figures. These are not part of the valuation;
# they exist so the forecast construct can be held against what the company
# actually printed.
# ---------------------------------------------------------------------------

def historical_post_lease_fcf() -> list[float]:
    """Reported operating cash flow less capital expenditure less lease principal.

    Operating cash flow as reported is net of tax paid AND of interest on lease
    liabilities, so this series charges the lease interest the v3 forecast
    omitted. It is not identical to the v4 forecast measure: reported operating
    cash flow also *includes* interest received (2.2 in FY2026), which the
    forecast excludes because cash is valued separately in the equity bridge.
    Capital expenditure here includes advance payments for non-current assets.
    """
    return [ocf - capex - lp for ocf, capex, lp
            in zip(I.OPERATING_CF, I.TANGIBLE_CAPEX, I.LEASE_PRINCIPAL)]


def forecast_roic(name: str = "Base") -> list[float]:
    """Return on invested capital the forecast itself produces. This is what the
    terminal reinvestment charge is calibrated to."""
    v = value_v4(name)
    out = []
    for y in v.schedule:
        invested = y.nwc + I.TANGIBLE_ASSETS[-1] + I.ROU_ASSETS[-1] * (y.revenue / I.REVENUE[-1])
        out.append(y.nopat / invested)
    return out


def historical_roic() -> list[float]:
    """NOPAT over working capital plus tangible and right-of-use assets.
    FY2019 predates IFRS 16 and is not comparable to the years after it."""
    out = []
    for i in range(len(I.YEARS)):
        nopat = I.EBIT[i] * (1 - I.TAX_CHARGE[i] / I.PBT[i])
        invested = I.COMPANY_NWC[i] + I.TANGIBLE_ASSETS[i] + I.ROU_ASSETS[i]
        out.append(nopat / invested)
    return out


def fy2026_backtest() -> dict:
    """Run the *v3* FCFF construct over FY2026 actuals and reconcile the gap to
    reported cash flow. v3 is the subject because the point of the exercise is
    to isolate what that construct was missing. Every term must be named; an unexplained
    residual means the construct is doing something undocumented."""
    ebit, pbt, tax = I.EBIT[-1], I.PBT[-1], I.TAX_CHARGE[-1]
    da = I.TANGIBLE_DEP[-1] + I.ROU_DEP[-1] + I.AMORTISATION[-1]
    construct = ebit * (1 - tax / pbt) + da - I.PURCHASE_OF_TANGIBLES_ONLY[-1] - I.LEASE_PRINCIPAL[-1] - 81.8
    reported = historical_post_lease_fcf()[-1]
    bridge = {
        "tax: rate on EBIT vs taxes actually paid (25.0)": -8.5,
        "working capital: balance move 81.8 vs cash effect 79.4": -2.4,
        "lease interest 6.2 not charged by the v3 construct": +6.2,
        "interest received 2.2 excluded (cash sits in the bridge)": -2.2,
        "non-cash addbacks: share-based pay 4.1, impairment 2.1, fair value 0.2": -6.4,
    }
    return {"construct": construct, "reported": reported,
            "gap": construct - reported, "bridge": bridge,
            "residual": construct - reported - sum(bridge.values())}


def market_multiples(price_hkd: float = I.PRICE_HKD) -> dict:
    """What the price implies on reported FY2026 numbers. Absent from v3, and
    the single fastest sanity check on a DCF."""
    mcap_usd = price_hkd * I.SHARES_ISSUED / I.USD_HKD
    pro_forma_cash = I.CASH_MAR2026 - I.FINAL_DPS_USD * I.SHARES_ISSUED
    ev = mcap_usd - pro_forma_cash - I.ASSOCIATE_AND_INVESTMENTS
    dps_usd = I.DPS_US_CENTS[-1] / 100
    declared = dps_usd * I.SHARES_ISSUED
    fcf26 = historical_post_lease_fcf()[-1]
    fcf_mean = sum(historical_post_lease_fcf()) / len(I.YEARS)
    return {
        "market_cap_usd": mcap_usd,
        "enterprise_value_usd": ev,
        "pe_fy2026": mcap_usd / I.NET_INCOME[-1],
        # EV here is lease-free, over an IFRS 16 EBIT. Adding the lease
        # liability back gives the lease-adjusted multiple.
        "ev_ebit_fy2026": ev / I.EBIT[-1],
        "ev_ebit_fy2026_lease_adjusted": (ev + I.LEASE_LIAB[-1]) / I.EBIT[-1],
        "dividend_yield": dps_usd * I.USD_HKD / price_hkd,
        "fcf_yield_fy2026": fcf26 / mcap_usd,
        "fcf_yield_8y_mean": fcf_mean / mcap_usd,
        "dividend_declared_fy2026": declared,
        "dividend_cover_fy2026": fcf26 / declared,
        "dividend_cover_8y_mean": fcf_mean / declared,
    }
