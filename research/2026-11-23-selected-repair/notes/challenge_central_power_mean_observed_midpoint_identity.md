# The central power receiver gives a positive observed midpoint functional

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **CME37**.
Status: exact finite-annulus central-branch inequality and scalar
second-variation calibration. No full rough-row or copy comparison.

## 1. Actual unweighted base and central branch

Use PNS35 `4ecf79fe9a8d8b3228c8e5a10491035b24c0ef3a` and its
matching audit `fefb68e166b5bd20fa7b92e42898cf4baeaf80f9`; the
complete FPC35 source `344dcc32223b4817dd9fc03417fe81426c4461f4`
and audit `90e0ff1e614c94ca4f88e0f084f8cdc50243571c`; and PCD37
`2e21ffa379a03cbac562fd8ce7ea21861bb73f5a`. All were read in full.

Let P=K mu, a_i=K(u_i^k mu), rho_i=a_i/P, with the SAME Gaussian
K and source prior, disjoint actual cap fields, 0<p<1, k>1 and
kp>=1. The unweighted-base sum has tests

    T_*=(1-p)sum_i rho_i^p, T_i=p rho_i^(p-1),
    phi_j=K^*T_j.                                         (C1)

Fix a finite physical annulus and an increment h=Lw. The central
receiver branch imposes s_++s_-=2. Dropping only the individual
upper caps increases the feasible set and gives the exact colored
minimum

    2 u_i^k [ M_(k)(phi_i^+,phi_i^-)-phi_i ],
    M_(k)(x,y)=[(x^(-1/(k-1))+y^(-1/(k-1)))/2]^(-(k-1)).  (C2)

Equivalently M_(k)=sqrt(xy)cosh(log(x/y)/(2(k-1)))^(-(k-1)).
The original source-reserve term vanishes on this mean-preserving
branch. C2 does NOT bound the minimum over mean-changing branches.
It can be used only where the actual full scalar dual has selected
this branch, or where a separate comparison to it is proved.

## 2. The power mean passes through the same Gaussian

For every exponent s<1, the two-variable power mean of order s
is concave on positive vectors. For C2, s=-1/(k-1)<0. One direct
verification differentiates F=(x^s+y^s)^(1/s): its quadratic Hessian
form is a positive factor times

    (s-1)[(x^s+y^s)(x^(s-2)dx^2+y^(s-2)dy^2)
                        -(x^(s-1)dx+y^(s-1)dy)^2]<=0,

where the bracket is nonnegative by Cauchy. Homogeneous constants
do not change the sign. Jensen under the ORIGINAL probability
kernel K(y-z) therefore gives

    M_(k)(phi_i(z+h),phi_i(z-h))
       >=int K(y-z)M_(k)(T_i(y+h),T_i(y-h))dy.              (C3)

This retains the finite k correction. Replacing the power mean by
the geometric mean would be a stronger assertion and is not used.

Suppose for this step that the physical row q(w) is independent of
the source z; it may be even and mark-dependent. Integrating C3
against u_i^k mu, and the base paired increment against mu, gives
a lower bound by q(w)/2 times the integral of sum_i Q_i, where

    Q_i=P delta_h^2[(1-p)rho_i^p]
            +2a_i[M_(k)(T_i^+,T_i^-)-T_i].                 (C4)

All these expressions are formed on the common finite annulus.
At a fixed positive covariance and compact source stage they are
finite. No all-mark subtraction of separately infinite Euler
currents has been made.

## 3. Exact positive decomposition at every output

Fix one color and abbreviate rho=rho_i(y), rho_+=rho_i(y+h),
rho_-=rho_i(y-h). Set

    b=(1-p)/(k-1)<=p,
    A=(rho_+^p+rho_-^p)/2,
    B=[(rho_+^b+rho_-^b)/2]^(p/b).                          (C5)

The power-mean inequality gives B<=A. Direct substitution into
C4 yields the EXACT identity

    Q_i=2P[(1-p)A+p rho B^(-(1-p)/p)-rho^p]
       =2P{(1-p)(A-B)+D_p(rho,B^(1/p))},                  (C6)
    D_p(x,y)=(1-p)y^p+p x y^(p-1)-x^p>=0.

The sign of D_p is the tangent inequality for the concave p power.
Thus the central observed integrand is nonnegative POINTWISE,
for every positive triple rho,rho_+,rho_-, at every finite mark.
When kp=1, b=p and A=B; the entire quantity is the displayed
midpoint Bregman defect. No positive local first-gradient reserve
is required for this exact nonlocal sign.

An alternative useful form uses

    m=(log(rho_+/rho)+log(rho_-/rho))/2,
    h_0=(log(rho_+/rho)-log(rho_-/rho))/2.

Then

    Q_i/(2P rho^p)=(1-p)e^(pm)cosh(p h_0)
            +p e^(-(1-p)m)cosh(b h_0)^(-(k-1))-1.          (C7)

Minimizing over m leaves
cosh(p h_0)^(1-p)/cosh(b h_0)^(p(k-1))-1>=0.
This is equivalent to monotonicity of log cosh(t)/t for t>0,
using b<=p and b(k-1)=1-p. Formula C6 is preferable at zero
ratios; positive regularization gives the appropriate extended
limits whenever those are needed.

## 4. The stable second-difference mechanism

For small log-ratio increments, Taylor expansion of C7 gives

    Q_i=p(1-p)P rho^p[m^2+Delta h_0^2]+O((|m|+|h_0|)^3),
    Delta=p-b=(kp-1)/(k-1).                                (C8)

The remainder statement is at fixed p,k and a positive source
ratio. There is no parameter-uniform Taylor claim. In particular,
the square of the second difference of log rho has a coefficient
that is NOT multiplied by the small local fraction Delta.

For a flat periodic calibration rho=rho_0 exp(epsilon f), the
quadratic part is

    [p(1-p)P rho_0^p epsilon^2/4]
       [(delta_h^2 f)^2+Delta(f(y+h)-f(y-h))^2].             (C9)

This calibration alone is not an actual finite Gaussian prior.
The separate FPG37 actual-prior construction
`e082cd2a3941d27a033c6dfeb50d78e773bfd0e1` supplies an appropriate
small-amplitude realization in its explicitly limited setting.

With int(1-cos(eta.w))nu(dw)=|eta|^sigma, a Fourier mode of
frequency xi in the output coordinate, and h=Lw, satisfies

    int |delta_h^2 f|^2 nu=8(1-2^(sigma-2))|L^Txi|^sigma||f||_2^2,
    int |f(.+h)-f(.-h)|^2 nu=2^(sigma+1)|L^Txi|^sigma||f||_2^2. (C10)

Hence the central quadratic stable current retains the fraction

    1-(1-Delta)2^(sigma-2)                                (C11)

of the corresponding passive quadratic current. It is bounded
below by 1-2^(sigma-2)>0 for EVERY fixed sigma<2, even when
Delta tends to zero. This is the exact reason why a local
order-p Schur fraction need not decide the full stable comparison.

## 5. What remains before a current theorem

If q depends on the actual source, C4 instead contains the two
different arrays K(q mu) and K(q u_i^k mu). They cannot be
replaced by one common qP and q a_i. The pointwise identity C6
does not by itself pay that difference. The true paired source
and cap may also select a mean-changing branch, for which C2 is
not a lower bound. Those obligations must be settled together
with any allocated baseline and original delta J source.

Finally, positivity of Q_i is not the desired quantitative bound
for the LITERAL finite Gaussian covariance copy. The copy changes
the actual posterior optimum and has its own full adaptation gap.
Neither a pointwise Fisher comparison nor an all-amplitude stable
copy comparison is proved here. Full physical tails may make a
separately frozen positive current infinite; all further arguments
must retain combined finite-annulus identities or a declared
regularization. C6--C11 identify a concrete positive midpoint
resource, not a completed native proof.
