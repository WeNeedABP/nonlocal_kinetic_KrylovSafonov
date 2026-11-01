# A partial carrier extension using temporal graph clusters

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: conditional corollary of the EXACT TGC1--4 theorem and its
hyperspace construction, pending TGC's independent audit. The argument
below reconstructs the additional partial-carrier step explicitly.
SPC and DSE have separately been reconstructed without a gap.

## PTC1. Statement

Work in one position and one velocity dimension under TGC/SFG's actual
cadlag kinetic-path assumptions and annular lower/upper bounds.
Let E be a deterministic Borel spacetime set whose GIVEN indicator has
a continuous separate factorization

    1_E(t,x)=Phi_E(A_E(t),B_E(x)),

with Borel factors into separable metric spaces and continuous Phi_E.
Let b be a GIVEN finite jointly Borel field satisfying only

    1_E(t,X_t)[V_t-b(t,X_t)]=0 for dt dP-almost every (t,omega).

The graph b is not required to have a continuous separate factorization.
For a compact time interval J, form its actual compact temporal graph
Gamma_x and finite fiber C_b(t,x) exactly as in TGC2--3.

Then at occupation-almost every (t,x,v) with (t,x) in E and v!=0,

    (v-R_*,v+R_*) subset C_b(t,x).                    (PTC1)

If, for Lebesgue-almost every x, the GIVEN section t->b(t,x) has finite
left and right limits at each interior time, its cluster fiber is at
most {b(t-,x),b(t,x),b(t+,x)}. Therefore

    E integral 1_E(t,X_t)1_(V_t!=0)dt=0.              (PTC2)

If the same actual law also satisfies DSE's drift-free pure-jump stable
upper hypotheses, DSE2 removes V=0 and the entire E occupation is zero.
All conclusions are local on compact interior time intervals.

## PTC2. The right-side carrier density is the only added premise

Use TGC's fixed spatial null set for its hyperspace Borel version and
approximate Hausdorff continuity. Add SPC's fixed spatial null set for
B_E and fixed time null set for A_E. Annular jumps at nonzero prevelocity
avoid all these exceptional sets by the same area-formula/compensation
argument. This does not alter b at a point sampled by occupation.

Consider an actual jump tau with (tau,X_tau) in E, nonzero prevelocity
and nonzero postvelocity. Right continuity makes X bi-Lipschitz on a
sufficiently short RIGHT interval. The approximate continuity of A_E
at tau and of B_E at X_tau transfers to the composition on that side.
As its indicator value at the jump equals one,

    {u>tau:(u,X_u) in E}

has density one at tau from the right. No same-sign requirement on the
two velocity limits is needed for this right-sided statement.

Intersect this density-one set with the Hausdorff-good spatial inverse
images used in TGC3 and with the full-time set on which the partial graph
identity holds. There are u_m decreasing to tau such that

    (u_m,X_(u_m)) in E,
    V_(u_m)=b(u_m,X_(u_m)),
    d_H(GammaBar_(X_(u_m)),GammaBar_(X_tau))->0.

The actual cadlag limit and closedness of GammaBar then give
V_tau in C_b(tau,X_tau), exactly as in TGC5. Thus the receiving
trace statement remains valid even though the graph identity is
known only on E.

## PTC3. Predictable source compensation and scope

Insert the additional predictable factor 1_E(t,X_t) in TGC6.
It is predictable because X is continuous and E is deterministic Borel.
The actual post-jump trace excludes its receiving complement on every
finite annulus. Lower activity and closedness of the receiving fiber
then give PTC1 at E occupation with nonzero velocity. The regulated
temporal-section assumption gives PTC2; DSE gives the final zero-speed
removal only under its explicitly stronger actual-law assumptions.

This corollary never discards x-dependent null temporal sections or
replaces b by a temporal equivalence class. It uses TGC's given-version
closed graph, with exactly the representative qualification recorded
there. An arbitrary jointly Borel carrier E does not acquire the
needed right-side density-one property from ordinary Borel return in
probability. That case remains outside the proof.

Compared with SPC, the carrier class is unchanged, while the graph
class now includes all the regulated temporal sections covered by
TGC, whether or not a continuous separate evaluation factorization
is available.

## PTC4. An alternative carrier class with regulated spatial sections

The carrier's continuous separate factorization can instead be replaced
by the following independent set of hypotheses:

- for Lebesgue-almost every t, the GIVEN indicator x->1_E(t,x) has
  finite left and right limits everywhere locally;
- Law(X_t) has no atoms for Lebesgue-almost every t in the strip.

The second condition holds for the actual target stable class by the
inherited terminal projection concentration theorem. Retain exactly
the same temporal graph-cluster hypotheses on b as above; in particular
b need not have regulated spatial sections. Then PTC1--2, and the full
zero-occupation conclusion after DSE, remain valid.

The required carrier-return input is RPC2--4 of
`carrier_packing_regulated_spatial_partial_carrier.md`, frozen Git blob
`f7387a79a9d067257542812a1a72a089f3fd444a`, independently audited in
`direct_regulated_partial_carrier_audit.md`. Its argument is logically
independent of RPC's separate spatial regularity hypothesis on b:
only the compact spatial graph of 1_E is used in RPC2--4 before the
paragraph introducing the graph B_t of b.

Here is the exact interface. The spatial discontinuity set of the
regulated indicator is countable at each retained t. Fixed-time
position atomlessness makes its occupation zero, and annular
compensation excludes source jumps there. The compact indicator-graph
field is approximately Hausdorff continuous at almost every time;
all jumps avoid the deterministic exceptional time set. At any
remaining source jump in E, its indicator graph fiber is the singleton
{1}. Compactness and continuity of X force actual future return to E
on a set of right density one, as RPC4 proves.

Independently, TGC's temporal graph field of b has one fixed spatial
exceptional null set. Nonzero prevelocity source jumps avoid it by the
area formula and compensation. At nonzero postvelocity, right local
bi-Lipschitz behavior of X transfers its approximate Hausdorff
continuity to a density-one set of future times. Intersect that set
with the just-proved carrier-return set and the full-measure actual
partial graph identity. This yields the same receiving trace
`V_tau in C_b(tau,X_tau)` used in PTC2. The compensation and closed-
fiber argument of PTC3 is unchanged.

Thus spatially regulated carrier indicators can be paired with
temporally regulated graph sections, without either kind of temporal
regularity for E or spatial regularity for b. This is still a proper
carrier class; an arbitrary spatial indicator can have both cluster
labels at every source point, so its boundary cannot be removed by
position atomlessness alone.

