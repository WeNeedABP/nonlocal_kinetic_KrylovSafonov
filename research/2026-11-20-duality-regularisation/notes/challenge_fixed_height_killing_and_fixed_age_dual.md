# Fixed own-height killing localizes the native current to a fixed age band

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **FHK34**.
Status: exact cohort-dependent killed-law construction, source/exit accounting, passive quadratic wedge balance, and a fixed positive-age current gate. The original theorem remains open at a now fixed-age, source-compatible dual comparison.

Complete inputs read: GOT34 **083ad87e3b54e5e919023d5fbe7c5ce364a01a7a** and its audit; GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd** and its audit; HLC34 **645992ae10a2919df54b5c4b88b09a5caf52d58b**; SWQ34 **3cdaf5671739f34a4c31858ff7b01737618599a9**; IFA34 **65d6f64c07547bf53bec5ead4e36310366e1f708**; UNW34 **aee5cd5dae00e0bbf3cce3dd8be775817bd58e06**; FUC34 **c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**; and the literal ZBU/ZDH/GAP/QFF native height construction used in those notes. The bounded-height proposal was sent to the parent before this derivation; the parent requested the exact killed balance and the comparison with the initial face.

## 1. Fix the resource horizon, wedge and height level in that order

Choose a structural resource horizon `T_*<=1/4`, a fixed `0<zeta<1`, and a structural H such that

    T_w=H/zeta<=T_*/2.

Use the actual selected row range `ell=lambda/2<=q<=U`. Reserve a constant physical branch `lambda_b=ell/2` and use the triangular observer amplitude `b=lambda_b/2`, as in UNW/FUC. The normalized native initial atoms and the observer on the age strip `[H/2,H]` give a structural number `c_init>0` such that

    I_e=int_e^H M(0,h)dh>=c_init,       e<H/2.     (K1)

This lower bound involves only the initial atoms. It does not require a later-time coarse face to remain large.

Let M0 be a fixed structural height threshold, to be chosen large below. It is NOT the feature cap. Take M0 at least `max(1,c0)` and then take alpha small enough that `alpha M0<=1/16`. At a sufficiently large classical stage the two own initial heights are below M0.

For cohort i define the literal stopping time

    tau_i=min(tau_box, inf{t:H_i(t,Z_t)>=M0}),     (K2)

using the globally nonnegative ORIGINAL native H_i. The true jump receiver and crossing time are recorded. The corresponding live measure is

    M_i(t)=Law(Z_t; I=i, t<tau_i).

The phase row itself will be common and state-only. Only this analysis killing rule differs between the two cohorts.

## 2. The selected law is constructed with this killing declared in advance

One cannot stop an old GOT/GST law a second time and simply reuse its aggregate source constraint. That constraint used the old live posterior. Here the height killing is part of the experiment BEFORE choosing the row.

At a finite classical stage use the two deterministic time-dependent domains

    D_i(t)=D_j intersect {H_i(t,.)<M0}.

In the positive renewal or compact mild-map construction replace the killed constant-baseline propagator by the cohort-i propagator killed on leaving D_i(t). These are known stopping rules for the constant baseline, dominated by its full transition measure. The proposal gain for cohort i keeps a receiver only if it lies in D_i(t); otherwise it records the actual exit receiver and removes that particle.

The selected excess row q_M-ell is still ONE Borel function of time, source phase and mark. It is computed from the declared live pair and its common output tests. The immutable label is not an acceptance argument. In fact the global height sum prevents D_0(t) and D_1(t) from intersecting for the present small alpha, so the live source posterior is exactly 0 or 1 on its support. Domain membership is a state property, not a hidden path-label instruction to the row.

The fixed-parameter proposal Lipschitz proof is unchanged: the new receiving indicator is a fixed deterministic function for each component, bounded by one. The positivity statement is also unchanged:

    N_i(M)+L0 M_i>=0,
    mass[N_i(M)+L0 M_i]<=L0 mass(M_i).            (K3)

For GOT, the two sub-Markov propagators therefore give the same causal short-interval contraction and iteration. For GST, the candidate density pair is required to vanish outside its respective D_i(t); this is a closed convex condition in space-time L1. The compact positive-map proof applies separately to the two components. Its free-evolution representation has an immigration measure and the actual cohort exit measure. Their masses are uniformly bounded at the finite stage; their receiving tails are tight by the same upper-row large-mark estimate. Height exits inside the box add no new spatial tail. Thus the same compactness proof, not an unproved continuity of an exit boundary, supplies the fixed point.

Freeze the resulting deterministic flow and row. Construct one conservative common phase process with that state-only row, and apply K2 to the two initial analysis cohorts. Its live marginals are the fixed point by the linear killed renewal equation. This realizes the selected law without interpreting the live pair itself as the marginals of a common conservative Markov transition. In particular RPR's conservative-posterior monotonicity is NOT automatically an identity for this differently killed pair.

The objective may be the full current, its fixed-band restriction below, or the finite tail, but that choice is declared before this construction. No optimizer is reused for a changed objective.

## 3. Re-derived height budget pays the cohort-dependent sink

On the new live pair impose exactly GOT's per-time constraint, or GST's global occupation constraint, using its actual source posterior. The literal field inequality is unchanged on every live source:

    (T+L_q)(alpha H_i)
       <=A alpha+epsilon_j+(1-2i)L_u W_j.         (K4)

Stopped Dynkin applies at K2, retaining the true height at the crossing receiver. The fields are globally nonnegative and have the same subcritical receiving growth, so the finite-stage and tail passages are the original ones.

For the per-time GOT version, after its declared j-first errors,

    E H_I(t wedge tau_I,Z_(t wedge tau_I))<=A t,
    P(tau_height<=t, tau_height<=tau_box)<=A t/M0. (K5)

For the GST version the exact resource is instead

    int_0^T_* E H_I(t wedge tau_I,Z_(t wedge tau_I))dt
                          <=K_*:=A T_*^2/2,       (K6)

in the first limit, with the genuine initial and finite-penalty errors retained before it. If a height exit occurs by T_w, its stopped height contributes at least `M0(T_*-T_w)` to this integral. Hence

    limsup_j P(tau_height<=T_w, tau_height<=tau_box)
                               <=K_*/[M0(T_*-T_w)].         (K7)

A source allowance d_alpha adds `d_alpha/alpha` to K_* and has that actual cost in K7. Zero allowance is used below. The box-exit probability tends to zero first by the unchanged upper-row bound. Thus the complete removed mass before the wedge closes is bounded by the right side of K7 plus the true box-exit error.

This is a new proof on the new killed law. It does not infer an arbitrary-extra-stop estimate from the old mean-only source statement.

## 4. Exact quadratic balance with the two different exit measures

Let Xi_i(dt,dz) be the positive measure of actual exit times and receiving phases for cohort i. In the weak forward equation the live pair satisfies

    T M_i=L_q^*M_i-Xi_i.                          (K8)

The full generator in K8 keeps the receiving gain before killing. The positive exit measure removes that same gain when it is outside the live domain, and also records continuous transport/time-boundary exits. It is not a compact-receiver substitute.

After observation, the removal term is `-K_h*Xi_i`. The quadratic overlap is increasing in each density and has first variations in [0,1]. Therefore removal produces a nonnegative overlap loss D_exit(h,dt), of total size at most the removed mass. At an atom this is the exact finite difference of the overlap; equivalently integrate its first variations along the removal segment. On its continuous part it is the usual tested source. The Lipschitz bounded-variation chain rule therefore handles both parts without a false atom linearization.

For the direct full-current organization write `r=q-lambda_b>=0`, let C_r(t,h) be its complete tested current, and retain the genuine positive actions P_full of FUC. The exact unweighted shrinking-wedge balance is

    I_e+(1-zeta)S_e+int_(Omega_e)P_full
       =F_e-int_(Omega_e)C_r+D_exit(Omega_e).      (K9)

Here `Omega_e={0<t<(H-e)/zeta, e<h<H-zeta t}`. Every exit contributes only over its actual available age interval, so

    0<=D_exit(Omega_e)<=H P(tau_I<=T_w).          (K10)

This estimate does not require that the two cohorts have the same killing rule.

Alternatively insert TQB's algebraic finite-flux split in the same balance. Its complete inner covariance is paid by IFA/UNW, with the same positive sloping face and an additional `C kappa^(4-2sigma)B_e` debit. K6 and HLC keep B_e structurally bounded independently of M0. Thus one can choose fixed kappa as in UNW and retain the finite-tail gate as well. No new derivative of the split is introduced by the killing.

## 5. The positive initial face pays the height-exit loss independently of core separation

Choose M0 sufficiently large that

    H K_*/[M0(T_*-T_w)]<=c_init/8.                (K11)

This choice is made after H, the observer and c_init are fixed, but before alpha, the classical approximation and the row construction. The initial atoms remain alive for large j, so c_init is unchanged. No factor involving `exp(-C M0)` occurs in K11.

At a live source the own height is strictly below M0. QFF/GAP therefore separate the two entire live supports by a fixed kinetic distance at least `exp(-8M0)`, after the stated small-alpha/classical restrictions. There is no high-own-height source remainder in their classifier. The triangular observer consequently gives

    M(t,h)<=C[ h exp(8sigma M0)
                +h^(1+sigma)exp(8sigma(1+sigma)M0)]
            =:C_M0[h+h^(1+sigma)].               (K12)

This bound is uniform over the actual live laws in the declared row range and retains the full observer tails. Hence the fine face tends to zero as e decreases to zero, with M0 fixed. The law can be chosen independently of e as explained in the next section.

Using K1, K7, K9--12, positivity of the sloping face and reserves, and the first classical passage gives

    liminf_(alpha->0) liminf_j liminf_(e->0)
                         [-int_(Omega_e)C_r]>=3c_init/4,    (K13)

with the constant reduced to retain all vanishing approximation debts. The small-e limit is legitimate on one fixed law when its objective is declared on a fixed positive age band. Equivalently one may keep finite e and use the uniform bounds in K12 before taking the ordered limits. This is not the old alpha-dependent fine-age diagonal.

The kernel separation in K12 may be exponentially small in M0, but only dictates how small the proof's fine age must be. It does not reduce the initial face or multiply the exit debit. This is the precise sense in which the initial face absorbs the O(1/M0) removal loss independently of that exponential.

## 6. All required negative current can be localized to fixed positive ages

FUC's complete residual-row lower bound is

    C_r(t,h)>=-C M(t,h)/h.                        (K14)

Therefore K12 gives, uniformly over the selected laws,

    int_(Omega_e intersect {h<h0}) [C_r(t,h)]_- dhdt
                  <=C C_M0 T_w[h0+h0^(1+sigma)/(1+sigma)]. (K15)

Choose one `0<h0<H/2` so that the last quantity is at most `c_init/8`. This choice is structural, after M0, and independent of alpha, j and e. Then K13 implies the fixed-band gate

    liminf_(alpha->0) liminf_j
       [-int_{0<t<T_w, h0<h<H-zeta t} C_r(t,h)dhdt]
                                                  >=c_init/2. (K16)

For the finite-tail organization, UNW's lower bound replaces K14 by `Tail>=-C kappa^(-sigma)M/h`; the same argument gives a fixed band after retaining that fixed kappa factor and the paid inner error.

We may NOW declare the objective of the row construction to be exactly the full current on the fixed band in K16. All constants entering the choice of M0 and h0 were uniform consequences of the source constraint and row bounds, so this is not circular. The constructed law does not depend on the auxiliary proof cutoff e. Its first source construction only needs the fixed preliminary coefficient bound `C log(H/h0)`, not a bound deteriorating along a native fine sequence.

The positive actions and the signed full current near age zero have finite integrated bounds from K9, K12 and K14. One can justify the small-e passage by retaining their positive and negative parts separately; the negative part is uniformly integrable by K15. No divergent signed quantity is being silently cancelled.

## 7. Exact dual and a quantitative source consequence

For the fixed-band objective put

    c_band(t,z,w)=sum_i r_i(t,z)
             int_(h0)^(H-zeta t) delta_w^2(K_h^*T_i)(z)dh,
    b_H=(T_*-t)(1-2r_1)delta_w^2 W_j.             (K17)

The age integral in K17 is explicitly `int_(h0)^(H-zeta t)` when the upper endpoint exceeds h0, and zero otherwise. GST's exact one-scalar nonnegative dual applies to this separately declared objective. Its source constraint is imposed on this actual height-killed pair throughout the resource interval, not on the original un-killed law.

On the live support, `r_1` is exactly 0 or 1. For any tau>0 define the residual on the actual controlled annulus A

    R=c_band-tau b_H.

The original classical annular choice supplies the uniform exterior absolute-curvature debt

    E_j^ext=sup_live int_(A^c)|delta_w^2 W_j|nu(dw)
                 <=C_j rho^(2-sigma)+C M_j R_mark^(-sigma),

which tends to zero first. This is the same full receiving debt retained in ODP/GST. At every live source,

    int |delta_w^2 W_j|nu(dw)
       <=[C log(H/h0)+int_A |R|nu(dw)]/[tau(T_*-t)]
                                                    +E_j^ext. (K18)

This is a direct rearrangement using `|1-2r_1|=1` and TDP's absolute kernel bound. It does not require BCR's exact global rigidity or a small pointwise residual. On the objective horizon `T_*-t>=T_*-T_w`, the original source equation gives the corresponding actual-source L1 material-derivative estimate after integrating K18 against M.

The finite dual support integral is at least `(lambda/4)int_A|R|` at a chosen multiplier, while its infimum and the fixed-band linear objective are uniformly bounded by the deterministic kernel envelope. Thus a near-minimizing multiplier has a uniformly bounded integrated ANNULAR residual. Together with the separately retained E_j^ext, a sequence of diverging multipliers forces the material derivative to vanish in L1 on this live source carrier as the classical debts vanish. No full-mark dual estimate has been inferred merely from an annular constraint. This conclusion has no claim about material derivatives on deterministic connecting flights or new receiving spatial fibres.

## 8. Exact remaining obligations

The fixed-height construction removes the rare-height concentration from the fine-age part of the passive ledger and leaves a full-current dual on a fixed positive observation band. It also makes the live raw source labels exactly pure. These are actual changes of the declared auxiliary experiment, with the source budget re-established on that experiment.

The live carrier still occupies only the two height cores. Neither its purity nor K18 creates a full-centre velocity-fibre relation for BCR, a positive spatial reference density, or the flight coverage required by PFR. A uniform strict lower bound for the optimized fixed-band residual current, incompatible with K16, remains to be proved. The O(1/M0) sink can be absorbed by the positive initial face, but that fact alone is not such a lower bound.
