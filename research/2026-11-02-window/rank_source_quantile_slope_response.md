# The first source response in the absolutely continuous quantile slope

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate; independent reconstruction requested.
The original Holder problem and the Borel source-trace gate remain open.

## QSL1. Actual scope and the derivative being used

Use QSR1--8 in rank_source_quantile_initial_response.md: an actual scalar
law X'=V, square-integrable martingale velocity with bounded predictable
bracket density, finite second position moment, and nonatomic spatial
laws on a buffered time strip [s,T]. The chosen finite annular source
category has intensity at most L and marks a<=|W_tau|<=b, with source times
tau in I=[s,t_1], t_1+H<=T. All measures below are the actual source-Palm
measure M_A(F)=E sum_tau F(tau,original path).

Let Q_t be the standard spatial quantile, R_t=F_t(X_t), and let

    q(t,m)=d(D_m Q_t)_ac/dm.

Choose the usual Borel representative given by its finite derivative
where that derivative exists, and zero elsewhere. It is the ordinary
two-sided derivative of the monotone function Q_t at almost every m.
No derivative of u=partial_t Q in m is assumed.

For any compact mass strip K=[epsilon,1-epsilon], enlarge it slightly
to K'=[epsilon/2,1-epsilon/2]. The uniform second position moment gives
a uniform bound for |Q_t| on K', and hence

    integral_s^T integral_(K') q(t,m) dm dt<infinity.    (QSL1)

In particular q is finite for ordinary dt dm-almost every point.
Bounded source compensation transfers this to the PRE-source
(tau,R_tau). Endpoints m=0,1 have zero source-Palm mass. One may exhaust
(0,1) by compact K after proving each localized statement.

The receiving quantile identities have the deterministic full-measure
good-age qualification stated in QSR3. All limits involving receiving
quantiles below are through those good ages. A whole graph is not
assumed until QSL3.

## QSL2. A source-averaged secant slope converges to the old derivative

Write Delta_h=R_(tau+h)-R_tau. For Delta_h nonzero set

    S_h(tau)=
      [Q_(tau+h)(R_(tau+h))-Q_(tau+h)(R_tau)]/Delta_h.

On Delta_h=0 define S_h=q(tau+h,R_tau); this convention only defines the
auxiliary variable, not a nonzero response at zero displacement.

Then, on sources with R_tau in K,

    S_h -> q(tau,R_tau) in M_A-measure.                 (QSL2)

Here is the full differentiation argument. For delta<epsilon/2 define

    D_delta(t,m)=sup_(0<|n-m|<=delta)
       |[Q_t(n)-Q_t(m)]/(n-m)-q(t,m)|.

This is a measurable extended function. A countable rational supremum
and the one-sided limits of the monotone Q give the same bounds for all
n; at ordinary differentiability points it decreases to zero as delta
decreases to zero. Therefore, for each eta>0,

    integral_s^T integral_K 1_(D_delta(t,m)>eta) dm dt
                         ->0 as delta->0.            (QSL3)

At a fixed h the field D_delta(t+h,m) is deterministic. Predictable
source compensation at the old rank yields

    M_A(R_tau in K, D_delta(tau+h,R_tau)>eta)
      <=L integral_I integral_K
                   1_(D_delta(t+h,m)>eta) dm dt
      <=L integral_s^T integral_K
                   1_(D_delta(t,m)>eta) dm dt.        (QSL4)

On the complementary event with |Delta_h|<=delta, the secant error
|S_h-q(tau+h,R_tau)| is at most eta, including the zero-displacement
convention. Actual continuity of R and the finite expected source count
give M_A(|Delta_h|>delta)->0 for each fixed delta. QSR18 gives a
quantitative version when the uniform spatial Frostman hypothesis holds.

First choose delta using QSL3--4, then send h to zero. This proves

    S_h-q(tau+h,R_tau)->0 in M_A-measure on K.

Finally ordinary time-translation continuity of q in L1 on the buffered
time/mass strip, followed by PRE-source compensation, gives

    E sum_tau 1_(R_tau in K)
           |q(tau+h,R_tau)-q(tau,R_tau)| ->0.

This proves QSL2. No receiving rank density or receiving graph trace
was substituted for the pre-source compensator.

## QSL3. Finite slope gives the exact linear rank response

Let

    Z_tau=V_tau-u(tau,R_tau)
         =W_tau+[V_(tau-)-u(tau,R_tau)].

QSR13 says A_h=S_h Delta_h/h tends to Z_tau in L2(M_A), with the product
interpreted as zero on Delta_h=0. Combining this with QSL2 gives, on
every localized set R_tau in K and q(tau,R_tau)>=c>0,

    Delta_h/h -> Z_tau/q(tau,R_tau)
                           in M_A-measure.            (QSL5)

No upper bound for q is needed for this localized convergence; it is
finite source-almost surely by QSL1. Under the whole ordinary graph,
the pre-source identity removes the conditional residual, so that

    Delta_h/h -> W_tau/q(tau,R_tau)
                 on {q(tau,R_tau)>0}.                 (QSL6)

The last notation means convergence in measure after restricting to
q>=c and then exhausting c down to zero and the compact mass strips.
This does not assert an L1 limit for the reciprocal q.

At a zero-slope source with a nonzero Z_tau, the rank response is
necessarily faster than linear:

    for every M<infinity and c>0,
    M_A(R_tau in K, q(tau,R_tau)=0, |Z_tau|>=c,
                    |Delta_h|/h<=M) ->0.             (QSL7)

Indeed, on that event |A_h|<=M|S_h|, while S_h tends to zero and A_h
tends to Z_tau. Under the whole graph |Z_tau|=|W_tau|>=a, so the
condition |Z_tau|>=c may be dropped for any c<=a. Its direction is
the mark's direction by QSR8.

A constant source category with an absolutely continuous mark density
also has M_A(Z_tau=0)=0 without a whole graph: conditional on the
pre-source state, Z_tau is the mark translated by a fixed residual.
Thus the zero-slope divergence is not specifically a monokinetic
phenomenon; the graph-sensitive statement is the exact mark W in QSL6.

## QSL4. Quantitative meaning and limitations

For a constant nonzero annular category, M_A has positive total mass.
Under a whole graph, the finite derivative q and QSL2 imply that some
compact source set has positive mass and S_h is bounded there with
probability bounded below. Since |A_h| tends to |W_tau|>=a,

    liminf_(h->0, good h)
          h^(-1) E sum_tau |Delta_h|>0.               (QSL8)

This lower bound needs no CIE crossing estimate. Its constant is allowed
to depend on the chosen source strip and actual finite moments. One
can also obtain it directly from the weak-L1 maximal-slope bound for
monotone functions on a compact mass strip.

If q(tau,R_tau)=0 on a source set of positive M_A mass, then QSL7 and
Fatou's elementary truncation argument give

    lim_(h->0, good h)
          h^(-1) E sum_tau |Delta_h|=infinity.          (QSL9)

For example, if the spatial law is purely singular at almost every
source time, then q(t,m)=0 for almost every (t,m): the monotone area
formula applied to a full-mass spatial null set shows its quantile's
absolutely continuous derivative vanishes. Thus QSL9 applies to every
constant nonzero source category in that situation.

Neither QSL8 nor QSL9 contradicts QSR18 or the proper-class CIE bound.
A bound O(h^beta), beta<1, allows faster-than-linear motion. Finite
variation of a continuous path likewise permits an infinite one-sided
derivative at an inaccessible source time. These statements must not
be promoted to an ordinary-time rank derivative or to a total-variation
lower bound obtained by summing overlapping source intervals.

The remaining possible use is geometric: a hypothetical whole graph
must encode the fresh velocity mark either by the precise linear
motion W/q at positive slope or by superlinear-in-age rank response
at zero slope. To conclude, one still needs a payment for the actual
receiving measure, or a theorem excluding these responses under the
full actual jump law. Approximate continuity at the pre-source point
does not itself pay either obligation.

## Sources and provenance

- rank_source_quantile_initial_response.md, QSR1--8,
  frozen blob bd0754640401c501e5317a9dcb6edefa350e1408.
- ../2026-11-01-window/carrier_packing_quantile_hilbert_interface.md,
  QHI1--3, read in full for the underlying H1 quantile identity.
- The maximal-slope lower-response observation was independently
  suggested by /root/signed_current. QSL2--7 give the fuller derivative
  identification and retain the actual source chronology.

