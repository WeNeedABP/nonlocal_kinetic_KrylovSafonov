# Independent audit of the thin-boundary carrier criterion

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_thin_boundary_carrier_exclusion.md`, Git blob
`e15f51100dde1bf77ac0009ab49bb3c2080d498b`.
Dependencies inspected: `carrier_packing_regulated_spatial_partial_carrier.md`
and `direct_regulated_partial_carrier_audit.md`.

Verdict: **PASS under the displayed occupation and null-cluster premises.**
Arbitrary deterministic Borel G is sufficient. No temporal regularity of
E or G is missing. The first inspected version omitted adaptedness of V
although it later used predictability of V_(t-). The author added that
assumption in the audited version above; it is automatic for the intended
actual kinetic process. No other material gap was found.

This is an auxiliary proper-carrier criterion. The thinness and cluster
premises are genuine additional assumptions, not consequences of merely
having a Borel carrier. The inherited spatial projection estimate is an
input to TBC5 only; this audit does not independently reprove it.

## 1. Compactification and section measurability

Take the explicit homeomorphism theta(v)=v/(1+|v|) onto the open unit
ball. This avoids interpreting "continuous compactification" as an
arbitrary noninjective continuous map. Both ambient graph spaces are
compact metric spaces. Adding all (t,x,0) to G makes its graph closure
nonempty. Closure commutes with this finite union, so it adds exactly
the singleton zero to each finite-velocity cluster fiber. Nullity of
that fiber is unchanged.

For each open set O of either ambient graph space, the compact closure
hits O exactly when the original graph hits O. The corresponding time
set is the projection of a Borel set in (t,x), or (t,x,v) for G. It is
analytic, hence universally and Lebesgue measurable. Open-hit sets
generate the Borel sigma field of the compact hyperspace. Thus the two
compact-valued maps are Lebesgue measurable into a Polish space and have
Borel versions outside deterministic null time sets.

The argument does not assert that the original section-closure graph is
jointly Borel without modification. At every retained time, the chosen
version is exactly the closure of the original section. Lusin
approximation and density points yield approximate Hausdorff continuity
at almost every retained time. Symmetric density one implies right
density one as well, since the measure of the bad set in a right half
interval is bounded by its measure in the full interval.

Distances to a Borel compact-valued field are jointly Borel in time and
the tested point. Consequently D^J and the graph of C^J are Borel for
the chosen versions. Integrating the Borel indicator of
C^J_t(x) intersect B_R in v gives a Borel function of (t,x). Hence the
positive-measure-fiber exceptional field N^J is Borel. Arbitrary Borel
G suffices at every step; closed sections or a Borel pointwise selector
are not required.

## 2. All compensated tests use current or pre-jump information

The map (t,omega)->(t,X_t(omega)) is predictable because X is continuous
and adapted. Deterministic Borel functions of that pair are predictable.
Adapted cadlag V has predictable left limits V_(t-). Therefore the
localized indicators of E, D^J, and N^J, as well as the receiving-mark
test

    1_{theta(V_(t-)+w) in H^J_t(X_t)},

are legitimate predictable tests. Finite annular upper intensity bounds
turn each zero dt dP source occupation into zero expected jump count.
The deterministic null time sets of the compact fields likewise contain
no annular jumps. A countable collection of boxes, time strips, and
annuli makes these exclusions simultaneous on one probability-one set.
Only a countable exhaustion of boxes is needed for the conclusion.

The good receiving set is null only outside N^J. One first excludes
source jumps in N^J by its zero occupation, or explicitly inserts
1_{(t,X_t) not in N^J} in the receiving test. On the remaining sources
the translated mark set has zero Lebesgue measure for every prevelocity.
Thus there is no implicit pointwise upgrade of an almost-everywhere
null-fiber assertion.

## 3. Reconstruction of the fragile future-return step

Fix a retained source jump tau and x=X_tau in E_tau and int J. Since
x is outside D^J_tau, (x,1) is in the compact indicator graph and
(x,0) is not. Compactness gives a positive distance from (x,0) to that
graph, and therefore a spatial neighborhood of x containing no label-zero
graph point.

On a right-density-one set of nearby times, Hausdorff continuity preserves
this exclusion in a smaller neighborhood. Continuity of X puts X_u in
that neighborhood for all sufficiently close u. Thus those good future
times satisfy (u,X_u) in E. This conclusion is pathwise at the retained
jump; no future-density event is inserted into a compensator.

Fubini applied to the assumed dt dP carrier constraint supplies, on one
probability-one event, a full-measure set of times where it holds along
the actual path. For each accuracy 1/n, intersect this set with the
indicator good times, the Hausdorff-good times for H^J, and the complement
of all deterministic null time sets. There is a decreasing sequence
u_n down to tau in these intersections. The actual original graph G
contains (u_n,X_(u_n),V_(u_n)); hence its compact closure contains the
compactified point. Hausdorff convergence, continuity of X, and right
continuity of V imply

    (X_tau,theta(V_tau)) in H^J_tau.

Right continuity supplies a finite postvelocity, so no point at infinity
in the compactification is used. This proves exactly the required finite
receiving-cluster trace.

The predictable null-fiber test counts no such receiving jumps, while
the pathwise argument requires every retained source jump to be one.
The positive annular lower intensity then forces the localized carrier
occupation to be zero. Countable exhaustion finishes the proof.

## 4. The Hausdorff-null corollary and its exact scope

For each retained t, a ball bound mu_t(B_r(x))<=C_t r^beta with finite
C_t annihilates every Hausdorff-beta-null Borel set by a countable cover
and countable subadditivity. Applying this separately at almost every
time gives zero occupation by Fubini. No integrability of C_t is needed,
because the resulting integrand is identically zero almost everywhere.
The Borel section descriptions above justify this Fubini step for D^J
and N^J, including their intersections with E_t. The strict Hausdorff
dimension inequality is a valid sufficient condition, not an assertion
at the critical dimension when Hausdorff beta measure is positive.

There is a useful equivalent reading of the source boundary condition.
For x in E_t and int J,

    x not in D^J_t  iff  x belongs to the spatial interior of E_t.

Indeed the missing label zero is exactly a neighborhood disjoint from
J\E_t. Thus TBC2 says that almost all actual carrier occupation comes
from its spatial interior, up to the chosen localization. In particular,
if every retained E_t is open, TBC2 is automatic even if its boundary
has large Hausdorff dimension: that boundary is outside the source
carrier. Continuous nondegenerate hyperplane constraints then have null
cluster fibers and are excluded on such open-section carriers without
using a spatial concentration estimate.

Conversely, if E_t has empty interior, its occupied points all lie in
the source boundary. In that case TBC2 already requires their zero
occupation. This makes explicit why the theorem does not solve the
arbitrary dense Borel carrier case. Arbitrary Borel G is allowed, but
nullity of its spatial cluster fibers remains a substantive premise.
