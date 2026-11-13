# Independent audit: constant-core actual source overlap

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
CANDIDATE_VERSION: CSO v1,
notes/constant_small_core_actual_source_overlap.md,
exact Git blob 6d653297601126b74f5c3eb93ad2d7b98fe6ef7c.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction of
the complete immutable source and the complete exact GSR and SOT
dependencies listed below. No numerical or formal verification.
VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Exact evidence and scope

Read CSO v1 in full, together with GSR
3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4 and SOT
4233cfef2560b0f52c927dea7247ef1f55dede41.

Checked the original constant-core realization, transformed
birth likelihood, convolution kernel, its mass and derivative,
actual Campbell measures and count inequality, inherited striped
array calculation, optimized age/cutoff cost and limiting-order
restriction. The known GSR potential estimate and marked-source
construction remain explicit inherited inputs.

Not supplied: a constant-core radius bounded below on the native
diagonal, overlap for an arbitrary original row without CSO1,
a classical target counterexample, or a target Hölder proof.

## 2. The actual transformed minorant

The original process has a constant compensated symmetric
small-jump driver below epsilon and an independent dominating
Poisson proposal process for ALL larger marks. The total proposal
rate is L |S^(d-1)| epsilon^(-sigma)/sigma. Suppressing proposals
therefore has the exact probability exp(-M_epsilon u).
This event is independent of the additive driver and initial
velocity, even when the acceptance rule retains prebirth history.

The transformed birth receiver is r_*=r kappa/a_*.
Multiplying this initial density ratio by the exact per-state
ground-state path density cancels kappa(V_s). The complete
prefix density relative to original birth r is

    kappa(V_(s+u))/a_* times exp(-int_s^(s+u) Vcal).

On the no-proposal event the actual original endpoint is
(v+S_u^epsilon, x+u v+J_u^epsilon). Bounding the potential factor
below by exp(-C_kappa u) and integrating r(v) gives exactly
CSO3--6. This reconstructs the endpoint kappa weight; it cannot
be replaced by a fixed receiver density without that factor.

The transformed row itself need not be even or constant-core.
The argument uses the original path law and its exact transform,
so no such extra assertion is required. Likewise, the event
suppresses dominating proposals above epsilon, not all accepted
jumps or all source labels. Later marked resets remain in the
complete phase law. There is no missing exp(-a_*u) survival factor.

## 3. Kernel bounds with correlated endpoint and flight

Conditional on the additive path, the initial continuous velocity
v maps to displacement y=u v+J_u. Its Jacobian is u^d, yielding
CSO4 with the two densities evaluated at the displayed arguments.
No joint density of S_u and J_u, and no independence between them,
is needed.

The truncated stable driver's second moment is
C q0 u epsilon^(2-sigma), uniformly bounded on the fixed strip.
It consequently has a fixed compact event of probability at
least one half. Restricting the v integral to a fixed ball gives
the positive lower mass for K because r and kappa are positive
there and on the displaced compact. The upper mass uses only
bounded kappa and int r=1.

Differentiation in y and the change back to v give

    ||grad k||_1
      <=[||kappa||_infinity||grad r||_1
          +||grad kappa||_infinity||r||_1]/(a_*u).

Thus both mass bounds and the C/u derivative estimate are
uniform over epsilon and all 0<u<=H. This derivative controls
translation only AFTER convolution; it gives no TV continuity
of the unsmoothed actual spatial marginal.

## 4. Actual source histories and the two-time count inequality

GSR's transformed marked source has constant intensity a_* and
receiver r_*. Conditional on the full prebirth record, the
minorant just reconstructed is valid with the same convolution
kernel and constants. Integrating that record yields CSO7 with
the actual incoming spatial measure m_i(s).

For fixed source time and age, the two color losses at a common
terminal spatial point are theta and 1-theta. Integration against
the common part therefore bounds their sum below by the common
mass. Campbell's identity contributes the actual intensity a_*.
Changing variables from (source time, age) to terminal time
shows that each eligible source event contributes one term to
N_t. This proves CSO8. A selected active population or restricted
source/age windows only remove nonnegative terms.

The continuation in this calculation is complete; no original
exit has been killed or projected. The native counted upper
bound is consequently an additional same-observable input with
its own true-exit comparison, as the source explicitly states.

## 5. The scalar striped array and optimized scale

For d=sigma=1, SOT supplies the exact oscillatory approximation
CSO9 and fixed compact initial velocities. The per-state
ground-state density bounds the active velocity first moment
by C_H omega: kappa(V0) is bounded below on that initial compact,
the potential is bounded below, and sup_v |v|kappa(v)<infinity.
Integrating X'=V proves CSO10 without pretending the correlated
RFA initial phase law is a product birth.

The C/u kernel derivative then gives CSO11. The mean-zero
periodic mask has a bounded primitive. Integration by parts
puts one derivative on E_tau or one on k, yielding the error
C_H omega(tau+tau^2/u) in CSO12. The kernel mass upper bound
also pays the inherited O(omega tau) initial approximation error.

The common comparison density E_tau*K has mass at least c_H omega.
Choosing eta_0 sufficiently small relative to this mass and the
fixed positive gamma_i makes the errors from s/u, tau and
tau^2/u uniformly smaller than that common mass on the stated
rectangle. The minorant factor is bounded below by
exp(-C_H u0/epsilon) throughout that rectangle. Hence CSO14
is valid, and its source and age volumes give two factors u0
in CSO15.

Choosing u0=c_*epsilon with c_* fixed and sufficiently small
keeps the exponential factor structural. The condition
tau^2=o(epsilon), together with tau->0, pays the oscillatory
errors. This proves the polynomial lower bound
c omega epsilon^2 in the scalar Cauchy scope.

The general-dimensional statement stops at CSO1--8. The note
does not silently extend the scalar array theorem to every
dimension/order; its epsilon^(2sigma) sentence is explicitly
conditional on another matching array calculation.

## 6. Native order and conclusion

For the final MBA controlled row, the constant core is its
SECOND cutoff delta, not the earlier baseline radius rho.
Neither MBA nor CSO gives a lower bound on that delta relative
to alpha and tau. Consequently the legal-diagonal exclusion
alpha=o(omega epsilon^2), tau^2=o(epsilon) is a genuine
restricted statement. It is not available by choosing the
classical cutoff after the source geometry has been optimized.

The all-mark smooth baseline of the later GSM candidate would
not satisfy CSO1 merely by being smooth; no transfer to that
different class is implied by this audit.

CSO establishes an actual, full-continuation source overlap
minorant and its precise scalar small-age improvement. The
remaining cutoff compatibility is correctly left open.
No source revision was needed for the stated scope.
