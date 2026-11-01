# Proper carriers with thin spatial boundaries and null cluster fibers

Date: 2026-11-01. Author: `/root/direct_route`.
Status: proved extension of RPC. The thin-boundary and null-cluster
premises are explicit; neither is automatic for an arbitrary Borel
carrier. This criterion applies in every dimension.

Inputs checked: `carrier_packing_regulated_spatial_partial_carrier.md`,
blob `f7387a79a9d067257542812a1a72a089f3fd444a`, and its independent
audit `direct_regulated_partial_carrier_audit.md`. The fixed-time
projection power estimate is used only in the corollary in TBC5.

## TBC1. General statement

Let X be continuous and adapted in R^d, let V be adapted and cadlag
in R^d with respect to the same compensator filtration, and
suppose the nonzero velocity jumps have predictable compensator

    K_t(w) dw dt,
    lambda |w|^(-d-sigma)<=K_t(w)<=Lambda |w|^(-d-sigma),
    0<sigma<2.

History dependence is allowed. Only the finite upper and positive
lower bounds on one fixed nonzero mark annulus will be used below.
Let E be a deterministic Borel subset of (0,T) x R^d, and let G be a
deterministic Borel subset of (0,T) x R^d x R^d, such that

    1_E(t,X_t) 1_{(t,X_t,V_t) not in G}=0
                                      for dt dP-almost every point. (TBC1)

Thus G can be a graph, a finite union of graphs, a hyperplane field,
or another velocity constraint. Enlarge G by all points with v=0.
This does not weaken the conclusion below and only adds the singleton
zero to every finite cluster fiber. It makes the compact graph fields
used below nonempty.

Fix any compact spatial box J and a continuous compactification
theta:R^d -> open unit ball, for example theta(v)=v/(1+|v|). Form

    A^J_t=closure{(x,1_E(t,x)):x in J},
    H^J_t=closure{(x,theta(v)):x in J, (t,x,v) in G}.

The closures are in J x {0,1} and J x closed unit ball. Define the
spatial indicator boundary and finite-velocity receiving cluster fiber by

    D^J_t={x in int J:(x,0) and (x,1) belong to A^J_t},
    C^J_t(x)={v in R^d:(x,theta(v)) belongs to H^J_t}.

Suppose on every such box and every compact time interval away from
zero that the following two occupation conditions hold:

    E integral 1_E(t,X_t)1_{D^J_t}(X_t)1_{X_t in int J}dt=0,    (TBC2)
    Leb_d(C^J_t(X_t))=0
        for dt dP-almost every source with (t,X_t) in E,
                                           X_t in int J.      (TBC3)

Then E has zero actual occupation:

    E integral_0^T 1_E(t,X_t)dt=0.                  (TBC4)

No temporal regularity of E or G is assumed. No density of the
spatial law, velocity law, or phase law is assumed.

## TBC2. Measurable versions and predictable source tests

For each fixed J, an open-hit preimage of either compact graph field
is the projection of a Borel set. It is therefore universally
measurable. A measurable map into the compact hyperspace has a Borel
version outside a deterministic null time set and is approximately
continuous in Hausdorff distance at almost every time. These facts
can be obtained from Lusin approximation exactly as in SCG and RPC.

All definitions in TBC2--3 may henceforth use those Borel versions.
At retained times they equal the closures of the original sections.
The indicator boundary D^J is Borel by two graph-distance tests. The
set of pairs (t,x,v) with v in C^J_t(x) is also Borel. In particular

    (t,x) -> Leb_d(C^J_t(x) intersect B_R)

is Borel for each R by integration of its Borel indicator. Taking
the countable union of the positive-measure sets over integer R
gives a Borel exceptional source field N^J.

Continuity and adaptedness of X make deterministic Borel functions
of (t,X_t) predictable. The current pre-jump velocity V_(t-) is also
predictable. Thus TBC2 and TBC3 imply, by finite-annulus compensation,
that no source jump in E occurs in D^J or N^J. Every jump also avoids
the deterministic exceptional-time sets of the two graph fields.
Countably many boxes, time strips and mark annuli make these
exclusions simultaneous outside one probability-zero event.

## TBC3. The compact indicator graph forces carrier return

Consider a retained source jump tau with x=X_tau in int J and
(tau,x) in E. Since x is outside D^J_tau, its indicator graph fiber
is the singleton {1}. Compactness supplies a neighborhood of x in
which A^J_tau has no label-zero point.

Approximate Hausdorff continuity gives a right-density-one set of
nearby times u on which A^J_u remains close enough to preserve that
exclusion in a smaller neighborhood. Continuity of X then gives
1_E(u,X_u)=1 on that density-one set near tau. This is the step that
an arbitrary history-dependent predictable carrier would not supply.

Intersect these times with the density-one Hausdorff-good times for
H^J and with the full-measure times where TBC1 holds along the actual
path. A sequence u_n decreasing to tau can be chosen with

    (X_(u_n),theta(V_(u_n))) in H^J_(u_n),
    d_H(H^J_(u_n),H^J_tau) -> 0.

Continuity of X and right continuity of V yield

    V_tau in C^J_tau(x).                              (TBC5)

The argument is pathwise. It does not compensate a future-density
event or identify a dt representative at an arbitrary stopping time.

## TBC4. Null receiving fibers contradict positive source activity

At every retained source (t,x,v), TBC3 says the receiving mark set

    {w:v+w in C^J_t(x)}

has zero Lebesgue measure. The Borel graph-distance description in
TBC2 makes its indicator a valid predictable mark test after inserting
(t,X_t,V_(t-)). Compensation on any fixed nonzero annulus therefore
counts no source jumps whose receiving velocities satisfy TBC5.

But TBC3 forces exactly that receiving trace for every retained source
jump. Hence there are no source jumps in E on that annulus. Its
strictly positive lower intensity bounds their expected count below
by a constant times E's localized occupation. The occupation is zero.
Countable exhaustion proves TBC4.

The proof needs no special kinetic relation between X and V beyond
continuity of X. The kinetic stable assumptions enter when one pays
the source boundary condition using an actual spatial concentration
estimate, as next.

## TBC5. A thin-fractal-boundary corollary

Suppose that for almost every positive t the spatial marginal mu_t
satisfies, for some fixed beta>0 and finite C_t,

    mu_t(B_r(x))<=C_t r^beta,       0<r<=1, all x.      (TBC6)

For example the repository's inherited terminal projection power
estimate supplies this: a Euclidean ball is contained in the interval
of radius r in any one unit projection. No integrability of C_t in t
is required for the zero-set conclusion below.

If a deterministic Borel set S has Hausdorff beta measure zero, cover
it by balls of radii at most delta with sum r_i^beta arbitrarily
small. TBC6 gives mu_t(S)<=C_t sum r_i^beta, hence mu_t(S)=0.
Consequently TBC2--3 hold whenever, for almost every t and every J,

    H^beta(D^J_t union N^J_t)=0,
    N^J_t={x in int J:Leb_d(C^J_t(x))>0}.             (TBC7)

It is enough that the displayed sections have Hausdorff dimension
strictly less than beta. The sections may be uncountable fractal
sets; no countability or regulated representative is required. The
same conclusion holds if only their intersections with E_t have
Hausdorff beta measure zero.

In d=1, RPC is recovered by the countable indicator boundary and
finite regulated b-cluster fibers. In any dimension, a continuous
hyperplane field with nonzero continuous normal has null cluster
fibers locally, so a carrier with TBC7's thin spatial boundary is
excluded. More generally continuity is needed only off the thin
exceptional set and with locally controlled nondegeneracy there.

This does not settle a dense arbitrary Borel carrier. Its indicator
graph may have both labels over every spatial point, so D^J_t can
have full spatial dimension and full mu_t measure. Likewise an
arbitrary graph or hyperplane field may acquire a positive-measure
velocity fiber after taking its spatial closure. TBC2--3 identify
precisely the additional premises still required in those cases.
