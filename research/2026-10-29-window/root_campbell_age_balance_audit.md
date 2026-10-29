# Independent audit of the original Campbell source-age balance

Date: 2026-10-29. Auditor: `/root`.

Source read in full: `binary_campbell_age_rectangle.md`, Git blob
`9da361ce0edc205eed5a4e49bb0c1246426fb187` (CAR1--6).
Dependencies CBR and ORT were independently reconstructed in
`root_curvature_and_receiver_count_audit.md`, Git blob
`dfe0000fe98885c0797abdfbc2c80e3301c647e2`.

Verdict: **NO_GAP_FOUND in the stated same-law source construction,
boundary identities, and necessary interior-current budgets**.
There is no source-to-positive-age upper bound in this result.

## 1. The original law really is retained

The smooth departure cutoff and fresh receiving density form a
finite dominated subkernel, so marking it changes no jump or drift
of the original law. Uniform tag masses and the velocity moment
bound give the stated positive lower mass for almost every birth
time. Normalizing its compensator therefore preserves a uniform
initial phase moment. Every receiver is followed under the entire
original future, including subsequent selected jumps.

Optional sampling at each selected birth, tested against its full
retained past, proves the future cohort martingale identities after
disintegration in the birth time. The count has finite expectation
and exponential moments, so this operation is integrable. No
strong Markov property or new coefficient realization is required.
Counting several births from one path creates only a finite
multiplicity, not a new physical evolution.

For an LSP-readable tag, X is continuous at the selected jump.
Bounded-rate compensation therefore samples no exceptional
physical-time set at birth. At later cohort ages the displayed
pathwise integral is bounded by N_T times the original zero-length
exceptional set. Hence spatial readability survives at almost every
cohort age. In the finite-alpha case, the ORT count argument pays
the aggregate initial source deficit. Original martingale means
and the uniform overshoot bounds then give CAR2.3, including the
full bracket bound, as claimed.

## 2. Every boundary has the correct sign

For the immutable binary tag, the SFC identity is
(partial_a-partial_h)D_s=-T_s. On the triangle a+h<=H the vector
(1,-1) is tangent to the sloping boundary. Its outward flux on
a=0 is negative and on h=epsilon is positive. Thus

    integral T_s=integral D_s(0,h)dh
                      -integral D_s(a,epsilon)da.

The same computation for log(D_s/r_s), with the two sloping strip
boundaries, gives CAR4.1. The cohort mass r_s is constant in age,
so it produces no derivative term. Uniform initial tag masses,
moments and positivity of the reference density give a strictly
positive lower overlap on every fixed interval a0<=h<=H. The
logarithmic initial edge is consequently bounded below uniformly
in the birth time and profile exponent.

For readable limiting cohorts, zero-noise risk tends to zero for
almost every age by bounded continuous approximation under each
fixed prior. Dominated convergence pays the triangle's lower edge.
For the logarithmic strip, apply Fatou to -log risk on a strictly
interior fixed age interval; this avoids any dependence of the
moving edge endpoints on epsilon and already gives divergence.
Its positive part is dominated by the finer CBR current budget.

## 3. Quantitative trace transfer is not conditional Bayes monotonicity

The original bounded spatial classifier can be evaluated on every
cohort. Summing its loss counts eligible births before each physical
time and is at most N_T times the original loss. On the product
space with independent uniform physical time and observation noise,
the ORT exponential-count estimate applies to this bounded loss.
This proves the E_alpha L(E_alpha) bound in CAR5.2. It does not
compare two posterior risks under different conditioning by an
unjustified monotonicity assertion.

The lower cohort mass and Jensen on the strip's bottom edge give
CAR5.3 with its exact area S(H-a0). At
epsilon=exp(-L_alpha^2), the transferred trace tends to zero while
the necessary normalized interior current grows at least on the
order of log L_alpha. All fixed positive powers of alpha times
log(1/epsilon) tend to zero. The initial fresh-source curvature
edge nevertheless has its finite CBR bound. Both facts can hold:
the transport identity alone supplies no estimate for curvature
after positive physical age.

The last-reset alternative would carry an additional prediction
loss evaluated under the old posterior. CAR correctly retains
full conservative cohorts instead of silently dropping that term.
The unresolved upper estimate is precisely the positive-age mixed
curvature/reveal contribution of this original tagged law.
