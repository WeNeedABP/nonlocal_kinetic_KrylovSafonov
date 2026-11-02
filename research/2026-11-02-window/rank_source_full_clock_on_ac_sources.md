# Full source-Palm rank clocks on the absolutely continuous source part

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate; independent reconstruction requested.
This removes SCL's speed cutoff under explicit bounded-jump hypotheses.
It does not prove a receiving Borel graph trace.

## FRC1. Actual scope and localized statement

Retain the actual scalar CIE/PRC law and source category in
rank_source_local_crossing_clock.md. Assume additionally that V is
a square-integrable martingale, its jumps are bounded by a fixed J_*,
and its predictable bracket density is uniformly bounded. The source
marks have bounded density and compact annular support as in SCL1.
The source interval I=[s,t_1] has a fixed future horizon H inside [s,T].

CIE has one admissible positive power 0<q<min(1,sigma), and its
negative power may be chosen with 0<a<1. No contrast condition from
CIE or BV condition from PRC is removed.

Let

    nu_t(E)=E[(1+|V_t|^2)1_(X_t in E)].

For L<infinity define the deterministic weighted-density set

    G_L={ (t,x):
             nu_t([x-r,x+r])<=Lr for every r>0 }.      (FRC1)

Countable rational radii, with an immaterial fixed enlargement,
give a Borel version. An equivalent formulation with all real radii
follows from monotonicity. Fix B_0<infinity and retain only sources
with (tau,X_tau) in G_L and |V_(tau-)|<=B_0.

Define the FULL actual conditional pair clock

    K(tau,h)=E'[N_pair((tau,tau+h]) | full first path]. (FRC2)

It dominates TV(R;[tau,tau+h]) by PRC/RSP, including these random
source intervals. For every integer p>=1 and 0<h<=H,

    E sum_tau 1_(G_L)(tau,X_tau) 1_(|V_(tau-)|<=B_0)
                 K(tau,h)^p
                        <=C_(p,B_0) |I| (Lh)^p.     (FRC3)

There is no global bounded-speed indicator in FRC3. Its constants
also depend on the fixed CIE class, source category, J_*, bracket
bound, and H. No uniform factorial growth in p is asserted.

## FRC2. Uniform conditional future-increment tails

For any stopping time S, the bounded-jump martingale increment has,
for every finite M, the conditional bound

    E[sup_(0<=r<=H)|V_(S+r)-V_S|^M | F_S]<=C_M.      (FRC4)

Only future increments occur here, so no M-th initial velocity
moment is required. One direct justification is the jump exponential:
for a fixed lambda the compensated cumulant satisfies

    integral (exp(lambda w)-1-lambda w) K_S(dw)
       <=C lambda^2 exp(|lambda|J_*),

by the bounded bracket and jump size. Stop, apply the exponential
supermartingale inequality in both signs, and remove stopping.
This gives conditional exponential tails for the increment supremum
on the finite horizon, and hence FRC4.

Introduce p independent partners, as in SCL3, and put Z equal to the
maximum of the first particle's and all p partners' future increment
suprema over the available horizon. The same conditional estimate
gives, for any N,

    P(Z>2^(k-1) | F_tau)<=C_(p,N) 2^(-2kN),
                                                 k>=1. (FRC5)

This is in the actual post-source filtration; no future coefficient
is frozen. The constants are uniform in all current velocities.

## FRC3. Pair moments and the responding tail are paid in the right order

Let N_i count meetings with partner i during (tau,tau+h]. On the
event Z<=2^k, positivity of every N_i forces the initial cone

    |D_i|<=C_(B_0) h(1+|v_i|+2^k),                 (FRC6)

where v_i is the partner's pre-source velocity. The first source
mark is bounded and |V_(tau-)|<=B_0. This explains the fixed constant
in FRC6. The positions do not jump at the source.

Use k=0 for Z<=1 and k>=1 for 2^(k-1)<Z<=2^k. Conditional Cauchy--
Schwarz, then Holder across the p partner counts, and CIE give

    E[product_i N_i 1_(Z in bin k) | F_tau]
       <=C_(p,N) 2^(-kN)
                    product_i W(D_i,Y_i)^(1/(2p)),   (FRC7)

where the tail factor is read as one at k=0. Indeed CIE bounds
E[N_i^(2p)|F_tau] by C (2p)! theta^(-2p) W(D_i,Y_i);
FRC5 pays the event factor. These are conditional estimates under
the true post-source law.

For the common true source mark w,

    Y_i=V_(tau-)-v_i+w.

Holder in the SINGLE mark measure J_tau(w)dw gives

    integral J_tau(w) product_i W(D_i,Y_i)^(1/(2p))dw
       <=product_i
               [integral J_tau(w) W(D_i,Y_i)^(1/2)dw]^(1/p).

The negative power is integrable in w, since a/2<1. The positive
terms imply the bound

    integral J_tau(w) W(D_i,Y_i)^(1/2)dw
        <=C_(B_0) [1+|v_i|^(q/2)+|D_i|^(q/(2(1+sigma)))].

On the cone FRC6, h<=H consequently gives

    integral J_tau(w) product_i W(D_i,Y_i)^(1/(2p))dw
       <=C_(p,B_0) 2^(kq/2)
                    product_i (1+|v_i|)^(q/(2p)).    (FRC8)

The mark integration occurs only after FRC7. All surviving factors
are pre-source quantities, so ordinary source compensation is now
legal. Simultaneous jumps of independent partners at a finite first
source time have probability zero.

## FRC4. The initial kinetic cones cost one factor h per partner

For 0<=r<1 and (t,x) in G_L,

    integral 1_(|x-y|<=C h(1+|v|+2^k))
                           (1+|v|)^r f_t(dy,dv)
                         <=C_r L h 2^k.             (FRC9)

This is a deterministic weighted-density calculation. Split velocity
into dyadic ranges 1+|v| comparable to 2^j, j>=0. On that range,
f_t is at most C 2^(-2j) nu_t in the spatial marginal, while its
weight is at most C 2^(jr). The spatial interval has radius at most
C h(2^j+2^k). FRC1 therefore bounds the sum by

    C Lh sum_(j>=0) 2^(j(r-2))(2^j+2^k)
                                                    <=C_r Lh 2^k.

Both geometric series converge because r<1. The condition in FRC1
is imposed at all radii; a large radius has not silently been charged
to a small-radius density bound.

Apply FRC9 with r=q/(2p)<1. At a deterministic source time the partners
are independent copies, conditional on the first pre-source state.
Combining FRC6--8 and source compensation thus bounds the contribution
of bin k to E sum K^p by

    C_(p,N,B_0) |I| (Lh)^p 2^[-k(N-p-q/2)].

Choose N>p+q/2 and sum k. This proves FRC3. The high conditional future
moments remove the cutoff; only the SECOND weighted spatial moment
density is required at the pre-source point.

## FRC5. Where the weighted-density localization is available

For each t the finite measure nu_t has a finite centered maximal
density at Lebesgue-almost every x. This follows directly from the
usual one-dimensional covering proof of the weak-(1,1) bound for
the maximal density of a finite measure. Hence

    union_(L integer) G_L

contains Lebesgue-almost every spatial point for almost every t.
Measurability and Fubini make this a joint spacetime statement.
It follows that these sets exhaust the absolutely continuous part
of the ordinary spatial source measure. Velocity truncation B_0
then exhausts its finite-velocity sources.

They need not exhaust a singular spatial source component. No
density of that component is inferred from this maximal-function
statement.

For the whole graph and a pre-source rank with q(tau,R_tau)>0,
the quantile area formula identifies this, source-almost surely,
with the absolutely continuous spatial component. Indeed a full
singular spatial null carrier pulls back to a rank set on which
the monotone quantile's ordinary derivative is zero almost everywhere.
Thus the G_L and B_0 localizations cover source-almost every positive
quantile-slope point, after null exceptions are removed by predictable
source compensation.

## FRC6. A strong version of the finite-slope initial response

Under the whole graph, add q(tau,R_tau)>=c>0 to the localization in
FRC1. QSL6 gives

    [R_(tau+h)-R_tau]/h -> W_tau/q(tau,R_tau)

in source-Palm measure, through its deterministic good ages. Its
absolute value is bounded by K(tau,h)/h. FRC3 at any larger moment
therefore proves, for every finite r>=1,

    E sum_tau 1_(localized source)
       |[R_(tau+h)-R_tau]/h-W_tau/q(tau,R_tau)|^r ->0. (FRC10)

The limiting variable is bounded by b_0/c, so ordinary uniform
integrability proves this upgrade. No receiving quantile identity
beyond QSL's good-age statement is used.

FRC3 controls the full uncancelled meeting clock at the source, and
therefore the full rank variation, at the LINEAR age scale on these
localized cohorts. FDC11 simultaneously places rank-motion measure
on the exact critical set q=0. A contradiction does not follow
merely by taking weak limits: measures supported on a dense Borel
critical set may converge to an absolutely continuous measure.
The still-missing step is a legal test of that current by the
ordinary quantile slope, or equivalent receiving-measure regularity.

In particular FRC10 is not a chain rule for a Borel graph u along
rank variation. The amount of rank motion is now paid at these
sources; its trace against rough population fields remains open.

## Sources used

- rank_source_local_crossing_clock.md, SCL1--3,
  blob 83af787546959546465b4aabfc21bb50dc1dcb0c.
- ../2026-11-01-window/lower_activity_conditional_inverse_speed_exponential_count.md,
  CIE's conditional exponential estimate and proper-class hypotheses.
- ../2026-11-01-window/carrier_packing_positive_rank_collision_measure.md,
  PRC's actual BV rank and conditional meeting-count domination.
- rank_source_quantile_slope_response.md, QSL2--6,
  blob 2c266b0186572f72222506a6668fdcc3355fe1d8.
- rank_crossing_finite_density_support.md, FDC10--11,
  blob 2646cdc87ad4dd4ccd56cd5d85a4139da340dae5.

