# Audit of the scoped proper-entropy source obstruction

Date: 2026-11-15 UTC. Reviewer: /root/independent_route.
Status: **CHECKED / NO_GAP_FOUND under the stated curvature hypotheses**.
This is a written mathematical audit, not formal verification.

## Exact version and review provenance

Reviewed the complete RPE version 1 note,
`../notes/lag_regularly_varying_proper_entropy_faces_have_signed_sources.md`,
Git blob `065ecdbca0e07de73d852f3aeb2c0c3b6e9fc3b6`.

The reviewer co-derived and previously audited the inherited MSN grid
construction. The regular-variation normalization, new source expansion,
changed powers, and r<1 tail calculation in RPE were derived by the lag
worker and were independently reconstructed in this review. Accordingly
this is an independent check of the stated extension, with shared
provenance for its MSN input.

## 1. Normalization and endpoint regular variation

The assumption int u(1-u)w(u)du<infinity makes ell_0(u) and ell_1(u)
finite for every interior u. It also makes h continuous with zero
endpoint values. For example u int_u^delta (1-t)w(t)dt is bounded
by int_u^delta t(1-t)w(t)dt, and tends to zero as first u tends to
zero and then delta does. Differentiation on compact interior intervals
gives h''=-w and the displayed normalized proper-loss derivatives.

For r=2-kappa>0 choose 0<delta<r. The locally uniform regular-variation
assumption gives an eventually uniform dyadic ratio bound. Iterating it
and using the ratio bound on [1/2,1] yields

    w(ut)/w(u)<=C t^(-kappa-delta),     0<t<=1.

The integrand t w(ut)/w(u) is therefore dominated by the integrable
power t^(1-kappa-delta). Its pointwise limit integrates to 1/r.
This proves RPE3 without an unmentioned endpoint theorem. The strict
inequality kappa<2 is used essentially here.

## 2. Source derivative and full-space small-n limit

Adding the color-zero source changes the critical posterior by

    d u_n=-u_n K_s/P_n.

Multiplying this by Q ell_0'(u_n)+n p_y ell_1'(u_n), and adding the
new direct face loss p_s ell_0(u_n), gives exactly RPE4 with its
displayed sign. In particular the refitting term is retained.

For the fixed finite prior, compact critical translation comparisons
give 0<a_min<=K_y/P<=1/2. Thus u_n/n stays in one compact positive
interval. Local uniform regular variation applies uniformly in the
entire observation variable, including the tails, and RPE3 gives

    w(u_n)/w(n)->a^(-kappa),
    ell_0(u_n)/(n^2w(n))->a^(2-kappa)/(2-kappa).

The actual atom at s gives K_s/P_n<=1. After normalization, the direct
term is dominated by C p_s, the positive refit by C p_y, and the
negative refit by C(Q+n_0p_y). These are full-space integrable functions.
The resulting limit is exactly RPE6: its powers are r, r-1, r+1 in
the indicated places. The constants may depend on the chosen finite
grid; this is sufficient because the proof first fixes that grid and
only afterwards sends the opposite-color mass to zero.

## 3. Positive terms, including the difficult r<1 receiver region

The first positive term uses the endpoint estimate
K_y/P<=C[(1+|x|)/L]^d near zero and the bound 1/2 elsewhere.
The truncated moment of order dr gives RPE7. Since r>0, that
moment order is strictly positive.

For the second term, P>=K_0+2K_y gives the exact bound

    K_0 K_y^(r-1)/P^r <= t/(t+2)^r,
    t=K_0/K_y.

Near y this is bounded by C_r t and hence by
C_r[(1+|u|)/L]^d. For r>=1 the complementary factor is bounded,
so the ordinary stable tail pays it.

For 0<r<1, the stated upper bound is instead C_r t^(1-r).
Multiplying by p(u) gives

    C_r(1+|u|)^(-beta-dr)(1+|u+y|)^(-d(1-r)).

On |u|>L/2 and |u+y|<=2L, the first factor is at most
C L^(-beta-dr), while the second integrates to C_r L^(dr).
On |u+y|>2L, both distances are comparable and the product has the
ordinary integrable tail |u+y|^(-d-beta). Both regions cost
O(L^-beta). This verifies RPE8 for every r>0 and pays the source
endpoint neighborhood that would be missed by treating the factor
as bounded when r<1.

## 4. Negative grid contribution and choice order

The audited MSN grid supplies K_0,K_y comparable to L^-d, complete
P<=C L^-d, and Q>=c L^-d on N disjoint unit balls. Therefore

    K_0 Q K_y^r/P^(r+1) >= c_r L^-d

on those balls, with all original parents retained in the posterior.
Its integral is at least c_r N/L^d=c_r(log m)^(-2d). Both positive
terms in RPE10 decay by a strictly positive power of m, possibly
times a logarithm. Thus one finite grid has G_r<0. The established
small-n limit then supplies a sufficiently small positive n with
the strict negative literal source derivative in RPE11.

This checks the stated order: fix d,beta,r and a sufficiently large
finite grid first; then choose n. No uniform-in-grid regular-variation
limit is required or asserted.

## 5. Balance, compensation, and limits of the result

For symmetric h, the normalized losses exchange under bit reversal,
so the MSN remote-copy argument applies. Its uniformly interior
posterior range bounds both losses and w; inverse source-mass bounds
and fixed translated face densities dominate the complete refitting
terms. The symmetric balanced-source corollary is valid. The note
correctly withholds it at the other endpoint for a general nonsymmetric
h without an additional applicable hypothesis.

At fixed positive ages the centered entropy perspective is bounded
by a constant times the centered quadratic perspective, because h''
is bounded on the relevant compact posterior interval. NCD gives
finiteness. Direct critical-age differentiation yields

    a partial_a D_a^h=B_a^h-Mh(c).

The first-order centered parent contribution integrates to zero.
The coordinate derivatives of the unscaled entropy perspective are
ell_0 and ell_1, both nonnegative; hence its finite-age difference
is pointwise nonnegative. This agrees with the finite identity in
RPE12 and avoids subtraction of divergent uncentered entropies.
Continuity of the source derivative on a positive age neighborhood
follows from the same compact posterior interval and full-face
domination. RPE13 therefore follows from the strict face sign.

The result concerns normalized proper losses with continuous positive
curvature, endpoint integrability, and the explicit locally uniform
regular-variation index -kappa with kappa<2. It does not exclude every
proper score, does not settle the kappa=2 boundary, and does not supply
native low-work chronology or a target-admissible classical family.
Those limitations are stated correctly. No gap was found in RPE1--13
within this scope.
