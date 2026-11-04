# Independent audit of actual finite-factor mark redistribution

Date: 2026-11-04. Auditor: `/root/communication2`.
Candidate read in full:
`defect_actual_mark_redistribution_finite_factor.md`, frozen
`14319b113e33e0dbd4cd4b70d0e16f0628aa5dec` (MRA).

Verdict: **NO_GAP_FOUND** in the actual coadapted construction, its
path/observation estimates, and its stated factor-complexity scope.
This is independent reconstruction, not formal verification. The
new process has a genuine finite-factor predictable compensator; its
sharp common-profile fidelity and a useful uniform communication
constant have not thereby been proved.

## 1. The new predictable compensator is the one actually constructed

The annulus has finite intensity. Independent marking at each original
annular jump can therefore be made causally, with no future uniforms
revealed in the filtration. This preserves the original actual law.
Conditional on the actual incoming history and original mark cell,
the new mark has normalized nu law on that SAME SIGNED cell.
Integrating the old mark in the joint compensator gives exactly its
cell average times nu on the new cell.

The signed-cell distinction is essential: sampling on the union of a
cell and its reflection would not give the displayed small displacement.
The original evenness instead identifies the two separate cell rates.
Their conditional means cancel only after pairing the signs. Thus the
new row is even in the original interval, and its total annular first
moment is zero. No assertion of zero mean on an individual signed cell
is used. Independent constant small and large noises complete a genuine
full stable row, with no continuous velocity martingale or hidden drift.

The new annular coefficient depends on the OLD predictable history.
It is not evaluated at a fictitious old state equal to the new state.
That history dependence is allowed for the constructed joint law and
is retained when its compensator is identified.

## 2. The difference martingale and full tail charge are valid

The joint annular compensator is invariant under simultaneous reflection
of old and new marks. Hence the raw sum of the finite annular mark
differences has zero total predictable mean and is a square-integrable
martingale. Each difference has size at most the signed-cell diameter.
Its bracket bound is the sum of squared diameters times cell masses.
The independent new small noise and the original small martingale
contribute at most `C Lambda T r^(2-sigma)` to the difference bracket.

The probability that either full large tail jumps is bounded by its
expected number, `C Lambda T R^(-sigma)`. This uses no tail first
moment. On the complementary event the full velocity difference is
exactly the small-plus-annular martingale, and the position difference
is its transport integral. Doob is applied BEFORE this event is
restricted; no conditional compensator on a selected no-tail event is
assumed. This proves MRA13--14 with their stated T factors.

The process on the bad-tail event is still present. The estimates
charge its probability and do not replace it by a killed population.
Finite annular activity, ordinary Levy noises, and the integrated
cadlag velocity also prove conservativity directly.

## 3. Actual smooth and noisy fidelity survive with the displayed costs

For a bounded Lipschitz terminal F, the value difference on the
no-tail event is at most `L T sup|M|`, whose expectation is bounded by
`C L sqrt(Lambda) T^(3/2)e`. The bad event costs at most its probability.
The same immutable initial bit is carried by both paths, so the
triangle inequality proves MRA15 without a new posterior or new source
fidelity premise.

For the Gaussian observation, condition on the coupled old/new states
and retain their common bit. The translation total variation bound is
`C min(1,|Delta X|/a_x+|Delta V|/a_v)`. Averaging, with the same tail
charge, gives MRA16. This is a bound on the marginal observed laws;
it does not rely on exact equality of two observations using the same
Gaussian realization. Lipschitz continuity of the binary perspective
then transfers the Bayes risk at these fixed positive copy widths.

## 4. The dyadic exponents and Hilbert factor bound check exactly

Writing `a=(d+sigma)/(d+2)` and
`zeta=d(2-sigma)/(d+2)`, the two identities needed are

    2a-sigma=zeta,             d(1-a)=zeta.

At the smallest radius the relative mesh is
`c_d kappa^(d/(d+2)) R^(-zeta/2)`, and it decreases thereafter.
The dyadic distortion sum is bounded by
`C kappa^2 R^(-zeta) sum rho^zeta <= C kappa^2`.
The core distortion equals kappa squared and the large-tail probability
equals kappa. The geometric sum has no logarithmic factor because
zeta is positive for every fixed sigma below two.

The cell count is
`C kappa^(-d) R^((d+2)zeta/2)`; substituting
`R=kappa^(-1/sigma)` gives the exponent
`d(sigma+2)/(2sigma)` in MRA21. The inherited disjoint-cell Hilbert
norm grows as sqrt(1+J), giving exactly half that exponent in MRA22.
These are constructive upper bounds, not complexity lower bounds.

## 5. The adapted-factor occupation application is paid through its equation

PEA was reread at frozen
`6b070a27abe74cc07f319026ce1036ddfd7f0b54`, and HFA at
`c925537ab77f4b2a0c4c42ca44f89dcf37324e93`. The actual new vector measure
is `E[B_t delta_(Z_t^fin)]dt`; conditioning it on the current phase
gives the Borel vector in MRA23 with the same norm bound. Averaging
the actual smooth-test identity gives its exact weak forward equation.

PEA's smoothed physical equation uses precisely this vector measure.
Its auxiliary coefficient equation freezes physical time, and never
differentiates B_t or invokes a martingale property for B_t. Thus the
posterior power argument applies to this actual occupation with the
same finite-factor bounds. This is a checked weak-equation extension
to the displayed predictable factors, not an assertion that state
averaging changes the actual full path compensator.

The note also correctly retains the distinction between the uncolored
state average and the two separately tagged rows. No common Markov
transition or exact readability of I from the new phase is inferred.

## 6. The unresolved rate issue is accurately stated

Applying the sharp alpha modulus to the path difference produces the
fractional powers in MRA25. Under this PARTICULAR estimate, a vanishing
profile error requires `alpha log(1/kappa)` to diverge. The displayed
choice for a power of alpha error is sufficient and makes the available
factor bound nonstructural in alpha. This is not a no-go theorem for
all conceivable approximations, and MRA does not present it as one.

For a fixed smooth terminal posterior, the transfer is genuinely paid
at polynomial constructive factor cost. A target proof must still
match the finite-factor communication or occupation constants to that
cost, or use an additional common-profile argument. The existence of
the coupling and of PEA separately does not make those constants
uniform as the approximation is refined.
