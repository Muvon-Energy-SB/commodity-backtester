from backtester.metrics import total_return, max_drawdown, cagr


def test_total_return():
    assert total_return([100.0, 150.0]) == 50.0
    assert total_return([100.0, 50.0]) == -50.0


def test_max_drawdown_finds_the_worst_peak_to_trough():
    # peak 100 -> trough 60 is a 40% drawdown, the recovery to 120 doesn't erase it
    equity = [100.0, 60.0, 80.0, 120.0]
    assert max_drawdown(equity) == 40.0


def test_max_drawdown_is_zero_for_a_straight_line_up():
    assert max_drawdown([100.0, 110.0, 120.0]) == 0.0


def test_cagr_over_two_years():
    # doubling over 2 years -> CAGR = sqrt(2) - 1 ~= 41.42%
    result = cagr([100.0, 200.0], years=2.0)
    assert round(result, 2) == 41.42
