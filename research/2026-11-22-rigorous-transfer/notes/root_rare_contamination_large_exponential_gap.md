# A rare contamination can spend the large-B joint-sum gap

Date: 22 November 2026. Author: /root.
Identifier: **RCB35**.
Status: exact scalar calibration and a limitation of one proposed use
of BPA35. It is not a native-history or target counterexample.

## 1. The proposed large-B use and its actual question

BPA35, exact 05210137c2f9d40ce8b03f68f74c8b021bdbf86c,
proves the complete UNSUBTRACTED JSC clock for beta=B/H,
ell=exp(-B), and p<=a epsilon^4/(32 e b),
epsilon=ell/(1+ell). Its passive Gaussian clock constant can be
chosen independent of B; B only restricts p.

A tempting next step is to take B large. A fully mixed coarse
posterior has a Jensen gap of order pB, whereas the adverse
unsubtracted clock has coefficient O(p). One might hope that
discarding a small fixed amount of high-height mass gives a
fine gap which is a fixed smaller fraction of pB. The following
exact scalar calculation rules out THAT inference from ordinary
discarded mass alone. It does not rule out using stronger actual
native geometry or time history.

## 2. Exact two-type calculation

For 0<ell<1 and 0<delta<=1, mix vectors

    (1,ell) with mass 1,
    (ell,1) with mass delta.

These are the exact zero-gray JSC source vectors. Let the observer
merge the two source types into one observed bin, so the observed vector
is their sum.
Write H_p(x,y)=(x+y)^(1-p)(x^p+y^p), and define

    Z_p(delta,ell)
      =H_p(1+delta ell,ell+delta)
                          -(1+delta)H_p(1,ell).                 (R1)

This is a nonnegative Jensen gap by concavity and homogeneity.
Put S=(1+ell)(1+delta),
r=(1+delta ell)/S, r_0=1/(1+ell). Then

    Z_p=S[f_p(r)-f_p(r_0)],
    f_p(r)=r^p+(1-r)^p.                                        (R2)

At p=0 both shapes equal two. Differentiating at p=0 yields the
EXACT first-order coefficient

    lim_(p->0) Z_p/p
      =S log[(1+delta ell)(ell+delta)
                                      /(ell(1+delta)^2)]
      =S log[(1+delta ell)(1+delta/ell)/(1+delta)^2].           (R3)

All quantities are positive, and the expression is zero when
delta=0. This formula keeps the literal unobserved baseline.

For ell=exp(-B) and fixed delta in (0,1], it becomes

    Z_p/p
      =S[B+log delta-2log(1+delta)+o_B(1)]
                              +O(S p(B+log 2)^2).             (R4)

The Taylor remainder is uniform on these posteriors: all the
logarithms of r,1-r,r_0,1-r_0 have absolute value at most
B+log 2 (the interval between the two source ratios contains every
mixture ratio). For L<=0,
|exp(pL)-1-pL|<=p^2 L^2/2. Applying this four times proves the
displayed bound with an absolute constant.

Consequently, along ANY BPA-admissible p=p(B)>0,

    Z_p/(S pB) -> 1                                           (R5)

as B tends to infinity with delta fixed. The same conclusion holds
if delta tends to zero with |log delta|=o(B); for example
delta=B^(-m) for any fixed m>0. The condition on p in BPA implies
pB->0, as required for this uniform expansion.

Thus an arbitrarily small FIXED or polynomially small contaminating
mass can retain essentially the entire order-pB gap. A bound on the
discarded mass is not a bound of that same fraction on this gap.

## 3. The scale needed for a prescribed fractional reduction

If delta=exp(-theta B), with fixed 0<theta<1, then R3 gives

    Z_p/(S pB) -> 1-theta.                                    (R6)

If theta>1 the ratio tends to zero. In particular a fixed reduction
of the large-B gap requires control at an exponentially small
contamination scale in B, rather than merely delta=o(1).

This is an exact entropy sensitivity statement. The scalar example
uses one observation that completely merges the source types; it is not asserted to
be an exact fixed-separation Gaussian realization. Nearby source
locations can approximate that observation, but no native geometry
is claimed for such an approximation.

## 4. What a first-height-moment argument would and would not supply

The actual gray-height estimate E D<=C gives only
mu{D>L}<=C/L by itself. Combining ONLY that ordinary mass estimate
with an assertion that the removed mass causes a proportional
loss of the large-B Jensen gap is invalid by R3--6.

If such a proof insists on bounding contamination by a fixed
exponential exp(-theta B), its Markov estimate needs
L>=C exp(theta B). The native logarithmic opposite-height
separation then produces scales whose logarithmic width cost can
be of order L. This does not supply the hoped-for comparison of
a coarse pB gap with a p times logarithmic-width clock.

The last paragraph describes the cost of that PARTICULAR
first-moment/low-height-set argument. It is not a necessary bound
on every possible native Gaussian observation, and it is not a
proof that a stronger height-history estimate is impossible.

## 5. Continuation point

BPA remains valid. Its relative-baseline obligation is not closed
by increasing B and discarding a small amount of gray mass.
A successful continuation must retain a weighted receiving
estimate, stronger actual height-tail information, or a complete
relative-gap/current argument. The authoritative Holder target
remains open.
