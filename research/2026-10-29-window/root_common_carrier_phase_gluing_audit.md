# Independent audit of common endpoint carriers and the glued phase tag

Date: 2026-10-29. Reviewer: `/root`.

**CANDIDATE_VERSIONS**

- FGC, `trace_fixed_gap_common_endpoint_carriers.md`,
  `7b035ac8d2e782fd063bed02d6cd797f69751171`.
- PTD, `trace_phase_tag_dense_spatial_foci.md`,
  `704b0db4d7aa88587ca787530eeca2bac9567e0b`.

**VERDICT: NO_GAP_FOUND**, within their exact actual-law and imported
proper-class scope. Both complete candidates were read. The microscopic
model, full-kernel comparison, probabilistic carriers and coefficient
gluing were independently reconstructed below. This strengthens the
endpoint/phase countertests, not the requested classical counterexample.

## 1. A bounded backward test sees the full shell hierarchy

FPD's genuine one-cycle torus quotient and Doeblin minorization were
already reconstructed in `root_floquet_endpoint_and_row_class_audit.md`,
`79319114003d3f09a26744179fc19324324907f2`. FGC only needs a fixed
finite number L of those cycles.

For the one-band model the residual perturbation is finite activity.
Its coefficient and every fixed phase derivative are uniformly bounded.
The additive reference semigroup differentiates through the ballistic
initial-state translation, with bounds polynomial in this fixed horizon.
The bounded-perturbation Duhamel expansion consequently gives the stated
uniform C2 bounds for the terminal-cosine backward test. This does not
require uniform-norm strong continuity for unbounded transport.
The test is continuous at deterministic clock resets; its backward
equation is used separately between them.

In the j-th intrinsic coordinates, all coarser perturbations have
|z|>=Q and all finer ones |z|<=2/Q. Since the physical shells are
disjoint, their combined magnitude is at most epsilon at each mark.
Thus the large-mark test error is bounded by C epsilon Q^-sigma,
and centered second differences bound the small-mark error by
C epsilon C_L Q^(-(2-sigma)). There is no divergent count of shells.
The transport terms cancel exactly. Conditional Dynkin on the actual
infinite law, first stopped in phase and then unstopped, gives the
claimed uniform conditional digit bias. Its error is integrated over
the fixed microscopic time L, with Q selected after L.

## 2. Common carriers follow from one filtration, not independence

For one focus, choose the deterministic shell subsequence so that
n_(j_l) h_(l+1) is summable to every small positive power. The value of
the l-th terminal spatial cosine differs summably in expectation from
its value at time t_*-h_(l+1), by X'=V and the actual stable maximal
moment bound. Tonelli also pays the sum of conditional expected errors.

Those earlier observations are measurable in the next filtration
F_(t_*-h_(l+1)). Their centered bounded martingale differences therefore
have Cesaro averages tending to zero, using convergence of the
square-summable divided martingale series and Kronecker's lemma.
The uniform negative conditional mean yields the negative limiting
upper bound along every actual path outside a null event.

In contrast, the distinct integer spatial cosines have dyadic averages
tending to zero at Lebesgue-almost every real x, by orthogonality and
Borel--Cantelli. The resulting Borel carrier is fixed before any
starting point is chosen. Deleting a finite prefix covers every earlier
start time, and mixture over deterministic starting points covers
arbitrary initial probabilities. No simultaneous probability-one
event over an uncountable collection of laws is required by the
universal transition assertion.

This proves common null carriers at all assigned times. Their being
common is important: they do not distinguish two initial populations.

## 3. The three-word phase bias uses the preinteraction symbol correctly

For the terminal microscopic phase at t=N+r, the frequency is
(1,1-r). Read the selected chronological signs (-,+,+) backward.
Immediately before the last shift the velocity frequency is
N+1-s3. After subtracting that positive coefficient frequency,
the spatial frequency is zero and the velocity frequency is 1.
Immediately before the second shift the shell symbol is therefore
ell(1). After it the spatial frequency is -1; transporting backward
to s1 gives velocity frequency s1-N+1. Subtracting the negative
first shift makes both initial frequencies zero.

The three prescribed time intervals keep these preinteraction
arguments in the asserted compact sets separated from zero.
Their product has a positive uniform lower bound, the integration
volume is 1/128, and all intervening frequencies are bounded by 2
over an interval of length less than 3. The damping estimate follows.

Every surviving word has odd length because its integer spatial shifts
must cancel the terminal frequency one. The initial spatial Haar law
annihilates all other words, and the initial Gaussian characteristic
is nonnegative. Thus all surviving contributions have the same
negative sign. Absolute convergence holds for this finite annular
perturbation, so retaining the displayed three-word box is legitimate.

The observable g_r is periodic in the INITIAL two-torus: a representative
shift changes the final phase by 2pi(k+l). This suffices for passing
the uniform bias to the cycle invariant law. From a general cycle
phase, a first partial cycle, L-1 full cycles and a last partial cycle
give the stated uniform Doeblin error. The C2 and full-shell payments
from the first section are uniform in r, including the right-hand
clock convention at a reset.

## 4. A phase carrier at every deterministic age

PTD adds a second summability constraint
M_(j_l) h_(l+1)^(1/sigma). For the actual increment-even process,
large-jump intensity and truncated small-jump quadratic variation give
the conditional maximal tail
min(1,C h R^-sigma), hence a beta moment C h^(beta/sigma) for
0<beta<min(1,sigma). This pays the velocity part of moving a phase
observation to the preceding filtration. The spatial part is paid
as in FGC.

The same bounded martingale-difference argument produces opposite
phase-average signs for the two raw laws. A single chosen subsequence
works for every deterministic age: for each age only its finite
initial prefix is omitted. The formula is Borel in (t,x,v), since
all clock functions are Borel. For each fixed (t,v), orthogonality
in x gives a null section, and Fubini gives a phase null set.

The assertions are probability one at each deterministic t, and
therefore also almost everywhere for physical time times law.
They do not assert one pathwise statement at every uncountable time.

## 5. Gluing gives one common Borel kernel without a uniqueness claim

The two raw occupation measures are supported on disjoint phase
carriers. Define the common coefficient to use the positive raw sign
on its carrier and the negative sign elsewhere. Under each actual
raw law, the generator integrand of every compact smooth test changes
on a set of dt times law measure zero. Stable bounds make that
integrand integrable. Each raw law therefore remains an actual
martingale solution for the same glued coefficient, including when
they begin at the same deterministic phase point.

Raw CFU uniqueness is not transferred to this new coefficient.
Indeed the construction supplies distinct solutions for it. At each
assigned focus, the analogous opposite spatial cosine carriers
distinguish the branches. No time-occupation spatial classifier follows
from a dense countable set of focal times.

The row-window bound survives gluing, since only the sign of each
same disjoint radial perturbation is selected. Choosing the budget
before RSH's required window and then choosing the gap retains ERH's
proper classical Holder implication with its explicitly imported
analytic premises. This is consistent: arbitrary martingale solutions
and a common original-classical sharp-field family have not been
identified.

## 6. Exact remaining distinction

The construction now pays full phase memory under one coefficient
and opposite spatial memory at dense prescribed times. It does not pay
position-only memory for almost every physical time, nor an O(alpha)
full jump-energy family of common classical fields with two anchors.
Any passage from these singular laws to a refutation of the exact
target must still establish those missing properties.
