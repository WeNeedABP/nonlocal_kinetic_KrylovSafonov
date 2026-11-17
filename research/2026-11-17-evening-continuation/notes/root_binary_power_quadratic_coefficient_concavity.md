# Sharp quadratic coefficient corrections for degree-one binary powers

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **RQC28**, version 1.
Status: complete proposed finite-dimensional auxiliary theorem; independent
audit requested. This is a sharp obstruction to one Gaussian parameter
averaging correction, not an obstruction to the target estimate.

## 1. The precise correction being tested

For `0<p<=1/2`, let

    phi(u)=[u(1-u)]^p,  0<u<1,
    P=P_0+P_1, u=P_1/P, R(P_0,P_1)=P phi(u).

An observed coefficient can be centered before this calculation. Suppose
`|A_i|<=M`, and write `N_i=A_i P_i`. The domain

    P_0,P_1>0,  |N_i|<=M P_i

is convex. The dependence of a common latent coefficient on the two
colors does not reduce this domain: arbitrary interior conditional means
can be realized by distributing the two endpoint coefficient values
within each original color. This observation concerns finite priors,
not a new native realization.

Consider the one-color and two-color quadratic corrections

    F_1=R[C-(N_1/P_1)^2],
    F_2=R[C-(N_0/P_0)^2-(N_1/P_1)^2].               (RQC1)

Their EXACT least constants for joint concavity on the stated domains are

    C_1^sharp=((2-p)/p) M^2,
    C_2^sharp=(2(1+p)/p) M^2.                       (RQC2)

Joint concavity here includes simultaneous variation of the original
color masses and the coefficient numerators. Concavity only in the
coefficient variables is insufficient for a Gaussian de Bruijn argument.
When `M=0`, both assertions reduce to the known concavity of `R`.

## 2. Perspective reduction and the one-color Hessian

Both functions are homogeneous of degree one. Consequently joint
concavity is equivalent to concavity of the normalized perspective
at `P=1`, with coordinates `u` and `b_i=N_i/P`.
For the first correction this is

    f_1(u,b)=C phi(u)-b^2 h(u),  h(u)=phi(u)/u^2,
    |b|<=M u.                                      (RQC3)

The coefficient Hessian is `f_bb=-2h<0`. Its Schur complement shows
that the full Hessian is nonpositive exactly when

    C >= b^2 [2h'(u)^2-h(u)h''(u)]/[-h(u)phi''(u)]. (RQC4)

The denominator is positive because `phi''<0`. Let

    e(u)=u phi'(u)/phi(u)=p(1-2u)/(1-u),
    D(u)=e(1-e)-u e',
    N(u)=(e-2)(e-1)-u e'.

With `b=u A`, RQC4 is exactly `C>=A^2 r_1(u)`, where

    r_1(u)=N(u)/D(u),
    D(u)=p[1-p-2(1-2p)u(1-u)]/(1-u)^2.             (RQC5)

Here `N(u)>0` as well. For example, `e<=p<=1/2` gives
`(e-2)(e-1)>0`, and `e'<0`. Direct expansion gives the useful exact
identity

    (2-p)D(u)-p N(u)
                   =2p(1-2p)u^2/(1-u)^2 >=0.      (RQC6)

Therefore `r_1(u)<=(2-p)/p`. Equality holds for every `u` at
`p=1/2`; for `p<1/2` its supremum is approached as `u` decreases
to zero. This proves sufficiency of `C_1^sharp`.

For necessity, choose `u>0` sufficiently small and `|A|<M`
sufficiently close to `M` that RQC4 fails whenever
`C<C_1^sharp`. This is an interior point of the convex domain, so a
negative determinant gives an actual line segment on which concavity
fails. No tangent direction outside the coefficient bounds is used.

## 3. The two-color sharp constant

For the second correction, the normalized function is

    f_2=C phi-b_0^2 h_0-b_1^2 h_1,
    h_0=phi/(1-u)^2, h_1=phi/u^2.

The coefficient block of its Hessian is diagonal with entries
`-2h_0,-2h_1`. The same Schur complement, now with both independent
coefficient directions, says exactly

    C >= A_0^2 r_1(1-u)+A_1^2 r_1(u).              (RQC7)

Thus the least uniform constant is
`M^2 sup_u[r_1(u)+r_1(1-u)]`. Put `z=u(1-u)`.
RQC5--6 give

    r_1(u)+r_1(1-u)
      =2(2-p)/p
        -2(1-2p)(1-2z)/[p(1-p-2(1-2p)z)].         (RQC8)

The ratio `(1-2z)/(1-p-2(1-2p)z)` has derivative
`-2p/[1-p-2(1-2p)z]^2`. It decreases on `0<z<=1/4`.
Consequently RQC8 increases with `z`, reaching its maximum at
`u=1/2`. Substitution gives `2(1+p)/p` exactly.

This proves sufficiency of `C_2^sharp`. Necessity follows by taking
`u=1/2` and both `|A_i|<M` approaching `M`, again entirely within
the interior of the original convex domain. This also verifies the
endpoint `p=1/2`, where the sharp constants are `3M^2` and `6M^2`.

## 4. What this does and does not rule out

The correction can be written as

    p F_i=R[pC-p sum_i A_i^2].

Its coefficient-direction curvature then has the useful size
`p R`, which matches the scale of coefficient-gradient terms left
after the binary-power Fisher reserve is used. But joint concavity
requires `pC` bounded below by a nonzero structural multiple of
`M^2` as `p` tends to zero. Thus the whole concave correction is
generally of size `R`, rather than `p R`.

In particular, a Gaussian parameter integration cannot treat this
quadratic correction as a bounded potential of size `O(p)E` while
retaining its required coefficient-gradient curvature. Its boundary
values do not inherit the small `p` gain of GFC/DFG merely by multiplying
the coefficient squares by `p`. The rare-color denominator `P_i`
is the source of the sharp `1/p` cost.

This is a statement about RQC1, not a no-go theorem for all nonlinear
coefficient corrections. It does not rule out an estimate using the
actual native time-strip profile, a signed current with additional
terms, or a different bounded functional. It does not contradict the
complete `p Gamma_*` clock in DFG28: that theorem uses the actual
Gaussian semiconvexity defect rather than this concavity correction.

## 5. Provenance and the motivation for this test

GFC28, RBD28 and DFG28 in this window establish a complete conservative
binary-power current with an adverse clock proportional to `p`. A
possible next step would imitate Gaussian-parameter absorption with a
coefficient-information potential. RQC identifies the exact loss in
the most direct quadratic color-conditional potential.

The local second-order method of Hao--Zhang uses a Gaussian coefficient
energy and its parameter derivative (arXiv:2609.15534v1, Lemmas 2.3--2.5
and Theorem 2.7). Its hypotheses and density conclusion concern a local
Brownian kinetic equation. They are not asserted for the present
full-stable target. The present Hessian calculation is independent of
that theorem and was derived directly in this research window.

The already recorded QLC28 concerns a different quadratic-label
concavity family. RQC retains the degree-one binary entropy and the
separate original color denominators explicitly; it does not silently
substitute one family's constant for the other.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
