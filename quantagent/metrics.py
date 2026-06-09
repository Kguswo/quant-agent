"""Performance metrics for evaluating a return series.

These are pure functions: no I/O, no global state. That keeps them trivial
to test and reusable by the backtest loop later.
"""

import math

# Annualization base for daily bars. Use 365 for 24/7 crypto.
TRADING_DAYS_PER_YEAR = 252


def total_return(returns):
    """Compound per-period returns into one cumulative return.

    `returns` is a sequence of period returns as decimals (0.01 == +1%).
    """
    equity = 1.0
    for r in returns:
        equity *= 1.0 + r
    return equity - 1.0


def sharpe_ratio(returns, risk_free=0.0, periods_per_year=TRADING_DAYS_PER_YEAR):
    """Annualized Sharpe ratio of a per-period return series.

    Uses the population standard deviation (divide by N). Returns 0.0 for an
    empty series or when volatility is zero, so callers never hit a division
    by zero.
    """
    if not returns:
        return 0.0

    per_period_rf = risk_free / periods_per_year
    excess = [r - per_period_rf for r in returns]

    mean = sum(excess) / len(excess)
    variance = sum((x - mean) ** 2 for x in excess) / len(excess)
    std = math.sqrt(variance)
    if std == 0:
        return 0.0

    return (mean / std) * math.sqrt(periods_per_year)
