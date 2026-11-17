# Preserved draft: full Hellinger receiving gains on a positive Gaussian floor

Date saved: 2026-11-17 UTC, during preservation after the research window.
Author: `/root/joint_current`.
Status: **UNAUDITED DRAFT / NOT AN ESTABLISHED RESULT**.
This records reasoning already developed before the observed interruption.
No further research or verification was performed after the deadline.

## Proposed narrow statement

For one existing conservative ORIGINAL increment-even bounded-row law,
with immutable initial colors and no killing, consider a smooth Gaussian
observation covariance Gamma(t) on a compact positive floor. The proposed
claim is that the full large-mark Hellinger receiving gain is integrable
in physical time on that floor, even though it can be infinite at an
isolated static atomic prior. If justified, this would strengthen TCH's
conditional all-mark current statement for actual continued laws.

This is not asserted for a killed alive law, an arbitrary static prior
at every instant, a non-even ground-changed row, or the zero-floor limit.

## Existing calculation to be checked next

In free coordinates Z_t=(X_t-tV_t,V_t), write the smoothed colored
equation with a fixed positive finite mark cutoff a (or a uniformly
positive bounded time-dependent cutoff):

    partial_t P_i = A_i + G_i - D_i.

Here G_i is the NONNEGATIVE large-mark receiving density, D_i is its
departure density with `0<=D_i<=K(t)P_i`, and A_i contains the paired
small-mark source plus the actual derivative of the Gaussian covariance.
The original annular compensation is zero by the original row's
increment evenness, before any population restriction.

At each output point P_i is positive for a nonzero conserved color.
The bounded Gaussian test and the original compensator should give
pointwise absolute continuity in t on the positive floor. With
`h=sqrt(P_0P_1)` define

    N=(1/2)sum_i (h/P_i)G_i >=0,
    S=(1/2)sum_i (h/P_i)A_i,
    D=(1/2)sum_i (h/P_i)D_i <=K(t)h.

The proposed pointwise chain rule is `partial_t h=N+S-D`.
HGR's same-original-Gaussian exponential moment bound appears to give
an absolute bound on `int |S|dy`, uniformly over priors on a fixed
positive covariance floor. For small marks this uses the paired second
difference and a bounded normalized shift; for the covariance derivative
it uses the Gaussian quadratic score. The constants may grow arbitrarily
as the floor decreases, so no uniform zero-noise claim is intended.

For static output cutoffs 0<=chi_R increasing to one, integration of
the local identity would give

    int chi_R h(t_1)-int chi_R h(t_0)
       =int_(t_0)^(t_1) int chi_R N
          +int_(t_0)^(t_1) int chi_R S
          -int_(t_0)^(t_1) int chi_R D.

If the stated absolute S bound is fully justified, the rightmost two
terms and the affinity endpoint bounds give a uniform upper bound on
the NONNEGATIVE N integral. Monotone convergence would then prove its
time-integrability and allow the full integrated chain rule. Products
of finitely many independently observed continued copies would inherit
the corresponding exact time-integrated factorization.

## Unchecked obligations and limitations

Before promoting this draft, verify pointwise-time regularity from the
actual martingale law, the uniform compact-output lower bounds needed
for its chain rule, the exact absolute small-source and covariance-score
estimates, and the cutoff limit without any hidden full-tail subtraction.
All true initial/birth conventions must remain. For source fibers one
must keep their actual outer mass and verify uniform positive-floor
constants before integrating. A killed population has an additional
unbounded Hellinger sink and is NOT covered by this proposed argument.

This draft neither closes the covariance-domain geometry nor reduces
the critical leverage clock. It is preserved only as the next possible
technical lemma; TCH27/HGR27 retain their audited scope until this is
independently checked in a newly authorized research window.

Relevant frozen inputs:
- HGR27 v1 `90184ee0d7a21d7126e0ba295e4a369244dd2609`.
- TCH27 v2 `23c4a61bf3d7e1a924e3880cc9b2c9ed1e13631a`.
- MHD27 v1 `c2e0d07b80642e25a6ac6931f9572e9bb28002da`.
