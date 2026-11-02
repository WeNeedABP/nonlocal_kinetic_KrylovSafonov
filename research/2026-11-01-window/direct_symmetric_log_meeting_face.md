# A symmetrized log contact removes the local meeting-face normal

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: proved local face lemma. It does not pay the initial/lateral
inflow boundary of the additional reflected branch.

## SLM1. Exact finite branch family

Work first in d=1 on the ordered spatial domain `Y=x0-x1>=0`.
Let `F_A=-log U_A`, `F_B=-log U_B`, with the complementary deficits
`U_A=1-f+delta`, `U_B=1+f+delta`. Choose two compact velocity bumps
phi_A,phi_B with disjoint ordered supports. Let P be a smooth spatial
and time penalty. Include BOTH branches in one global maximization:

    Q_A=F_A(t,x0,v0)+F_B(t,x1,v1)
            +log phi_A(v0)+log phi_B(v1)-P(t,x0,x1),

    Q_B=F_B(t,x0,v0)+F_A(t,x1,v1)
            +log phi_B(v0)+log phi_A(v1)-P(t,x1,x0).

If both assignments of deficit roles relative to the ordered velocity
supports are needed for a trial pair, include the second such pair of
branches as well. Every active branch is a classical weighted-log
expression near its contact, since its bump values are positive.
An active branch at a maximum of the finite family is itself globally
maximal among its admissible competitors.

## SLM2. A boundary maximum has an equal reflected copy

For all arguments where the two branches are defined,

    Q_B(t,x0,x1,v1,v0)=Q_A(t,x1,x0,v0,v1).           (SLM1)

At a meeting face x0=x1, swapping the velocities and switching the
branch therefore preserves the EXACT value. Both configurations
remain in the same ordered domain. Thus any boundary maximum has
an equally high copy with the velocities in the opposite order.
In particular one can choose the copy with `v0-v1<0`, the outflow
orientation needed by CLO. This is a new maximizing configuration;
it is not a relabeling of one prescribed backward trajectory.

The exact symmetry gives more. Suppose this is an ordinary spatial
face point, with all other spatial constraints inactive and with a
one-sided inward spatial neighborhood at the same time. In coordinates
`X=(x0+x1)/2`, `Y=x0-x1`, both maximizing branches satisfy
`partial_Y Q<=0`. SLM1 makes their two normal derivatives opposite.
Consequently BOTH normal derivatives are zero. The face is locally
glued as an interior contact by the reflected family.

At a time-interior or terminal-time contact the required time derivative
also has its correct sign. Hence the exact CLO transport lower bound
is legitimate at this face, and its same-position residual contradiction
applies when its height and source assumptions hold.

## SLM3. Precise geometric qualifications

The two branches must genuinely be included in the SAME global
maximization. One cannot add the reflected branch only after finding
a contact if its unaccounted values elsewhere might exceed that contact.
Their domains must likewise be included with the slot reflection.
Spatial penalties with moving centers can be paired exactly by
`P_B(t,x0,x1)=P_A(t,x1,x0)`; they agree on the meeting face.

The normal conclusion requires an actual spatial inward direction at
fixed time. At the temporal vertex of a wedge collapsing to Y=0,
that direction may not exist, and an initial-time maximum has no
backward-time derivative inequality. SLM2 does not supply either one.
For higher dimensions the same local normal calculation applies at
a full common-position point with an admitted ordered normal and
its reflected comparison geometry; a single scalar projection meeting
does not by itself make the two physical positions equal.

## SLM4. The reflected branch carries a real inflow obligation

The local face repair does not complete a comparison domain. If the
original branch's prescribed spatial centers follow its velocities,
the slot-reflected branch follows the reflected velocity assignment.
The original branch may be excluded on a past ordered face while the
reflected branch is correctly ordered there and remains admissible.
Using unreflected spatial centers instead gives that branch a new
transport-penalty mismatch, which must be explicitly paid.

There is an elementary invariant reason. A smooth barrier with positive
`T_pair P` along an outward branch increases along its forward
characteristic. The backward characteristic from an interior point
of that branch travels away from the meeting face and reaches some
other inflow boundary. Its initial/lateral barrier value therefore
cannot simultaneously exceed the terminal value merely by the same
positive-transport construction. That inflow datum cannot be removed
by local velocity placement or by the meeting-face symmetry.

Thus SLM supplies a valid local shared-solution improvement over a
fixed-label contact. Any full oscillation proof must still bound the
reflected branch on its actual inflow and handle any temporal vertex.
No Holder conclusion is drawn from this face lemma alone.
