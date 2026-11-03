# Root audit of relative-speed matched color resets

Date: 3 November 2026. Reviewer: /root.
Source: counter_relative_speed_color_reset.md,
819819f8eab5ae5a6745684885525df3e6b50102.
Verdict: NO_GAP_FOUND in WCR1--6 at the stated original-profile
realization scope. The favorable slow-encounter probability is not proved.

I read the complete candidate and reconstructed its new variable-radius
construction, the weighted stopping identity, and its conditional
opportunity estimate. The underlying finite-channel MRP passage is the
one checked in root_audit_matched_color_reset.md; no claim of uniqueness
or of coupling arbitrary preselected Borel-history laws is added here.

## Exact marginal construction

For B=4 max(a,|W|), J_W is bounded by
J_dom^a=(lambda/2)max(4a,|w|)^(-d-sigma). Its stated integral follows by
separately integrating |w|<4a and |w|>=4a. Also J_dom^a is at most half
the original stable lower row. Subtracting J_dom^a, restoring
J_dom^a-J_W separately, and adding the common J_W coupling restores
each complete original marginal row exactly. All proposals added in this
step have finite rate for each fixed a>0. The remaining baseline is still
a nondegenerate additive Levy row.

Since |W|<=B/4, the two postvelocity balls have overlap at least the
radius-3B/4 midpoint ball. This proves the displayed structural matching
rate. Continuity of B away from zero and L1 continuity of translated
balls give the claimed continuity on compact source sets. The fixed
integrable dominating measure pays mark tails in the finite-channel
limit. No a-to-zero passage is required or claimed. After relaxation,
the common profile and admissible predictable barycenter rows survive;
the note explicitly retains this distinction from an already fixed law.

## Sharp phase geometry and actual exit

Before the color stop, the full eighth-power modulus forces
|W|^8+|D|^(8/q)>r_delta^8. In the tube |D|<=(theta r_delta)^q,
this yields |W|>(1-theta^8)^(1/8)r_delta, so the chosen positive floor
is inactive there. A matched receiver has exactly equal velocities;
its profile gap is at most (1-2delta)theta^alpha<1-2delta.
Its actual wrong-color sum is therefore strictly greater than 2delta.
It causes the genuine color stop, including simultaneous other exits.

The distinguished count with the predictable before-stop flag is at
most one. The stopped wrong-color expectation pays its probability by
epsilon/(2delta). Compensating this count gives WCR10 without any extra
spatial-width factor. All original unmatched and residual jumps remain
in the two marginal laws. The elementary logarithmic estimate
-4K<=alpha^(-1)log(1-2K alpha)<=-2K verifies the stated scale bounds
when K alpha<=1/8 and A_alpha is in the specified range.

## Conditional slow-encounter opportunity

At an honest stopping time S satisfying WCR11, the original marginal
even-row maximal estimates apply conditionally in the joint filtration.
A union bound controls the relative-velocity deviation by
C Lambda h r_delta^(-sigma), although the DIFFERENCE row itself need
not be even. Prior to that deviation, the deterministic identity D'=W
and the chosen c_L keep D inside half the matching tube for the whole
h=c_L r_delta^sigma interval.

The match rate is then at least k_L r_delta^(-sigma) until the actual
color or geometric stop. The exit-causing event is included by the
predictable survival flag even if it simultaneously changes W by the
geometric threshold. The conditional expected stopped length is at least
h times one minus the geometric-stop probability minus the color-stop
probability. Thus
p>=k_L c_L(3/4-p), exactly as claimed. This is an intensity argument
inside the surviving population, not subtraction of an unconditional
noise probability from a smaller rare-event success probability.

Multiplying the resulting conditional lower bound by any F_S-measurable
slow-encounter event and using the original color-exit bound proves
WCR14. It does not prove that such an event has positive uniform mass.
The inherited first-passage estimates operate at the current starting
radius and, when used, require an even relative row. The source correctly
does not apply them across the new common channel or assert that a
macroscopic crossing has velocity of size r_delta.

This audit confirms the weighted hazard and the conditional implication.
The outstanding gate is the frequency of slow near encounters from the
actual opposite anchors at exponentially small kinetic scale.
