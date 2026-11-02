# Independent audit of the actual fixed-weight reversible evolution

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `root_fixed_weight_reversible_evolution.md`, blob
`b53c796078ddda14d06cb702739a65e017425308`.
Verdict: **NO_GAP_FOUND** for the displayed fixed-weight reversible,
increment-even subclass, including the weak-energy construction,
whole smoothing interface, actual law identification, and the weaker
stopped-law interface needed by WRP. No hard-killed global composition
or boundary-trace uniqueness theorem is imported.

## RWE1--RWE3: actual approximants and the full energy limit

Detailed balance and original ellipticity bound the normalized weight
above and below by Lambda/lambda and its reciprocal. The conductance
J is symmetric, and transport is antisymmetric in the fixed measure
omega(v)dx dv.

The finite cutoff |w|>epsilon gives a bounded Borel collision operator
with a structural finite proposal rate. Actual uniformization and
acceptance therefore define the process without coefficient continuity.
Symmetry is retained by the cutoff. Its Lq contractions, conservation,
and energy identity follow from that bounded collision operator and
the exact free-transport isometries. No first velocity moment is used
for transport cancellation.

For fixed delta>epsilon the delta-band energy is bounded. Its weak
lower semicontinuity, followed by delta decreasing to zero, gives full
H^s energy only for the limit, as stated. In the weak equation the
unresolved small band pairs with a smooth test at cost delta^(1-s),
by the energy Cauchy--Schwarz estimate. The fixed remaining band is a
bounded operator and passes weakly. The added testwise equicontinuity
paragraph supplies pointwise weak L2 traces; weak spacetime convergence
alone would not have supplied that step.

## RWE4: energy identity and rough-weight renormalization

Mollification only in t,x commutes with T(omega f). The decomposition

 (L_J f)_delta=L_J f_delta+R_delta,
 R_delta ->0 in L2 H^{-s},

is valid because both terms approach L_J f in that norm; it does not
require any continuity of J. Testing with a fixed velocity cutoff of
f_delta, removing a spatial cutoff while velocities remain bounded,
and then removing the velocity cutoff justifies the transport
cancellation without a velocity moment. Duality pays R_delta. The
resulting energy identity and the previously passed initial energy
upper bound give strong continuity for the constructed solution.

For varying initial densities, an upper bound on their norms need not
give a strong trace of the weak limit. The final frozen source correctly
uses backward-adjoint duality to obtain uniqueness with a weak initial
trace instead. The adjoint has a strong endpoint trace; bilinear energy
cancellation then identifies the candidate. This also pays the weighted
future used in the deterministic-time Markov consistency paragraph.

For each FIXED C2 beta, composition with beta' is continuous in H^s
on the bounded solution range. The symmetric difference-quotient
identity gives the displayed D_beta, with sign nonnegative for concave
beta. Its magnitude is controlled by the energy integrand. This
justifies each logarithmic renormalization before taking its separate
parameter limit; no uniform bound in that parameter is claimed.

## RWE5--RWE6: smoothing and actual measurable-row identification

The previously audited RWS linear estimate uses exactly the energy
and H^{-s} source now constructed. Positivity and duality therefore give
the asserted whole transition density bound after positive age.

Actual finite-cutoff paths have uniform stable maximal and Aldous
bounds: large marks have controlled finite rate, and the remaining
symmetric compensated marks have quadratic budget C r^(2-sigma).
Integrated position is tight without requiring the first moment of
all large jumps.

With a bounded initial density, every deterministic-time law is
bounded by a constant times omega dx dv. This passes to occupation
measures of any path limit. A compact smooth test has a bounded
measurable original generator; even-row cancellation makes the removed
small-jump generator error O(epsilon^(2-sigma)). Continuous L1(dt dmu)
approximation and occupation domination therefore identify that
original generator in the limit, including with bounded past tests.
This avoids the invalid passage of a merely Borel coefficient directly
under weak path convergence.

The deterministic-time Markov check retains bounded past cylinder tests,
puts their future densities in the energy class, and invokes the
weak-trace adjoint-duality uniqueness already paid. It does not claim
an exceptional-state or source-Palm strong Markov result.

## RWE7: the stopped-law interface actually used

Absorbing finite-cutoff transport and killed collision are sub-Markov
and dissipative. Their limits have the original local equation and
local energy, and are dominated by the whole density. For bounded
absolutely continuous initial laws this is sufficient; no global
boundary restart theorem is needed.

After positive age, whole domination bounds a surviving density
uniformly independently of its initial density norm. The exact cutoff
identity in RWE7 then bounds local energy uniformly. This test is
applied to solutions already known to have their own finite energy,
so it does not assume that arbitrary bounded distributional solutions
are energy solutions. WRP's revised proof uses precisely these local
bounds and absolutely continuous initial laws.

For classical comparison, the small-jump removal error is paid by the
individual solution's Hessian on a buffered equation compact. Its
constant need not be uniform in a contradiction sequence because the
cutoff is removed for each original solution first. Bounded source and
exit contributions pass by their bounds. Interior terminal values are
continuous on the stopped compact; arbitrary exterior-data continuity
is not asserted.

## RWE8: orbit extension

Inside the velocity ball, symmetry and increment evenness give
kappa(v,w)=kappa(v+w,w) whenever both bases are inside. If two integer
points of one orbit v+Z w lie inside the convex ball, every intervening
integer point lies inside, so their values agree. Consequently the
least-absolute-integer selector gives a measurable extension retaining
all inside rows, including marks whose receivers are outside the ball.
The +/-w orbits are the same and the inside row is even, so the
extension is even; shifting v to v+w leaves the orbit unchanged, so
it is symmetric as a conductance. The baseline on orbits missing the
ball has both properties.

For almost-everywhere identities the countable-shift repair can also
include the reflection w->-w. These maps preserve null sets in (v,w),
so a common invariant full-measure set exists and the repair changes
no weak equation. Extending the normalized weight by one preserves
controlled comparability. No extension of an unrelated original
outside row is required.

## Exact scope

The fixed velocity detailed-balance weight is extra structure. It is
preserved under the Galilean changes and dilations needed by the local
theorem, but it does not follow from arbitrary increment-even rows.
This audit validates the RWE contribution to the proper-class closure;
it does not validate an unrestricted-kernel Holder claim.
