# Independent audit of spatial-cluster whole-graph exclusion

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_spatial_cluster_graph_exclusion.md`, Git blob
`88e5bf7395a625697e84f180731882d4161d7bcc`.
Outcome: **NO GAP FOUND in SCG1--SCG6 at their stated scope.** This
excludes a whole occupation graph with null spatial cluster fibers;
it does not establish the required trace for a proper carrier.

## 1. The deterministic bad-time set is legitimate

For the compact graph closure Gamma_t, hitting an ambient open set is
equivalent to the original section graph hitting that open set. The
latter is a projection of a jointly Borel set, hence analytic and
universally measurable. Open-hit sets generate the Borel sigma-field
of the compact hyperspace. Since that hyperspace is Polish, the completed
Lebesgue measurable map has a Borel representative equal outside one
deterministic null time set. Countably many compact spatial/time boxes
permit one further countable union of null sets.

Approximate continuity almost everywhere for this metric-valued map can
be reconstructed directly from Lusin approximation: choose compact sets
whose excluded measures tend summably to zero and on which the map is
continuous; almost every point belongs to such a set and is its density
point. Continuity on that set gives the desired density-one neighborhoods.
The exceptional times remain deterministic. A dt-absolutely-continuous
annular jump compensator therefore makes every nonzero jump avoid them
almost surely, using countably many finite annuli.

## 2. The post-jump trace uses whole occupation, not a stopping-time substitution

At a good actual jump tau, approximate continuity gives density-one
future sets on which the Hausdorff distance to Gamma_tau is arbitrarily
small. The whole-graph identity fails only on a pathwise null set of
times, by Fubini. Their intersection therefore contains times decreasing
to tau from the right. Continuity of X and right continuity of V put the
limit point (X_tau,theta(V_tau)) in Gamma_tau. No selected random sequence
is used as a compensator integrand; its role is solely this pathwise
closed-set argument.

This remains valid under arbitrary temporal Borel dependence of b.
It requires only X continuity and the stated whole occupation identity,
so the source correctly does not use X'=V or increment evenness here.

## 3. The receiving test is predictable and has zero mark measure

For a regulated spatial section at an interior x, every convergent graph
sequence with spatial coordinate tending to x either stays at x or has
a subsequence approaching from the left or right. The only finite
velocity cluster values are consequently b(t,x), b(t,x-), and b(t,x+).
Finite one-sided limits also exclude spurious infinite compactification
values near that x. The receiving set formed from the Borel hyperspace
version is Borel via its distance function.

Because X is continuous adapted and V_- is predictable, the test
1_{X_t in int J}1_{V_(t-)+w in Cbar_J(t,X_t)} is predictable in (t,w).
Its allowed mark set is finite at every good time, hence has zero
Lebesgue measure. The bad time set has zero dt measure. Annular
compensation therefore says no actual jump lands in the fiber, whereas
the pathwise trace says every such jump does. Exhaustion gives the
contradiction with the positive lower jump intensity.

The same proof only needs Lebesgue-null fibers. Without that premise,
compensation of their complement and the stable lower bound yields
almost-everywhere inclusion of receiving marks. Closedness of the finite
velocity fiber fills the receiving interval in SCG5. This necessary
condition is representative dependent, as the source explicitly states.

## 4. Proper-carrier limitation is essential

A positive right upper density of actual future carrier times would
still intersect the density-one Hausdorff-good time sets and give the
same post-jump trace. The source correctly records this as a sufficient
extra hypothesis. Neither ordinary time differentiation at dt-typical
occupied times nor PCR's changing-scale Palm return fractions supplies
that assertion at one fixed actual jump. Such a future-density event
cannot be inserted as if it were the predictable carrier indicator.
No extension from whole graph to a proper singular carrier has been
licensed by this audit.

## 5. Added actual-clock diagnostic SCG7

The added SCG7 was independently checked at source blob
`59ccf8a9d6ea57f176994f8a14c45304e714f1be`: **PASS**. For every
annularly enumerated actual jump time tau, the positive delay
ell(Delta V_tau) is F_tau measurable. Thus tau+ell is a stopping time.
Both indicators 1_{t>tau} and 1_{t>tau+ell} are adapted and left
continuous, so the indicator of (tau,tau+ell] is predictable. Countable
annular enumeration and a countable union preserve predictability.

Campbell's formula bounds the expected length of the union by the
sum of interval lengths, at most T integral ell(w)nu(dw). Overlap only
improves that upper bound. The integrability follows from the radial
power r^(gamma-1) at zero and the finite large-mark activity. On the
other hand, the current jump's own interval has positive length and
forces the remaining clock A to vanish immediately to its right.
The example therefore has positive predictable occupation and zero
right upper A-density at every jump with A_tau=1.

There is no lower-compensator inconsistency. Stable jump activity is
unchanged; source compensation applies to A_tau, whereas the future
density condition is not a predictable source property. SCG7 is an
actual history-clock diagnostic, not a Borel (t,x) carrier construction.
