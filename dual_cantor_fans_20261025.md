# Ordered transverse fans may all cross and still have no weighted overlap

Version DCF1, 25 October 2026. Author: `/root/compactness_rigidity`.
**Exact geometric diagnostic, self-checked; separate review requested.** This
note tests a proposed step in the two-extrema calibrated-path route. It is not
a kinetic solution or a full-target counterexample. In particular it does not
realize the two fans below as near-high and near-low contacts of one solution
with a small source.

## DCF1 — Every pair of curves crosses

Fix0<a<b, x_0>0, and compact Lebesgue-null sets

    C_+ subset[a,b],    C_- subset[-b,-a],

carrying nonatomic probability measures nu_+,nu_-. These can be affine copies
of a Cantor set and its Cantor probability. For v in C_+, w in C_-, define
backward spatial lines

\[
 X_v(q)=x_0-qv,\qquad Y_w(q)=-x_0-qw.              \tag{DCF1.1}
\]

Each fan is strictly ordered in its velocity parameter. Every pair intersects
at exactly one time

\[
 q(v,w)=\frac{2x_0}{v-w}\in[x_0/b,x_0/a].          \tag{DCF1.2}
\]

Choose a compact time interval I contained in(0,infinity) whose interior
contains[x_0/b,x_0/a]. Thus all pairwise crossings occur strictly inside the
same fixed observation window. There is no lack of topological crossings or
transversality: v-w>=2a.

## DCF2 — Their spacetime occupation measures are mutually singular

Let

\[
 \mu_+(E)=\frac1{|I|}\int_I\int_{C_+}
                  1_E(q,x_0-qv)\,\nu_+(dv)dq,
\]

\[
 \mu_-(E)=\frac1{|I|}\int_I\int_{C_-}
                  1_E(q,-x_0-qw)\,\nu_-(dw)dq.    \tag{DCF2.1}
\]

Let S_+ and S_- be the corresponding compact fan supports in I times R.
Each measure has mass one and is supported on its named fan. Nevertheless

\[
 \mu_+(S_-)=0,\qquad \mu_-(S_+)=0.                 \tag{DCF2.2}
\]

Indeed, for fixed v the condition(q,X_v(q)) in S_- is equivalent to

    2x_0/q-v in C_-.

The map q->2x_0/q-v is a smooth diffeomorphism on I with derivative bounded
away from zero and infinity. The inverse image of the Lebesgue-null set C_-
therefore has zero time measure. Fubini proves the first equality; the second
is identical. Consequently mu_+ and mu_- are mutually singular even though
EVERY line of one fan crosses EVERY line of the other.

The statement requires only that the receiving direction set of the opposite
fan be Lebesgue-null. It is not remedied by a positive Hausdorff dimension,
even one arbitrarily close to one. Singular measures with large dimension may
be used on both fans.

## DCF3 — The failure persists as vanishing overlap of smooth approximations

Take smooth compactly supported probability densities nu_{+,n},nu_{-,n}
converging weakly to nu_+,nu_-, respectively, with supports inside small
neighborhoods of the two velocity intervals. The corresponding occupation
measures mu_{+,n},mu_{-,n} have spacetime densities

\[
 m_{+,n}(q,x)=\frac1{|I|q}
             \nu_{+,n}((x_0-x)/q),
\]

\[
 m_{-,n}(q,x)=\frac1{|I|q}
             \nu_{-,n}((-x_0-x)/q).               \tag{DCF3.1}
\]

They converge weakly to mu_+,mu_-. Their common mass tends to zero:

\[
 \int_{I\times\mathbb R}\min(m_{+,n},m_{-,n})\,dq\,dx
                   \longrightarrow0.             \tag{DCF3.2}
\]

An elementary proof avoids any unproved density-limit statement. Because the
limiting probability measures are mutually singular and Radon, for every
epsilon>0 choose disjoint compact sets K_+,K_- carrying more than1-epsilon of
their respective masses. Choose disjoint open neighborhoods of these compact
sets. Weak convergence implies that each approximating measure puts at least
1-2epsilon in its corresponding neighborhood for all large n. Any common
submeasure then has total mass at most4epsilon. The largest common submeasure
has density min(m_{+,n},m_{-,n}), proving DCF3.2.

## DCF4 — The exact trace estimate that a crossing argument would need

The pairwise crossing measure is the pushforward of nu_+ times nu_- under
(v,w)->(q(v,w),X_v(q(v,w))). It has total mass one. For fixed v, its conditional
crossing-time distribution is the pushforward of nu_- by

    w -> 2x_0/(v-w).

This is a smooth bi-Lipschitz change on the fixed compact velocity intervals,
so a singular nu_- gives a singular conditional crossing-time distribution.
A Lebesgue-time integral of a nonnegative deficit along X_v cannot control its
values against that crossing-time measure without an additional trace estimate.
This is the precise reason a pointwise complementarity identity at crossings
does not follow from small time-integrated deficits on both fans.

For contrast, if nu_- had a density bounded by L, then for every fixed v this
crossing-time density would be bounded by C(a,b,x_0)L. A bounded nonnegative
cost A(q,X_v(q)) at crossings could then be charged to its ordinary time
integral along the high curve. Doing the same in the opposite direction, or
using a suitable uniform-integrability substitute, would turn a complementary
pointwise deficit into a positive total path cost. Such a uniform conditional
trace bound is not supplied by ordering alone.

## Scope for the actual research problem

SEB gives costs along actual contact-generated paths, and CPO orders those paths.
DCF refutes only the additional geometry-only inference that ordered transverse
fans with all pairwise crossings must have a uniformly positive weighted overlap.
It does not construct a common f whose upper and lower contact paths equal these
fans while satisfying the full equation with a small source. That same-solution
and small-source condition may impose a further restriction, and is the exact
place where a successful two-extrema argument must add new mathematics.

Likewise, introducing independent launch times can regularize straight-line
fans, but in the actual problem the subsequent paths depend on rough spacetime
coefficients/contact structure. Treating such curved paths as the straight lines
in DCF1 without controlling that dependence would reintroduce an unproved
transport approximation.
