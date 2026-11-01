# Temporal graph clusters constrain actual velocity jumps in one dimension

Date: 2026-11-01. Authors: `/root/carrier_packing`, with `/root` supplying
the compact-hyperspace formulation extending the initial Skorokhod probe.
Status: complete auxiliary candidate; independent audit requested.
This excludes whole graphs with regulated temporal sections and records
the exact necessary cluster condition for a general Borel whole graph.
The latter condition depends on representatives; that limitation is
explicitly retained below.

## TGC1. Actual-law setting and compact temporal graph

Use SFG's one-dimensional actual law: X is absolutely continuous with
X'=V, V is cadlag, and its jump compensator is `K_t(w)dw dt`, locally
bounded on finite annuli and bounded below by
`lambda |w|^(-1-sigma)` on `0<|w|<R_*`. Assume for contradiction or
for deriving a necessary condition that one finite-valued jointly Borel
field b satisfies the WHOLE occupation identity

    V_t=b(t,X_t) for dt dP-almost every (t,omega).            (TGC1)

Fix a compact time interval J strictly inside the open law interval,
and work at times in the interior of J. Put

    theta(v)=(2/pi) arctan(v),
    Gamma_x=closure{(u,theta(b(u,x))):u in J}
                               subset J times [-1,1].       (TGC2)

This is a nonempty compact set. Its finite receiving-velocity fiber is

    C_b(t,x)={z in R:(t,theta(z)) in Gamma_x}.                (TGC3)

It is closed relative to R. No value at infinity is counted as a finite
receiving velocity.

The result is that for phase occupation-almost every `(t,x,v)` with
`v!=0`,

    (v-R_*,v+R_*) subset C_b(t,x).                           (TGC4)

If the lower bound holds for all nonzero marks, the right side must be
all of R at such occupied points. The proof uses the whole graph in
(TGC1); no restriction of a forward equation to a singular component
is taken.

## TGC2. A measurable hyperspace version and a fixed spatial exceptional set

The nonempty compact subsets of the compact metric space
`J times [-1,1]`, with Hausdorff distance, form a compact separable
metric space H. The map x->Gamma_x is universally measurable. Indeed
for an open set O in the ambient compact space,

    {x:Gamma_x intersects O}
      ={x:exists u in J with (u,theta(b(u,x))) in O}.

The equality uses that O is open, so meeting the closure is equivalent
to meeting the original graph. The set on the right is a projection
of a Borel set, hence analytic and Lebesgue measurable. A countable
base of open hit sets generates the Borel sigma-field of H, which
gives the asserted completed-Lebesgue measurability.

A completed-Lebesgue measurable map into a separable complete metric
space has a Borel version off a spatial null set. For example approximate
it by countable-valued measurable maps of successively smaller error,
replace their measurable level sets by Borel versions, and take the
pointwise limit outside the countable union of discrepancies. Apply this
on countably many bounded spatial intervals. Denote the resulting Borel
map by x->GammaBar_x, and enlarge its disagreement set to a Borel null
set N1.

The separable-metric approximate-continuity argument of SFG2 supplies a
second fixed spatial null set N2 outside which GammaBar is approximately
continuous in Hausdorff distance. Let N=N1 union N2. Thus, at every
`x notin N`, GammaBar_x is the ACTUAL compact temporal graph Gamma_x,
and nearby good spatial points have Hausdorff distance to it tending to
zero on density-one sets. No change of b at an occupation point is
being made.

As in SFG3, the area formula gives

    integral 1_N(X_t)|V_t|dt=0,

pathwise on compact intervals. Jump compensation therefore ensures that
all jumps with prevelocity bounded away from zero avoid N, almost surely.
Use countably many annuli, velocity thresholds, and compact time intervals
to make this simultaneous.

## TGC3. The actual receiving velocity lies in the temporal cluster fiber

Consider a jump time tau in the interior of J with

    |V_(tau-)|>0,  |V_tau|>0,  X_tau notin N.

Right continuity gives an interval immediately after tau where V has
fixed nonzero sign and magnitude bounded above and below. Hence X is
bi-Lipschitz on that RIGHT interval. No same-sign assumption between
pre- and postvelocity is required for this step.

Approximate Hausdorff continuity at x=X_tau transfers along this inverse
Lipschitz map: for each m there are arbitrarily small u>tau such that

    X_u notin N,
    d_H(GammaBar_(X_u),GammaBar_x)<1/m,
    V_u=b(u,X_u).

To justify the simultaneous selection, the spatial Hausdorff-good sets
have density one at x, their inverse images have density one on the
right time interval, the image/preimage of N is null there, and the
graph identity fails only on a null set of times. Choose u_m down to
tau satisfying these conditions. Then

    (u_m,theta(V_(u_m))) in GammaBar_(X_(u_m)),
    (u_m,theta(V_(u_m))) -> (tau,theta(V_tau)).

Hausdorff convergence to GammaBar_x and closedness imply

    V_tau in C_b(tau,X_tau).                               (TGC5)

This is a statement about the actual post-jump velocity. It is obtained
from actual future path points, not by identifying a dt representative
with a stopping-time trace.

## TGC4. Compensation converts the trace into an interval of receiving values

Define the Borel receiving set using GammaBar:

    Cbar(t,x)={z:(t,theta(z)) in GammaBar_x}.

Its graph is Borel because distance of a point to a compact set is
continuous in the point and in the Hausdorff metric. Thus the marked
integrand

    1_(|V_(t-)|>c) 1_(V_(t-)+w !=0)
                    1_(V_(t-)+w notin Cbar(t,X_t))

is predictable in (omega,t) and Borel in w. On each fixed annulus its
sum over actual jumps vanishes, by TGC2--TGC3. Compensation gives

    E integral dt 1_(|V_(t-)|>c)
      integral_annulus 1_(V_(t-)+w !=0)
          1_(V_(t-)+w notin Cbar(t,X_t)) K_t(w)dw =0.         (TGC6)

Exhaust positive rational c and small annuli. The stable lower bound
implies that, at occupation-almost every source with v!=0, almost every
`w in (-R_*,R_*)` has `v+w in Cbar(t,x)`. The excluded single value
`v+w=0` and the point w=0 have zero Lebesgue measure. Since the fiber is
closed in R, it contains the entire open receiving interval. Sources
with nonzero velocity avoid N for dt occupation as well, so Cbar is the
actual C_b there. This proves (TGC4).

## TGC5. Regulated temporal sections cannot support a whole graph

Suppose that for Lebesgue-almost every x, the GIVEN section
`t->b(t,x)` has finite left and right limits at every interior time,
with arbitrary finite actual point values. This includes cadlag,
caglad, and continuous sections, as well as regulated sections with
isolated point-value spikes. No spatial regularity and no temporal
modulus or BV bound is assumed.

At such an x, the compact temporal graph has the finite fiber

    C_b(t,x) subset {b(t-,x),b(t,x),b(t+,x)}.                 (TGC7)

Every sequence of graph points approaching t either equals t
infinitely often, approaches from the left, or approaches from the
right; the assumed one-sided limits prove the inclusion. Enlarge N by
the fixed spatial null set of exceptional sections. That enlargement
is harmless by the area formula and jump compensation.

Equations (TGC4) and (TGC7) force zero occupation of every nonzero
velocity. The cadlag path V is then identically zero on the interior,
contradicting the positive annular jump compensator. Thus (TGC1) is
impossible for this class.

For cadlag sections the receiving fiber is at most the two points
`{b(t-,x),b(t,x)}`. One can prove that special case directly through
the separable Skorokhod J1 space: spatial approximate continuity of
the temporal section map gives time changes close to the identity,
and the fixed cadlag section has only those two limiting values.
The hyperspace proof avoids any need for a point-evaluation continuity
claim in Skorokhod space and also handles the arbitrary actual values
in (TGC7).

## TGC6. Representative dependence and a common-null-time variant

The necessary interval condition (TGC4) is not intrinsic to a dt
occupation equivalence class. Changing b at a countable dense set of
deterministic times can make every temporal cluster fiber all of R:
partition a countable dense time set into countably many dense sets
and assign a different rational velocity on each. Such changes do not
alter (TGC1), and dt-compensated jumps avoid those deterministic times.
They do change the topological compact graph in (TGC2).

Accordingly (TGC4) must not be advertised as intrinsic temporal
roughness of an equivalence class. The useful exclusion statement is
that no actual whole graph admits a representative with the regulated
sections specified in TGC5 (or any other representative whose fibers
are Lebesgue-null receiving sets at all relevant source points).

One invariant strengthening is available for each FIXED deterministic
Borel Lebesgue-null time set T: omit T from the graph in (TGC2). The entire
proof remains valid. In TGC3 choose the times u_m outside T as well;
this removes only a null time set. Thus for every such fixed T, the
receiving interval must lie in the closure fiber generated by
`u in J minus T`, at occupation-almost every nonzero-velocity source.
The exceptional occupation set may depend on T. A countable collection
of choices can be imposed simultaneously; an uncountable intersection
is not justified.

Replacing the graph by the SUPPORT of the temporal pushforward of dt
would instead discard time-null sets depending on x. That step is not
valid here: a kinetic occupation can lie on a spacetime set having
null temporal sections, such as a diagonal curve. The common fixed-time
deletion and an x-dependent deletion are different operations.

## TGC7. Intrinsic conditional occupation support, without a graph assumption

There is a representative-free support theorem for the ACTUAL law.
It does not require (TGC1). On J define the compactified nonzero-speed
occupation measure

    muStar=E integral_J 1_(V_t!=0)
                         delta_(t,X_t,theta(V_t)) dt.

Its spatial marginal nu is absolutely continuous with respect to dx:
for every spatial null N the area formula kills occupation on
`X in N, |V|>1/m`, and the union over m covers V!=0. Disintegrate

    muStar(dt,dx,dz)=nu(dx) P_x(dt,dz),

where P_x is a Borel probability kernel on the compact space
`J times [-1,1]`, with any fixed default where its kernel version is
unspecified. Let

    G_x=support(P_x).

This compact-set map is Borel: for an open O,
`G_x intersects O` if and only if `P_x(O)>0`. Consequently it is
approximately Hausdorff-continuous outside one spatial null set.
Moreover, the actual occupied point `(t,theta(V_t))` belongs to G_(X_t)
for dt dP-almost every time with V_t!=0, simply because each P_x is
carried by its own support. This is an intrinsic occupation statement,
not a choice of an extension of b.

Repeat TGC3 using these occupied support points after an actual jump.
Repeat TGC4 with the receiving fiber

    C_mu(t,x)={z in R:(t,theta(z)) in G_x}.

One obtains, for occupation-almost every `(t,x,v)` with v!=0,

    (v-R_*,v+R_*) subset C_mu(t,x).                         (TGC8)

This holds for EVERY actual one-dimensional law in TGC1's stochastic
setting, independently of whether its occupation is monokinetic.
In fact it bootstraps to a product-support statement even when the
lower bound is assumed only for small marks. For nu-almost every x,
the good points at which (TGC8) holds have full P_x measure and hence
are dense in G_x. Approximate any finite-velocity point `(t,theta(v))`
in G_x by such good points. Closedness then gives
`(v-R_*,v+R_*) subset C_mu(t,x)` at EVERY finite-velocity support point.
Every nonempty finite fiber is thus a closed subset of R stable under
adding `(-R_*,R_*)`; it must equal R. Finite-velocity support points
are dense in G_x because P_x gives zero mass to the compactification
endpoints. Closing their full fibers also fills every limiting time.
Consequently, with T_x the compact time projection of G_x,

    G_x=T_x times [-1,1] for nu-almost every x.               (TGC10)

This is a product of SUPPORTS, not a product decomposition of P_x.

The result concerns support, and not lower bounds for P_x on short
time-velocity rectangles. In a hypothetical monokinetic law P_x is
concentrated on the Borel graph of `t->b(t,x)`, yet its topological
support can have vertical intervals. A measurable graph can have
dense two-dimensional support. Thus (TGC8) alone does not exclude
such a law.

The exact relation to the inherited crossing trace is visible by the
one-dimensional area formula. For almost every spatial level x, the
unnormalized kernel in this disintegration is

    q_x(dt,dv)
      =E sum_{u:X_u=x, derivative exists, V_u!=0}
                     |V_u|^(-1) delta_(u,V_u)(dt,dv).       (TGC9)

It has finite total mass for almost every x, since its integral over
x equals the finite nonzero-speed occupation time. Normalize q_x to
obtain P_x, then compactify velocity. Formula (TGC9) is an
almost-every-level identity, with derivative-exceptional times removed;
it is not a statement at a prescribed exceptional level.

The new conclusion is that these actual crossing traces have all
small receiving velocities in their closed support at occupied
nonzero-velocity source points. It does NOT say their time marginal
is absolutely continuous, does NOT bound its density, and does NOT
give a source-retaining overlap of two receiving sublaws. In
`source_moving_frame_coarea.md` this is precisely the unpaid
conditional line-time kernel. `conditional_rank_finite_interlacing_crossing_trace.md`
establishes physical-time AC for each raw finite interlacing model,
but its density bound deteriorates with the cutoff and last-jump age;
the infinite-activity uniform-integrability obligation remains.

## TGC8. Remaining scope and inspected sources

The arbitrary jointly Borel whole-graph case remains open because its
temporal cluster fibers may contain intervals. A proper singular
occupation component remains outside the proof because TGC3 needs the
graph identity along actual future path points. Higher-dimensional
space also remains outside: a one-dimensional kinetic path does not
transport ambient spatial null sets to null occupation when d>1.

For the alternative cadlag-only route, the standard function-space
facts were checked in Abedi, Li, Schultz, *Absolutely continuous and
BV-curves in 1-Wasserstein spaces*, Calculus of Variations 63 (2024),
article 16, Section 2.3, Definition 2.9, Theorem 2.10, Lemma 2.12:
https://doi.org/10.1007/s00526-023-02616-1 . Those statements give the
J1 time-change convergence, separability, and evaluation-generated
Borel sigma-field. The proof above uses compact hyperspaces instead
and does not import a stochastic theorem from that paper.

The intrinsic support/crossing discussion was checked against the full
inherited files
`../2026-10-28-continuation/source_curve_diffuse_occupation_entropy.md`,
`source_moving_frame_coarea.md`,
`source_spacetime_and_crossing_capacity.md`, and
`conditional_rank_finite_interlacing_crossing_trace.md` in that directory.
The quantitative PTC/SPC capacity bounds and the sigma-finite-H1
diffuseness are stronger than generic non-atomicity, but none of these
sources identifies support thickness with an AC crossing trace.
