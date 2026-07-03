"""Moving-average crossover: the classic, easy-to-hand-check trend-following signal."""


def sma(prices, window):
    """Simple moving average. None for indices before there's enough history."""
    out = []
    for i in range(len(prices)):
        if i + 1 < window:
            out.append(None)
        else:
            out.append(sum(prices[i + 1 - window:i + 1]) / window)
    return out


def crossover_signals(prices, fast=3, slow=12):
    """'long' once the fast SMA is above the slow SMA, 'flat' otherwise.
    One signal per price, None until both SMAs exist."""
    fast_sma = sma(prices, fast)
    slow_sma = sma(prices, slow)
    signals = []
    for f, s in zip(fast_sma, slow_sma):
        if f is None or s is None:
            signals.append(None)
        else:
            signals.append("long" if f > s else "flat")
    return signals
