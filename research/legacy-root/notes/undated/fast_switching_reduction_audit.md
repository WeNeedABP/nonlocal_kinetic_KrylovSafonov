# Whole-candidate audit of the fixed-cutoff switching limits

**CANDIDATE_VERSION:** `fast_switching_reduction.md`, Git blob
`46454933dd514e354a975a64a9cd3298f19a237a`, FSR1–FSR4.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Written independent-agent
reconstruction by `proof_route/ordered_sign_check` on 2026-10-24. The
candidate's coupling and Dyson-series arguments were proposed and written
by `proof_route`, following root's broader request to investigate removal
of the switching packing condition. The reviewer received shared research
context and the author's candidate; this was not a blind fresh-context
review. The reviewer first checked the frozen version
`4f34fe9ff5710fad348e8758dab3c5565456068d`, then reconstructed the complete
FSR1–FSR4 argument. Two presentation/scope clarifications suggested by the
reviewer were incorporated by the author: the essential-infinity-norm
argument in FSR1, and the explicitly unstopped premise in FSR4. The final
frozen version above includes both. The reviewer did not edit the proof.
No formal verification or external-expert certification is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** All four sections, for every dimension,
every `0<sigma<2`, globally Borel increment-even coefficients between the
fixed ellipticity constants, each fixed positive physical cutoff, and
every fixed deterministic starting point and time in the stated time
interval. The review includes the full joint occupation bound, FSR2's
path-law total-variation convergence, FSR3's terminal and joint-occupation
total-variation convergence, and the conditional implication in FSR4.
It does not establish any rate uniform as the cutoff tends to zero, any
coefficient-uniform rate for the shear approximation, path-law convergence
for temporal multiplexing, or the postulated packing-free occupation
modulus. It does not resolve the unrestricted Hölder target.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No unresolved material issue in the final frozen version.
The two earlier clarifications are resolved as follows. First prove FSR1
with a pointwise bound, then deduce null-set avoidance and replace by an
essential representative. In FSR4 the premise is expressly the global
unstopped SFH3-type bound; arbitrary path-dependent killing is not passed
through FSR3's weaker convergence. Once the limiting unstopped bound is
known, the limiting process's own killed occupation is dominated by it.

## FSR1: the actual fixed-cutoff law and its occupation bound

The coefficient splits into the full additive lambda-stable part and a
nonnegative finite-rate residual. The proposal rate is exactly
`M_delta=(Lambda-lambda) integral_(|w|>=delta) nu(dw)`. Acceptance is
state-dependent, but the proposal clock and marks are independent of the
stable driver. The recursive construction is therefore meaningful for
arbitrary Borel coefficients, with finitely many proposed residual jumps
on every bounded interval. Evenness gives the stated zero-drift convention
under symmetric compensation. If lambda=Lambda, the residual is absent
and all assertions reduce to the additive case.

For an observation time at least h after the start, discard the event
that any residual proposal occurs in the preceding h units. Its probability
is at most `M_delta h`. Conditional on the earlier state and the absence
of proposals, the terminal state is a kinetic translation of the additive
stable endpoint over an interval of length h. The exponent

\[
 c_{d,\sigma}\lambda\int_0^h|\eta+r\xi|^\sigma\,dr
\]

gives a density bounded by `C h^(-Q)`, with
`Q=d(1+2/sigma)`. To reconstruct the bound, scale velocity frequencies by
`h^(-1/sigma)` and position frequencies by `h^(-1-1/sigma)`. On the unit
sphere in the resulting frequency pair, the integral of the nonnegative
continuous function `|eta+r xi|^sigma` is positive: an affine function
cannot vanish throughout an interval unless both coefficients are zero.
Compactness gives a uniform positive lower bound. Its homogeneous
extension makes the characteristic function integrable, and Fourier
inversion yields the claimed density bound and scaling exponent.

Integrating the discarded probability and the no-proposal density bound,
and removing the first h units of time, gives FSR1.1. This argument
discards proposed jumps, not merely accepted jumps, so it does not
incorrectly assert independence of state-dependent acceptance. The
length restriction `T-s<=1` accounts for the displayed coefficient.

For a null-set indicator the pointwise supremum is one and the L1 term
vanishes; sending h to zero proves zero occupation. This justifies the
subsequent essential-norm formulation. For a set of measure u with
`u<=1+M_delta`, choose
`h=(u/(1+M_delta))^(1/(Q+1))`. Both terms then have order
`(1+M_delta)^(Q/(Q+1)) u^(1/(Q+1))`. The bound one handles larger sets.
Thus FSR1.2 is valid uniformly over all coefficients at a fixed delta,
but its deteriorating dependence on `M_delta` remains explicit.

## FSR2: measurable shears and path-law total variation

The proposed coefficient is a closed-focus coefficient on each time
piece: substitute `z=h_N(t)w` in
`b_(j,N)(t,y,z)=a(t,y,z/h_N(t))`. Evenness is preserved, and interval
endpoints have no effect on compensators or occupation. Applying the
same physical cutoff to both coefficients leaves the common additive
driver unchanged.

Couple the two processes with that driver and the same residual
proposals and acceptance marks. Before the first different acceptance
their complete states agree. For a proposed increment w at a matched
state, the acceptance intervals have lengths `a(t,x+h_N v,w)-lambda`
and `a(t,x,w)-lambda`. Their symmetric difference has length exactly
the absolute coefficient difference. Multiplication by the proposal
intensity cancels the acceptance-mark normalization. The stopped mismatch
compensator therefore gives FSR2.3. Dropping the no-prior-mismatch
indicator leaves an upper bound evaluated along the one fixed reference
a-process, not a changing law.

Here is the local measurable-shear argument explicitly. Fix bounded x
and v sets and an increment annulus `delta<=|w|<=L`. Approximate the
bounded Borel function a in L1 on a slightly enlarged compact set of
`(t,x,w)` by a continuous bounded function c. For each fixed `(t,v,w)`,
the map `x -> x+h_N(t)v` has Jacobian one. Consequently the transformed
approximation error, after integration over the bounded v set, is at
most its volume times the L1 approximation error on the enlarged set.
The untransformed error satisfies the same bound. For the continuous
approximant, the difference tends uniformly to zero because
`|h_N(t)v|<=C/N`. Taking the approximation error to zero proves local
Lebesgue L1 convergence for the original Borel function. The stable
weight on the fixed annulus causes no difficulty.

FSR1 supplies a fixed integrable occupation density for the reference
process. Uniformly bounded convergence in Lebesgue measure on a compact
set implies convergence against that density: truncate the density at
a finite height, use local L1 convergence on the bounded part, and make
the density tail small by integrability. Spatial and velocity tails
are small because this fixed occupation measure has finite mass. The
increment tail is bounded by
`(Lambda-lambda)(T-s) integral_(|w|>L) nu(dw)`. Hence the entire
mismatch bound tends to zero. On no mismatch the full paths coincide,
which proves path-law total-variation convergence by the coupling
inequality. No regularity of a or initial density was used.

## FSR3: bounded-perturbation averaging in terminal L1

For each label, the residual jump operator is

\[
 B_l(t)\varphi(x,v)=\int_{|w|\ge\delta}
  [\varphi(x,v+w)-\varphi(x,v)]
  [b_l(t,x+a_lv,w)-\lambda]\,\nu(dw).
\]

Its operator norm on bounded Borel functions and its adjoint norm on
finite signed measures are bounded by `2M_delta`. Its kernels are jointly
Borel. A norm-convergent chronological perturbation expansion can be
derived directly from finite proposal recursion, without assuming strong
continuity of the additive semigroup on all bounded Borel functions.
Indeed a residual proposal has transition operator `I+B_l/M_delta`.
Expanding the finite-proposal formula in these factors, and summing over
the positions of identity factors using the additive semigroup property,
gives the Dyson expansion. Absolute convergence is bounded by the
exponential series with terms `(2M_delta(t-s))^n/n!`. The zero-rate case
is immediate. This verifies the asserted expansion in the stated Borel
setting.

For a fixed order and label word, decompose each B into its positive
gain kernel minus its bounded multiplication kernel. Each of the finitely
many resulting signed terms is an iterated Borel kernel integral. At
strictly ordered times, the final additive interval has positive length;
convolution with its jointly Borel kinetic stable density produces a
jointly measurable terminal density. The absolute L1 norm of the full
word is at most `(2M_delta)^n`. Joint measurability and separability of
L1 provide strong measurability as an L1-valued function of the time
vector. This function is Bochner integrable over the finite simplex.
No uniform pointwise density bound near its time boundary is necessary:
the L1 bound is uniform, and the boundary has zero measure.

For each label word the scalar multipliers
`product_i chi_(l_i)^N(t_i)` converge weak-* to
`product_i pi_(l_i)`. For a rectangle in the time cube the integral
factors into one-dimensional averaging integrals. Finite linear
combinations of rectangle indicators are dense in scalar L1, and the
multipliers are uniformly bounded by one. This proves the assertion
for every scalar L1 test, including tests supported on the ordered
simplex. The fact that the coordinate indicators use the same fast
clock does not obstruct this product-space argument.

Approximate the terminal L1-valued kernel by a finite Bochner simple
function. For that approximation weak-* convergence applies to each
scalar coefficient; the remainder is controlled by its integrated L1
norm. Thus each fixed Dyson order converges in terminal L1. There are
only finitely many label words at each order. The factorial bound for
the unsplit order is uniform in N and also holds for the averaged
operator, so the series tails can then be removed. This proves terminal
total-variation convergence for every fixed positive elapsed time.

Transition laws are jointly measurable by the actual construction (or
by the same terminal densities). Their total-variation distance is
bounded by one. Integrating in the terminal time and using dominated
convergence therefore gives total-variation convergence of the joint
spacetime occupation measures. Neither this step nor the Dyson argument
asserts total-variation convergence of full path laws under multiplexing.

## FSR3: replacing each ridge piece by a closed phase

On a label-l subinterval starting at r, the new focus `r+a_l` gives phase
coefficient `a_l-(t-r)`. Its difference from the fixed ridge slope is
at most `1/N`; its possible zero occurs at only one time. Dividing the
increment argument by that coefficient gives a Borel even closed-phase
representation away from that irrelevant time, with the same ellipticity.

The first-mismatch coupling now uses a reference law depending on N.
That distinction is correctly handled by FSR1's uniform fixed-delta
estimate, rather than by pretending that the occupation density is fixed.
In the coordinates `y=x+a_l v`, the same local measurable-shear proof
applies to each of the finitely many b_l. On a fixed increment annulus,
integrating the differences in w gives uniformly bounded state functions
whose local L1 norms tend to zero. Apply FSR1 with h fixed first, then
send N to infinity, then h to zero. This makes the compact contribution
to the mismatch probability vanish.

The tail removal is uniform over the N-dependent reference processes.
Split jumps at a radius R. The probability of at least one larger jump
is at most `C(T-s)R^(-sigma)`. The compensated smaller-jump martingale
has second moment at most `C(T-s)R^(2-sigma)`; Doob's inequality gives
the same probability bound at threshold proportional to R. Evenness
cancels the finite annular drift. Integrating the resulting maximal
velocity tail yields a uniform positive p-moment for
`p<min(1,sigma)`. The integrated position is bounded by the time length
times the velocity supremum, plus the deterministic starting position.
This justifies uniform spatial/velocity tail removal. The increment
tail is integrable above the fixed cutoff. The shear-corrected and
multiplexed path laws therefore approach each other in total variation.
Together with Step 1, this proves precisely the terminal and occupation
limits stated in FSR3.

## FSR4 and exact uniformity limits

The final frozen premise explicitly assumes an unstopped projected
occupation modulus of the SFH3 form, uniform in piece count, lengths,
locations, and cutoff. FSR2 passes it to x-only coefficients using its
stronger path-law convergence. FSR3 passes it to finite convex ridge
mixtures using joint occupation total variation and the contraction of
total variation under spatial projection. The resulting global bound
then dominates the limiting process's own stopped occupation. This does
not require, or establish, convergence of arbitrary killed path laws in
FSR3.

All limits are taken with delta fixed. The constants in FSR1 and the
Dyson expansion can diverge as delta tends to zero. The local shear
approximation has no uniform rate over all rough coefficients, and its
finite-mixture argument permits constants depending on the fixed slopes
and count during approximation. Only a postulated modulus already
uniform in those features would pass unchanged in FSR4. The actual
packing-dependent SFH estimate does not have that property for equal
pieces. The note therefore establishes a closure implication, not a
packing-free occupation or full Hölder theorem.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** Terminal total-variation averaging
of the Dyson series for merely Borel time/state coefficients. The final
positive additive interval gives jointly measurable L1 densities, the
ordered-simplex multipliers converge weak-*, and Bochner approximation
converts that convergence to terminal L1 before summing the factorially
controlled tail. Full path-law averaging is not used.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The needed finite-proposal construction,
stable Fourier bound, coupling inequality, measurable-shear approximation,
bounded-perturbation expansion, and tail estimates were reconstructed
directly. No uninspected external regularity theorem or full-class
cutoff-uniform estimate is a dependency. The unchanged research procedure
was read in full; its hash is
`64805277286a091ae28f0cbea6b485e5fb8ce8d3`. The exact target remains
unresolved, as stated in the repository checkpoint.
