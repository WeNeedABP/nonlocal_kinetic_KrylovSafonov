# Whole review of the actual-path causal gap budgets

CANDIDATE_VERSION:

* `causal_dynamic_gap_budget_20261025.md`, frozen Git blob
  `f1efd8ef3be57b90babd405c4ccd93058280146b` (CDG1–5);
* `causal_dynamic_gap_energy_20261025.md`, frozen Git blob
  `25d80ad08c1ce3ecc6f274ff9daf0414e95f1933` (DGE1–4).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Whole written review by the separate
collaborating agent `/root/backward_coupling`. The reviewer proposed the
causal envelope earlier and discussed its contact obstructions with the
author, but did not author these pathwise gap identities. This is not a
fresh-context or independent-origin review, formal verification, or external
expert certification. Both complete frozen files and the relevant CCE/CNC
dependencies were read and the calculations reconstructed.

SCOPE_CHECKED_AND_NOT_CHECKED: Finite-activity backward cutoff processes,
bounded pointwise sources or the explicitly selected extremal-kernel
constant-source variant, and smooth obstacles stopped in a compact
classical region (with ordinary localization if needed). The author
confirmed this bounded-source interpretation; no assertion about an
undefined path integral of an arbitrary unbounded representative is made.
Checked are the nonsmooth-envelope free-flight loss, cutoff error,
terminal/maximal defect, jump energy, and stopped bad-receiver hazard.
No projected occupation estimate, cutoff-uniform process limit, or full
target Holder conclusion is included.

VERDICT: **NO_GAP_FOUND** in the stated auxiliary scope.

## CDG: reconstruction of the delicate sign and stopping interfaces

Before the stop, velocities lie in the central ball B_(kappa R). A kernel
truncated to |w|>epsilon has rate at most C Lambda epsilon^(-sigma), so
bounded-time paths have finitely many jumps and can be constructed by a
fixed dominating Poisson proposal process with measurable acceptance. The
backward free-flight drift is X'=-V, physical time decreases at unit rate,
and arbitrary coefficient extensions outside the stop are harmless.

The causal envelope is bounded, nonnegative, continuous and concave in
velocity, with zero extension outside B_R. Its value is nonincreasing on
each backward free-flight piece. Adding the nonnegative decreases over
the finitely many pieces gives the continuous loss A. The pathwise
identity is exactly

    Gamma_terminal=Gamma_initial-A+sum jump increments.

Including the velocity-exit jump in the terminal value is essential and
is done in the candidate. Each preceding base velocity is still central,
so the drift and compensator estimates remain applicable. Boundedness
of Gamma and the finite expected jump count make the loss integrable
for every fixed cutoff.

The CNC2 tail calculation was checked at source
`causal_nonlocal_contact_interface_20261025.md`, blob
`ced858db1684c7b93219abd050586c2ef9523382`. It uses only a supporting
supergradient of the nonnegative concave fiber, not its smoothness. All
positive centered differences are in the one-receiver boundary shell,
while the far tail is negative. Truncation below
epsilon<(1-kappa)R removes only nonpositive inner differences and keeps
that whole shell and far tail. Thus

    L_(k,>epsilon)Gamma<=-(lambda/4)N_(Gamma,epsilon)

holds at every pre-stop base. The ratio bound is still below1/2. If
Gamma vanishes at a central interior point, nonnegative concavity makes
the whole fiber zero, so the same statement is immediate.

For the original obstacle, the whole-region inequality gives

    -Tu+L_(k,>epsilon)u >= -h-L_(k,<epsilon)u.

Hence the smooth Dynkin identity yields a LOWER bound for the expected
terminal u, whereas compensating the envelope identity gives an UPPER
bound for terminal Gamma. Subtracting in this order proves

    E D_terminal+E A+(lambda/4)E integral N
      <=D_initial+E integral h+E integral L_(k,<epsilon)u.

This reconstructs the sign in CDG3.1 without assuming a sign for the
small-jump error. Evenness and the fixed smooth Hessian bound give its
absolute value C Lambda M_2 epsilon^(2-sigma). The bound is for a fixed
test obstacle; the source correctly does not assert a uniform Hessian
estimate for a varying sequence.

Replacing the terminal stop by any earlier bounded stop gives CDG3.3
for a nonnegative constant upper source H. Integrating that estimate
controls the original defect until stopping; nonnegativity allows the
stopped terminal extension after the stop to be discarded.

## DGE: exact increasing-loss decomposition

Let b=g+e_epsilon>=0 and B be its stopped time integral. Direct subtraction
of the jump decompositions gives

    D=D0+M+B-L,

where

    L=A+integral[b-(Tu-L_>u)-L_>Gamma].

The integrand is nonnegative: Tu-L_>u<=g+e_epsilon=b and L_>Gamma<=0.
The original free-flight envelope loss A is continuous; the remaining
terms are time integrals. Thus L is continuous and increasing. The
martingale jumps are exactly the jumps of D. The bounds0<=D<=M and the
finite rate imply square integrability of this compensated jump martingale.
Optional expectation gives the exact identity

    E D_terminal+E L_terminal=D0+E B_terminal=:q.

Stopping at a first defect threshold and using B_stop<=B_terminal gives
P(sup D>=a)<=q/a. If a supremum is approached from a left limit, one may
first stop at level a-eta and then let eta decrease to zero; this gives
the stated non-strict maximal bound without assuming the supremum is
attained.

The finite-jump square identity gives

    E sum(Delta D)^2
      =E D_terminal^2-D0^2-2E integral D dB+2E integral D dL.

Its negative terms may be dropped. Since D<=M and
E D_terminal+E L_terminal=q,

    E sum(Delta D)^2
      <=M E D_terminal+2M E L_terminal<=2M q.

Compensation gives precisely DGE2.2, including all exit overshoots. No
continuity of the kernel or symmetry between two different velocity
bases is used.

## Bad-receiver hazard and the omitted small ball

Assume D0<a and stop additionally at the first value D>=a. Before this
stop the defect is below a. A jump from there to a receiving value at
least2a can occur at most once before or at the stop; on that event the
terminal defect is at least2a. Therefore its expected count is at most
q/(2a). The compensator is the original, state-dependent jump intensity,
and gives DGE3.1. A continuous crossing of a contributes no counted
jump. Endpoint conventions are immaterial for the Lebesgue-time
integral and are consistent with including the exit jump in the count.

For epsilon<|w|<rho, lower ellipticity implies that the rate of bad
receivers is at least lambda rho^(-d-sigma) times their volume. The
receiving ball |w|<=epsilon has volume at most C_d epsilon^d and was
not sampled by the truncated process. Dividing by |B_rho| gives exactly
the two terms in DGE3.2. Its normalized version divides by the fixed
window length T, not E tau_a; the latter could be arbitrarily smaller
and would not be justified.

## Source representatives and essential norms

The finite-activity path has a positive probability of a deterministic
free flight before its first jump. Thus an arbitrary phase-null set
need not be occupation-null for this law. CDG4 explicitly retains this
limitation for measurable sources; the audit does not replace an
essential bound by a pointwise trajectory bound.

For the stated compact-velocity smooth obstacle, Tu-M^+u is continuous.
An a.e. inequality Tu-M^+u<=H therefore extends pointwise. The displayed
kernel k^+, selected from the sign of the centered difference, is Borel,
increment-even, within[lambda,Lambda], and realizes M^+u exactly. Applying
CDG/DGE to this kernel is legitimate and supplies the constant essential
bound version. These are selected-kernel paths, not the original kernel's
finite-cutoff law. Continuous projected upper sources admit the same
repair; general measurable projected sources still need a separate
occupation/approximation justification.

ISSUES: No material gap found. The bounded-source/compact-stop scope and
the threshold limiting detail are stated above. These are not claims of
a uniform result for an unconstructed infinite-activity envelope loss.

MOST_FRAGILE_STEP_RECONSTRUCTED: The entire original PDE is used to lower
bound E u_terminal before subtracting it from the envelope's supermartingale
bound. This produces an increasing loss despite the nonsmooth envelope and
retains noncontact transport through A. The square-jump constant2M follows
from the exact relation E D+E L=q, not from separate rough bounds.

SOURCE_AND_HYPOTHESIS_CHECKS: CCE1 causal envelope and boundedness;
CNC2 central shell/far-tail absorption at the quoted frozen hash; actual
finite-rate construction, all receiving velocities, included exit jump,
bounded pointwise source, explicit small-jump error, and selected-extremal
essential-norm variant were all checked. The remaining spreading/overlap
argument is explicitly unproved in both candidates.
