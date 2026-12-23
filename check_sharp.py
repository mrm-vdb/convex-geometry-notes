"""Exact checks for the numerical estimates in sharp-sums.md.

This only verifies rational bounds and polynomial identities. Geometry,
the cited theorems, and all limiting arguments need separate review.
"""
from fractions import Fraction as F
from math import factorial


def exp_upper(x, n=10):
    """For x>=0 the omitted Taylor tail has successive ratios <= x/(n+2)."""
    assert 0 <= x < n+2
    return (sum(x**j / factorial(j) for j in range(n+1))
            + x**(n+1) / factorial(n+1) / (1-x/(n+2)))


def high_dimensions():
    q, C = F('1.9'), F('4.8')
    assert 1-q/32 > q-1
    assert 3*C == 2*(q-1)*8
    # The multiplier is (1+qx)(1+rx).
    r = (q+2)/3
    assert r == F('1.3')
    x0 = F('.64')
    assert q+r+q*r*x0 <= C
    # Large negative y = -x. The excess term decreases past x0.
    z = 1+q*x0
    assert z == F('2.216')
    assert sum(z**i / factorial(i) for i in range(8)) > F('9.1')
    b = F('.425')
    assert F(2,32) + 2*(1+x0)/F('9.1') < b
    a2, a1, a0 = 2*C-(1+q)**2, 2-2*b*(1+q), -b**2
    assert (a2,a1,a0) == tuple(map(F, ('1.19','-.465','-.180625')))
    assert a2>0 and 2*a2*x0+a1>0
    assert a2*x0**2+a1*x0+a0 == F('.009199')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    high_dimensions()
    print('High-dimensional rational scalar checks passed.')
