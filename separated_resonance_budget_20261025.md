# Separated velocity resonances and arbitrary affine strip placements

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Auxiliary extension, author checked.** The full stable lower bound is retained.
This extends the audited periodic velocity estimate in
`periodic_velocity_fan_budget_20261025.md` (blob
`7f5d1e6fe1dd7764428e656f680ba3cb0093de96`) to arbitrary separated velocity
centers and arbitrary measurable placements of the corresponding affine strips.
No general spacetime covering theorem is asserted.

## SR1. One barrier for every separated resonance

Use the process assumptions of PVB1, with `0<sigma<2`. Let S be any nonempty
k-separated subset of R: distinct points have distance at least k>0. S may be
infinite. For the same structural exponent kappa=sigma-p>0 and `0<r<=k/8`,

    E int_0^tau 1_{dist(V_t,S)<r}dt
       <=C (r/k)^kappa (T+k^sigma).                    (SR1.1)

The constant is independent of the number and positions of points of S.

Here is an explicit bounded smooth test. Choose a fixed smooth cutoff chi,
equal to1 on [-1/8,1/8] and zero off (-1/4,1/4), and set

    Phi(v)=k^p - sum_(a in S) chi((v-a)/k)
                     [k^p-(r^2+(v-a)^2)^(p/2)].        (SR1.2)

The supports in this sum are disjoint. The sum is locally finite, and its
values are bounded by Ck^p. Near each a it equals the same power as VS1; away
from every a its first two derivatives have the uniform scaled bounds. Exactly
the near-well tail comparison and far-well derivative estimate in PVB1 give

    L_K Phi(v)>=c(r+dist(v,S))^(-kappa)-Ck^(-kappa).    (SR1.3)

For a point farther than k/16 from every center, the positive term on the right
is bounded by Ck^(-kappa), so the far-well estimate suffices. Near one center,
all other wells are outside a fixed k-neighborhood; boundedness of their sum
controls the tail without a cardinality factor. Dynkin and the oscillation
bound Ck^p prove (SR1.1), including the range r/k>1/32 by the trivial estimate.

## SR2. Affine strips with arbitrary placements

Let `S={a_1,...,a_N}` be k-separated with `0<k<=1`, and let A_j be arbitrary
Borel subsets of R of finite Lebesgue measure. Define

    E={(t,x):0<=t<=T, x-a_j t in A_j for some j},
    M=sum_j |A_j|,             T<=1.

Then the stopped projected occupation obeys

    E int_0^tau 1_E(t,X_t)dt
       <=C [M(r^(-1)+T r^(-1-sigma))
                +(r/k)^kappa(T+k^sigma)]              (SR2.1)

for `0<r<=k/16`. In particular,

    E int_0^tau 1_E(t,X_t)dt
       <=C min{1,(M/k^(1+sigma))^(kappa/(1+sigma+kappa))}. (SR2.2)

The constant does not depend on N or the placements of A_j. A harmless larger
constant multiplying the minimum is understood; when M=0 the occupation is0.

For smooth compactly supported `0<=b_j<=1`, write
`H_j(y)=int_(-infinity)^y b_j(z)dz`. Then `||H_j||<=int b_j` and the exact
test `H_j(x-a_jt)g_r(v-a_j)` from AP1 gives

    E int_0^tau b_j(X_t-a_jt)chi((V_t-a_j)/r)dt
       <=C (int b_j)[r^(-1)+T r^(-1-sigma)].           (SR2.3)

Away from distance2r to the entire set S, every cutoff chi is1. Sum (SR2.3)
and use (SR1.1) once for S. This proves (SR2.1) for the smooth tests. The open-set
approximation and outer regularity argument in AP1 proves it for arbitrary
Borel A_j: first prove the estimate for a finite union of compact subsets of
open A_j, then increase to the open sets, and cover each Borel A_j by an open
set with arbitrarily small excess Lebesgue measure. Positivity permits every
enlargement. Thus no boundary regularity of A_j is assumed.

For (SR2.2), put z=M/k^(1+sigma). When z is small choose
`r=k z^(1/(1+sigma+kappa))`; then r<=k/16, r<=1, and both main terms in
(SR2.1) are bounded by C z^(kappa/(1+sigma+kappa)). For larger z use occupation
<=1. The estimate for M=0 follows by arbitrary small open covers in (SR2.1).

## Exact scope

For N strips of width rho, M is of order N rho. If the slopes lie in a fixed
bounded interval and are k-separated, N<=C/k and (SR2.2) gives the same scale
rho/k^(2+sigma) as the lattice fan estimate. This excludes some very thin
separated fans, regardless of their placements. It does not bound M in terms
of the area of an overlapping union E; a Kakeya-type union can have a much
smaller area than its sum of widths. A further weighted geometric input or a
different argument is still necessary for arbitrary measurable receiving sets.
