"""Exact sign tests for the two explicit branches in the short addendum.
Run with Python 3 without -O. Polynomial coefficients by forward differences.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def rows(r):
    a = (1+2*r)**2*(1+3*r)*(2+3*r)
    n = (Q(".395")*(3+2*r)/2*(1+3*r/4)*(1+2*r)**2*(2+3*r)
         + Q(".0727776")*(3+2*r)*(2+r)*(1+2*r)*(1+3*r)
         + Q(".558")/Q(".912")*(1+r/2)*a)
    x = (6*a-4*n)*(1+r)
    w = 3*r*n
    y = (12*r)**2*(1+2*r)*(1+3*r)**2*(2+3*r)**2 * (
        Q(".0708282")*(3+2*r)*(1+r/2)*(1+r))
    return [x*w-y, w-x, (x+w)**2-4*y]


def coefficients(f, degree):
    v = [f(i) for i in range(degree+1)]
    answer = [Q(0)]*(degree+1)
    basis = [Q(1)]
    for j in range(degree+1):
        for k,b in enumerate(basis):
            answer[k] += b*v[0]
        v = [y-x for x,y in zip(v,v[1:])]
        basis = [(x-j*y)/(j+1) for x,y in zip([0]+basis,basis+[0])]
    return answer


for k,lo,hi in [(0,Q(0),Q(2,5)), (1,Q(2,5),Q(1,2)), (2,Q(2,5),Q(1,2))]:
    def f(i):
        return (1+i)**12*rows((lo+hi*i)/(1+i))[k]
    cs = coefficients(f,12)
    if k==0:
        assert cs[0]==0
        cs=cs[1:]
    bound = [2, 8, 106][k]
    assert min(cs)>bound
    print(["XW-Y", "W-X", "(X+W)^2-4Y"][k], "on",lo,"to",hi,
          "positive coefficients",len(cs),"minimum",min(cs),">",bound)
assert rows(Q(2,5))[0]>0
print("All three sign tests passed.")
