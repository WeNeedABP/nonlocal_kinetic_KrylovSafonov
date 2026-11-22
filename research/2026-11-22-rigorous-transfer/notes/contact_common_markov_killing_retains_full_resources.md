# A common Markov killing rule retains every expected contact resource

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **CKR35-contact**.
Status: **written exact finite-law corollary; independent audit requested**.

This strengthens CSK35 by an explicit common killing rule. It removes
the rare-classifier-branch expectation problem while losing only the
already paid maximal classifier-error probability. Killing at a direct
jump between the two good classes is essential to the statement.

## 1. Inputs and one common stopped algorithm

Use CSK35, `contact_common_state_reset_kernel_and_information.md`, exact
`07a01989fa2b64b228a860aaf9eac0c109190f45`, and the full finite RSC35
construction, exact `5b30322cc0c29f2ae901409793bec59a200ff585`.
Require the stronger maximal version of its classifier premise:

    P_i(sup over the live path before physical source/time exit
                       |g-gamma_i|>=d_tag)<=epsilon_i. (E1)

The supremum includes pre-reset states and live left-limit/boundary
values. This stronger convention is supplied by the native maximal
estimate; it excludes an unnoticed first boundary hit immediately
followed by a resetting jump.

Here g is continuous on the finite classical source region, C_i is the
open class {|g-gamma_i|<d_tag}, the classes are disjoint, and initial
color-i mass is supported in C_i. If the initial law has an exceptional
part outside C_i, remove it as an explicit nonnegative entrance loss;
E1 bounds that loss. No conditioning or renormalization is necessary.

Run the SAME constant c-stable kinetic motion between the same finite
deterministic mesh resets. At a live source z in C_i, use kappa_i, which
is exactly CSK's state kernel K on that class. Add this common rule:

* stop on continuous entry into the complement of C_0 union C_1;
* after every stable jump or sampled reset, stop if its actual receiver
  is not in the SAME class as its immediately preceding live source;
* retain the physical source/time exit and its actual receiver.

All rules are evaluated in the same original calendar time. A receiver
outside the physical source is assigned to the physical exit; it does
not require a classifier extension. A stopping reset is sampled in
full and included in the ledger, not conditioned on surviving.

This is one time-inhomogeneous Markov rule. Its live class is a function
of its CURRENT phase. The jump/reset killing decision is a function of
the source-receiver pair. No stored initial tag, cumulative variance
clock, or color-dependent transition parameter is needed. An absorbed
status and the actual exit phase/time make the stopped state explicit.
Time-dependent class boundaries cause no ambiguity because g is
continuous between the cadlag kinetic jumps.

## 2. Exact identification with the original own-contact laws

For color i let tau_i be its own RSC physical stop, and let theta_i be
the first exit of its path from C_i before tau_i, including an exit
caused by a sampled reset. Couple the new common algorithm to the own
RSC law using the identical initial state, stable noise and reset coins.

Before theta_i, the current phase lies in C_i and the two transition
rules are literally identical. If theta_i is caused by a reset, its
source is still in C_i, so the entire killing reset is also identical.
If caused by a stable jump, the same jump receiver is retained. Hence
the new common law started from color-i mass is EXACTLY

    the original own RSC law stopped at tau_i wedge theta_i. (E2)

This is stronger than total-variation proximity. In particular

    P_i(theta_i<tau_i)<=epsilon_i.                 (E3)

A direct C_i-to-C_(1-i) jump is an exit from C_i even though its receiver
is in the union. It is killed in E2. Continuing across that jump and
changing the selected contact field would invalidate E2 and could lose
the next segment's near-contact estimate.

## 3. Full expected resources on the common stopped law

Every RSC estimate is valid at bounded honest stopping horizons. Apply
it at tau_i wedge theta_i in E2. Thus all expected resources transfer,
including the actual receiver of the killing jump/reset:

    E sum_(sampled reset increments) |Delta V|^2 <=2 E_i,
    E int [B_(G_i)+(lambda-c)N_i]/q <=E_i,
    E int (P_i+N_i)/q <=Pi_i+E_i/(lambda-c),
    E int |YG_i|/q <=the exact RSC R11 bound,
    E int Gamma_k(G_i)/q <=4 E_i,                  (E4)

together with the reset-gap and reset-feature-square bounds. All
integrals are before the common stop and retain the original full
receiving tails. The actual source index i is equivalently the current
class index, a common Borel state function.

For a nonnegative mixture of the two initial cohorts, sum E4 with their
actual masses. This gives a single common Markov law with globally
small EXPECTED total reset variance and source action before its own
declared stop. There is no uncontrolled rare branch after classifier
failure: that branch has ended at its actual receiving state.

The exact shared-noise martingale comparison to the c-stable reference
is consequently valid in expectation for the entire stopped algorithm,
with the RSC Doob constant. The reference is evaluated at the SAME
common stopping horizon, not at its own independently frozen exit.
A sampled reset causing exit has its squared reset increment counted
before the path freezes. A stable exit mark can have infinite second
moment and is not part of this sum: it cancels under the shared noise.
The source a.e.-to-law
argument is unchanged: positive-age c-stable densities dominate live
occupation between the finitely many resets, and stopping only removes
occupation.

## 4. Information, flux and the remaining gate

CSK's full-phase Bayes-risk data-processing identity applies to this
COMMON stopped Markov channel on its explicit alive/absorbed state.
For every full conservative reset BEFORE restricting to live receivers,
its colored spatial mass and first velocity flux are unchanged and its
velocity stress is positive. Killing then has an explicit exit defect;
E3 pays the additional class-exit mass, separately from physical exits.

The native RSC maximal own-feature estimate and the CMF product identity
make epsilon_i tend to zero at fixed source compact. Thus the common
algorithm has the full expected RSC resource package, loses only o(1)
extra class-exit mass, and retains both distinguishable native tags on
its live part. This conclusion does not need a new common-deficit chain
rule; it follows from the exact stopped-law identity E2.

What remains is a quantitative same-clock spatial communication or
information-production estimate for this common class-preserving
kinetic channel. Commonness and positive velocity stress alone do not
prove such an estimate. Any argument that deletes the absorbed part
must retain both the physical-exit loss and the small class-exit loss.
