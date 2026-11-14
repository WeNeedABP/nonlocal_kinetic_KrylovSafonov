# Independent audit of the dynamic telescope and recent-source interface

Date: 2026-11-14 UTC. Reviewer: /root.
This is written mathematical reconstruction, not formal verification.

Frozen candidates:

- DGW, `notes/dynamic_average_generator_and_weak_velocity_work.md`,
  blob `0e483b4b2d69e95a7c42f7e25258e30154634779`.
- DGS, `notes/dynamic_average_signed_time_telescope_and_scale_derivative.md`,
  blob `a83e01c97a39d8a8b9fe012d2f33c076008c6418`.
- RDI, `notes/maximal_dynamic_mismatch_on_actual_recent_sources.md`,
  blob `9fb5f3f16250a8f5f2550ab6a57bdb02332512f2`.

## Dynamic action and the positive drop

The time-inhomogeneous rolling average is formed with the unchanged
actual transition. Its extended generator is the terminal semigroup
value minus the initial integrand, divided by the interval length.
This follows from the elementary backward evolution identity, or from
its bounded martingale identity. It does not require a separate
classical transport derivative of the limiting dynamic field. At each
fixed positive averaging age the displayed generator is bounded, so
the classical approximation and bounded convergence used by DGW are
legitimate; full receiving squares subsequently pass by Fatou.

For the SAME upper field F and harmonic field U, the function
m(t)=E F(t,Z_t) decreases and its total decrease is at most F(a,z)-U(a,z).
The integral of m(t)-m(t+r) over any permitted physical-time interval
is nonnegative and at most r times this total decrease. The exact
boundary-strip formula is valid even when the two strips overlap.
The corresponding semigroup difference has a pointwise sign before
taking the starting expectation. Thus DGS uses a positive Stieltjes
drop, not an unjustified cancellation of absolute values.

The instantaneous velocity smoothing error is at most C u A_g F.
The derivative with respect to u is also bounded by C A_g F: SVS gives
this for the stable family, and differentiating the even Student
kernel and its denominator gives the Student assertion in DGS2.
After time shifting along the SAME law, both error contributions cost
C u W(a,z), where W=F-U. Dividing by delta proves DGS9. Integrating
the positive drop first over the averaging parameter proves DGS10
with its genuine factor delta+u.

The derivative in delta holds u fixed. Its F contribution has a sign,
and the same drop is counted for length delta-s; integration in s
therefore gives the stated factor one-half. The u derivative acts only
on the reference regularization. On u=kappa_ref delta, the two
parameter derivatives yield the uniform conditional bound DGS14.
These operations do not differentiate the actual transition in its
starting velocity or replace it by a reference transition.

The square identities in DGW and DGS have the correct endpoint signs.
For G-F, the prelimit action is K_n+J_n and the integrated J_n is at
most F_n(a,z)-U(a,z). Passing at fixed delta and then using full-mark
Fatou avoids an unproved prelimit full-curvature estimate outside the
control annulus. The limiting endpoint is bounded by C W, from DAF.
Hence both DGS16 and DGS17 hold at their stated conditional scope.

## Genuine channels, parameters and source ages

DGW's complementary upper Bellman field supplies a second positive
majorant with full centered-curvature work. The even-channel receiving
identity is exact and includes the companion and the actual ground
ratio. It pays all increments weighted by min(|w|^beta,1) for beta>sigma.
It does not pay beta=1 at sigma>=1. In particular the proof does not
hide an uncompensated first-order bracket in the compensated second-
order estimate.

RDI does not interchange a supremum with separate potential bounds.
At a fixed native stage, continuity of F and stochastic continuity of
the actual process give zero mismatch as delta decreases to zero.
The fundamental theorem of calculus on each compact positive
parameter interval, followed by this zero limit, bounds the supremum
by the integral of absolute parameter derivatives. Tonelli and DGS
then give ONE nonnegative field B_D whose future potential is bounded
by C D W at every starting phase. The common buffer t<=T_1-D is
necessary and is retained.

NCT's maximal receiving inequality applies to this future potential.
The normalized Student receiver is the true receiver of a designated
original-even channel; its natural rate remains state-dependent.
The ensuing descendant population uses the actual continuation after
that receiver. Its age density is at most C/h, so its integral of B_D
is at most C/h times the received future potential. This proves the
factor D/h in RDI6 without asserting an instantaneous O(D) mismatch.

For RDI7, each positive Bellman majorant has an exact centered
convolution bound at the true parent and is excessive after the
receiver. The receiving value and curvature budgets therefore pay
the dynamic average uniformly over the whole parameter family. Adding
the maximal mismatch proves the asserted strong first-moment bound
on genuine recent descendants. The naturally scaled velocity jets
follow from the pointwise positive-regularization inequalities; no
transport jet is included.

The horizon rectangle in DGS is an ordinary (t,delta) change of
variables, with Jacobian one. RDI's inverse-horizon estimate instead
uses a fixed band tau>=r and D<=c h r. Neither argument supplies an
unintegrated-horizon trace, a supremum of |E_delta|/delta, or a chain
rule for an arbitrary state-selected diagnostic parameter.

## Verdict and exact limit

No gap found in the three frozen candidates at the stated auxiliary
scope. DGS strictly improves DGW's crude inverse-age generator and
square estimates. RDI supplies a genuine source/descendant interface
for its maximal value mismatch. The remaining source transport,
parent-versus-receiver velocity commutator, and terminal-ground signed
current are not estimated by these results. They do not resolve the
authoritative target.
