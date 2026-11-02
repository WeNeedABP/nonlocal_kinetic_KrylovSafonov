# A finite-density source has a linear bounded-speed crossing clock

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate; independent reconstruction requested.
The result is localized to bounded-speed crossing clocks in the proper
CIE class. It does not establish a full receiving graph trace.

## SCL1. Actual hypotheses and the source clock

Use the actual independent-pair CIE/PRC law on a buffered strip [s,T].
In particular the conditional meeting-count estimate holds after any
actual stopping time S off the phase origin:

    E[exp(theta N_pair((S,S+H])) | F_S]
        <= C W(D_S,Y_S),

    W(D,Y)=1+(|Y|+c|D|^(1/(1+sigma)))^(-a)
                      +|Y|^q+|D|^(q/(1+sigma)).       (SCL1)

Here theta,c,C>0, q>0 are fixed, and choose an admissible a with
0<a<1. Such a choice is available in CIE's small-exponent range.
All CIE proper-class restrictions remain in force; no arbitrary-row
crossing-count theorem is asserted.

Let A be an actual finite source category of the FIRST particle, with
predictable mark density

    0<=J_t(w)<=C_A 1_(a_0<=|w|<=b_0).

Sources tau lie in I=[s,t_1], t_1+H<=T. Lower positivity or evenness of
J is unnecessary for the estimate, although a genuine constant even
lower category may be chosen. Source marks are not replaced by new
independent future continuations.

For B>=1 put A_B^1={sup_[s,T]|V|<=B}, and use A_B^2 for an independent
partner. Define the actual nonnegative bounded-speed crossing clock

    K_B(tau,h;omega)
       =1_(A_B^1) E'[
          1_(A_B^2) N_pair((tau,tau+h]) | full first path]. (SCL2)

Only the independent partner is averaged in this definition. The
source time and true mark remain fixed in the first path.

Let G_(L,r_0) be any deterministic Borel base set satisfying

    mu_t([x-r,x+r])<=Lr
       for (t,x) in G_(L,r_0), 0<r<=r_0.              (SCL3)

The claim, for every integer p>=1 and
0<h<=min(H,r_0/(2B)), is

    E sum_(tau in A intersect I)
       1_(G_(L,r_0))(tau,X_tau) K_B(tau,h)^p
                   <=C_B |I| p! (C_B L h)^p.         (SCL4)

Constants depend on CIE's exact class, the selected source category,
B, and the buffered horizon, but not on h or on the Borel set G.

## SCL2. Genuine continuous marks remove the conditional inverse-speed cost

At a source, the partner does not jump simultaneously, almost surely.
This follows from independence and the diffuse-time compensators,
or by conditioning on the first particle's finite source time.
Thus its source state is predictable for first-source compensation,
and the post-source relative velocity is

    Y_i=V_(tau-)-V^i_(tau-)+w.

On bounded initial velocities and |D_i|<=2BH,

    integral_(a_0<=|w|<=b_0) J_t(w) W(D_i,Y_i) dw
                                                       <=C_B. (SCL5)

Indeed the positive powers are uniformly bounded there. For the
negative power use

    (|Y_i|+c|D_i|^(1/(1+sigma)))^(-a)<=|Y_i|^(-a),

and integrate the translate of |w|^(-a) over a fixed bounded interval.
Its integral is uniformly finite precisely because a<1. A possible
zero phase point occurs at at most one mark and is therefore harmless
in this mark integral. The CIE hypothesis is applied off that null set.

The source may depend arbitrarily on its past; J_t(w) is bounded
pointwise, so no independence from the pre-source state is needed.
Crucially, CIE is applied conditionally AFTER the true jump, and only
its resulting deterministic bound is subsequently compensated.

## SCL3. Replication of independent partners proves every moment

For a fixed first path, raise the partner expectation in SCL2 to the
p-th power by introducing p independent partners with the original
law. Write N_i for its meeting count with the first path. On the
global speed restrictions, N_i>0 in (tau,tau+h] implies

    |X_tau-X^i_tau|<=2Bh.

It also implies |V^i_(tau-)|<=B. The first pre-source velocity is at
most B+b_0, since its post-source velocity is at most B and its mark
is bounded. Drop the future global-speed indicators after retaining
these initial conditions. This gives an upper bound of the form

    1_(all initial gaps <=2Bh, bounded initial velocities)
                                                     product_i N_i.

At the actual post-source stopping time in the enlarged filtration,
CIE and x^p<=p! theta^(-p) exp(theta x) give

    E[N_i^p | F_tau]<=C p! theta^(-p) W(D_i,Y_i).

The extra independent partner histories do not change the predictable
rows or CIE's conditional proof. Conditional Holder across the p
counts therefore gives

    E[product_i N_i | F_tau]
        <=C p! theta^(-p) product_i W(D_i,Y_i)^(1/p). (SCL6)

Now integrate the COMMON true source mark. Holder in the finite mark
measure J_t(w)dw and SCL5 give

    integral J_t(w) product_i W(D_i,Y_i)^(1/p)dw
      <=product_i [integral J_t(w)W(D_i,Y_i)dw]^(1/p)
      <=C_B.                                        (SCL7)

One has not given the first particle a separate mark for each partner.
The common-mark Holder step is what makes the replication legitimate.

Only after SCL6--7 is ordinary first-source compensation used. At a
deterministic source time, conditional on the first pre-source state,
the p partners' initial positions are independent with law mu_t.
Their gap event has probability

    mu_t([X_t-2Bh,X_t+2Bh])^p <=(2BLh)^p

on G_(L,r_0). All remaining bounded-velocity indicators may be dropped.
Integrating over the first state and t in I proves SCL4, with the
factor theta^(-p) absorbed into C_B^p.

## SCL4. Uniform exponential integrability at the linear age scale

Summing SCL4 in p shows that, for a sufficiently small fixed c_B>0,

    E sum_tau 1_(G_(L,r_0))(tau,X_tau)
            [exp(c_B K_B(tau,h)/(Lh))-1] <=C_B |I|.  (SCL8)

Thus K_B/h is uniformly integrable on these source cohorts, and all
of its finite moments are uniformly bounded. This is stronger than
combining an unlocalized meeting probability with the global CIE
exponential moment, which gave h^kappa log(e/h) in RSP.

The gain comes from two exact structures used simultaneously:
independent initial partner positions each pay their own small spatial
interval, while the actual continuous source mark integrates the
conditional inverse-speed weight uniformly.

## SCL5. Relation to actual rank and the remaining localization

The clock K_B bounds the variation of the corresponding bounded-speed
partner CDF along a bounded-speed first path. Define the finite spatial
measure

    mu_t^B(E)=E[1_(sup_[s,T]|V|<=B)1_(X_t in E)]

and its CDF F_t^B. This is only a deterministic subpopulation measure;
its future path weight is not asserted predictable or to preserve the
original row equation. The geometric pair-crossing identity does give,
on A_B^1,

    TV(F_t^B(X_t); [tau,tau+h])<=K_B(tau,h).

Its proof is pathwise comparison of indicators and then partner
averaging, exactly as in PRC. No stochastic law is changed.

As B increases, K_B increases to the full conditional meeting clock,
which dominates the actual rank variation. However the constants in
SCL4 depend on B. Monotone convergence alone therefore does not give
a uniform Lp or exponential bound for the full rank clock divided by h.
A tail estimate using weighted phase-density information would be an
additional step.

Likewise SCL8 does not bound the spatial density of the receiving
cohort. The current may be supported on a dense exceptional set even
when its mass per source is uniformly controlled. FDC11's critical-set
support and QSL6's finite-slope initial response are consequently
compatible with this estimate until a further source-sensitive trace
or geometric argument is supplied.

A concrete next test is to localize the PRE-source weighted spatial
moment densities, use actual conditional supremum-moment bounds to
remove the global-speed cutoff, and then check whether the resulting
full-clock integrability permits a legal test by the quantile slope.
No such removal or slope chain rule is included in SCL4--8.

## Exact sources

- ../2026-11-01-window/lower_activity_conditional_inverse_speed_exponential_count.md,
  CIE's stopping-time exponential count estimate and its proper classes.
- ../2026-11-01-window/carrier_packing_positive_rank_collision_measure.md,
  PRC's conditional meeting-count domination and exact representation.
- rank_source_palm_crossing_and_receiving_trace.md, RSP1--5, for the
  genuine source conditioning/compensation order.
- rank_crossing_finite_density_support.md, FDC, and
  rank_source_quantile_slope_response.md, QSL, for the comparison of
  this new localized clock with the remaining source/critical-set gate.

