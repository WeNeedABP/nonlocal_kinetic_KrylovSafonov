# Whole review of finite affine-interface phase regularity

Reviewed by the theorem-interface worker on 2026-10-24, during the
authorized execution window. **NO_GAP_FOUND** in the complete proper-subclass
theorem HPP1–HPP6 at the frozen source
`finite_hyperplane_phase_holder.md`, Git blob
`35cd212ea8d260aaaf67d6c6394fd0309fbb83ac`.

This verdict covers every section of that file, including its actual
process construction, asymptotic occupation estimate, essential-source
comparison, fixed-cylinder limiting argument, and all-dimensional Holder
conclusion. It is not a verdict on the unrestricted target. The source
assumes finitely many affine spacetime interfaces and one affine phase on
each arrangement cell; its constants may depend on the number N of
interfaces. Its explicit classical domain is also retained exactly.

## Provenance and dependencies

Root proposed the hysteresis/layer mechanism and the author wrote the
candidate. Before reading the frozen file, this reviewer received the
author's outline of that mechanism and the order of limits. The reviewer
then read the complete frozen source and reconstructed its load-bearing
steps independently. This is separate whole-proof checking, not an
independent discovery or formal verification. Root also reported a separate
complete reconstruction. No source edit was requested during this review.

The reviewer previously completed whole written reviews of APOD1–4 in
`affine_phase_occupation_all_dimensions.md`
(`e7a88741b6391056a79111948bcbe9cafe9cc1c4`) and of the combined AHP/APH
Holder interfaces. The corresponding reports are
`affine_phase_occupation_all_dimensions_audit.md`
(`abfe405c531b11cc48cf560e50499221f6bd9f06`) and
`affine_phase_holder_all_dimensions_audit.md`
(`ea4a694f7d12357c6c413d7d801eb1f99295f273`). Those source results, rather
than their introductory candidate-status wording, are the inputs here.

For this review the complete TAB source was read again, including its
actual-process scope, projected scalar generator inequality, remaining
clock, localization, and moving-tube integration. The relevant frozen
source is `terminal_affine_barrier.md`,
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`.
The CB3–CB6 growth/covering interface was also reread, together with the
complete all-dimensional APH1–3 source. CB's purely geometric primary
covering input had been verified in the existing whole CB audit; this
review does not purport to be a new live-source inspection of that paper.

## 1. Exact subclass and affine layers

The arrangement has at most N nonzero normalized spacetime covectors and
at most 2^N open cells. Each cell has its own globally Borel, elliptic,
increment-even profile in one normalized affine phase. The theorem does
not require that this phase equal a boundary normal, or that the solution
or source depend on that phase. Profiles and boundary directions can have
arbitrary contrast, radial dependence, angles and offsets.

HPP2 is valid for the augmented actual laws, without a projected Markov
closure. When the spatial part of a normalized boundary normal has size
at least 1/[4(R+1)], TAB applied at each deterministic terminal time gives
the spatial-slab bound with a deterministic moving center. The power
`rho^(sigma alpha) t^(-alpha(1+sigma))` is integrable after decreasing
alpha so that `alpha(1+sigma)<1`. The spatial normalization costs only a
constant depending on R. When the spatial part is smaller, the derivative
of the boundary phase along the continuous spatial path is `c+e dot V`;
it has constant sign and absolute value at least 1/2 up to the comparison
stop. Thus the path spends at most 4 rho units of time in that layer.
This covers nearly temporal as well as purely temporal boundaries, with
no small-angle loss. Summing over N planes proves the stated layer bound.

TAB's proof uses a bounded test and the actual generator inequality, so
adapted mode dependence is allowed. A killed survival probability is
handled by dropping the nonnegative exit value. Conditional restart gives
the same estimates, since they are uniform in the deterministic starting
time and state. Extension after comparison exit with constant noise is
admissible, if needed for this argument. Hyperplanes themselves therefore
have zero expected occupation.

## 2. Actual hysteresis law and null-set avoidance

Each cell episode is exactly an APOD custom-cutoff law: the cell profile
above delta, its own dyadic coefficient a0,C in [lambda/2,lambda] below
delta. The filler is a full constant lambda-stable law. There is no
unproved limit martingale problem or state-dependent transformation of
independent jump marks in this construction.

At a cell activation all affine distances are at least 2 eta; a completed
cell episode reaches distance eta. A completed filler episode, except
possibly the initial one, starts with a distance eta and ends with all
distances at least 2 eta. Since each affine distance is Lipschitz in time
with constant at most 1+R before exit, each such completed episode has
duration at least eta/(1+R). The deterministic finite episode bound is
therefore correct. Velocity jumps do not spoil it, since position and all
spacetime boundary phases remain continuous.

Finite strong-Markov concatenation at these hitting times gives a Borel
law on the augmented state. Switching changes no physical coordinate and
adds no jump, drift, or continuous covariance. The exact symmetric jump
characteristics retain the fixed pair lambda/2,Lambda. A cell mode cannot
cross an original cell boundary before its eta trigger. During filler
there is a boundary distance below 2 eta, until the exit instant. Hence
off the 2 eta layers the original cell profile is active.

Joint spacetime occupation absolute continuity is used only for each
fixed eta,delta. Conditional on an episode's starting time and state,
APOD (or the additive stable filler) avoids every fixed base-null set;
further killing preserves this property. Integration against the starting
law and the finite episode sum preserve it as well. The switching instants
have zero time measure. No joint density uniform in eta or delta is
claimed, and the unaugmented physical process need not be Markov.

## 3. The asymptotic occupation estimate

For rho>2 eta, the successive global core excursions start with all
boundary distances at least 2 rho and end when one first reaches rho.
Every completed excursion uses at least rho/(1+R) physical time. Thus
their number is at most `1+T(1+R)/rho`, including the last incomplete
excursion. This counts global excursions; multiplication by the number
of arrangement cells is unnecessary.

At a core entrance the active mode is necessarily the correct cell mode.
On the entire outer excursion all distances exceed rho>2 eta, so neither
a filler switch nor a cell change occurs. Its conditional law is exactly
the corresponding APOD law, killed additionally at the outer or comparison
exit. APOD's uniform occupation modulus therefore applies at every such
entrance. All uncovered times lie in the 2 rho layer union. These facts
give exactly HPP4.1.

The qualification in HPP4 is essential and correctly stated: this is a
uniform small-volume estimate for all sufficiently small eta after rho
has been selected. It is not asserted to be a vanishing modulus uniformly
over all fixed positive eta. For the use below one chooses the desired
occupation threshold, then rho, then the receiving-volume threshold, and
only then restricts eta<rho/2. Every choice before eta is structural. This
is sufficient for the normalized growth step; no stronger quantifier is
silently substituted.

## 4. Original-kernel comparison and exact limit order

The AHP/APH essential-norm clipping and nonnegative cutoff construction
give a fixed compact-velocity classical test G with
`TG-L_k G>=0` almost everywhere on comparison bases. There is no extremal
kernel selection, which could destroy the cell phase class. Off the
boundary layers the only coefficient change is below delta, and centered
second differences give the test-dependent error
`C Lambda ||D_vv G|| delta^(2-sigma)`.
On the layers both actual and original coefficients have bounded stable
intensities, so the entire collision difference is bounded by a finite
constant C_G from the same local Hessian and bounded tail. This verifies
HPP5.1. It is immaterial that C_G is not uniform over solutions: eta and
delta are sent to zero for each fixed test.

Episode-wise joint null-set avoidance makes the a.e. comparison valid
along the stopped actual law, including the essential source convention.
The expected layer error is bounded by HPP2; backward time and velocity
reflection preserve the required class. Nonnegative overshoot values can
be dropped. This proves HPP5.2 with its stated sign and error terms.

CB2's support argument depends only on the actual stable compensator and
its symmetry. The finite-large-jump likelihood is legitimate for the
augmented law, while the unchanged small-jump martingale has the same
quadratic bound. No independent additive noise in physical time is being
assumed. Thus support and confinement constants are uniform in eta,delta.

In CB3, the bad-projection estimate is used in one fixed small hitting
window with fixed stopped velocity radius. HPP4 makes its occupation at
most T0/4 by choices independent of the later stack length m. The
jump-landing argument therefore gives the same nearly-full density
threshold mu for all m. Only the support connection from the stack and
the larger ambient comparison error may depend on m. Conditional restart
retains a consistent mode, so HPP4 applies on the hitting window.

For each fixed cylinder, fixed m, fixed test and fixed starting point,
nonnegativity and Dynkin now yield the stack lower bound minus an error
that tends to zero with delta and eta. Taking that limit first establishes
the deterministic stack implication for the original supersolution. The
same argument establishes the deterministic open-box connection
inequality. CB4 then composes these already obtained inequalities a finite
number of times at each radius; CB5 uses deterministic level sets and the
geometric covering theorem. No single approximation parameter is required
to work simultaneously on an infinite collection of cylinders. This is
the needed and valid distinction from applying CB4–CB5 directly to an
uncontrolled boundary-layer source.

## 5. Scaling and the final scope

An invertible kinetic affine coordinate change sends each boundary to a
nonzero affine covector, which can be renormalized. It preserves the number
of planes and sends each cell phase to another nonzero affine phase.
Uniformity in directions and offsets in HPP2 and APOD is therefore enough.
One may construct a fresh normalized hysteresis law in each fixed
cylinder, since its approximation limit has already been taken before the
deterministic covering argument. Exact invariance of a common positive
eta is neither true in general nor required by the proof.

The CB measure-to-point and one-scale oscillation arguments now have
structural constants depending additionally on N. NB2 tail clipping
changes the test and source, not the coefficient's cellwise phase
structure. Its scaling, nonlocal tail sum, interior covering and Euclidean
conversion apply. This gives the stated interior Holder estimate in all
dimensions in HPP1's explicit classical domain.

The estimate is a genuine finite-interface extension of the one-phase
theorem. Nothing here bounds the constants as N tends to infinity,
approximates a general measurable coefficient with a uniform modulus, or
settles the exact unrestricted problem. Those limitations are explicit in
the source and are part of this review's verdict.
