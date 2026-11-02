# Actual annular source Palm crossing bounds and the receiving graph trace

Date: 2026-11-02. Author: /root/rank_source.
Status: written auxiliary candidate, with the full ordinary-graph gate explicitly
retained. Independent reconstruction requested. This note makes no claim about
the unrestricted Holder target.

## RSP1. Exact scope

Use one real kinetic law X'=V in CIE's proved proper row class, with bounded
initial phase and the source conditions of CIE1. This includes its fixed
near-constant class, or the separately proved strict low-order contrast class;
it does NOT assert arbitrary-contrast arbitrary-row crossing estimates.
On a buffered horizon [s,T], retain PRC's actual continuous BV rank
R_t=F_t(X_t), uniform at deterministic times, and an independent copy (X',V').
Use the full stable upper row and the available uniform buffered spatial
Frostman estimate with exponent beta>0.

Select an actual finite-rate source category A by independent thinning of
velocity jumps. Its predictable marked intensity is J_t(w)dw dt, with

    0<=J_t(w)<=C_A 1_{a<=|w|<=b},   0<a<b<infinity,
    integral J_t(w)dw<=L.

Its mark can depend on the current original history through J. The category
does not replace the original law. Source times tau are restricted to a fixed
buffered deterministic interval I=[s,t_1], with t_1+H<=T. Counts below are
strictly after tau; at source tau the pair state is the actual POST-jump state.
Write

    D_tau=X_tau-X'_tau,
    Y_tau=V_tau-V'_tau.

Take CIE's fixed exponents a_0 and q_+ and weight

    W(D,Y)=1+(|Y|+(b_0|D|)^(1/(1+sigma)))^(-a_0)
                +|Y|^q_+ +|D|^(q_+/(1+sigma)),

where a_0/(1+sigma)<beta and a_0<sigma. The source annulus endpoint a is
unrelated to CIE's negative-power exponent a_0.

For any fixed 0<r<sigma put kappa=beta*r/(beta+r)>0.

## RSP2. Source-weighted strict-future exponential moments

There exist theta>0 and C<infinity such that

    E sum_(tau in A intersect I)
         exp(theta N_pair((tau,tau+H])) <= C.          (RSP1)

Here N_pair counts all meetings of the original two physical paths. In
particular no changed law, frozen prior, or future-valued compensator appears.

Proof. Conditional CIE9 at the bounded stopping time tau gives

    E[exp(theta N_pair((tau,tau+H])) | F_tau]
                                              <=1+C W(D_tau,Y_tau).

Enumerate the actual source times and condition at each one, then use Tonelli.
Only the resulting F_tau-measurable POST-source weight is compensated.
The compensation integrand is W(D_t,Y_(t-)+w). D is unchanged at the
velocity jump. Its inverse-power term is bounded by
C |D_t|^(-a_0/(1+sigma)), independently of w. The pre-source joint law
is the ordinary independent pair law, multiplied by the bounded source
intensity; PTC pays its inverse moment on the buffered interval.
The bounded annular mark shifts preserve the positive sub-stable velocity
moment. The position moment follows from the ordinary path moment bound.
Therefore E sum_tau W(D_tau,Y_tau)<infinity, structurally in this scope.

Source times with D_tau=0 have probability zero: compensate the indicator
and use the ordinary independent spatial nonatomicity. Simultaneous jumps
of the independent second path also have probability zero. Thus the stopping
source is away from CIE's excluded joint origin almost surely. This completes
the proof of RSP1.

## RSP3. The deterministic time modulus survives actual source Palm averaging

For 0<h<=min(H,1),

    E sum_(tau in A intersect I) N_pair((tau,tau+h])
                           <=C h^kappa log(e/h),       (RSP2)

and

    E sum_(tau in A intersect I) TV(R;[tau,tau+h])
                           <=C h^kappa log(e/h).       (RSP3)

Proof of RSP2. Regard E sum_tau as a finite measure on source-marked
original pair paths; it need not have mass one. Let A_h be the event that
a meeting occurs strictly after its marked source and by age h.
For B>=1, a meeting while |Y_tau|<=B and
sup_(0<=u<=h)|Y_(tau+u)-Y_tau|<=B requires |D_tau|<=2Bh.
Consequently

    (E sum_tau) 1_(A_h)
       <=C[(Bh)^beta+B^(-r)+h B^(-sigma)].             (RSP4)

The first term is compensated at the PRE-source state: position does not
jump, J is bounded, and ordinary pair PTC applies. The second is paid by
the bounded annular mark and the ordinary r-th velocity moment. For the
third use the actual conditional stable maximal estimate after tau and
then compensate only the total source count. No future event is treated
as predictable. With B=h^(-beta/(beta+r)), RSP4 is at most C h^kappa.

RSP1 gives a bounded exponential integral under this same finite
source-marked measure. Jensen on A_h therefore yields

    (E sum_tau) [N_pair((tau,tau+H]) 1_(A_h)]
       <= (p_h/theta) log(C/p_h),  p_h=(E sum_tau)1_(A_h),

which proves RSP2. The nonnormalized formula is legitimate by normalizing
the restriction to A_h; the exponential integral C includes its mass.

For RSP3 use PRC8 as an inequality of positive measures on the ENTIRE
buffered strip:

    |dR|(first path) <= E'[meeting-count measure | first path].

It holds outside one first-path null set, so it can be integrated over
the random intervals [tau,tau+h] and summed over the actual first-path
source times. Tonelli and RSP2 give RSP3. This is why an interval-by-interval
exceptional-set argument is unnecessary.

The same conditional Jensen argument with PRC8 and RSP1 also gives

    E sum_tau exp(theta TV(R;[tau,tau+H]))<=C.         (RSP5)

These are source-Palm bounds on FUTURE crossing and rank motion. They do
not identify the ordinary graph at the source's POST-jump velocity.

## RSP4. Capped young-source receivers and their exact weak limit

Define the finite birth measure

    S(phi)=E sum_(tau in A intersect I) phi(tau,R_tau,V_tau).

For 0<h<=H let

    C_h(t)=# {tau in A intersect I : tau<t<=tau+h},
    B_h(t)=1_(C_h(t)>=1),

and the positive receiver measures

    tilde_nu_h(phi)=h^(-1) E integral C_h(t) phi(t,R_t,V_t)dt,
    nu_h(phi)=h^(-1) E integral B_h(t) phi(t,R_t,V_t)dt.

All times lie in [s,T]. The uncapped identity is exactly

    tilde_nu_h(phi)
        =E sum_tau h^(-1) integral_0^h
                        phi(tau+u,R_(tau+u),V_(tau+u))du. (RSP6)

Every fixed positive-age receiver is absolutely continuous with respect
to ordinary rank-velocity occupation Gamma. The capped receiver satisfies
the explicit measure bound

    0<=nu_h<=h^(-1) Gamma.                            (RSP7)

Moreover

    ||tilde_nu_h-nu_h||_TV<=C L^2 T h.               (RSP8)

Indeed C-1_(C>=1)<=(C(C-1))/2. For each deterministic recent interval of
length at most h, the bounded intensity gives E[C(C-1)]<=L^2 h^2,
by the ordered-pair compensator identity. Integrate in t and divide by h.

By the actual right continuity of (R,V), RSP6 tends to S on bounded
continuous tests. Dominated convergence is paid by the integrable
actual source count; RSP8 gives the same limit for nu_h.

There is also a quantitative bounded-Lipschitz bound. For any fixed
0<q<min(1,sigma), the conditional stable moment bound after tau and
RSP3 give

    d_BL(nu_h,S)
       <=C [h^kappa log(e/h)+h^(q/sigma)+h].          (RSP9)

The rank difference is bounded by future rank variation. The velocity
difference is tested only by min(1,|Delta V|), bounded by |Delta V|^q;
conditional sub-stable increments have q-th moment C u^(q/sigma).
Time contributes C h. Averaging u in (0,h) and using RSP8 proves RSP9.

RSP9 is a weak quantitative receiving trace. Its test class cannot be
enlarged to arbitrary Borel graph tests without an additional argument.

## RSP5. What a whole ordinary graph would force

Suppose, as a conditional hypothesis, that

    Gamma(dt,dm,dv)=dt dm delta_(u(t,m))(dv)

for one finite jointly Borel u on the buffered horizon.
Compensation transfers this identity to PRE-source values:

    V_(tau-)=u(tau,R_tau) at every selected source tau, almost surely.

Indeed R is continuous and adapted, so u(t,R_t) is predictable. The ordinary
graph identity holds equally with V_- in dt occupation, and the annular
intensity is bounded. This argument does not transfer the POST-source value.

For definiteness select a nonzero fixed lower category
J(w)=j_0 1_(a<=|w|<=b), b<=1, permitted by the retained lower row on this
annulus. Its total rate ell>0 is constant. The birth measure is then exactly

    S(dt,dm,dv)=1_I(t) dt dm J(v-u(t,m))dv.           (RSP10)

Thus, for g(t,m,v)=min(1,|v-u(t,m)|),

    S(g)>=a ell |I|>0,       nu_h(g)=0.             (RSP11)

The latter follows because nu_h<<Gamma, despite RSP9's weak convergence.
This is a CONDITIONAL necessary trace defect of any whole graph under
the actual source; it is not an independently constructed counterexample.

More quantitatively, let b(t,m) be any globally Lipschitz comparison field
on the compact time/mass strip, extended Lipschitzly outside, and put

    E_b=integral_s^T integral_0^1 min(1,|u-b|)dm dt,
    omega(h)=h^kappa log(e/h)+h^(q/sigma)+h.

The bounded-Lipschitz test g_b=min(1,|v-b(t,m)|), RSP7, RSP9 and RSP10 yield

    a ell |I|
       <=(ell+h^(-1)) E_b+C(1+Lip(b)) omega(h).     (RSP12)

The graph approximation has to be accurate relative to h AND sufficiently
slowly varying at the actual receiving scale. Qualitative Lusin approximation
alone does not supply that joint choice. In particular the newly paid
source-Palm rank motion does not remove the receiving density factor 1/h.

## RSP6. Relation to the remaining target

The new contribution is the ACTUAL lower-source Palm extension RSP1--5,
and its quantitative receiving trace RSP9. Earlier deterministic-time
CIE bounds and CRD's crossing-receiver identity do not by themselves state
this source-marked estimate. The proof keeps the stopping-source weights
and original responding paths, and compensates no future quantity.

The whole graph/current compatibility gate remains open. To use this note
for closure, one needs an argument strong enough to control the Borel test
in RSP11 despite RSP7, or a property of the actual quantile/source evolution
that violates the necessary inequality RSP12. No such property is established
here. The unrestricted target also still requires reaching arbitrary rows,
not only the proper crossing classes used for RSP1--9.

## Sources actually inspected

- ../2026-11-01-window/lower_activity_conditional_inverse_speed_exponential_count.md,
  CIE1--9 (especially stopping sources, exponential count, and time modulus).
- ../2026-11-01-window/carrier_packing_positive_rank_collision_measure.md,
  PRC1--7 (finite Borel current and exact pair-meeting representation).
- ../2026-11-01-window/carrier_packing_crossing_receiver_domination.md,
  CRD1--4 (positive-age receiver domination and its age cost).
- ../2026-11-01-window/root_strong_collision_graph_trace_diagnostic.md,
  FGT1--4 (free-law graph-trace obstruction).
- ../2026-11-01-window/lower_activity_forced_monokinetic_rank_calibration.md,
  FMR1--4 (synthetic rank equation and missing actual compatibility).

