# Connector-preserved root review of the smooth-baseline construction

Date: 2026-11-13 UTC. Auditor: /root; candidate author: /root/smooth_baseline.

CANDIDATE_VERSION: MBA v1, Git blob 8a54c4ffc99ad05eb74a10a4a251311700104f64,
notes/smooth_finite_activity_baseline_and_simultaneous_adjoint_work.md.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent executing-agent written review.
The root read the complete frozen source, reconstructed its new arguments,
and checked the precise inherited CPB, RRP, PFA and PAV interfaces. This
is not formal verification or an external expert certification.

VERDICT: NO_GAP_FOUND in the explicitly stated auxiliary scope.

This review is newly written through the functioning GitHub connector
during the executor outage. The earlier more expansive local root audit
has exact blob identity 3f9e897d63f669b33953326558b5f1f9b07c55b0, but that
object had not been uploaded when the executor disappeared. Its exact
byte recovery remains separate; this file does not pretend to be those
bytes. The candidate source itself was recovered exactly and uploaded.

## Scope and source checks

The review covers MBA1--29 conditional on the inherited classical CPB
input, pointwise sharp range envelope and structural maximal moments.
It does not re-prove the entire target-to-ancient-field reduction,
derive a uniform overlap theorem, or close the original target.

Exact inspected sources:
CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d;
RRP v2 af4902ae2fb3a7182a5275638cf8fa503bb8298c and audit
2bc2ff726f8528f99720c5a74737627548100c76;
PFA v2 36da1038718b26d65ff5dad1977973196bf6fbf5, Sections 3--5, and audit
86d374c3cfbb9d0d9a2f898f46af47c1a2add81b;
PAV v2 52b011282d61255913dd81785f63349c1400fd46 and audit
1b03f7754b215e56be5cf3dafa57e8f72fc24354.
These references retain all original assumptions and true-exit conventions.

## 1. The pointwise core error and cumulative margin

With D=delta_w^2 H_W and R=s delta_w^2 W-D>=0, direct algebra gives

    (qhat+b-k*)D-k*R
       =(qhat+b-k*)s delta_w^2 W-(qhat+b)R.

The latter coefficient stays positive, so the fold remainder is
favorable. The raw classical core curvature is bounded by
C||D_v^2 W_j|| rho^(2-sigma). This pays both the possible positive
error and the omitted core part of the coercive raw-curvature integral.
No quadratic bound is assigned to the folded cusp.

For |w|>=rho, the fixed-j selector is uniformly phase/time Lipschitz
because its denominator has a positive floor. Positive convolution
preserves evenness and coefficient bounds. Its lambda/8 approximation
plus the later lambda/8 control spends one cumulative lambda/4 margin.
The initial comparison row, original exit box and actual overshoot
are unchanged. The estimates are pointwise before they are integrated
on the new law. PFA's paired clipping compensators then pay A_f and
the actual bracket as claimed.

## 2. Most fragile step: classical Duhamel construction

The baseline is a constant stable kinetic process plus a nonnegative
smooth finite-activity operator B_t. Its C_b^k operator norm is finite
because the mark measure outside rho is finite and the coefficient's
phase derivatives are uniformly bounded there.

The affine initial-state dependence of the constant kinetic semigroup
gives its bounded C_b^k norm. Ordered time integrals yield the factorial
denominator in MBA17; the series and each fixed phase derivative
therefore converge uniformly. Local stochastic continuity suffices
for time continuity. Global strong continuity on C_b^k is not asserted.

The subtle generator calculation is valid at every 0<sigma<2.
For J_h=int_0^h L_r dr, select
sigma/(1+sigma)<p<min(1,sigma). Then

    E|J_h|^p=C_p h^(p(1+1/sigma))=o(h).

Boundedness plus the spatial Lipschitz norm bounds the change due to
J_h by C|J_h|^p, even though J_h and L_h are correlated. The deterministic
shift h v gives v dot grad_x locally in v. The pure stable generator
uses centered second differences, uniform C_b^3 bounds and an
integrable full-tail majorant. Thus MBA18 remains valid for the
varying test F_h=U(t+h), without a first stable velocity moment.

The short-time mild identity now gives a locally continuous right
time derivative; the continuous-right-derivative criterion yields the
ordinary time derivative. The exact PDE holds pointwise. Its bounded
localized martingale identifies U with the actual baseline terminal
expectation. Nonexplosion and boundedness remove localization, proving
0<=U<=1 at every phase and true receiver.

## 3. Actual spatial initialization

The natural product receiver is reserved beneath the actual even
row using |y-v|<=C<v><y> and its reflected version. For a bit I,
the paired receiver error is exactly

    2|f_v-I|+(1-2I)delta_w^2 f.

MBA3 therefore pays the weighted receiving error on the baseline
itself. Removing g0(V) by truncation at L costs
C[L^(d+sigma)D+L^(-beta)]. Its optimizer gives the stated sublinear
exponent beta/(d+sigma+beta). The original exit probability pays the
bounded postexit extension.

Time averaging supplies one deterministic Theta in the fixed
buffered interval. Fixed-j spatial mollification approximates the
decoder uniformly and preserves its range. Conditional Jensen with
the common baseline transition yields the initial U deficit on the
unchanged tagged initial distribution. No different Doob law's
linear spatial rate is imported.

The initial-law wording is read in CPB's specified sense: a tagged
spatial input with common velocity/product structure and common
transition, not identical color-conditioned phase laws. The latter
would contradict a nontrivial near-bit hypothesis and is not used.

## 4. Second cutoff and new-law work

The even U-control has magnitude at most lambda/8, vanishes below
a later delta and admits a direct finite-proposal construction.
The supporting-plane remainder for H_U is nonnegative. At the
cusp, p=0 makes it the sum of the absolute receiving displacements;
off the cusp it gives the displayed bound on |delta_w^2 U|.

The negative baseline remainder and bD_U pay full raw curvature
outside delta. The omitted raw core costs
C||D_v^2 U||delta^(2-sigma), chosen AFTER U. The fold cusp is again
handled through nonnegative Tanaka losses. Since H_U>=0 at all
terminal and true-exit states, stopped expectation pays A_U on the
new law. The exact identity (T+L_qnew)U=L_b U pays drift variation,
and the bounded square identity pays its full bracket.

## Conclusion

MBA fills the previous PAV construction and initialization premises
for a deliberately modified baseline. The native estimates have
structural constants; the construction cutoffs and individual
derivatives need not be uniform. Neither fixed-cutoff regularity
nor positive fixed-cutoff density establishes uniform communication.
No gap was found in this auxiliary result; the unrestricted target
and the cutoff-independent receiving/current estimate remain open.
