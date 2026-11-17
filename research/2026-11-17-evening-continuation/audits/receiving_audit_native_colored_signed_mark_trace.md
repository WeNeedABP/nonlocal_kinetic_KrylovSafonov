# Independent audit: native counted and signed-mark traces

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Identifier: **NCT28-A2**, version 1.
Verdict: **NO_GAP_FOUND** in the quantitative native trace and the
constant-row endpoint calibration at their stated scope.

## Candidate and exact inputs

Candidate: `../notes/material_native_colored_count_and_signed_mark_trace.md`,
NCT28 v1, blob `39b6bfcc2f35c4bd30ec30441b9aa81e1a350a06`.
The full candidate was read and its calculations reconstructed.
The exact MAT28 v2 coupling, `5ead463de47b3f9f38b014dc4ed4f5be2684eadc`,
was independently audited earlier in this window. The CPB v2 native
fidelity/bracket scope, `9c264371414cff9e6206dfe9c9abb6c36147c00d`, and
EBD28 v2 distinction, `425147c733c55feb5a38f357770b60d8e8755560`, were
also checked at their relevant use-points. This audit introduces no
additional independence or density assumption.

## Counted fidelity and true age normalization

For the original selected lower channel, deterministic compensator
`a_r pi_r(dw)ds` gives mean m_t and variance m_t for the recent count,
with m_t<=c. The variance also follows directly from compensated-count
isometry, so no independence of the count from the residual kinetic
path is needed. Writing e_t=E|F_t-I|, the bounded-label inequality
E|F_t-I|^2<=e_t and Cauchy--Schwarz give exactly

    E[N_t|F_t-I|]/c<=e_t+sqrt(e_t/c).

The source marginal after age integration is
`min(h,H-s)/h ds Law(Z_s)`, whose weight is at most one. Reversing
source/age order turns the endpoint sum into the actual N_t count.
This proves the initial-strip and terminal-strip versions without an
extra h error, and the triangle inequality gives NCT4.

For a cadlag field the pre-value and ordinary value have the same
dt error. For a merely Borel spatial decoder composed with continuous
X, its predictable value is the source value; no nonexistent left
limit needs to be assigned. The note correctly retains the native
error of that specific decoder as a hypothesis.

## Signed marks and predictable source coefficients

For each fixed endpoint time t, the deterministic age weight preserves
predictability. The mark-centering condition eliminates the entire
compensator, and isometry bounds E Q_t^2 by A^2 c. Since I is in the
initial sigma field, E[Q_t I]=0. Applying Cauchy--Schwarz to
Q_t(F_t-I), followed by time Cauchy--Schwarz, proves
`A sqrt(H epsilon/c)` with the displayed normalization 1/c.

This permits bounded measurable source normals because they are
predictable at the true pre-source point. It does not permit an
endpoint normal or endpoint multiplier to be moved to that point.
The pre-field signed term is exactly zero by compensation, so the
same estimate applies to F_end-F_pre. No conditionally independent
future trajectory was substituted for the actual continuation.

The diagonal exponents are correct: h tends to zero if a<b sigma,
the signed estimate divided by r tends to zero if 2b<1+a, and the
additional unsigned epsilon/r term requires b<1. The explicit small-b
choice a=b sigma/2 satisfies them for every sigma in (0,2).

## Exact additive stable calibration

For the constant full row, Poisson add-one calculus multiplies the
full characteristic factor exp(-Phi_t) by

    (a_r/c) int_0^h int [w/(2r)] exp(i xi u w)pi_r(dw)du.

Here a_r/c=1/h, and the full stable exponent still includes all
complementary marks. Symmetry leaves the sine term in NCT11.
The leading sine contribution is

    (1/h)int_0^h xi u E[w^2]/(2r)du
       =xi m_2 r h/4.

The next term is O_xi(r^3 h^3), because the selected annulus has
|w|<=2r. Thus for any fixed positive endpoint time with h<=t, division
by rh gives the stated strictly positive limit although F=I=1 and
the native error is zero. This checks both the add-one coefficient and
the factor 1/4. It calibrates the extra endpoint multiplier current;
it is not a counterexample to the target or to the preceding native
source estimate.

## Remaining obligation retained

The native trace gain is real but does not identify an endpoint spatial
derivative. The missing same-law conversion must evaluate the actual
endpoint current in NCT10 and cannot use a derivative-dependent
Taylor scale before the fixed-alpha classical limit. The candidate
states those limitations explicitly.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
