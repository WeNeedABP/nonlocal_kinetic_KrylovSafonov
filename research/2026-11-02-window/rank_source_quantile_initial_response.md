# The initial quantile response at an actual velocity source jump

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate derived from the actual path and QHI identities.
This is a necessary consequence of a WHOLE ordinary graph, not its exclusion.

## QSR1. Finite-moment actual scope and notation

Use RLV/QHI's actual scalar kinetic law with square-integrable martingale
velocity, uniformly bounded predictable bracket density, continuous position
X'=V, and nonatomic spatial laws on a buffered strip [s,T].
Its actual rank R_t=F_t(X_t) is uniform at every deterministic time.
Let Q_t be the spatial quantile and

    u(t,m)=E[V_t | R_t=m].

The proved QHI identity is Q in H1_t L2_m and partial_t Q=u.
Assume, conditionally for this note, the whole ordinary graph

    V_t=u(t,R_t) for dt dP-almost every (t,omega).       (QSR1)

Choose an actual finite annular source category as in RSP1, with predictable
intensity bounded by L and marks W_tau satisfying a<=|W_tau|<=b.
Source times tau lie in I=[s,t_1], t_1+H<=T. No Markov assumption is used.

All limits below are averaged over ACTUAL source times:

    M_A(F)=E sum_(tau in A intersect I) F(tau,original path).

This is a finite measure. Conditioning at a source retains its true mark
and responding future. A deterministic full-measure set of ages h may be
needed to evaluate the ordinary graph at shifted source times.

## QSR2. Ordinary temporal differentiation survives at pre-source ranks

Let

    E_h(t,m)=[Q_(t+h)(m)-Q_t(m)]/h-u(t,m)
           =h^(-1) integral_0^h u(t+a,m)da-u(t,m).

Forward averaging in L2(I times (0,1)) gives ||E_h||_2 -> 0.
The integrand E_h(t,R_t) is predictable: all population fields here are
deterministic Borel functions and R is continuous adapted.
Consequently ordinary source compensation yields

    E sum_tau |E_h(tau,R_tau)|^2
        <=L integral_I integral_0^1 |E_h(t,m)|^2 dm dt -> 0. (QSR2)

No derivative of a future random path appears in that compensator.
The future population quantile Q_(t+h) is a deterministic marginal-law
object, and the rank argument is the PRE-source R_t.

Likewise, temporal translation continuity of u in L2 gives

    E sum_tau |u(tau+h,R_tau)-u(tau,R_tau)|^2 -> 0.       (QSR3)

The ordinary graph itself transfers at source times only to the pre-jump
velocity:

    V_(tau-)=u(tau,R_tau),                              (QSR4)

by the same bounded-intensity compensation. Thus

    V_tau-u(tau,R_tau)=W_tau.                          (QSR5)

## QSR3. The actual physical displacement sees the receiving velocity

The bounded conditional bracket density gives, at every source stopping time,

    E[ sup_(0<=a<=h)|V_(tau+a)-V_tau|^2 | F_tau]<=C h.

Hence

    E sum_tau |[X_(tau+h)-X_tau]/h-V_tau|^2<=C h.        (QSR6)

One may instead use the integrated martingale second moment directly.
This statement is under the original post-source continuation, with no
change of future coefficients.

The quantile identities X_t=Q_t(R_t) hold in ordinary dt dP occupation.
They hold at each source tau by bounded source compensation, because X and
R are continuous. For the shifted source tau+h they hold for almost every
deterministic h: apply Tonelli pathwise to the ordinary full-time identity,
shift by the countably many actual source times, and then average.
The same argument applies to the whole graph at tau+h.

If the actual spatial quantiles have a jointly continuous version on the
relevant compact mass strips, the quantile identity holds at all ages.
That extra regularity is not required for the almost-every-age conclusion.

## QSR4. A nonzero response in the FUTURE quantile metric

For good ages h define

    A_h(tau)=
       [Q_(tau+h)(R_(tau+h))-Q_(tau+h)(R_tau)]/h.

Using X_tau=Q_tau(R_tau), the exact subtraction is

    A_h(tau)
       =[X_(tau+h)-X_tau]/h
            -[Q_(tau+h)(R_tau)-Q_tau(R_tau)]/h.

QSR2, QSR5 and QSR6 therefore prove

    E sum_tau |A_h(tau)-W_tau|^2 -> 0.                 (QSR7)

The current quantile is Q_(tau+h), not Q_tau. Replacing it silently by the
old quantile would introduce an uncontrolled moving-rank commutator.

Since each Q_t is nondecreasing, sign(A_h) agrees with the sign of the
rank displacement whenever A_h is nonzero. The annular lower mark size
therefore implies

    E sum_tau 1_{ W_tau (R_(tau+h)-R_tau)<=0 } -> 0.     (QSR8)

In particular an actual source jump must, immediately afterward, move the
rank in the direction of its velocity mark, up to a source-Palm error
vanishing as age tends to zero. Continuous rank does not make this response
zero; it makes its unscaled displacement vanish.

Multiplication by the bounded source mark and Cauchy--Schwarz also give

    E sum_tau W_tau A_h(tau)
                      -> E sum_tau |W_tau|^2
                       =E integral_I integral |w|^2 J_t(w)dw dt. (QSR9)

For a nonzero constant lower annular category, the last quantity is strictly
positive. This is an actual source-response identity in the quantile metric,
not a sign assertion about an arbitrary formal rank flux.

## QSR5. An order-one graph increment over vanishing rank motion

For good ages, the whole graph at tau+h and the source identities yield

    B_h(tau)=u(tau+h,R_(tau+h))-u(tau+h,R_tau).

The actual velocity increment has source-Palm L2 norm O(h^1/2), while QSR3
pays the population field's temporal increment at the fixed pre-source rank.
Consequently

    E sum_tau |B_h(tau)-W_tau|^2 -> 0.                 (QSR10)

This is stronger than merely observing that the post-jump graph value is
unknown at the source instant. It specifies the size and sign of the
necessary receiving rank-scale oscillation.

When CIE/PRC's proper-class assumptions also hold, RSP3 simultaneously gives

    E sum_tau |R_(tau+h)-R_tau|
                          <=C h^kappa log(e/h).        (QSR11)

Thus the same actual source experiment has vanishing rank displacement and
an order-one graph-value increment. The receiving rank distribution still
has an age-dependent concentration cost. Approximate continuity of a Borel
u with respect to ordinary dt dm does not contradict QSR10.

## QSR6. What this changes, and the remaining obligation

QSR7--10 use both the actual path compatibility X=Q_t(R) and the genuine
velocity jump source. Neither FGT's source-free free-flow example nor FMR's
synthetic smooth rank equation has these combined identities.
They identify a concrete constraint that a hypothetical whole graph must
satisfy: every annular velocity innovation produces a first-order physical
separation in the future quantile metric, and an order-one receiving graph
oscillation at a rank displacement tending to zero.

These identities alone do not exclude that concentration. The ordinary
uniform rank law pays the PRE-source differentiation in QSR2--3. It does
not give a uniformly bounded density to the post-source rank at age h.
RSP's factor 1/h remains at that interface. Nor does an ordinary quantitative
time modulus for rank variation dominate the source-weighted difference
quotient A_h, which divides by h.

A concrete next action is to combine QSR7 with additional actual quantile
geometry to bound the source-Palm graph increment B_h by a quantity tending
to zero. Any such bound must retain the receiving source measure; replacing
it by ordinary dt dm or by a frozen-prior rank coupling is not justified.


## QSR7. General barycentric residual and an exact even-source identity

The main quantile subtraction does not require a whole graph. Without QSR1,
the same proof of QSR2 and QSR6 gives, for good ages,

    A_h -> V_tau-u(tau,R_tau)
        =W_tau+[V_(tau-)-u(tau,R_tau)] in L2(M_A).    (QSR13)

Thus QSR7 is exactly the specialization that removes the pre-source
conditional-velocity residual.

For a constant even annular category J(w), let
ell=integral J(w)dw and q_A=integral w^2 J(w)dw. The source compensation
formula and conditional centering give the precise variance identity

    lim_(h->0) E sum_tau |A_h-W_tau|^2
       =ell integral_I E|V_t-u(t,R_t)|^2 dt.          (QSR14)

In particular a whole graph is equivalent to vanishing of this specific
source-Palm initial-response residual. This equivalence is qualitative and
does not supply the residual's required strict lower bound.

There is also an exact identity, before taking h to zero:

    E sum_tau W_tau A_h(tau)=q_A |I|                (QSR15)

for every good h. To verify it, use the quantile subtraction in QSR4.
The term W_tau Q_(tau+h)(R_tau) has zero expected sum by compensation:
the quantile field is deterministic, R_tau=R_(tau-), and integral wJ=0.
The same holds for W_tau X_tau. Optional sampling of the ACTUAL velocity
martingale gives

    E[X_(tau+h)-X_tau | F_tau]=h V_tau.

Finally V_tau=V_(tau-)+W_tau, and the pre-source cross term has zero
expected sum by the same even source compensation. The remaining sum
is h E sum W_tau^2=h q_A |I|.

QSR15 holds with or without monokineticity. Its strictly positive value
must therefore not be advertised as a contradiction to a whole graph.
The graph-sensitive content is the stronger L2 residual identity QSR14
and the receiving graph oscillation QSR10.

## QSR8. A quantitative endpoint bound without a crossing estimate

There is a stronger endpoint estimate under an explicit spatial
concentration hypothesis. Retain QSR1's finite-moment actual law, but do
NOT assume the whole graph. In addition assume that, uniformly for
t in [s,T],

    |F_t(x)-F_t(y)|<=C_F |x-y|^beta,  0<beta<=1.       (QSR16)

It is enough to have this bound for |x-y|<=1, because a CDF has oscillation
at most one. RLV1 records this consequence of spatial PTC in its actual
bounded-jump scope. The proof below requires only QSR16 and the QHI
finite-moment identities; it requires neither a near-constant row, CIE,
crossing counts, nor bounded variation of rank. If QSR16 is established
for an arbitrary-row finite-moment variant, the conclusion holds there
without a contrast restriction. This statement does not silently assume
a second moment for a full stable tail.

Assume explicitly E|X_s|^2+E|V_s|^2<infinity, that V is a square-integrable
martingale with predictable bracket density at most C_V, and that the
chosen actual annular source count has predictable intensity at most L
and marks bounded by b. All sources lie in I=[s,t_1], with t_1+H<=T.
These hypotheses give uniformly bounded second moments on this strip.

For each fixed 0<h<=H set

    Z_h(tau)=[X_(tau+h)-Q_(tau+h)(R_tau)]/h.

The source identity X_tau=Q_tau(R_tau), paid by predictable source
compensation, gives

    Z_h=[X_(tau+h)-X_tau]/h
                 -[Q_(tau+h)(R_tau)-Q_tau(R_tau)]/h.

The first term has a uniformly bounded L2(M_A) norm: QSR6 pays its
difference from V_tau, and

    E sum_tau |V_tau|^2
        <=2L integral_I E|V_t|^2 dt+2b^2 L|I|.

For the second term the deterministic future quantile field is evaluated
at the PRE-source rank. Compensation and the H1 time identity yield

    E sum_tau |[Q_(tau+h)(R_tau)-Q_tau(R_tau)]/h|^2
      <=L integral_I ||[Q_(t+h)-Q_t]/h||_2^2 dt
      <=L integral_s^T ||u_t||_2^2 dt.

Thus

    sup_(0<h<=H) E sum_tau |Z_h(tau)|^2<=C.           (QSR17)

For a continuous probability CDF and its standard generalized inverse,
F_t(Q_t(m))=m for EVERY 0<m<1. Source ranks avoid the two endpoints by
compensation. Consequently QSR16 gives directly

    |R_(tau+h)-R_tau|
      =|F_(tau+h)(X_(tau+h))
                      -F_(tau+h)(Q_(tau+h)(R_tau))|
      <=C_F h^beta |Z_h(tau)|^beta.

Holder's inequality on the finite source-Palm measure now proves

    E sum_tau |R_(tau+h)-R_tau|^p<=C_p h^(beta p),
                         0<p<=2/beta.                (QSR18)

QSR18 holds for EVERY deterministic age h in (0,H]. It does not evaluate
X_(tau+h)=Q_(tau+h)(R_(tau+h)), or the whole graph, at a receiving endpoint;
the exact CDF/inverse identity uses the OLD rank as its argument. The
ordinary quantile H1 identities in the pre-source calculation hold for
almost every (t,m) for each fixed h, which is precisely what bounded
predictable compensation needs. No common pathwise exceptional set for
all h is asserted or needed. QSR7--10 and QSR13--15 retain their stated
deterministic full-measure good-age qualification.

The same proof gives Z_h -> V_tau-u(tau,R_tau) in L2(M_A) for every
deterministic h tending to zero. Unlike A_h, this variable does not need
a receiving quantile identity.

For the capped age-averaged receiving measure nu_h in RSP6--8, QSR18 with
p=1 and the post-source martingale increment bound improve the weak
trace estimate to

    d_BL(nu_h,S)<=C[h^beta+h^(1/2)+h].                (QSR19)

Indeed average the time, rank and velocity displacements over 0<a<h;
the replacement of the multiplicity count by its indicator costs O(h)
by the bounded-intensity factorial count estimate already proved in RSP.
The measure cap remains nu_h<=h^(-1) Gamma. Neither QSR18 nor QSR19 gives
bounded compression at a fixed age, control of rank TOTAL VARIATION, or
convergence for an arbitrary Borel graph defect. This sharper endpoint
bound therefore quantifies the source trace debt without closing it.

## Sources actually inspected

- ../2026-11-01-window/carrier_packing_quantile_hilbert_interface.md, QHI1--5.
- ../2026-11-01-window/carrier_packing_actual_rank_low_variation.md, RLV1--7.
- rank_source_palm_crossing_and_receiving_trace.md, RSP1--12.

