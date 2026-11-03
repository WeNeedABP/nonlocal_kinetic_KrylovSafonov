# A martingale rational-route version of the two-cone diagnostic

Date: 2026-11-03. Author: /root/communication.
Status: new auxiliary construction; independent audit requested.

This strengthens TFC's routing mechanism to a genuine velocity
martingale at every intermediate history. It remains OUTSIDE the
target: the additional routing corrections occur at predictable
rational times and generally have asymmetric centered two-point laws.
They have no absolutely continuous stable compensator or lower floor.
The genuine distinguished Poisson source itself stays diffuse and even.

The construction shows that adding the martingale property alone to
TFC's geometric premises still does not force descendant overlap.
The complete original jump-characteristic hypotheses must be used.

## MRT1. Rational times, superlacunary grids, and a rounding kernel

For each birth time s, use TFC's Borel rational times

    t_n in (s+2^(-n-1), s+3*2^(-n-2)),       n>=0,

selected as the first acceptable rational in a fixed enumeration.
They decrease to s. Put Delta_n=t_n-t_(n+1). Then

    2^(-n)/8<Delta_n<2^(-n)/2,                       (MRT1)
    1/2<Delta_(n-1)/Delta_n<8       for n>=1.

Fix a small positive rational epsilon, and use the rational grids

    e_n=epsilon*2^(-n^2-2n-20),
    d_n=e_n/Delta_n.                                (MRT2)

For a real z and an independent uniform U in (0,1), define

    R_e(z,U)=e[floor(z/e)+1_(U<=z/e-floor(z/e))].

This randomized rounding has

    R_e(z,U) in e Z,
    |R_e(z,U)-z|<=e,
    E R_e(z,U)=z.                                   (MRT3)

For the SAME U it is nondecreasing as a function of z. Consequently

    P(R_e(z,U)!=R_e(z',U))
                         <=min(1,|z-z'|/e).          (MRT4)

For |z-z'|<=e this follows by measuring the corresponding interval
of uniform thresholds, including a possible intervening grid boundary;
for larger differences the bound is trivial.

The source data are (s,y,v). Take independent uniforms U_0,U_1,...,
independent of the past and of every future distinguished Poisson
event. They will be REVEALED one by one at their routing vertices,
not all at the birth.

## MRT2. Finite entrances from a fine rational vertex

For an integer N>=2, initialize at t_N by deterministic rational
approximations

    p_N^[N] in e_N Z,
    |p_N^[N]-[y+v(t_N-s)]|<=e_N,

    q_N^[N] in d_N Z,
    |q_N^[N]-v|<=d_N.

Nearest lower grid points give one Borel choice. For k=N-1,...,0
recursively set

    p_k^[N]
      =R_(e_k)(p_(k+1)^[N]+Delta_k q_(k+1)^[N],U_k),

    q_k^[N]=(p_k^[N]-p_(k+1)^[N])/Delta_k.           (MRT5)

Here q_k is the velocity on [t_(k+1),t_k). It is chosen at
t_(k+1), after seeing the incoming q_(k+1), by revealing U_k.
The conditional mean is exactly

    E[q_k^[N] | all finer-index coins]
                                         =q_(k+1)^[N].      (MRT6)

The increments obey the deterministic bound

    |q_k^[N]-q_(k+1)^[N]|<=d_k.                     (MRT7)

Every p_k^[N] and q_k^[N] is rational. The finite construction is
only an entrance approximation from t_N. It is not asserted to
start at the exact position y at s; that is established by its
infinite-entrance limit below.

## MRT3. Adjacent finite entrances coalesce with summable failure

Couple the N and N+1 constructions by using the same U_k whenever
both use that coin. At index N, comparison with the common ballistic
point and velocity, using MRT1--3, gives for an absolute C

    |p_N^[N]-p_N^[N+1]|<=C e_N,
    |q_N^[N]-q_N^[N+1]|<=C d_N.                     (MRT8)

For example the N+1 construction reaches t_N from its seed with
a velocity rounding error at most d_N; the smaller seed errors
are bounded using Delta_N/Delta_(N+1)<8. Thus the constant in
MRT8 is uniform in s,y,v,N.

At the next coarser step, the two predicted positions differ by
at most C e_N. Conditional on the finer coins, MRT4 therefore gives

    P(p_(N-1)^[N]!=p_(N-1)^[N+1])
                                      <=C e_N/e_(N-1).     (MRT9)

If these positions agree, the two q_(N-1)'s differ only because
the preceding p_N's differ. Hence their next predicted positions
differ by at most

    C e_N Delta_(N-2)/Delta_(N-1)<=C e_N.

The fresh shared coin U_(N-2) gives a further failure probability
at most C e_N/e_(N-2). If BOTH p_(N-1) and p_(N-2) agree, then
q_(N-2) agrees too, and all subsequent coarser states agree exactly.

It follows that, for any k<=N-2,

    P((p_k^[N],q_k^[N])!=(p_k^[N+1],q_k^[N+1]))
       <=C[e_N/e_(N-1)+e_N/e_(N-2)]
       <=C*2^(-2N-1).                               (MRT10)

The series over N converges. For each fixed k, Borel--Cantelli
therefore implies that (p_k^[N],q_k^[N]) is eventually CONSTANT
as N tends to infinity. A countable intersection gives this
simultaneously for every k. Write the limits p_k,q_k.

This is stronger than subsequential weak compactness. It gives an
explicit limit from the same coin array, without selecting a
parameter-dependent subsequence or a measurable weak solution.

Every finite construction is jointly Borel in (s,y,v,U). Taking
the coordinatewise limit on its Borel convergence set, and choosing
an arbitrary fallback on its complement, gives a jointly Borel
entrance. MRT10 is uniform in the source data, and the failure
set has probability zero for EACH fixed source triple. It remains
null when those triples are themselves random, by conditional
integration.

## MRT4. The exact path and its prescribed right tangent

MRT7 and the superlacunary grids imply

    |q_k-v|<=sum_(j>=k)d_j
             <=C epsilon 2^(-k^2-k-17)
             <=C epsilon 2^(-k).                    (MRT11)

The same bound holds in the approximants, up to their last seed
error. The ratio of successive upper bounds for d_j is at most
1/4, so the displayed tail bound is elementary.

Define Y by linear interpolation through all (t_n,p_n), set Y_s=y,
and extend beyond t_0 along the final segment with slope q_0.
For t in [t_(k+1),t_k), set V_t=q_k, using the next segment's
right-continuous value at a vertex, and put V_s=v.

The limiting positions converge to y as t_n decreases to s.
Indeed the finite chains satisfy

    p_n^[N]
       =p_N^[N]+sum_(j=n)^(N-1) Delta_j q_j^[N],

and their seed positions and velocities converge to the specified
ballistic initial data. MRT11 bounds the remaining errors by the
integral of C epsilon (t-s). Passing to the stabilized limit yields

    Y_t=y+int_s^t V_r dr,                            (MRT12)
    lim_(t downarrow s)V_t=v,
    |V_(s+u)-v|<=C epsilon u,
    |Y_(s+u)-y-uv|<=C epsilon u^2                   (MRT13)

for sufficiently small u, with the corresponding uniform
O(epsilon) velocity bound on the entire route.

The routing velocity has summable jump variation, since
sum_k d_k<infinity. It is cadlag and pure jump. At positive ages
away from the countable vertices, its graph is a rational affine
line

    Y_t=q_k t+b_k,       b_k=p_k-q_k t_k in Q.       (MRT14)

The limiting birth position and velocity need not be rational.

## MRT5. This velocity is a martingale in its actual route filtration

In the infinite entrance, p_(k+1),q_(k+1) are measurable with respect
to the finer coins (U_j)_(j>=k+1), whereas U_k is independent of those
coins. Eventual stabilization preserves the exact transition MRT5.
Thus

    E[q_k | (U_j)_(j>=k+1)] = q_(k+1).               (MRT15)

Reveal U_k at t_(k+1). On every interval between vertices V is
constant. At each vertex its conditional jump mean is zero by
MRT15. The entire route is bounded by |v|+C epsilon, and its right
limit at s is v. Equivalently one may pass the finite entrance
martingale identities using bounded convergence and then increase
the finite past sigma-fields. Therefore

    E[V_t | route history through r]=V_r,
                         s<=r<=t<infinity.          (MRT16)

The right-continuous germ at the birth does not expose the entire
coin array. It lies in the independent tail sigma-field of the
uniforms, which is trivial up to null sets. Hence conditioning on
the original birth history preserves MRT16. In particular the
two birth-conditioned means

    E[V_(s+u)|birth]=v,
    E[Y_(s+u)|birth]=y+uv

are consequences of a full martingale property, rather than a
substitute for it.

The predictable routing jumps are CENTERED. Except at special
rounding fractions their two possible increments have unequal
magnitudes and unequal probabilities. They are generally not
increment-even. No statement about the target's full row symmetry
has been inferred from their conditional mean zero.

## MRT6. Repeat the genuine even source and keep all actual futures

Use the same independent rate-lambda Poisson process and source marks
as TFC:

    Gamma(dw)=1/2 1_[2,3](w)dw+1/2 1_[-3,-2](w)dw.

Initially Y=V=0. At every actual source s, jump by its genuine
mark W_s, then start a fresh MRT route from (s,Y_s,V_(s-)+W_s).
Stop the old route at this actual event. Use a fresh independent
uniform array for the new route and reveal its coins only at their
designated vertices.

The future source process is never revealed by these arrays or
by the routing rule. Its compensator remains exactly
lambda dt Gamma(dw), before and after every previous source.
The next Poisson event almost surely avoids the countable rational
routing times. The position concatenation is continuous and obeys
X'=V after adding the fixed offset below.

Every old route stopped at the next source is a martingale segment.
The new source increment has conditional mean zero, and the next
route has that actual POSTvelocity as its initial value. Pasting at
the finitely many source stops therefore makes V a genuine
martingale on every finite horizon. The bound

    sup_(t<=T)|V_t|<=3N_T+C epsilon N_T

pays all its supremum moments and justifies the localization/pasting
passage. The routing total variation is also bounded by
C epsilon N_T. The source and routing paths are the actual paths
used in every descendant population; no future is replaced.

## MRT7. The same Frostman graph and two actual singular cone laws

Add an independent standard two-digit base-16 Cantor variable A,
and set X=A+Y. Neither the dynamics nor the routing uses A.
TFC's proof therefore gives at every deterministic time

    sup_x P(|X_t-x|<=r)<=C r^(1/4),      0<r<=1.     (MRT17)

Its difference set C-C is null. Outside the deterministic null set

    union_(q!=q', b,b' rational)
       {t:(q-q')t+(b-b') in C-C},

rational affine carriers C+qt+b of different slopes are disjoint.
MRT14 consequently supplies a Borel whole ordinary graph

    V_t=u(t,X_t)       dt dP-almost everywhere.      (MRT18)

There is no graph assertion at genuine source POSTinstants.

Now retain the same predictable incoming core |V_pre|<=1/4 and a
compact buffered birth region, and split the source by mark sign.
Its two actual birth measures agree, including PREhistory and
absolute mark. For sufficiently small epsilon, MRT11 keeps the
positive true descendants above 3/2 and the negative descendants
below -3/2 until their next genuine source, fixed-age stop or
buffer exit. All those faces are retained.

Their genuine physical normal currents have exactly

    div J_+ = beta-epsilon_+,
    div J_- = beta-epsilon_-.

Their ordinary occupations are dominated by the same original
base law, by the finite-count argument in TFC. MRT18 and the
separated velocity cones make those occupations mutually singular.
Thus the non-overlap conclusion of TFC survives the added
martingale property at every actual intermediate history.

## MRT8. The decisive remaining target failures

This construction has all of the following at once:

- repeated actual fixed-rate diffuse even source marks;
- a genuine cadlag pure-jump velocity martingale and X'=V;
- uniform every-time spatial Frostman bounds and finite moments;
- a whole ordinary Borel velocity graph;
- equal positive/negative source births, true cone currents and
  stopping faces, dominated original descendants;
- mutually singular occupations of the opposite descendants.

It does NOT have the target's original jump characteristics.
All additional routing vertices are rational deterministic times.
Nontrivial corrections therefore put jump mass on a countable
predictable time set, which a dt absolutely continuous compensator
cannot do. Their centered two-point laws are generally asymmetric,
and no stable lower floor is present. These failures are explicit;
the construction is neither a full-row counterexample nor a
classical-solution counterexample to the Holder target.

This narrows the two-cone route's logical obligation. The facts
"martingale velocity, diffuse even distinguished source, genuine
normal cone currents, common births and descendant domination"
still do not alone force overlap. A successful argument must use
the COMPLETE absolutely continuous increment-even stable
characteristics, or another actual feature excluded here.

## Supporting versions and provenance

TFC: pairing_two_cone_fertility_geometric_countermodel.md,
955105c3edf959b24dbea591bf27056f69a9e8e4.
Its independent audit is
communication_audit_two_cone_geometric_model.md,
2a15c80053298657aca42274b2f396c09c588598.

TFC supplies the rational-route/Cantor-offset geometry, repeated
source, and the final cone/current argument. The new work here is
the forward unbiased rounding, the summable two-step coalescence
proof of its Borel infinite entrance, and the genuine intermediate-
history martingale property. This does not replace the frozen
nonmartingale TFC note.

PEC: ../2026-11-02-window/direct_paired_even_source_currents.md,
f8dd41d1682ea3719c062cbb7f69eeb4091239cd, for the actual paired-current
interface whose missing geometric inference is being tested.
