# Independent audit of the fast phase operation and its source price

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/duality_fast_phase_operation_and_costate_relaxation.md`,
exact Git blob **2c3836d0ad624be0b9ef620e2a00d2d6e000b9a0**.
Verdict: **NO_GAP_FOUND in the ordered finite-operation and conditional
fixed-reward full-space scope**.

I read the complete first version 37ac3f08 and its current exact
localization correction. I authored the underlying DMC tree and
independently suggested the two-tree phase construction; this is
an audit of the written finite-operation/source bookkeeping,
not an independent rediscovery claim for that construction.

The first tree targets velocity (x'-x)/delta. Its rare failed
velocity has size O(delta^-1/epsilon_1), and failure terminates
the operation before the intended flight. After a successful
flight, the second tree targets v'. Each rare terminal height
contribution is bounded by the displayed epsilon plus
delta^-r epsilon^(1-r). Choosing depth after delta with
epsilon<=delta^k, k>r/(1-r), sends this price to zero.
The main-flight occupation is O(delta+delta^(1-r)); subcritical
baseline velocity and integrated-position moments vanish at the
stated stable scales.

The correction explicitly stops large baseline excursions before
the second tree, so every finite approximation uses one finite
mark annulus and finitely many intended channels. Its stopped
subcritical tails are removed before the next diagonal choice.
Finite node depths, widths and excursion cutoffs precede the
upper-rate limit. The tree-duration and spatial-excursion bounds
then justify F3 and F4. No uniform quadratic velocity moment is
claimed; that moment in fact diverges on rare balancing branches.

For a general C1 time weight, integration by parts in stopped
Dynkin gives endpoint chi F minus initial chi F minus the
integral of chi A_F+chi'F. This checks every sign in F5 and
proves the exact limiting source price F6. The new wording
correctly states this first at compact stops. F1 alone does not
imply absolute global integrability of YF and L_qF separately;
only the stated signed localized identity and its controlled
limit are used. The genuine native-box application has ordinary
integrability at its fixed classical stage.

For the conditional full-space fixed-reward value, perform the
operation and then a fixed finite-control continuation. Its
interior continuity, the negligible operation reward, and F6
give F7 after the gauge cancellation. Rare-branch continuation
values have the required uniform sublinear lower bound. Taking
the supremum only after fixing each continuation is legitimate.
The candidate correctly excludes changing native boxes, changing
optimized rewards, and changing multipliers from this conclusion.
The source price and running height remain real, so phase
independence is not identified with cheap native communication.
