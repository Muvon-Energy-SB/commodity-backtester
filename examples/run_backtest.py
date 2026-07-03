"""Runs the SMA crossover strategy against FRED's palm oil price series and
compares it to a plain buy-and-hold baseline. Prints the numbers, saves a plot.
Run with: python examples/run_backtest.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt

from backtester.data import load_prices
from backtester.strategy import crossover_signals
from backtester.engine import run_backtest, buy_and_hold
from backtester.metrics import summarize

FAST, SLOW = 3, 12
STARTING_CASH = 10_000.0


def main():
    rows = load_prices()
    dates = [d for d, _ in rows]
    prices = [p for _, p in rows]

    signals = crossover_signals(prices, fast=FAST, slow=SLOW)
    strategy_equity, trades = run_backtest(dates, prices, signals, STARTING_CASH)
    baseline_equity = buy_and_hold(prices, STARTING_CASH)

    strategy_stats = summarize(dates, strategy_equity, trades)
    baseline_stats = summarize(dates, baseline_equity, [])

    print(f"Palm oil (PPOILUSDM), {dates[0]} to {dates[-1]}, {len(prices)} months")
    print(f"SMA({FAST}/{SLOW}) crossover vs buy-and-hold, starting cash ${STARTING_CASH:,.0f}\n")
    print(f"{'':20}{'strategy':>15}{'buy & hold':>15}")
    print(f"{'total return':20}{strategy_stats['total_return_pct']:>14.1f}%{baseline_stats['total_return_pct']:>14.1f}%")
    print(f"{'CAGR':20}{strategy_stats['cagr_pct']:>14.1f}%{baseline_stats['cagr_pct']:>14.1f}%")
    print(f"{'max drawdown':20}{strategy_stats['max_drawdown_pct']:>14.1f}%{baseline_stats['max_drawdown_pct']:>14.1f}%")
    print(f"{'trades':20}{strategy_stats['num_trades']:>15}{'1 (buy once)':>15}")

    plt.figure(figsize=(10, 5))
    plt.plot(dates, strategy_equity, label=f"SMA({FAST}/{SLOW}) crossover")
    plt.plot(dates, baseline_equity, label="buy & hold", linestyle="--")
    plt.xlabel("date")
    plt.ylabel("equity ($)")
    plt.title("Toy palm oil backtest: SMA crossover vs buy-and-hold")
    plt.legend()
    plt.tight_layout()
    plt.savefig("examples/backtest_result.png", dpi=120)
    print("\nSaved plot to examples/backtest_result.png")


if __name__ == "__main__":
    main()
