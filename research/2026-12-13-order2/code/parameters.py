"""Finite cross-checks for the quantitative bounds. No numerical inference."""
from fractions import Fraction as Q
from itertools import product
from math import ceil


def quantitative(p):
    """A and U use the same scores. Both short and long bands are tested."""
    u = p + 2
    a = p - Q(54,1000)
    q = p - Q(53,1000)
    ell = Q(895,1000)
    gamma = Q(11,100)
    chi = Q(1,2000)
    score = 2*a + gamma
    weak = a - 2*gamma - Q(1,1000)
    m = ceil(1000*u)
    length = m + 100
    cutoff = 4*u*(length + 10)
    z = 1/(25*cutoff)
    k = (1+z)/score
    b = ceil(10**6*u*(m+20))
    assert 2*q - 2*p + 1 - ell == -Q(1,1000)
    assert a-chi-ell >= Q(1,2000)
    assert a-2*gamma-chi >= Q(6755,10000)
    assert k*(score-weak) < Q(65,100)
    assert z*m < k*weak
    assert 1-k*(2*p+Q(1,1000)) >= Q(3,10000)/u
    assert k*(3*score/4 - p - Q(4,100)) > Q(1,5)
    assert z*b < 11000
    assert k*(score*(m+8)+4*(p+10)) < 2*(m+20)
    assert z/(2*m+1) > Q(1,10**9)/u**3
    g = m//(2*u)
    assert g == 500 and (p+Q(102,100))*g+a+6 < m
    assert z*cutoff + 7 - Q(1,5)*g < 0
    g = (int(cutoff)+1)//u
    assert g >= 4*(length+10)
    assert Q(98,100)*g > a+5
    if p >= 10:
        t = Q(17,10)*p + Q(1,20)
        kap = Q(51,100)/t
        peak = ceil(1000*p)
        cutoff = ceil(10**6*p)
        assert Q(101,100)*kap*Q(304,100)*p < Q(93,100)
        assert 2*t*kap*(1-Q(5,1000)) == Q(10149,10000)
        assert peak+5 < Q(7,100)*cutoff
        assert 3*(Q(85,100)*p+5) < Q(1,100)*p*cutoff
        assert 12*t/cutoff < Q(2,100)*p


def overlap(n):
    """All integer lengths through the cap n, with one choice of M=n."""
    checked = 0
    for lengths in product(range(n+1), repeat=n):
        entries = [(i, i+m) for i,m in enumerate(lengths)
                   if m and i+m < n and not lengths[i+m]]
        size = sum(j-i for i,j in entries)
        union = len({k for i,j in entries for k in range(i+1,j+1)})
        assert union <= n*len(entries)
        assert size-union >= union+len(entries)-n
        if (2*n+1)*union > 2*n*n:
            assert 2*n*(size-union) >= union
        checked += 1
    return checked


if __name__ == "__main__":
    samples = [Q(x,101) for x in range(96,1212)]
    samples += [Q(19,20)] + [Q(10**j) for j in range(1,31)]
    for p in samples:
        quantitative(p)
    print("Exact parameter checks:",len(samples))
    print("Length profiles:",sum(overlap(n) for n in range(1,7)))
