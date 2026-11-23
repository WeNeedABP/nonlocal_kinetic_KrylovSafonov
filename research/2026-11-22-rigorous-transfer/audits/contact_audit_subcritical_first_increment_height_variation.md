# Audit of the subcritical non-even auxiliary and full height-variation theorem

Date: 22 November 2026. Auditor: `/root/contact_envelope`.
Identifier: **SBV35-contact-audit**.
Verdict: **NO_GAP_FOUND for the declared 0<sigma<1 scope**.

Reviewed in full `../notes/challenge_subcritical_noneven_auxiliaries_pay_full_height_variation.md`,
exact blob **d84ab060fdaeb9c5f73197133430e0e19fbf6ac3**. The auditor
contributed the maximal-height observation and independently checked the
one-sided-power extension in discussion, as disclosed by the source.
The audit reconstructs the full written construction and scopes; it is
not a fresh-context proof of those antecedent ideas.

## 1. The original row and the new auxiliary convention

The original PDE row remains exactly the source-even row of the target.
For a fixed classical height at sigma<1, its single-increment integral
is absolutely convergent: the local bound is C_stage|w| and the tail
growth exponent is below sigma. Thus `YF+lambda P1-Lambda N1<=C`
follows directly, without changing the original equation.

The auxiliary operator S1 is genuinely uncompensated. Its constant
finite actions consist of a symmetric full stable floor and finitely
many possibly asymmetric excess channels. In the alternate convention
with a small-mark gradient subtraction, their drift is nonzero and is
exactly the finite integral stated in Section 1. The proof consistently
uses the uncompensated finite-variation path and does not call that
other-convention drift zero.

The finite first-increment extremal library has the correct one-sided
error: eta0 is used on positive increments and M on negative increments.
Omitting negative small-mark choices costs `C_stage epsilon^(1-sigma)`;
omitting negative outer choices costs at most the live source height
times the outer stable mass. All actual actions retain their entire
floor, including both omitted regions. The remaining finite partition
uses the declared full receiving continuity. The action count and
derivatives affect the finite-stage choice, not the resource constants.

## 2. Rank algebra and the process estimates

For the symmetric constant reference, absolute convergence gives
`L_c F=c(P1-N1)`. Substitution then reconstructs both S4 and the PRR
identity `K+eta1 P1+R<=C` with no missing factor of one half. The
original even-pair definitions have been replaced throughout, rather
than mixed with first-increment quantities.

S7 follows by separating marks larger than a fixed multiple of r and
the sum of absolute sizes of smaller marks. Their expectations are
respectively bounded by `C E tau r^(-sigma)` and
`C E tau r^(1-sigma)`. The stopping and actual terminal mark can be
included in the predictable compensated count. No cancellation of
asymmetric small jumps is needed. Integrating the tail bound gives the
usual maximal moments of every order strictly below sigma.

The same conditional estimate after any finite mode start supplies the
long-mode probability in RNA's hysteresis construction. The finite
continuous action values have fixed-stage threshold gaps, so a
nonterminal switch requires a positive displacement. This gives the
same nonaccumulation proof. The original height drift and the algebraic
ranking arguments then pay P1, N1 and |YF| exactly as written in S8--S10.
For PRR the physical process remains the even constant reference, while
the residual finite actions use S7. Its independent physical clock and
fixed-stage integrated-defect proof are unaffected.

## 3. Total path variation and the maximum original height

At sigma<1, on every finite operational interval the actual small-jump
sum of absolute sizes is finite almost surely; there are finitely many
large jumps. The constructed velocity has no additional continuous
finite-variation component in convention S1. Calendar and position
have the stated absolutely continuous parts. The classical chain rule
for finite-variation paths therefore gives S11, with the exact finite
increment of F at every jump. A segment traversed by a jump need not
stay in the source box: its receiving increment is used directly, not
a Taylor integral through illegal source points.

Compensation of the nonnegative jump-variation sum gives S12. The full
actual row is bounded above, so S10 bounds it by a structural constant.
The actual first exit jump is included on both sides. No second moment
of velocity or of the complete unbounded receiving height is required.

Since F is nonnegative along the entire stopped path,

    sup F <= F_initial+Var F.

This proves the claimed STRONG first moment of the maximum, not merely
a maximal probability estimate. Any selected time taking values on that
same stopped path is bounded by this maximum, including a selection
using another path under a coupling with the original marginal. This
does not supply an arbitrary receiving-velocity value at the selected
base, exactly as the source states.

The exponential map on [0,infinity) has global Lipschitz constant a.
It therefore gives S14 pathwise and the full first-increment source
estimate S15 pointwise before integration. Squared bounded-feature
increments are no larger than their absolute increments. All these
statements retain the original complete feature and actual receivers.

## 4. Restricted-order natural-clock extensions

For a one-sided p-power at a positive source, scale to source 1. The
negative single-increment integral is uniformly bounded as p increases
to sigma<1: small marks have first-order size and integrate against
`r^(-sigma)dr`, while the negative far tail is bounded. The positive
far tail has a lower coefficient proportional to `1/(sigma-p)`.
The lower and upper row bounds therefore make the full action
nonnegative for p sufficiently close to sigma, even without symmetry.
At a negative source every increment is nonnegative. The source-zero
singularity is locally integrable in the distributional formulation
because p+1>sigma; positive smoothing is legitimate after freezing the
same row. This reconstructs the asserted capped-well/barrier extension.

FGC and GRC retain their EVEN constant physical reference. Only their
auxiliary Dynkin lower-generator premise changes, and the preceding
argument supplies exactly that premise. The CTS annular proof likewise
uses the full lower proposal channel and the upper maximal estimate;
its long tube is now paid by truncated total jump variation of size
`C kappa R`, rather than a centered martingale variance. Its relative
rare-event and first-failure chronology remains unchanged.

No such uniform argument is imported at sigma>=1. The small
first-increment integral then generally diverges and the asymmetric
truncation drift can grow with the cutoffs. The candidate states that
restriction explicitly.

## 5. Final scope

The theorem adds a first moment of full original pathwise height
variation and maximum height, and O(alpha) total variation of the
original native exponential feature, on an honest restricted-order
auxiliary law. The original target assumptions are unchanged. The
non-even rows belong only to the explicitly constructed comparison
experiment and are interpreted in their declared convention.

The remaining crossing/communication limitation is essential: own
height at a selected time is now paid, but a different receiving
velocity at the same base and the trace of its whole receiving source
are not. No target resolution follows from this audit.
