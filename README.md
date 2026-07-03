# commodity-backtester

A toy backtesting engine built from scratch, tested against real palm oil price
history. No backtesting library, no `backtrader`, no `zipline`, just a price
series, a moving-average crossover, and a loop that tracks cash and a position
month by month.

**This is a learning project, not a trading system.** I run an actual
commodity business, but nothing in this repo touches it. It's here to
understand how a backtest actually works mechanically, not to produce a
strategy anyone should trade real money on. See [Limitations](#limitations)
below for exactly why.

## why palm oil

I have 12,000 hectares of palm oil in Kuching, so it's the commodity I
actually care about instead of a random ticker. The data comes from FRED's
[Global price of Palm Oil](https://fred.stlouisfed.org/series/PPOILUSDM)
series (`PPOILUSDM`): monthly, in USD per metric ton, back to January 1992.
It's free, needs no API key, and there's no daily-resolution free equivalent
for palm oil, so monthly is what this repo works with. That's a real
tradeoff, not an oversight, see Limitations.

## how it works

1. **Load prices.** `backtester/data.py` parses FRED's CSV into a list of
   `(date, price)` pairs. A snapshot is committed in `data/palm_oil.csv` so
   the repo runs without a network call; `refresh_cache()` pulls a fresh copy
   when you want one.
2. **Generate signals.** `backtester/strategy.py` computes a fast and a slow
   simple moving average and says "long" whenever the fast one is above the
   slow one, "flat" otherwise. Classic trend-following, chosen because it's
   easy to hand-verify, not because it's good.
3. **Run the backtest.** `backtester/engine.py` walks the price series once.
   On a "long" signal it goes all-in with whatever cash it's holding; on
   "flat" it sells everything back to cash. No shorting, no leverage, no
   partial positions.
4. **Score it.** `backtester/metrics.py` computes total return, CAGR, and max
   drawdown, and compares the strategy against a plain buy-and-hold baseline
   using the same starting cash. Buy-and-hold is the honest bar to clear,
   same idea as comparing [huffman-compress](https://github.com/azuriru3/huffman-compress)
   against gzip instead of against nothing.

## usage

```
pip install -r requirements.txt
pytest tests/
python examples/run_backtest.py
```

## benchmarks

SMA(3/12) crossover vs buy-and-hold, on the full PPOILUSDM history
(1992-01 to 2026-05, 413 months), starting with $10,000, no cherry-picking
of the date range or the fast/slow window:

| | strategy | buy & hold |
|---|---|---|
| total return | 334.2% | 257.0% |
| CAGR | 4.4% | 3.8% |
| max drawdown | 49.8% | 71.3% |
| trades | 37 | 1 |

![equity curve](examples/backtest_result.png)

The crossover strategy comes out ahead here, mainly by sidestepping some of
buy-and-hold's worst drawdowns rather than by timing the big rallies. 37
trades over 34 years of monthly data is a lot of whipsawing for a "simple"
strategy, which is exactly the kind of thing a real backtest needs to flag,
not hide.

## limitations

This list is the point of the project as much as the code is:

- **Monthly data only.** FRED's PPOILUSDM is the cleanest free global palm
  oil series that exists, but it's monthly. A real strategy needs daily (or
  finer) data and this repo doesn't have a free source for that. Treat the
  results here as "the mechanics work," not "this would trade well."
- **No transaction costs or slippage.** Every trade fills instantly at the
  exact reported price. Real execution never works that way.
- **No real order book, no liquidity limits.** The backtest assumes you can
  always buy or sell the full position size at the quoted price.
- **Single position, no shorting, no leverage.** Deliberately simple so the
  mechanics stay readable.
- **One strategy, one commodity, one parameter set.** I didn't sweep
  fast/slow windows looking for a better number. 3/12 was picked before
  looking at the results, on purpose.
- **Backtests overfit by nature.** Any strategy that "worked" on 34 years of
  history said nothing about the next 34 years. This is a teaching example,
  not a signal.

## structure

```
backtester/
    data.py       loads and caches the FRED palm oil series
    strategy.py    SMA crossover signal generation
    engine.py       the backtest loop: cash, position, equity curve
    metrics.py      total return, CAGR, max drawdown
tests/
    test_data.py       CSV parsing, including FRED's missing-value marker
    test_strategy.py    hand-computed SMA and crossover cases
    test_engine.py       hand-computed buy/sell/equity cases
    test_metrics.py      hand-computed return/drawdown/CAGR cases
data/
    palm_oil.csv    committed snapshot of PPOILUSDM, so the repo runs offline
examples/
    run_backtest.py    runs the strategy, prints the table, saves the plot
```
