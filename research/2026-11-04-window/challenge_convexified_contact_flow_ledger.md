# Convexifying a contact graph need not preserve its height ledger

Date: 2026-11-04. Author: `/root/core_challenge`, following matching
calculations with `/root/kinetic_regularization`.
Abbreviation: CFL. Status: elementary contact-geometry calibration.
It supplies no native classical field, kernel, or counterexample to
the exact Hölder target.

## CFL1. Every actual branch has zero loss

For M>0, consider the two-branch envelope

    H_M(t,x)=max{-Mt+Mx,-Mt-Mx}=M(|x|-t).

Associate velocities +1 and -1 with the respective maximizing
branches. The active velocity set is

    A(x)={1} for x>0,  A(x)={-1} for x<0,
    A(0)={-1,1}.

At a nonzero x the matching active transport derivative is zero:
`H_t+v H_x=-M+M=0`. At x=0, for EACH actual active velocity v,

    [H_M(t+h,hv)-H_M(t,0)]/h=0.

Thus the exact right-directional inequality used in NET holds with
zero loss along every actual branch. Starting at x=0, its extremal
Euler construction first chooses one of the two velocities. At the
next positive time it is on that side and must keep the same velocity.
The two resulting paths are `x(t)=t` and `x(t)=-t`, and both retain
`H_M(t,x(t))=0`.

## CFL2. The convexified flow has additional paths with an unbounded loss

The convexified differential inclusion permits `x'=0` while x=0.
It therefore permits a path waiting at zero for any time tau, then
departing on either branch. Along this path,

    H_M(t,x(t))=-M min(t,tau).

In particular the stationary convexified path loses height Mt even
though EACH matching extremal branch has zero loss. The issue is the
pairing of the branch gradient with its own active velocity:
convexification mixes velocities without preserving that pairing.

If one only allows loss at most a fixed C on a horizon T, independent
of M, a waiting path can have `tau<=C/M`. Its endpoint lies within
`C/M` of one of `-T,+T`. As M tends to infinity, the endpoints of
all these uniformly budgeted paths remain the two separated points.
The connected full differential-inclusion funnel therefore gives no
connectedness theorem for the paths that retain the required ledger.

The same failure appears in a smooth drift approximation. The field
`tanh(x/epsilon)` approximates the convexified graph, is smooth and
bounded by one, but its trajectory from zero is stationary and has
the same loss Mt. A generic continuous-selection or graph-approximation
theorem does not bound this loss uniformly in M.

## CFL3. A continuous parameter does not repair the budgeted correspondence

Introduce a velocity-center parameter c and a fixed B>0 through

    H_M(t,x,c)=|Mx+2Bc|-Mt-B(1+c^2).

This is the supremum of the two affine branches
`-Mt+Mxv-B(v-c)^2`, `v in {-1,1}`. Its active velocity is
`sign(Mx+2Bc)`, with both choices at the tie. Thus the instantaneous
active graph is monotone in c, as in a quadratic envelope.

From x=0, all c>0 select the endpoint +T and all c<0 select -T;
c=0 has the two extremal choices. Their matching-branch height is
preserved. The initial envelope values are bounded on any fixed
compact c interval independently of M. At c=0 the additional
intermediate endpoints in the convexified funnel again require
waiting and lose height M tau.

This does not disprove a native endpoint-coverage theorem. The two
affine branches have not been completed into a globally bounded
classical solution of the original nonlocal equation. In particular
the original source at intermediate receiving velocities is absent;
NWC and VWS show that precisely such source conditions can obstruct
rapid well branching. CFL only prevents importing a connectedness or
acyclicity theorem for an UNCONSTRAINED inclusion and then assigning
its extra paths the NET height budget.

For FLR, the remaining requirement is therefore a continuous or
acyclic approximation of the VIABLE finite-height correspondence,
with that height controlled by the original source. A set-valued
flow theorem without this additional ledger does not establish the
needed spatial finite-locus overlap.
