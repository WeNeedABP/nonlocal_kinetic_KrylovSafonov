# Audit of Student-observed relative moments on the actual alive cohort

Date: 2026-11-19. Auditor: /root/kinetic_mollification.
Candidate read completely:
../notes/duality_student_observed_relative_cohort_moments.md,
Git blob 53de48491cca197fec21a7b1fc1d045650522173.

Verdict: NO_GAP_FOUND in S1--S13 and their stated positive-base-blur,
honest-cohort scope. The argument below independently reconstructs
the Student comparison and conditional probability/moment steps.
The historical KCS/MAL results are provenance, not an additional
unread theorem needed for this reconstruction.

Complete load-bearing inputs read: KG
53f86b5832e0701e60a8f23cdbc1385388faf3ae and its K1--K17 audit
b414519d473f8a3444a11af50136d993164fbe8f; BF
a05f02b63c31b004a8515f623612d08cbdb1e325 and the independent
reconstruction 40a4fb2989c83cf22b8cdb01e24e4d86cdebd670.

## 1. The comparison is uniform in the output and added noise

The elementary inequalities comparing 1+|z-D| squared/delta squared
with (1+|z| squared/delta squared)(1+|D|/delta) squared give S3 in
both directions, with constants depending only on N. They are
pointwise for every z,D. Convolution by any positive probability
kernel preserves the SAME two inequalities. In particular their
constants do not depend on the added Gaussian heat age a.

This step is precisely what a Gaussian base kernel would not supply
uniformly in the output. No unbounded Gaussian likelihood is used.

## 2. Conditional survival is not independence

The predictable large-mark hazard is bounded by C Lambda R^(-sigma)/h.
Conditional mass balance, or the conditional survival differential
inequality, therefore gives S5 for every initial history. The
small-mark martingale maximal bound in KG also holds conditionally
on that history because its predictable characteristic bounds are
deterministic. Higher even moments, followed by Holder, supply every
finite positive order required by S4.

The good-event probability is at least p0 minus the small-martingale
bad-event bound. Choosing B with that latter bound at most p0/2
gives p0/2. Survival and the small martingale are NOT declared
independent. The same original marked history is used on both events.

On an alive path the Galilean displacement is the time integral of
U=V-v_*. The incoming cell bounds U_s by epsilon; the actual small-mark
martingale then proves S6. Evenness removes all symmetric annular
compensation drifts, including when the cutoff exceeds one.
Neither an incoming-position moment nor a bound on v_* is required.

## 3. Every-output numerator and denominator estimates

Condition on the initial history, so X_s is fixed. Apply the upper
Student translation estimate with the actual displacement Xi_t-X_s.
S6 bounds its normalized size by L^(-1)(1+sup|M_small|/epsilon).
Together with |U_t|<=epsilon+sup|M_small| on alive paths, the
remaining expectation is a polynomial moment of order at most j+N.
A higher fixed even moment from S4 pays it. This proves S7 with the
same birth kernel at every y and every added heat age.

On the genuine good event, the lower translation bound is instead
a fixed positive multiple of that birth kernel. Multiplying by its
conditional probability at least p0/2 proves S8. No denominator is
replaced by unconditional mass, and no rare output is discarded.

Integration over the initial PAST cohort preserves both inequalities.
The Student-observed birth density is strictly positive at every
output for nonzero cohort mass. Dividing the numerator upper bound
by the denominator lower bound gives S9--S10 with exactly the actual
alive posterior. The division is made only after the original-law
estimates; it does not assign the old compensator to a process
conditioned on future survival.

## 4. Arbitrary weights and the bounded-entropy consequence

The moment estimate is pointwise in y, so multiplication by ANY
nonnegative output weight and integration proves S11, even for a
weight depending on the observed density. Choosing w_kappa(rho)
gives the relative carrier M2_w<=C epsilon squared R_w. There is no
additive ordinary-mass allowance for low-density or rare regions.

The fixed-direction Hessian, transport integration by parts, scalar
velocity collision and literal-exit estimates of BF require a
current-position convolution and common auxiliary spatial heat.
They do not require that the BASE spatial kernel be Gaussian.
The Student kernel and its further Gaussian convolution meet these
properties and have sufficient smoothness and integrable derivatives.
The scalar Gaussian/Bessel observation and matching m epsilon squared
remain unchanged. Thus the physical/auxiliary estimate F19 can use
the newly proved relative moment, yielding S13.

Since H>=R_w, its stated Gronwall form has the correct sign. At
A0=h epsilon squared and epsilon^sigma=h the rate is C_R/h and
the additional variance over one cohort interval has natural kinetic
size. The base width delta=L h epsilon remains present.

## 5. Remaining scope

This is an upper conditional-moment theorem. No every-output lower
spread bound is inferred from it. It does not remove the Student
base blur, run spatial heat backward, or replace the birth faces of
many fresh cohorts by one conservative source. Those restrictions
are explicit in the candidate and remain necessary.
