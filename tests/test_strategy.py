from backtester.strategy import sma, crossover_signals


def test_sma_needs_full_window():
    assert sma([1, 2, 3], 3) == [None, None, 2.0]


def test_sma_slides():
    assert sma([1, 2, 3, 4], 2) == [None, 1.5, 2.5, 3.5]


def test_crossover_goes_long_when_fast_pulls_above_slow():
    # prices flat at 1 then jump to 5. hand-computed with fast=2, slow=4:
    # idx3: fast=sma([1,1])=1.0, slow=sma([1,1,1,1])=1.0 -> not > -> flat
    # idx4: fast=sma([1,5])=3.0, slow=sma([1,1,1,5])=2.0 -> long
    # idx5: fast=sma([5,5])=5.0, slow=sma([1,1,5,5])=3.0 -> long
    prices = [1, 1, 1, 1, 5, 5]
    signals = crossover_signals(prices, fast=2, slow=4)
    assert signals == [None, None, None, "flat", "long", "long"]


def test_crossover_drops_to_flat_when_fast_falls_below_slow():
    # mirror image: prices start high then crash
    prices = [5, 5, 5, 5, 1, 1]
    signals = crossover_signals(prices, fast=2, slow=4)
    assert signals == [None, None, None, "flat", "flat", "flat"]
