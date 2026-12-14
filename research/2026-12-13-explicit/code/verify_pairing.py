"""Exact rational certificate for the scalar bound in pairing.tex.

No imports beyond Python's standard library. No floating point or sampling.
P(s) is the polynomial obtained by clearing the indicated positive factors.
Tests the coefficients of (1+x)^n P(x/(1+x)) using Newton differences.
"""
from fractions import Fraction as Q
from math import factorial, prod
from hashlib import sha256


def cleared(s):
    w = 4*(1+s)
    u = s*w
    c = Q(6,5)
    f = [(n*w+1)*(n+s) for n in range(1,5)]
    d = prod(f)*(6*w+s)
    E = (1+u)*prod(z-s for z in f)*6*w/d
    x = Q(13863,10000)*s
    p = sum(x**i/factorial(i) for i in range(9)) + Q(6,5)*x**9/factorial(9)
    y = -Q(2231,10000)*s
    m = sum(y**i/factorial(i) for i in range(5))/c
    H = (1-Q(5,3)*s**2)*(1-Q(917,32000)*u)**32*(
        Q(19,30)-Q(9879,12500)*u/(1+u)+Q(4,25)*u/(2+u))
    T = Q(7,100)*s**2*(3-2*s)*(1-Q(461,1600)*(1-s))**32
    upper = 2*c-2-c*p/2 + 3*(p-1)*(1+u)/(w*(1+s)) + E*(m-H-T)
    denominator = w*(1+s)*d*(4-s)*(1+u)*(2+u)
    return denominator*(24*s/(4-s)-upper)


def coefficients(n):
    # Newton polynomial at the consecutive integers, then monomial basis
    values = [(1+j)**n*cleared(Q(j,1+j)) for j in range(n+1)]
    basis = [1]
    result = [Q(0)]*(n+1)
    for i in range(n+1):
        for j, b in enumerate(basis):
            result[j] += b*values[0]/factorial(i)
        values = [b-a for a,b in zip(values, values[1:])]
        basis = [a-i*b for a,b in zip([0]+basis,basis+[0])]
    return result


if __name__ == "__main__":
    coeff = coefficients(100)
    print("degrees and signs",len(coeff)-1,[i for i,c in enumerate(coeff) if c<=0])
    print("first positive",coeff[1])
    print("coefficient sha256",sha256(("\n".join(map(str,coeff))+"\n").encode()).hexdigest())
    if coeff[0] or min(coeff[1:]) <= 0:
        raise ArithmeticError("certificate failed")
    print("strict positivity for 0 < s < 1 verified")
