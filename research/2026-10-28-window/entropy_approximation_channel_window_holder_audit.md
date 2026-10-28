# Independent full-composition audit of channel-window Holder regularity

Date: 2026-10-28. Reviewer: `/root/mixed_current`, a separate worker.
CANDIDATE_VERSION: `entropy_approximation_channel_window_holder.md`,
Git blob `18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04`.

PROVENANCE: read and reconstructed the complete CWH source. Also read
the complete closure interface `uniform_conditional_entropy_closure.md`,
final blob `c62c68e07c0ff1aea103ba2bf5902daa6be474ae`, and reread the original-
classical realization OCM in full, separating its row-budget-specific
step from its actual-law/profile construction. The reviewer independently
audited RCH1--RCH7 at source `2a76edc3f9e01af8677fdbdc7f11df06e2387a6f`,
as well as ARE/LPE, RCE and the preceding RWL composition. The inherited
STF/STE/LSP interfaces retain their previously checked scope.

SCOPE: the exact CWH window-data class, its fixed-parameter qualitative
Holder conclusion, the fixed-smoothing entropy passage through both
actual-law limits, and the finite-channel removal. The unrestricted
authoritative target is not resolved by this proper-class theorem.

VERDICT: **NO_GAP_FOUND** in the stated scope.

## 1. The quantifiers define a genuine invariant class

For each log window the hypothesis supplies deterministic shared channel
geometry and one jointly measurable field of bounded channel labels.
It does not ask the proof to select unrelated rowwise minimizing
representations. Restricting a supplied longer window preserves its
error budget on a shorter window. Under kinetic scaling, the pushforward
channel measure r0^sigma kappa_s(r0 dr) preserves both its stable radial
marginal and every shell constant C_s. The reference field remains
jointly measurable, and the log-square remainder norm on the shifted
window is unchanged. These are exactly the nesting and normalization
facts needed by the same-time classical failure blowup.

Negating the asserted existence of some finite L and some positive
uniform Holder exponent allows, for EACH fixed alpha, a sequence
L_j increasing to infinity with divergent same-time alpha seminorms.
The temporal bridge supplies this reduction just as in the earlier
RWL argument. Alpha stays fixed during the original classical compactness
and law construction. The subsequent outer alpha limit is a separate
step. This avoids an invalid interchange of small exponent and local
uniform compactness.

## 2. Fixed-smoothing entropy requires no global row remainder

On the rectangle epsilon<=h<=1, the same-smoother residual estimate
charges

    W_epsilon(w)=int_epsilon^1 min(1,|w|^2 h^(-2/sigma)) dh.

Both displayed bounds in CWH2.2 follow directly: the full h integral
is at most C_sigma min(1,|w|^sigma), while every integrand is at most
|w|^2 epsilon^(-2/sigma). On the central log window, the first bound
is dominated by the critical logarithmic measure and costs C B.
For the omitted small and large radii, respectively,

    int_(|w|<e^(-L/2)) W_epsilon nu
                  <=C epsilon^(-2/sigma)e^(-(2-sigma)L/2),
    int_(|w|>e^(L/2)) W_epsilon nu <=C e^(-sigma L/2).

The bounded remainder factor is structural. The fixed-lambda microscopic
replacement differs from the original kernel only below delta and adds
at most C epsilon^(-2/sigma)delta^(2-sigma). A two-square split is sufficient;
no comparison between delta and the window's inner radius is needed.

The channel reference error has the RCH bound C M^2 C0 independently
of its geometry. The exact full-kernel pair inequality and positive
entropy rectangle therefore give CWH2.3. Each finite-law estimate is
only smoothed; its bound may diverge when epsilon tends to zero while
j is fixed. For every FIXED epsilon, however, all three extra errors
vanish as j tends to infinity. The surviving constant is independent
of epsilon.

At a fixed restart scale r0 the log window is translated and the
microscopic radius becomes delta/r0. The omitted-tail factors may
acquire constants depending on this fixed r0, but still vanish in the
inner limit. The surviving bound B and reference cost are scale
invariant, so the limiting entropy constant has no r0 dependence.
The alternative of using the supplied window centered at log r0 gives
the same conclusion. This distinction between vanishing finite-j
errors and the uniform LIMIT constant is correctly maintained.

## 3. Original-classical realization uses no channel geometry limit

OCM2--6 construct a conservative actual law directly from each original
normalized classical equation. The compact test cutoff pays the real
receiving tail; the fixed-lambda small-jump cutoff is chosen using
that individual test's Hessian; finite large-mark proposals then define
an actual process. Its additive small-jump kinetic density pays all
joint PDE null sets and representative repairs. None of these steps
uses OCM's scalar reference coordinate or its row-budget closure.

Extending k by lambda and every channel label by lambda gives reference
lambda on the extended base region, so its window error is zero there.
Increasing the structural bound M to max(M,Lambda) is legitimate and
does not depend on j. The finite-j laws therefore satisfy the rowwise
window estimate at their actual occupation points, including after
arbitrary past conditioning.

Only the ordinary bounded actual kernel controls need be retained in
the compact weak-star control space. OCM's continuous controlled-generator
argument supplies the actual stable martingale problem in the limit.
Its stopped test martingales, actual overshoots, spare moments, vanishing
source and square uniform integrability identify the exact continuous
profile as a true martingale. OCM8--9 then give the usual clipped
O(alpha) source, energy and label budgets. The common receiving-fibre
initial data are the inherited DSC/LSP data. No new Bellman selector,
unrestricted TVA step, or limiting channel representation is assumed.

## 4. The first entropy limit is n before epsilon

For a fixed deterministic restart and scale, use a bounded continuous
past-cylinder weight and continuous compact starting-phase cutoff.
The same weight functional on the prelimit laws converges in mean;
positive limiting mass permits normalization. Uniform stable upper
characteristics exclude fixed deterministic velocity jumps, and retained
control measures have atomless time marginal. Consequently these past
weights are almost surely continuous under the limiting path/control
law. Weighted future occupation measures converge weakly by the usual
almost-everywhere-time path convergence and dominated convergence.

Fixed phase convolution preserves this weak convergence. The positive
convex entropy is weakly lower semicontinuous as a functional of finite
occupation measures, assigning infinity to any singular component.
Thus the fixed-epsilon limsup estimate gives the same entropy bound
for the limiting smoothed conditional occupation. Only now is epsilon
sent to zero. The approximate identity and a second lower-semicontinuity
passage give actual occupation absolute continuity and the unsmoothed
bound. This is the step that eliminates geometric compactness of the
channel reference without pretending the finite-j laws have a global
square remainder.

For a general positive-probability past event, bounded continuous
cylinders are dense in L1 of the completed canonical past. Multiplying
by a fixed slightly larger compact phase cutoff retains the initial
support condition. Their normalized occupations converge in total
variation to the event-conditioned occupation. The convergence error
may depend on 1/P(E), but the inherited entropy bound does not. Lower
semicontinuity gives the same uniform constant. UCE explicitly retains
any controls included in the limiting filtration, and makes no claim
about additional hidden variables. The natural phase/tag past alone
already contains the entrance events needed for communication.

There is no uncountable-subsequence problem: after the actual law and
its convergent original sequence have been fixed, this argument proves
the estimate separately for any chosen deterministic restart/scale.

## 5. No-J removal has an exact conditional density bound

Independent marks can be attached to the original jumps independently
of the entire original path and retained controls. Integrating a marked-
past event over its auxiliary past coins yields a bounded original-past
weight. Thus the entropy property extends to that marked filtration;
no independence of selected jumps from later residual dynamics is needed.

The selected count has compensator q dt, so

    L_t=e^(qt) 1_(N_J(t)=0)

is a bounded mean-one martingale. If Q=L_T P, then for E in the marked
past at s and a nonnegative future observable Y measurable at s+h,

    Q(E)=e^(qs)P(E intersect {N_J(s)=0}),
    E_Q[Y|E] <= e^(qh) E_P[Y|E intersect {N_J(s)=0}].

This is exactly CWH5.1, and its constant has no rare-event denominator
and no global-horizon factor. With h=tau r0^sigma and r0<=1 it is
bounded by e^(q tau). The full stable residual lower bound remains
lambda/2, as required later.

For the positive entropy Phi(u)=(1+u)log(1+u), direct differentiation
proves Phi(Du)<=D Phi(u)+D u log D for D>=1. Since Phi is increasing,
domination rho_Q<=D rho_P transfers the entropy bound with the stated
structural additive mass term. This establishes residual-law entropy
without any reference geometry in its coefficient. The same conclusion
also follows from UCE's u log_+u version; the stronger positive entropy
used in CWH dominates that version.

## 6. Outer closure and the actual contradiction

The entire fixed-alpha law and no-J construction is completed before
alpha decreases to zero. The entropy constants above depend only on
the structural class and normalized compact initial support, not on
alpha, geometry, individual Hessians, proposal rates, or window lengths.
LSP therefore supplies its actual residual law and exact nontrivial
spatial tag. Applying the same conditional-entropy closure to this
outer sequence retains the unsmoothed uniform estimate; convolution
can first be inserted by Jensen if desired.

RCE's contradiction only requires this conditional occupation estimate,
actual stable confinement, and tagged phase full support. It does not
require identifying a coefficient class in the limit. A positive-density
tag-one kinetic cylinder exists by phase occupation absolute continuity.
TFS enters its quarter box with tag zero at a deterministic time.
The event-conditioned entropy pays the small complementary volume,
while stable confinement gives most occupation in the box. This forces
positive occupation of the tag-one set under tag zero, contradicting
LSP's exact visibility. The original classical fixed-parameter Holder
conclusion follows by the stated contradiction argument.

## 7. Scope is preserved

RCH7's independent-block example shows that fixed M,C0 and fixed square
error B cannot cover arbitrarily many independent full-amplitude
logarithmic labels. The channel-window premise is therefore not supplied
by ellipticity alone. The proof removes the need to compactify reference
geometry; it does not remove the need for a uniform finite entropy
cost. The exact unrestricted research target remains open.

The final source explicitly distinguishes the normalized entropy duration
tau from physical duration h in the no-J likelihood. The final UCE source
also confines its optional right-continuous-filtration extension to
interior intervals unless shorter-horizon hypotheses are supplied.
Both changes were read and checked; the core CWH contradiction uses
interior deterministic entrance events and is unaffected.

ISSUES: no material repair requested. The generic entropy-closure lemma
has its own separate audit; this review additionally checks its precise
original-classical and small-cutoff inputs in the CWH composition.
