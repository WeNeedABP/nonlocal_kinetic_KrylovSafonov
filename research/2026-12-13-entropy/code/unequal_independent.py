"""Independent rational certificate for (3), (5) of newlower.md.

Run python3 -B work/unequal_independent.py. No external packages.
Includes the stronger squared target (1 + 2*(s+2/11))**2 for s >= 7/25.
"""
from fractions import Fraction as Q
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run without -O so every check is active.")

a, j = Q(17, 20), Q(3, 5)
q = Q(2, 11)
start = Q(7, 25)


def exp_neg(x, upper):
    """Bracket exp(-x) by Taylor polynomials of order 10,11 on [0,1]."""
    assert 0 <= x <= 1
    value = term = Q(1)
    for i in range(1, 11 if upper else 12):
        term *= -x / i
        value += term
    assert value > 0
    return value


def power_up(x, y):
    """Upper bound for x**y, x positive rational and y in [0,1].

    Round the exponent towards a larger power with denominator 2**24.
    Read its numerator from the low bit up. Each step multiplies the
    previous value by x**bit and takes an upper square root. The initial
    exponent is zero, so the final exponent is the rounded y.
    """
    assert x > 0 and 0 <= y <= 1
    size = 1 << 24
    p = (y * size) // 1 if x <= 1 else -((-y * size) // 1)
    if p == size:
        return x
    z = Q(1)
    grid = 1 << 40
    for _ in range(24):
        if p & 1:
            z *= x
        z = Q(isqrt((z.numerator * grid**2) // z.denominator) + 1, grid)
        p >>= 1
    assert p == 0
    return z


def check_moment():
    """Check (3) without a polynomial coefficient transform."""
    # After dividing both sides by u**2 the RHS equals
    # (27/10) * integral_0^1 (1-z)*exp(-5*u*z) dz, decreasing in u.
    slacks = []
    for i in range(275):
        left, right = Q(i, 250), Q(i + 1, 250)
        lhs = exp_neg(a * left, True)
        e = exp_neg(5 * right / 8, False)**8
        rhs = Q(27, 250) * (5 * right - 1 + e) / right**2
        slacks.append(rhs - lhs)
    assert right == Q(11, 10) and min(slacks) > 0
    # After division by u at and above 11/10, the LHS is at most 1/(a*e).
    assert exp_neg(Q(1), True) / a < Q(27, 50) * Q(9, 11)
    print("(3) lower slack after division by u^2 on (0,11/10], units 1e-8:",
          min(slacks) * 10**8 // 1)


def check_gamma():
    upper_log20 = Q(2995733, 1000000)
    assert sum(upper_log20**n / factorial(n) for n in range(20)) > 20
    assert sum(Q(1, n) for n in range(1, 21)) - upper_log20 - Q(1, 40) > Q(577, 1000)
    assert sum(Q(1, n*n) for n in range(2, 6)) + Q(1, 6) > Q(3, 5)


w_lo, w_hi = exp_neg(a*j, False), exp_neg(a*j, True)


def upper_cost(left, right):
    """Scalar upper envelope on [left,right]. See unequal_scalar.md."""
    k_lo, k_hi = 1/(4+4*right), 1/(4+4*left)
    # s*k increases, so every positive factor has the following upper bound.
    sk_lo = left * k_hi
    E = (1 + right/k_lo) / (1 + sk_lo/6)
    for n in range(1, 5):
        E *= 1 - sk_lo / ((n + right) * (n + k_hi))
    # Concave quadratic in u=1-s. Clamp its maximizing point to the interval.
    u = min(1-left, max(1-right, Q(141, 200)))
    g = 1 / exp_neg(Q(423, 1000)*u - Q(3, 10)*u**2, False)
    # Dbar increases with k by (1-exp(-c*k))/k = integral_0^c exp(-v*k) dv.
    d_lo = Q(27, 50) * (1 - (1 - 1/power_up(Q(6), k_lo))/(5*k_lo))
    d_hi = Q(27, 50) * (1 - (1 - power_up(Q(1, 6), k_hi))/(5*k_hi))
    d_lo = min(d_lo, left*w_lo/a)
    d_hi = min(d_hi, right*w_hi/a)
    V = (w_hi-a*d_lo)/(1-a*j)
    assert 0 < d_lo <= d_hi <= V and a*d_hi < w_lo
    C = k_hi * E * g * power_up(d_hi, left) * power_up(V, 1-left)
    h_lo = min(j, Q(1, 5) + Q(11, 20)*left)
    h_hi = min(j, Q(1, 5) + Q(11, 20)*right)
    t_lo = max(Q(29, 20), Q(13, 5) - 2*right)
    t_hi = max(Q(29, 20), Q(13, 5) - 2*left)
    P = power_up(Q(4), right)
    A_lo = max(Q(0), 2-P/2)
    A_hi = 2 - 1/(2*power_up(Q(1, 4), left))
    F_hi = 2*(P-1)/(1+right)
    # exp(-x)/(1-x) increases on [0,1), F(s) increases for s>=0.
    first = A_hi * exp_neg(a*h_hi, True) / (1-a*h_hi)
    second = max(Q(0), t_hi*F_hi-a*A_lo/(1-a*h_lo))
    return E * power_up(1/(1-a), k_hi) * power_up(1/t_lo, left) * (first + C*second)


def main():
    check_moment()
    check_gamma()
    assert (4-start)*(start+q) > 6*start  # decreasing difference on [0,start]
    stack = [(start, Q(1), 0)]
    cells = []
    while stack:
        left, right, level = stack.pop()
        margin = (1+2*(left+q))**2 - upper_cost(left, right)
        if margin >= Q(1, 10000):
            cells.append((left, right, level, margin))
        else:
            assert level < 22, (left, right, margin)
            mid = (left+right)/2
            stack.extend([(mid, right, level+1), (left, mid, level+1)])
    assert cells[0][0] == start and cells[-1][1] == 1
    assert all(c[1] == d[0] for c, d in zip(cells, cells[1:]))
    print("(5) strengthened to q =", q, "on", start, "through 1")
    print("accepted closed intervals:", len(cells), "maximum bisection depth:",
          max(c[2] for c in cells))
    print("minimum certified squared slack in units 1e-10:",
          min(c[3] for c in cells) * 10**10 // 1)


if __name__ == "__main__":
    main()
