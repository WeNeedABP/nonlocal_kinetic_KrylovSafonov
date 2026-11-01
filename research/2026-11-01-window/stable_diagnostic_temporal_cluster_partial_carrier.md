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

