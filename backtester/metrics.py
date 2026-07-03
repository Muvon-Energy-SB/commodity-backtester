"""Performance stats. Nothing fancy: total return, CAGR, max drawdown, trade count."""


def total_return(equity_curve):
    return (equity_curve[-1] / equity_curve[0] - 1) * 100


def cagr(equity_curve, years):
    if years <= 0:
        return 0.0
    return ((equity_curve[-1] / equity_curve[0]) ** (1 / years) - 1) * 100


def max_drawdown(equity_curve):
    """Largest peak-to-trough decline, as a positive percentage. A later
    recovery doesn't erase an earlier drawdown, it just stops making it worse."""
    peak = equity_curve[0]
    worst = 0.0
    for value in equity_curve:
        peak = max(peak, value)
        drawdown = (peak - value) / peak
        worst = max(worst, drawdown)
    return worst * 100


def summarize(dates, equity_curve, trades):
    years = (dates[-1] - dates[0]).days / 365.25
    return {
        "total_return_pct": total_return(equity_curve),
        "cagr_pct": cagr(equity_curve, years),
        "max_drawdown_pct": max_drawdown(equity_curve),
        "num_trades": len(trades),
        "final_equity": equity_curve[-1],
    }
