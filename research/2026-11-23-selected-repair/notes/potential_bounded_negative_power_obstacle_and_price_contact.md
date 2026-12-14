# A bounded negative-power obstacle has small actual price-weighted contact gap

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **NBO37**.
Status: proved finite-p native obstacle and weighted-contact estimates.
No material derivative or complete current is compared here.

## 1. Exact native source and old quantities

Use the root's NPP37,
`root_native_polynomial_price_and_true_receiver.md`, exact Git blob
`2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`, independently audited at
`b43ab0a11e0b2e36db4f191c85d87ea9e53f896c`. Its polynomial-price
calculation was independently checked by this author before it was
frozen. The obstacle reformulation below was then proposed by this
author and checked algebraically with the root.

Retain the actual positive-time native law, fixed classical cap field,
positive observer-age band and exact parameter order in NPP. The
physical row and every receiver remain unchanged. At one fixed slice
write

    v=u^alpha, m=2/p, k=2alpha/p, epsilon=1/(m-1)=p/(2-p),
    P=K_(p Sigma)*mu, A=K_(p Sigma)*(v^m mu), R=A/P,
    B=K_(p Sigma)*(R^(p-1)), C=v^mB,
    pi=2v^(m-1)B.                                      (O1)

The mass of mu is M, and `0<=u,v,R<=1`. At u=0 set C=pi=0.
NPP, with `alpha>=max(2,Q)`, supplies a constant D>=1, fixed uniformly
on the chosen time/age band and independent of p and the selected row,
such that

    pi<=2D p^(-Q).                                     (O2)

The exact old Euler mass satisfies `int C dmu=int P R^p<=M`.

## 2. The global bounded obstacle

Define the negative-power backprojection envelope and its scalar dilation

    w=B^(-epsilon),
    a_p=(D p^(-Q))^epsilon>=1,
    h=a_p w-v.                                        (O3)

Since `R^(p-1)>=1`, the Gaussian convolution gives `B>=1`. Thus
`0<w<=1`. At every active source the definitions give the exact identity

    v/w=(pi/2)^epsilon.                                (O4)

Equations O2-O4 imply, on the ENTIRE phase space,

    0<=v<=a_p w,  0<=h<=a_p,
    a_p-1<=C p[1+log(1/p)].                            (O5)

For sufficiently small p one may use `a_p<=2`. Inactive sources have
v=0, so O5 remains automatic there. The same inequality holds at every
actual receiver, including outside the native cap support. The scalar
a_p can be selected uniformly on the fixed time/age band and depends
only on p and those already fixed constants; it need not acquire an
additional calendar derivative.

## 3. Exact old-price contact error

For `x=pi/2`, O4 yields at active sources

    C |w/v-1|=v |x^(1-epsilon)-x|.                      (O6)

If `0<x<=1`, elementary one-variable maximization gives

    0<=x^(1-epsilon)-x<=epsilon.

If x>=1, use `1-x^(-epsilon)<=epsilon log x`, then O2 and the exact
mass bound on C. Integration therefore gives

    int C |w/v-1|dmu
        <=M epsilon[1+log(D p^(-Q))]
        <=C M p[1+log(1/p)].                           (O7)

Zero-feature sources contribute zero to the weighted formula. This
calculation retains the factor v in the small-price region; a naked
expectation of `|log pi|` would be unjustified.

In particular, because `pi=2C/v`,

    int pi |w-v|dmu<=C M p[1+log(1/p)],
    int pi h dmu<=C M p[1+log(1/p)].                    (O8)

For the second line write
`h/v=a_p(w/v-1)+(a_p-1)`, bound its first term in absolute value,
and use O5-O7 and `int C<=M`. Thus the contact gap is small with the
actual material price, not merely with the unweighted source law.
The same conclusion with weight C follows from v<=1.

## 4. Useful exact price moments and local geometry

For every `0<=s<=alpha`,

    int_(u>0) pi u^(-s)dmu<=2M.                        (O9)

Indeed `k-alpha-s>=k(1-p)`. Since u<=1, the integrand before
backprojection is bounded by `2u^(k(1-p))B`. Under the original base
posterior, concavity gives

    E[u^(k(1-p)) | y] <= (E[u^k | y])^(1-p)=R(y)^(1-p).

Multiplication by `R^(p-1)` cancels the powers exactly, and integration
over P proves O9. This bound does not require the pointwise polynomial
estimate O2, although that estimate was needed for the obstacle.

The Gaussian convolution also gives the matrix semiconvexity
`D^2 log B>=-(p Sigma)^(-1)`. Hence

    D^2 log w<=Sigma^(-1)/(2-p).                        (O10)

This is a uniform SEMICONCAVITY bound for log w, not a bound on the
absolute Hessian of w. On a neighborhood where the fixed native u is
bounded below, O5 provides a lower bound on log w as well. The elementary
one-dimensional secant estimate for a semiconcave function then bounds
its gradient there, and O10 bounds the upper Hessian of w. These local
bounds are uniform in p but may depend on the fixed native field and
the positive lower feature level. Negative curvature of w has not
been bounded by this argument.

## 5. Scope for a subsequent current transfer

The obstacle O5 is global and its contact error O8 has the exact source
price. It may therefore be used without replacing the old posterior,
the actual row, or the true receiving field. Nevertheless an integral
contact error is not automatically a generator estimate. Small-mark
curvature, the material derivative of w, and the actual observer
derivative must be handled if one compares complete currents.

In particular this note does not differentiate O8 in time, does not
assume that a source-dependent envelope is an old Euler decision, and
does not discard the signed SMR mean or the source capacity. The next
physical contact estimate uses O8-O10 only in its explicitly declared
order range.
