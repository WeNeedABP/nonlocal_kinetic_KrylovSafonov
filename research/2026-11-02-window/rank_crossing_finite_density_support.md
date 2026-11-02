# Actual crossing traces on the finite spatial density set

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate; independent reconstruction requested.
The argument uses actual upper activity and right-continuous velocities.
It does not identify the ordinary graph on the remaining singular trace.

## FDC1. Exact actual-law scope and the measure

Let (X,V) be a scalar actual kinetic law on [s,T], with continuous X,
X'=V, and cadlag V. Assume the actual increment-even predictable jump
row has the stable upper bound of PCT/CPT, no continuous velocity
martingale, and zero symmetric-truncation drift. Arbitrary dependence
on the actual past is permitted. No lower floor or velocity moment is
needed for FDC1--5.

Take two independent copies. Write D=X-X', W=V-V', and f_t=Law(X_t,V_t),
mu_t=Law(X_t). For B>=1 let

    A_B={sup_[s,T] |V|<=B and sup_[s,T] |V'|<=B}.

This is only a restriction of the nonnegative crossing measure; no
restricted process is claimed to solve the original martingale problem.

For an interior Borel base set E define

    zeta_B(E)=E[1_(A_B)
       sum_(tau in (s,T): D_tau=0, W_tau>0)
                      W_tau 1_E(tau,X_tau)].          (FDC1)

These are the actual right-moving visits of CPT2, including their
right velocity convention. CPT4 makes zeta_B finite. The visits with
speed at least 1/n are countable (indeed locally finite pathwise);
CPT's stopping-time enumeration makes the weighted sums measurable.
The opposite orientation has the identical conclusions by exchange.

Define the finite upper spatial density set

    G={ (t,x):
          limsup_(r down to0) mu_t([x-r,x+r])/(2r)
                                                   <infinity }. (FDC2)

The first conclusion is

    zeta_B restricted to G << dt dx.                 (FDC3)

Under the WHOLE ordinary graph hypothesis

    V_t=b(t,X_t) for dt dP-almost every (t,omega),

the stronger conclusion is

    zeta_B(G)=0.                                     (FDC4)

Thus graph crossings can remain only at points of infinite upper
spatial density. This is not a conclusion that the entire crossing
measure vanishes. In particular G need not have full crossing mass
even when the ordinary spacetime spatial occupation has a density.

## FDC2. A forward-box estimate with a predictable initial event

Put c_B=1+B, and use the forward box

    F_r(t,x)=[t,t+r) times [x-r,x+r],

where t+r<T. On A_B, any visit in this box forces

    X_t, X'_t in [x-c_B r,x+c_B r].

The event on the right is known at deterministic time t. Conditional
CPT4 at t bounds the expected total future bounded-patch visit speed
by a constant C_B, uniformly in the complete past. Therefore

    zeta_B(F_r(t,x))
       <=C_B mu_t([x-c_B r,x+c_B r])^2.               (FDC5)

Only the initial event was retained during conditional expectation;
the future global-speed restriction A_B was dropped in an upper bound.
No conditioning of a compensator on a future visit is involved.

This proof also applies with an arbitrary fixed compact interior
time range and arbitrarily small r; constants depend on that range,
B, the horizon, and the upper row parameters.

## FDC3. A one-sided covering lemma, proved directly

The fact that the point (t,x) is on the left boundary of F_r causes
no differentiation-basis assumption.

Lemma. Let eta be a locally finite nonnegative measure in the plane,
and let E be Borel. Suppose, for some r_0>0 and K<infinity, that

    eta(F_r(z))<=K r^2 for z in E and 0<r<r_0.

Then eta restricted to E is bounded by C K times planar Lebesgue
measure, locally away from the time boundary.

Proof. It is enough by inner regularity to consider a compact set
K_0 contained in E and in a bounded interior rectangle. Mesh that
rectangle by closed axis-parallel squares of side delta. In each
square meeting K_0 choose a point of K_0 in the square with minimum
time coordinate; it exists by compactness. Its forward box of radius
2delta contains K_0 in that square, including the top edge.

If N_delta is the number of squares meeting K_0, then

    eta(K_0)<=4K delta^2 N_delta
              <=C K |(K_0)_(3delta)|.

The last set is the Euclidean 3delta neighborhood. The mesh square
interiors are disjoint, and every selected square lies in that
neighborhood, up to an immaterial fixed enlargement constant.
As delta decreases to zero its Lebesgue measure tends to |K_0|.
This proves eta(K_0)<=C K |K_0| and hence the lemma.

To prove FDC3, exhaust G by Borel sets on which the finite limsup in
FDC2 is bounded by a fixed integer L from a fixed scale onward.
For centers in each such set, FDC5 gives the lemma's K=C_B L^2.
A countable exhaustion proves absolute continuity on G. For a point
whose upper spatial density is zero the same argument, exhausting
arbitrarily small L, gives zero crossing density there; FDC5 is not
being replaced by an unsupported domination by mu.

## FDC4. A velocity-bin refinement retains the actual response

Let U and U' be two bounded open velocity intervals, with disjoint
closures, and choose epsilon>0 so their epsilon neighborhoods are
disjoint. Let zeta_B^(U,U') be FDC1 with the further indicator

    V_tau in U,    V'_tau in U'.

Write

    p(t,x,r)=mu_t([x-c_B r,x+c_B r]),
    p_U(t,x,r)=f_t([x-c_B r,x+c_B r] times U^epsilon),

and analogously p_U'. Then

    zeta_B^(U,U')(F_r(t,x))
      <=C_B p_U(t,x,r)p_U'(t,x,r)
                       +C_(B,epsilon) r p(t,x,r)^2.  (FDC6)

Here is the chronological proof. Choose the bounded monotone transform
psi_(2B) from PCT, equal to the identity on [-2B,2B]. Its actual
decomposition has uniformly bounded drift and bracket rates.
Starting at deterministic t, stop at the first time either transformed
velocity has changed from its time-t value by epsilon. Conditional
Doob and the bounded drift give

    P(tau_exit<t+r | F_t) <= C_(B,epsilon) r           (FDC7)

for all sufficiently small r, uniformly in the complete pair history.

On A_B, if a counted visit occurs before tau_exit, then the initial
velocities belong respectively to U^epsilon and (U')^epsilon.
Their initial positions belong to the interval in FDC2. Keeping this
F_t event and applying CPT4 gives the first term of FDC6. Independence
of the original two copies factors the initial phase probability.

Every remaining counted visit occurs after tau_exit. Retain only the
initial-position event, stop at tau_exit, and apply CPT4 again there.
The result is at most C_B times the probability of that initial event
and tau_exit<t+r. FDC7 bounds this by C_(B,epsilon) r p^2.
The future trace is never itself put into a source compensator.

The countable union of such separated bins covers all velocity pairs
with W>0. Thus it suffices to prove FDC4 for each pair of bins.

## FDC5. Whole-graph consequence, without a Borel trace substitution

Under the whole graph, for almost every t,

    f_t(dx,dv)=mu_t(dx) delta_(b(t,x))(dv).

Let rho(t,x) be the density of the absolutely continuous part of mu_t.
Ordinary one-dimensional differentiation of the finite measures
mu_t and f_t( . times U^epsilon), followed by Fubini in t, gives for
Lebesgue-almost every (t,x)

    p(t,x,r)/(2c_B r) -> rho(t,x),
    p_U(t,x,r)/(2c_B r)
                       ->rho(t,x)1_(b(t,x) in U^epsilon),

and the analogous formula for U'. Since the two expanded bins are
disjoint,

    p_U(t,x,r)p_U'(t,x,r)/r^2 ->0.                   (FDC8)

This includes rho=0. It does not assume that Lebesgue measure is
dominated by ordinary occupation.

By FDC3, zeta_B^(U,U') on G gives no mass to the exceptional Lebesgue
null set in this differentiation statement. On the remaining set,
exhaust by uniform bounds p<=Lr at small r. Given any alpha>0, exhaust
further by sets where p_U p_U'<=alpha r^2 from a fixed scale onward.
For every such set, FDC6 gives

    zeta_B^(U,U')(F_r(z))
           <=[C_B alpha+C_(B,epsilon)L^2 r]r^2.

The compact minimum-time mesh argument in FDC3 applies again. Sending
the mesh size to zero eliminates the last term, and yields domination
by C_B alpha dt dx on that set. The increasing scale exhaustion
preserves the same bound. Sending alpha down to zero proves zero
measure. Finally take the countable bin union to obtain FDC4.

In particular no ordinary identity b(t,X_t)=V_t was evaluated at a
crossing time. Only ordinary fixed-time differentiation and actual
post-time maximal estimates were used.

## FDC6. Consequence for the actual rank collision measure

Retain the WHOLE ordinary graph hypothesis from FDC5, and now assume
the nonatomic spatial marginals and exact crossing representation
of PRC7. On a compact interior mass strip define
q(t,m) to be the finite ordinary derivative of Q_t at differentiability
points, and zero elsewhere, as in QSL1.

If q(t,m)>0 and x belongs to supp(mu_t) with F_t(x)=m, then

    x=Q_t(m),       limsup_(r down to0) mu_t(B(x,r))/r<infinity. (FDC9)

For the first assertion, positive finite differentiability makes Q
continuous at m; a nontrivial CDF plateau would instead create a
quantile jump at that rank. At x=Q_t(m), differentiability with
derivative q>0 gives, for small delta,

    Q_t(m+delta)>=x+(q/2)delta,
    Q_t(m-delta)<=x-(q/2)delta.

Choose delta=4r/q. Monotonicity gives
mu_t([x-r,x+r])<=8r/q for small r, proving FDC9.

Actual continuous sample paths belong almost surely to the support
of their law on C([s,T]). Evaluation at any fixed time is continuous
on this path space. Hence every such sample path lies in supp(mu_t)
at EVERY time, simultaneously. This justifies the support condition
in FDC9 at random crossing times without a deterministic-time
exceptional-set substitution.

Apply FDC4 and then exhaust B. Because each cadlag velocity path is
bounded on the compact horizon, A_B increases to full path measure.
The weighted meeting measure in PRC7 is therefore carried by

    { (t,m): q(t,m)=0 }.                              (FDC10)

The positive velocity primitive M and its base projection Pi share
this carrier, in PRC's finite-moment scope where Pi=integral M dv.
The finite signed rank current Xi shares it as well by its exact
pair representation. The conclusion uses the precise derivative
representative above; it is not a statement for arbitrary modifications
on a dt dm-null set.

There is also an uncancelled pathwise consequence in PRC's BV scope:

    E integral_s^T 1_(q(t,R_t)>0) |dR_t|=0.           (FDC11)

Indeed all PRC meetings are transverse. Zero positive crossing-speed
mass on a Borel set therefore gives zero unweighted meeting-count mass
there as well, by exhausting the speed sets |W|>=1/n. PRC's conditional
meeting-count domination of |dR| then proves FDC11. This does not follow
merely from a cancellation in the signed current Xi.

This is stronger information than ordinary graph equality, but it is
still ordinary critical-set support. QHI4 explicitly explains why it
does NOT identify -partial_m Pi with an L2 normal force: complementarity
there is with the full Stieltjes measure d_m Q and a continuous H1
primitive, not merely the ordinary derivative q.

## FDC7. Scope relative to the inherited results

The inspected prior sources do not already assert FDC3--6 generally.
MAP7 identifies critical-set support in its explicit free
smooth/Cantor example and retains the general singular chain-rule gate.
QHI4--5 explain why such support would still not pay Hilbert-force
regularity. FDC supplies an actual upper-activity proof of this partial
support statement, without claiming the stronger force conclusion.

The whole-graph conclusion is compatible with FGT: its crossings occur
at the moving Cantor population, where the spatial upper density is
infinite. It is also compatible with the Hencl two-density diagnostic:
ordinary spacetime Lp densities need not make the finite-density set
have full crossing mass, and that diagnostic lacks the actual velocity
semimartingale estimates used in FDC6.

FDC does not bound the source-Palm receiving rank density, and it does
not prove that a source born at q>0 cannot immediately move along the
critical set. Continuous finite-variation paths and approximate density
at their birth points alone do not establish that assertion. Combining
FDC10 with QSL6 is a concrete next test: the actual mark forces a
linear initial rank response W/q, while every subsequent rank-motion
measure is carried by q=0. A source-sensitive geometric or entropy
argument is still required to show these two properties incompatible.

## Exact sources read

- ../2026-11-01-window/carrier_packing_pair_trace_critical_power.md,
  cdbcd4881298f109696a9eb5c22033c47f103713, CPT1--4.
- ../2026-11-01-window/carrier_packing_actual_pair_crossing_trace.md,
  7dcc486c1e70c58f82f36a3bdf2daae3c52e6c39, PCT1--5.
- ../2026-11-01-window/direct_pair_crossing_conditional_moments.md,
  2e1efe1673ba70987717e10ee58fbc6ff34148eb, PCM1--3.
- ../2026-11-01-window/carrier_packing_positive_rank_collision_measure.md,
  8b8ea6ec5a7cbdeab56b3f9c06f34dad8506afb2, PRC5--7.
- ../2026-11-01-window/carrier_packing_monge_ampere_pair_trace.md,
  2acce745b980370034d923ebca8f18879fa3b87d, especially MAP5--7.
- ../2026-11-01-window/carrier_packing_quantile_hilbert_interface.md,
  0b5a280a6b274f1a118ddefc909479fcfd20b683, QHI4--5.
- ../2026-10-28-continuation/source_hencl_two_density_crossing_obstruction.md,
  74f96d1165ada4c328b1a3a56380c77d5e8ce458, read as a scope countertest.

