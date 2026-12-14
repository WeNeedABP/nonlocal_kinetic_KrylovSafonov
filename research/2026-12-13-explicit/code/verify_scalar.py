"""Exact rational certificate for the scalar bound in covariance.tex.

No imports beyond Python's standard library. No floating point or sampling.
P(s) is the polynomial obtained by clearing the indicated positive factors.
Tests the coefficients of (1+x)^n P(x/(1+x)) using Newton differences.
"""
from fractions import Fraction as Q
from math import factorial
from hashlib import sha256


def cleared(s):
    w = 4*(1+s)
    u = s*w
    d = (w+1)*(1+s)*(2*w+1)*(2+s)
    # Beta ratio upper bound from factors 1,2 and a bound on the tail
    E = (1+u)*((w+1)*(1+s)-s)*((2*w+1)*(2+s)-s)*4*w/(d*(4*w+s))
    x = Q(1387,1000)*s
    p = sum(x**i/factorial(i) for i in range(7)) + Q(5,4)*x**7/factorial(7)
    y = -Q(81,200)*s
    m = sum(y**i/factorial(i) for i in range(5))
    # Lower bounds for the two endpoint savings
    H = (1-Q(5,3)*s**2)*(1-Q(13,200)*u)**32*(
        1/(2*(1+u))-Q(3,8192)*s + u/(16*(2+u)))
    T = Q(7,100)*s*(1-Q(461,800)*(1-s))**16
    upper = -p/2 + 3*(p-1)*(1+u)/(w*(1+s)) + E*(m-H-T)
    denominator = w*(1+s)*d*(4*w+s)*(1+u)*(2+u)
    return denominator*(8*s-upper)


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
