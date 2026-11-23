# Independent audit of SCR35 v2: compatible rows and actual Hilbert feedback

20 November 2026. Reviewer: `/root`.

Exact candidate: `notes/envelope_smooth_compatible_rows_and_hilbert_feedback_law.md`,
Git blob `0c6c2769d3110a56bbf0b83ef4a869b6320e3755`.
The reviewer read the complete note, including the full-tail extension S8,
and checked its dependencies on DMT35 v2 and the relative-cost construction.

**Verdict: NO_GAP_FOUND in the stated continuous classical cutoff theorem,
its actual weak feedback construction, and its explicitly limited full-tail
extension.** The row is changed to a smooth approximately compatible row.
This is not a realization theorem for an arbitrary prescribed Borel row,
not uniform native regularity, and not the target Holder theorem.
This is a written mathematical audit, not formal verification.

## 1. The row selection preserves the right inequalities

Each paired generator increment is continuous as a map from the source
point into L1(nu). Near zero the continuous second velocity derivatives
supply a common quadratic majorant. Away from zero, bounded continuous
receiving values and the integrable stable tail supply dominated
convergence. Squared label increments have the same property using
first derivatives. This is precisely why a continuous classical cutoff
stage is substantive; an arbitrary Borel exterior would not suffice.

The finite family of source inequalities is affine in the source row.
Freezing one admissible row at each cover point and multiplying by a
smooth partition of unity therefore preserves evenness and the exact
ellipticity interval. Each inequality incurs at most delta. The absolute
label-source inequality is two affine inequalities, so it too is preserved.
There is no evaluation of the old row at a weakly moved atom in this proof.
Smoothness is in source coordinates with values in L-infinity of marks;
no regularity in the mark variable is needed.

The continuous birth certificate B_* is legitimate only when an identified
nonnegative receiving integrand J gives B_k between lambda integral J and
Lambda integral J. In that case replacing B_k by B_* weakens the favorable
height source and increases the label coefficient by at most Lambda/lambda.
The note explicitly assumes the L1 continuity needed for B_*. It does not
smooth a general measurable reserve by assertion.

## 2. The full feature family gives one genuine optimizer

For the quadratic problem, coercivity gives uniform second moments on
bounded state compacts. Strict convexity gives unique phase and feature
means among all minimizing probabilities. A separating family then gives
uniqueness of the probability itself. This is stronger than uniqueness of
a finite vector of moments and removes the control-index ambiguity in a
shared nonlinear jump generator.

For convergent states in the strong Hilbert topology, coercivity gives
subsequential weak convergence, first-moment uniform integrability passes
the phase mean, and uniform coordinate tails pass the entire feature mean.
The fixed limiting optimizer is an upper comparison for the value, while
lower semicontinuity gives the reverse bound. Bounded continuous F passes
under weak convergence. Subtracting the convergent penalties and F integral
then gives convergence of the positive quadratic q integral, hence W2
convergence. This checks the asserted optimizer continuity without requiring
an unproved quantitative inverse of the moment map.

The same argument with the relative sub-sigma coercive cost in S18 gives
weak continuity. It does not give a first moment when p<1, nor a lower
center Hessian bound. The candidate explicitly distinguishes these facts.
The product Moreau C1,1 statement S8 is used only for the quadratic
phase-mean construction.

## 3. The Hilbert compactness step is not merely a norm bound

After compatible row selection the drift and jump coefficient are
continuous in the state. Paired small marks give a bounded drift, and
bounded smooth features give a full jump bound C min(|w|,1).
The coordinate derivative tails give the same estimates with constants
tending to zero in the projected complement. Weak convergence of the
unique optimizer suffices because the feature generators are bounded
continuous at the declared global cutoff stage.

The Euler construction retains one common marked Poisson measure for the
center and target. Its Hilbert norm bound alone would not imply compact
containment. The separate estimates S14 on a sequence of projection tails
do: choose summable exceptional probabilities and vanishing tail bounds,
then intersect them with a norm ball. The resulting set is compact in the
Hilbert space. The stopped increment bounds give Aldous tightness.

On any fixed mark annulus, joint convergence retains the actual marked
events and the continuous coefficient at those events. The compensated
counting and exponential martingale identities retain the deterministic
Poisson intensity in the joint limiting filtration. Small omitted marks
have total quadratic variation bounded by C rho^(2-sigma), so no additional
continuous martingale can survive. These statements identify one actual
d_mu(w) at each shared event, rather than an average of nonlinear jump
generators. Only weak existence is asserted; uniqueness is not used.

## 4. The full stable center extension uses the correct compensation

For S18 and the full operator, the target has bounded large increments;
therefore both their first and second integrals against the large-mark
measure are finite. Compensating ALL target increments is valid. The
center instead compensates only small velocity marks. At sigma<=1 a
large absolute first velocity moment would diverge, and no such moment
is introduced.

The full center is tight because its marginal law is fixed. A small-jump
L2 martingale plus a finite-rate large-jump sum gives finite path supremum
p moments for p<sigma. The spatial time integral is tight as well. The
target still satisfies its Hilbert L2 and coordinate-tail bounds.

For bounded smooth cylindrical joint tests the large-mark remainder is
phi(z+w,H+d)-phi(z,H)-grad_H phi dot d. It is bounded uniformly in w;
its integral past L is O(L^(-sigma)). This justifies full-tail generator
identification without a center second moment or a forbidden large-center
linear subtraction. The bounded feature drift has the same large-tail
control. The small-mark joint remainder has the usual quadratic bound.

## 5. Actual time calculus and the source scope

For quadratic DMT, uniqueness and W2 continuity pass the two fixed-
competitor time difference quotients at every legal state. Quadratic q
derivatives pass by W2 and the field derivatives are bounded continuous
with their stated Hilbert tails. Thus the material derivative is an actual
continuous derivative on the stopped law, not a Lebesgue representative
assigned to a possibly singular occupation.

Finite-coordinate projection followed by finite-dimensional smoothing of
the C1,1 value preserves a uniform quadratic remainder bound. Gradients
and the actual time derivative converge on stopped compact state sets;
the small-mark majorant is integrable. Hence the stopped jump chain rule
requires no Hessian trace on the controlled law. The DMT source algebra
then cancels the feature-source multipliers before inserting the compatible
certificate. The delta source errors consequently have no kappa factor.

The relative-cost S18 value has only joint upper semiconcavity. S8 does
NOT claim the same exact C1,1 chain rule there, and correctly leaves an
upper-chain or discrete-source passage to RTM. This audit does not transfer
the quadratic chain theorem across that difference in regularity.

## 6. Native use remains an ordered limiting problem

All active sources must lie inside the legal classical source set; the
finite-kappa contact radius must be chosen before that set. A true exit
retains the post-jump terminal value and stops subsequent source use.
Neither weak optimizer continuity nor the feedback existence proof makes
that radius uniform in kappa.

The original Borel exterior can be restored only through the stated
uniform receiving-tail bound. The compatible row retains the ellipticity
interval, so a bound uniform over all such rows applies to it too. Without
that bound the result remains a continuous-cutoff theorem. Phase derivative
bounds of the selected row may deteriorate with the stage and delta; they
cannot be fed into a smooth-coefficient heat-kernel theorem and called
uniform. The complete native current, common spatial occupation and
quantitative Holder conclusion remain separate obligations.
