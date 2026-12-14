"""Chi-square distribution in pure Python (regularized incomplete gamma), so the build needs no scipy."""

import math


def _lower_series(a, x):
    term = 1.0 / a
    total = term
    n = a
    for _ in range(10000):
        n += 1
        term *= x / n
        total += term
        if abs(term) < abs(total) * 1e-16:
            break
    return total * math.exp(-x + a * math.log(x) - math.lgamma(a))


def _upper_fraction(a, x):
    tiny = 1e-300
    b = x + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        d = tiny if abs(d) < tiny else d
        c = b + an / c
        c = tiny if abs(c) < tiny else c
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-16:
            break
    return h * math.exp(-x + a * math.log(x) - math.lgamma(a))


def upper(x, df):
    """P(X > x) for chi-square with df degrees of freedom: the right-tail area."""
    if x <= 0:
        return 1.0
    a, half = df / 2.0, x / 2.0
    if half < a + 1:
        return 1.0 - _lower_series(a, half)
    return _upper_fraction(a, half)


def cdf(x, df):
    return 1.0 - upper(x, df)


def pdf(x, df):
    if x < 0:
        return 0.0
    if x == 0:
        return math.inf if df < 2 else (0.5 if df == 2 else 0.0)
    k = df / 2.0
    return math.exp((k - 1) * math.log(x) - x / 2 - k * math.log(2) - math.lgamma(k))


def critical(alpha, df):
    """The x with right-tail area alpha, by bisection."""
    lo, hi = 0.0, 10.0 + 10 * df
    for _ in range(200):
        mid = (lo + hi) / 2
        if upper(mid, df) > alpha:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
