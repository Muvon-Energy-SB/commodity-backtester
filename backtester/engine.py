"""A toy single-position backtester. All-in when the strategy says 'long', all-out
when it says 'flat'. No shorting, no leverage, no transaction costs by default,
because the point is to see the mechanics work, not to simulate a real broker."""

from dataclasses import dataclass


@dataclass
class Trade:
    date: object
    action: str  # 'buy' or 'sell'
    price: float


def run_backtest(dates, prices, signals, starting_cash=10_000.0):
    """Walks the price series once, acting on each signal in turn. Returns
    (equity_curve, trades), where equity_curve[i] is cash + position value at
    dates[i], marked to market whether or not a trade happened that step."""
    cash = starting_cash
    units = 0.0
    position = "flat"
    equity_curve = []
    trades = []

    for d, price, signal in zip(dates, prices, signals):
        if signal == "long" and position == "flat":
            units = cash / price
            cash = 0.0
            position = "long"
            trades.append(Trade(d, "buy", price))
        elif signal == "flat" and position == "long":
            cash = units * price
            units = 0.0
            position = "flat"
            trades.append(Trade(d, "sell", price))
        equity_curve.append(cash + units * price)

    return equity_curve, trades


def buy_and_hold(prices, starting_cash=10_000.0):
    """Baseline: buy at the first price, hold to the end, no trading at all."""
    units = starting_cash / prices[0]
    return [units * p for p in prices]
