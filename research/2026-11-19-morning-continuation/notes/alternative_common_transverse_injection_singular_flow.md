# A common noncrossing flow can make transverse continuous injection singular

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **CIS32**, version 1.
Status: explicit Borel common-semiflow countercalibration in one spatial
dimension. It disproves a proposed qualitative one-injection absolute
continuity lemma. It is not a kinetic stable-law construction or a
two-color invariant-domain example.

COS32 already excluded a uniform one-switch overlap bound by smooth
common-flow examples. The question tested here is weaker: does a
continuously injected family of births on a transverse curve necessarily
create SOME spacetime absolutely continuous occupation under one common
bounded-speed, order-preserving target semiflow? The answer is no for
Borel semiflows with the usual path and noncrossing properties.

## 1. An instantaneous rounding flow with bounded path speed

Fix C=8. For every integer n put delta_n=2^(-n) and

    I_n=[C delta_n/2,C delta_n],      G_n=delta_n Z.

The intervals cover the positive y axis, with adjacent endpoints.
On the interior of I_n define the scalar Borel field

    r(y,u)=0 if u in G_n,       r(y,u)=-1/C otherwise.       (CIS1)

Choose the sticky forward solution at each grid point. More precisely,
within this stage the selected map from s to y, s<=y in I_n, is

    R_n(y,s,u)=k delta_n
                 +max(u-k delta_n-(y-s)/C,0),
    k=floor(u/delta_n).                                    (CIS2)

These maps are Borel, order preserving, and satisfy the stage
semigroup law. Every selected path has derivative r almost everywhere,
stops upon reaching its grid point, and has speed in [-1/C,0].
At a grid point the differential equation may admit additional
nonsticky solutions; only the stated single consistent selection is
used. Values at the countably many stage boundaries have no effect
on the path equation.

For 0<s<y, concatenate the finitely many stages between s and y.
This defines one common forward semiflow R(y,s,u). To define its
entrance at y=0 explicitly, take y in I_n, abbreviate delta=delta_n,
and write

    k=floor(u/delta),
    b=floor(2u/delta)-2k in {0,1},
    F_y(u)=k delta+b(delta-y/C),      F_0(u)=u.             (CIS3)

At y=C delta/2 this is the downward rounding to (delta/2)Z.
At y=C delta it is the downward rounding to delta Z. Adjacent
stage definitions therefore agree. For each initial u the path is
continuous and piecewise affine, with slopes 0 and -1/C; also

    0<=u-F_y(u)<=y/C.                                      (CIS4)

Thus F_y(u)->u uniformly as y decreases to zero, and the entire path
on [0,infinity) is 1/C-Lipschitz. The infinitely many stages near zero
introduce neither a jump nor an unbounded path speed.

The exact compatibility relation is

    R(y,s,F_s(u))=F_y(u),     0<s<=y.                       (CIS5)

It follows directly from (CIS2) on the current stage, then from the
nested grids at later stages. Consequently defining R(y,0,u)=F_y(u)
extends the same semiflow to all starting heights s>=0. It is a
single selection for all starting points, not a family chosen after
observing an immutable label or the birth value.

For each y>0, however, the range of F_y is countable:

    F_y(R) subset G_n union (G_n+delta_n-y/C),  y in I_n.   (CIS6)

Every absolutely continuous distribution of initial u is therefore
sent to an atomic distribution at every positive y. This does not
contradict bounded path speed; the selected maps need not be
continuous in the initial point.

## 2. Turn the rounding coordinate into a genuine transverse flow

Use physical time t and space x. Set

    y=x+t,       c=1/2,       u=t-cy.

The incoming curve is x_-(tau)=-tau, so it is exactly the boundary
y=0, and its speed is -1. A birth at time tau on this curve is
continued into y>0 by

    t(y;tau)=cy+F_y(tau),       x(y;tau)=y-t(y;tau).         (CIS7)

For every tau the first map is continuous, strictly increasing, and
has derivative in [c-1/C,c]=[3/8,1/2] almost everywhere. It begins
at t(0;tau)=tau and tends to infinity. Hence it has a unique inverse
y(t;tau) for t>=tau. The resulting physical path is Lipschitz and

    dx/dt=1/(c+r(y,u))-1 in [1,5/3]                        (CIS8)

almost everywhere. It is uniformly transverse to the incoming speed
-1.

The field is one explicit Borel function on the half-plane y>0:

    b_+(t,x)=1/[c+r(x+t,t-c(x+t))]-1.                      (CIS9)

For any starting point (t0,x0) with y0=x0+t0>0, define
u0=t0-cy0 and replace F_y(tau) in (CIS7) by R(y,y0,u0).
The same increasing-time inverse then gives its selected trajectory.
For y0=0 use (CIS7); for y0<0 set b_+=1 until the path reaches y=0,
and then continue by that same selection. This defines a Borel common
physical-time semiflow on the entire plane. Borel measurability of
the inverse follows by testing it against rational y levels.

The semiflow law follows from (CIS5) and the corresponding law at
positive initial heights. If two selected physical paths meet, their
futures coincide because both restart from the identical (t,x).
Continuity then forbids crossing and later separating. Thus the
construction has precisely the one-dimensional order and coalescence
property available from a common semiflow. A discontinuity in its
initial-point map is not a violation of that property.

## 3. The entire continuously injected occupation is singular

Inject births at rate d tau on 0<tau<1, and retain each continuation
for a physical duration H>0. Its spacetime occupation is

    nu(A)=int_0^1 int_tau^(tau+H)
                 1_A(t,x(t;tau)) dt d tau.                (CIS10)

It has total mass H. For t>tau its point satisfies y>0. By (CIS6)
and (CIS7), when y in I_n it lies on one of the lines

    t=cy+k delta_n,
    t=(c-1/C)y+(k+1)delta_n,      k in Z.                  (CIS11)

The union over n,k is countable and has zero two-dimensional Lebesgue
measure in (t,y). The invertible affine map (t,y)->(t,x=y-t) preserves
null sets. Hence ALL the positive-age occupation in (CIS10) is carried
by one spacetime null Borel set. It is purely singular, with no
absolutely continuous component at all.

The input is a full continuous range of physical receipt times on a
uniformly transverse curve. Every output uses the same target field
and the same semiflow. Neither an initial-point continuity assumption
nor a density assumption has been inserted.

## 4. Relation to one genuine switching experiment

Take two common mode fields b_-=-1 and b_+ from (CIS9), with positive
constant Poisson switching rates. Start at (t,x)=(0,0) in mode minus.
Until its first switch the path is the incoming curve x=-t. The first
receipt time has an ordinary exponential density. On histories with
one switch and no second switch before observation, its plus motion
is exactly (CIS7). Reweighting the birth parameter by the positive
first-switch/no-further-switch density does not change the null
carrier in (CIS11). The one-switch post-receipt occupation is therefore
a genuine singular component of this one common switching experiment.
Equivalently, stop the experiment honestly at the second switch; all
of its occupation is supported on the incoming curve and (CIS11).

This construction DOES NOT show that the full unstopped switching
experiment has singular occupation. In fact it has a simple source of
absolute continuity after the second switch. Conditional on any first
receipt, its plus path has dy/dt in [2,8/3]. The second receipt time s
therefore produces an absolutely continuous distribution of y_s on
each positive holding interval. Once mode minus resumes, y=x+t is
constant. The map (s,t)->(t,y_s), for t>s before a third switch, has
nonzero Jacobian dy_s/ds almost everywhere. The independent positive
holding-time density gives a nonzero spacetime absolutely continuous
component. This explains exactly why the example does not refute an
all-history communication theorem.

## 5. The remaining native question

The proposed implication

    one common bounded-speed noncrossing semiflow
    + continuous transverse injection
    => some AC spacetime occupation

is false without additional structure. A proof for the kinetic research
problem must use more than these one-injection hypotheses: for example
the whole repeated-switch history, stronger regularity of the selected
flow, or the original native source and finite-height restrictions.

No fields F_0,F_1 satisfying the native complementary source ledger
have been constructed here. The chosen drift is not the original
kinetic relation X'=V with an actual full stable velocity law. The
example therefore does not refute ZDH16's desired original-position
communication statement or the authoritative Holder target.
