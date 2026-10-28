# One actual CDF-rank trace condition would exclude the Borel label

Date: 2026-10-28. Author: /root/label_rigidity.
Status: exact conditional bridge. The rank trace premise below is unpaid.
No ordinary-coordinate density of the spatial law is assumed.

## RTB1. The precise missing premise

Consider a one-dimensional square-integrable kinetic martingale X'=V on
an open time interval I, with cadlag V and continuous X. Suppose every
deterministic-time spatial law on I is nonatomic and has full support.
Let an initial nontrivial binary tag satisfy I_tag=chi(t,X_t), dt times P
almost everywhere, and suppose each tagged spatial law has full support
at one good deterministic time. The actual bounded-jump stable class has
the stated support and atomlessness properties by TFS and MRE.

Put F(t,x)=P(X_t<=x) and define the ACTUAL rank path

    M_t=F(t,X_t).

The additional trace premise is:

    M is locally absolutely continuous almost surely, and
    E integral_J 1_(M_t in K) |M_t'|dt <infinity          (RTB1.1)

for every compact time interval J inside I and compact rank interval
K inside (0,1). Then V must be constant on I. Consequently (RTB1.1)
would exclude the LSP label in the actual stable class, whose quadratic
variation rate is strictly positive.

This is a condition on the actual CDF composition, not on a weak limit
of artificially reset or observed paths. Finite crossing counts or BV
rank paths alone do not imply it.

## RTB2. The total rank current is zero

Continuity of X and atomlessness at every deterministic time make F
jointly continuous: if (t_n,x_n)->(t,x), the indicators
1_(X_(t_n)<=x_n) converge almost surely outside {X_t=x}, which is null.
Thus M is a continuous actual path. Each F(t,.) is continuous and strictly
increasing, and the probability-integral transform makes M_t uniform on
(0,1) for every t in I.

By (RTB1.1), the signed rank-current measure

    J(dt,dm)=E[M_t' delta_(M_t)(dm)]dt

is locally finite on I times (0,1). It is absolutely continuous with
respect to dt dm because the rank occupation itself is dt dm. Write its
density as J(t,m), with the same letter.

For any psi in C_c^infinity((0,1)), choose the bounded primitive
Phi(m)=integral_0^m psi(z)dz. The AC path chain rule is integrable by
(RTB1.1). Since the rank marginal is uniform, E Phi(M_t) is constant,
so

    integral psi(m) J(t,m)dm=0

for almost every t. A countable determining family of psi gives

    J(t,m)=0 for dt dm-almost every (t,m).              (RTB2.1)

Using a primitive that is constant near both endpoints avoids any
unproved flux boundary condition at ranks zero and one.

## RTB3. Exact spatial visibility freezes the tagged rank laws

The inverse Q(t,m) of F(t,.) is jointly Borel, as can be seen by writing
its sublevel sets using rational x. Hence

    theta(t,m)=chi(t,Q(t,m))

is Borel and binary, and I_tag=theta(t,M_t) dt times P-almost everywhere.
The tagged rank-current density is therefore theta*J, which is zero by
(RTB2.1). Apply the same integrable chain rule to I_tag Phi(M_t).
The tagged rank distributions are constant in t for almost every t.
At one good time, exact visibility and the uniform total rank law show
that they have densities theta_*(m) and 1-theta_*(m) for one fixed binary
Borel theta_*.

Full spatial support of both tagged laws at that time, together with
the strictly increasing CDF, gives positive Lebesgue mass to both rank
colors in every nonempty rank interval. Moreover

    I_tag=theta_*(M_t), dt times P-almost everywhere.

If an AC rank path were nonconstant, its range on some compact time
interval would contain a nonempty open rank interval. The image of its
bad-time null set is Lebesgue null. Thus almost every rank in that range
would have the path's fixed color, contradicting the preceding positive
mass of the other color. Therefore M is constant along almost every path.

## RTB4. Martingale contradiction and relation to the proved CDF criteria

At any deterministic t0 in I, the constant rank is F_t0-measurable.
At later deterministic times X_t=Q(t,M); continuity reconstructs the
entire future path from a countable dense set of such evaluations.
Its right derivatives V_t are consequently F_t0-measurable. The
martingale property forces V_t=V_t0, and then cadlag paths and an
exhaustion of I give constancy throughout I.

CBL/CDI prove a sufficient integrability regime for this mechanism by
ordinary-coordinate CDF commutators; their direct tagged-current argument
also handles spatially local bounds without assuming the global expected
rank-variation condition in (RTB1.1). RTB isolates the more intrinsic
probabilistic premise that could replace those density bounds.

The actual pair estimates in `pair_crossing_rank_trace_budget.md` and
`pair_crossing_fractional_position_rank_regularity.md` do not currently
prove (RTB1.1). The singular free-ridge diagnostic there has finite pair
crossings but singular-BV rank variation. A successful continuation must
control conditional crossing-time concentration or an equivalent actual
CDF trace, rather than only its total variation or fractional modulus.
