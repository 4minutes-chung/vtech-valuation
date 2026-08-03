"""Tests for the VTech model.

The first test is the important one: it reproduces the 28 July 2026 workbook to
the sixth decimal from inputs alone. Everything after it is a correction to a
model that is known to be reproduced, not a rewrite of one that isn't.

Run:  cd Vtech && python -m pytest tests -q
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import dcf  # noqa: E402
import inputs as I  # noqa: E402


# --------------------------------------------------------------------------
# 1. The v3 workbook reproduces exactly
# --------------------------------------------------------------------------

V3_PUBLISHED = {"Downside": 33.661645, "Base": 56.469797, "Upside": 78.575846}


@pytest.mark.parametrize("name,expected", V3_PUBLISHED.items())
def test_reproduces_v3_workbook(name, expected):
    assert dcf.value_v3(name).hkd_per_share == pytest.approx(expected, abs=1e-6)


def test_v3_terminal_share_matches_workbook_row_50():
    for name, expected in {"Downside": 0.6125664764, "Base": 0.6376671071,
                           "Upside": 0.6745712055}.items():
        assert dcf.value_v3(name).terminal_share == pytest.approx(expected, abs=1e-8)


# --------------------------------------------------------------------------
# 2. Reported history ties to the filings
# --------------------------------------------------------------------------

def test_segments_sum_to_group_revenue():
    for i, year in enumerate(I.YEARS):
        total = I.ELP[i] + I.TEL[i] + I.CMS[i]
        assert total == pytest.approx(I.REVENUE[i], abs=0.01), f"FY{year}"


def test_working_capital_components_tie_to_company_definition():
    # The forecast's opening balance must be on the same definition as the
    # forecast itself, or the first year's movement is meaningless.
    assert dcf.opening_nwc() == pytest.approx(I.COMPANY_NWC[-1], abs=0.01)


def test_fy2026_da_components_sum_to_total():
    assert I.TANGIBLE_DEP[-1] + I.ROU_DEP[-1] + I.AMORTISATION[-1] == pytest.approx(54.9)


def test_fy2026_post_lease_fcf():
    # 123.9 - 31.3 - 23.0
    assert dcf.historical_post_lease_fcf()[-1] == pytest.approx(69.6, abs=0.01)


def test_final_dividend_cash_and_pro_forma_cash():
    assert I.FINAL_DPS_USD * I.SHARES_ISSUED == pytest.approx(91.28068776, abs=1e-8)
    v = dcf.value_v4("Base")
    assert v.pro_forma_cash == pytest.approx(172.71931224, abs=1e-8)


def test_fy2026_backtest_reconciles_with_no_residual():
    b = dcf.fy2026_backtest()
    assert b["gap"] == pytest.approx(-13.32, abs=0.05)
    assert b["residual"] == pytest.approx(0.0, abs=0.05)


# --------------------------------------------------------------------------
# 3. The corrections behave the way the documentation says they do
# --------------------------------------------------------------------------

def test_lease_interest_is_charged_in_v4_and_not_in_v3():
    assert all(y.lease_interest == 0 for y in dcf.value_v3("Base").schedule)
    assert all(y.lease_interest > 0 for y in dcf.value_v4("Base").schedule)


def test_v3_terminal_implies_an_absurd_incremental_return():
    """v3 capitalises FY2032 free cash flow directly. Capex plus lease principal
    equal D&A exactly, so the only reinvestment left is the working-capital
    movement, and the growth it buys implies a return on new capital far above
    anything VTech has earned."""
    v = dcf.value_v3("Base")
    last = v.schedule[-1]
    reinvestment_rate = (last.capex + last.lease_principal - last.da
                         + last.change_in_nwc) / last.nopat
    implied_roic = I.BASE.terminal_growth / reinvestment_rate
    assert implied_roic > 0.75
    assert max(dcf.historical_roic()[1:]) < 0.50   # best post-IFRS16 year


def test_terminal_reinvestment_charge_reduces_value():
    assert dcf.value_v4("Base").hkd_per_share < dcf.value_v3("Base").hkd_per_share


def test_v4_ordering_and_sanity():
    d, b, u = (dcf.value_v4(n).hkd_per_share for n in ("Downside", "Base", "Upside"))
    assert d < b < u
    for n in ("Downside", "Base", "Upside"):
        v = dcf.value_v4(n)
        assert 0.4 < v.terminal_share < 0.8      # terminal value not dominant
        assert all(y.fcff > 0 for y in v.schedule), n


def test_downside_fy2027_is_the_thinnest_year_and_still_positive():
    """The downside pushes inventory to 120 days, which costs ~90 of working
    capital in one year and all but wipes out FY2027 free cash flow. Pinned
    because it is the year most likely to turn negative under a further stress,
    and a negative first year would invalidate the mid-year discounting."""
    s = dcf.value_v4("Downside").schedule
    assert s[0].change_in_nwc == pytest.approx(90.2, abs=0.2)
    assert 0 < s[0].fcff < 5
    assert s[0].fcff == min(y.fcff for y in s)


def test_capex_plus_lease_principal_equals_da_in_the_terminal_year():
    # Not a bug: it is how the assumptions were set (1.6% + 1.1% = 2.7%). Worth
    # pinning, because it is the reason the v3 terminal needed a reinvestment
    # charge rather than a depreciation correction.
    last = dcf.value_v4("Base").schedule[-1]
    assert last.capex + last.lease_principal == pytest.approx(last.da, rel=1e-9)


def test_terminal_growth_must_sit_below_wacc():
    with pytest.raises(ValueError):
        dcf.value(I.BASE, dcf.Policy.v4(), terminal_growth=0.12, wacc=0.095)


def test_mid_year_terminal_exponent_is_internally_consistent():
    """A perpetuity of mid-year flows discounted term by term must equal the
    closed form used in `value`. This is the check that settles whether the 5.5
    exponent on the terminal value is right."""
    w, g, last = 0.095, 0.015, 100.0
    # Year 7 lands at t=6.5 and grows at g from there.
    brute = sum(last * (1 + g) ** (k + 1) / (1 + w) ** (6.5 + k) for k in range(4000))
    closed = last * (1 + g) / (w - g) / (1 + w) ** 5.5
    assert brute == pytest.approx(closed, rel=1e-9)


def test_pv_terminal_matches_a_brute_force_perpetuity():
    """The same check, but against what `value` actually computes rather than
    against a formula retyped in the test."""
    v = dcf.value_v3("Base")
    w, g = I.BASE.wacc, I.BASE.terminal_growth
    last = v.schedule[-1].fcff
    brute = sum(last * (1 + g) ** (k + 1) / (1 + w) ** (6.5 + k) for k in range(4000))
    assert v.pv_terminal == pytest.approx(brute, rel=1e-9)


# --------------------------------------------------------------------------
# 4. Decision arithmetic
# --------------------------------------------------------------------------

def test_margin_of_safety_and_upside_are_different_quantities():
    v = dcf.value_v4("Base")
    assert v.margin_of_safety != pytest.approx(v.upside_to_price, abs=1e-3)
    assert v.margin_of_safety < v.upside_to_price


def test_implied_wacc_recovers_the_price():
    w = dcf.implied_wacc("Base", dcf.Policy.v4())
    got = dcf.value(I.BASE, dcf.Policy.v4(), wacc=w).hkd_per_share
    assert got == pytest.approx(I.PRICE_HKD, abs=0.01)


def test_dividend_was_not_covered_in_fy2026():
    m = dcf.market_multiples()
    assert m["dividend_cover_fy2026"] < 1.0
    assert m["dividend_cover_8y_mean"] > 1.0


# --------------------------------------------------------------------------
# 5. The generated workbook agrees with the model
# --------------------------------------------------------------------------

def test_generated_workbook_matches_the_model():
    """README claims the Excel file cannot drift from the model because it is
    written from it. This is what makes that true rather than asserted — it also
    catches a workbook that has been edited by hand."""
    openpyxl = pytest.importorskip("openpyxl")
    path = Path(__file__).resolve().parents[1] / "model" / "VTech_Valuation_2026-08-02_v4.xlsx"
    if not path.exists():
        pytest.skip("workbook not built; run src/build_workbook.py")
    ws = openpyxl.load_workbook(path)["Summary"]
    cells = {ws.cell(row=r, column=1).value: ws.cell(row=r, column=2).value
             for r in range(1, ws.max_row + 1)}
    assert cells["Base value per share"] == pytest.approx(
        dcf.value_v4("Base").hkd_per_share, abs=1e-9)
    assert cells["Price used (delayed, 28 Jul 2026, ex-div)"] == I.PRICE_HKD


# --------------------------------------------------------------------------
# 6. Reference data in inputs.py is verified, not just recorded
# --------------------------------------------------------------------------

def test_wc_components_tie_to_the_balance_sheet_totals():
    """The trade/other split in FY26_WC comes from the debtors and creditors
    notes; the totals come from the balance sheet. They have to agree."""
    w = I.FY26_WC
    assert w["trade_receivables"] + w["other_debtors"] == pytest.approx(I.DEBTORS[-1], abs=0.01)
    assert w["trade_payables"] + w["other_creditors"] == pytest.approx(I.CREDITORS[-1], abs=0.01)
    assert w["provisions"] == pytest.approx(I.PROVISIONS[-1], abs=0.01)
    assert w["inventory"] == pytest.approx(I.INVENTORY[-1], abs=0.01)


def test_balance_sheet_working_capital_movement_matches_the_cash_flow_effect():
    """FY2026 net working capital rose 81.8 while the cash-flow statement shows a
    79.4 outflow. The 2.4 gap is currency translation and classification, and it
    is the reason the forecast uses balances while the history uses cash."""
    movement = I.COMPANY_NWC[-1] - I.COMPANY_NWC[-2]
    assert movement == pytest.approx(81.8, abs=0.01)
    assert movement + I.WC_CASH_EFFECT[-1] == pytest.approx(2.4, abs=0.01)


def test_dividends_paid_in_fy2026_are_not_the_dividends_declared_for_it():
    """154.4 in the cash-flow statement is the FY2025 final plus the FY2026
    interim. Comparing it to FY2026 free cash flow would overstate the shortfall,
    so the dividend-cover figure uses the 134.4 declared instead."""
    declared = I.DPS_US_CENTS[-1] / 100 * I.SHARES_ISSUED
    assert declared == pytest.approx(134.4, abs=0.1)
    assert I.DIVIDENDS_PAID_CF - I.DIVIDEND_INTERIM_PAID == pytest.approx(111.4, abs=0.1)
    assert declared < I.DIVIDENDS_PAID_CF


def test_using_issued_shares_rather_than_diluted_is_immaterial():
    """Issued shares divide both the dividend cash and the equity value, so the
    two effects partly offset. This pins the claim that it is under 0.2%."""
    v = dcf.value_v4("Base")
    equity_ex_div = v.enterprise_value - I.BASE.operating_cash_reserve + I.ASSOCIATE_AND_INVESTMENTS
    on_diluted = (equity_ex_div + I.CASH_MAR2026 - I.FINAL_DPS_USD * I.SHARES_ISSUED)
    on_diluted = on_diluted / I.SHARES_DILUTED_WAVG * I.USD_HKD
    assert abs(on_diluted / v.hkd_per_share - 1) < 0.002


def test_terminal_roic_is_the_level_the_forecast_reaches():
    """The 30% terminal ROIC is calibrated to the model's own steady state, not
    to the FY2020-26 historical median of 40%. If the forecast drifts away from
    30%, the terminal assumption needs revisiting."""
    path = dcf.forecast_roic("Base")
    assert path[0] < path[-1]                      # capital turns over as WC unwinds
    assert path[-1] == pytest.approx(0.293, abs=0.01)
    assert dcf.Policy.v4().terminal_roic == pytest.approx(path[-1], abs=0.01)


def test_close_day_price_does_not_change_the_decision():
    v = dcf.value_v4("Base")
    assert 1 - I.PRICE_HKD_CLOSE_CHECK / v.hkd_per_share < 0.25   # still short of the buy rule
