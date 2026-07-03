from datetime import date

from backtester.engine import run_backtest, buy_and_hold


def _dates(n):
    return [date(2020, i + 1, 1) for i in range(n)]


def test_buy_and_hold_tracks_price_ratio():
    prices = [100.0, 150.0, 50.0]
    equity = buy_and_hold(prices, starting_cash=1000.0)
    assert equity == [1000.0, 1500.0, 500.0]


def test_backtest_buys_on_long_and_sells_on_flat():
    dates = _dates(4)
    prices = [10.0, 20.0, 20.0, 5.0]
    signals = [None, "long", "long", "flat"]
    equity, trades = run_backtest(dates, prices, signals, starting_cash=100.0)

    # t0: no signal yet, still all cash
    # t1: buy at 20 with 100 cash -> 5 units, equity = 5*20 = 100
    # t2: still long, price unchanged -> equity = 5*20 = 100
    # t3: sell at 5 -> cash = 5*5 = 25, equity = 25
    assert equity == [100.0, 100.0, 100.0, 25.0]
    assert len(trades) == 2
    assert trades[0].action == "buy" and trades[0].price == 20.0
    assert trades[1].action == "sell" and trades[1].price == 5.0


def test_backtest_stays_flat_when_never_signaled_long():
    dates = _dates(3)
    prices = [10.0, 20.0, 30.0]
    signals = [None, "flat", "flat"]
    equity, trades = run_backtest(dates, prices, signals, starting_cash=50.0)
    assert equity == [50.0, 50.0, 50.0]
    assert trades == []
