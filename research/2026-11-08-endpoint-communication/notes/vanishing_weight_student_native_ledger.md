# A vanishing weight closes the all-order Student source and scale ledger

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: VSW.
Status: **auxiliary actual-law and native entropy reduction; independent
audit requested.** The remaining original receiving-row covariance
is not bounded.

This combines SIG's Student scale-gap estimate, PGT's positive
Pearson transport channel, and NBR's live-field source-square
calculation. Two true additive sources are used on one physical
law. A vanishing weight on the less observed population pays the
Student scale derivative, while its entire original collision
current has a finite normalized debit. This removes the previous
sigma<1 scale restriction without retaining an unpaid original
current at the less observed level.

The final current is the SAME fully observed Student current
covered by HAR/PSR, including all original receiving tails. No
physical law is replaced by an analytic receiving row.

## VSW1. Both actual sources fit one native structural margin

Retain the original TSC row

    lambda_*<=k<=Lambda_*,

its immutable initial bit I, the same continuous U_alpha, and
F_t=clip_[0,1]U_alpha(t,Z_t). On the new law below write

    F=F_0+M^F+B^F,

including its possible continuous martingale bracket and its
continuous predictable finite-variation source.

Let p_H^+ be the normalized Student density with tail order
d+sigma+2. Let Gamma_H be PSR's POSITIVE connecting probability,

    p_H^+*Gamma_H=p_H^-,

where p_H^- has tail order d+sigma. Both channels are even and
satisfy full stable domination

    p_H^+(w)<=C_p H^sigma nu(w),
    Gamma_H(w)<=C_G H^sigma nu(w),
    nu(dw)=|w|^(-d-sigma)dw.                            (VSW1)

Fix p>1/sigma and, on 0<tau<=tau_c=1/2, put

    ell(tau)=log(e/tau),
    H(tau)=epsilon_0 tau^(1/sigma)ell(tau)^(-p),
    f_p(tau)=c_p H(tau)^(-sigma),
    f_G(tau)=c_G H(tau)^(-sigma).                       (VSW2)

Choose c_p,c_G>0 fixed so that

    C_p c_p+C_G c_G<=lambda_*/2

with the TSC half-margin convention. For larger remaining times
extend H positively, and cut both source rates off to zero for
tau>=1.

For each total diagonal time L in [2,3], the COMPLETE physical row
at s<L is

    q_s=k_s+
       [f_p(L-s)p_(H(L-s))^+
                  +f_G(L-s)Gamma_(H(L-s))]/nu.         (VSW3)

The two channels can be marked disjointly inside the old TSC row,
since their sum is at most lambda_* nu/2. Their total prefix count
has deterministic rate f_p+f_G. Doubling those marked channels gives
the strict-prefix density

    2^(N_p+N_G) exp(-int(f_p+f_G)).

Each positive-floor prefix is a true probability law and these
laws are consistent. CSP's measurable projective construction and
bounded-characteristic terminal extension apply unchanged. The
marked terminal likelihood need not be uniformly integrable and
is not used to transfer native estimates.

The sum of the two raw symmetric source drifts consumes at most
half the strict TSC curvature margin. Thus the SAME field has

    sup_(t<=L) E_(Q^L)|F_t-I|<=C D_alpha(3),
    E_(Q^L)([M^F]_L+TV(B^F;[0,L]))<=C D_alpha(3),
    D_alpha(3)=O(alpha),                               (VSW4)

uniformly in L, the positive copy floor, and the narrowing scale.
The complete row remains in one fixed stable interval. Both
sources retain their actual POST field values and full tails.

## VSW2. Two observations, one live field, and the weight

Use the genuine joint future copy with fixed amplitude
0<A<lambda_*. Let P_0 be the resulting population at physical
time t=L-tau, and let

    P_1=P_0*_v p_H^+.

For j=0,1 write

    u_j=E[F_t|O_j],
    r_j=E Var(F_t|O_j),
    Delta_0=r_1-r_0>=0.                                (VSW5)

All populations retain the actual control history. The conditional
field value F_t is frozen only when evaluating an observation
channel at a fixed physical time.

The same-prior Student source at level zero has frozen-label
Dirichlet square

    D_p^0=int P_0(z)int p_H^+(w)
                            [u_0(z+w)-u_0(z)]^2dw dz
         =Delta_0+int P_1(u_0-u_1)^2.                  (VSW6)

The Pearson channel at level one gives G=P_1*Gamma_H=P_0*p_H^- and

    D_G^1=int P_1(z)int Gamma_H(w)
                            [u_1(z+w)-u_1(z)]^2dw dz. (VSW7)

Define the vanishing deterministic weight

    a(tau)=K epsilon_0^sigma ell(tau)^(-p sigma),       (VSW8)

where K is fixed below. Take epsilon_0 small enough that 0<a<=1.
The combined risk is

    R=r_1+a r_0,        r_1<=R<=(1+a)r_1<=2r_1.        (VSW9)

In particular r_0<=r_1<=R. This inequality is essential when
normalizing the weight derivative and the less observed current.

The two useful clock identities are

    a f_p=K c_p/tau,
    a'=K epsilon_0^sigma p sigma/
                            [tau ell(tau)^(p sigma+1)]. (VSW10)

Since p sigma>1,

    int_0^(tau_c) a(tau)dtau/tau<infinity,
    int_0^(tau_c) a'(tau)dtau=a(tau_c)<infinity.        (VSW11)

The weight is increasing in tau and tends to zero at the fine face.

## VSW3. The changing Student scale is paid by the weighted true source

SIG's observation calculation applies to the bounded label F_t,
not only to an immutable binary variable. With the input P_0 fixed,

    |H partial_H r_1|<=C_score Delta_0,
    C_score=max(d,sigma+2).                            (VSW12)

The derivative term in the backward-copy risk balance is
+H' partial_H r_1. In the present schedule,

    H'/H=(1/tau)[1/sigma+p/ell(tau)].

Choose, for example,

    K>=8 C_score(1/sigma+p)/c_p.                       (VSW13)

Then, at every fine scale,

    |H' partial_H r_1|<=(a f_p/8)Delta_0
                                  <=(a f_p/8)D_p^0.  (VSW14)

This coefficient comes from the weighted physical Student source
at level zero. It does not require the Student scale generator
itself to be dominated by the original order-sigma Levy density.

The combined R is a sum of RISKS. Its exact weight-selection term
is +a' r_0. After division by R+eta it costs at most a', since
r_0<=R. Replacing this by a'/a would introduce a false divergent
clock.

## VSW4. Live-field jump products and the two actual source squares

Fix

    delta=(lambda_*-A)/4,         A_*=A+delta<lambda_*.

At level j let T_j denote the frozen-label ORIGINAL-k full-action
current with algebraic reference A_*:

    T_j=int P_j int Cov(F_t,k(w)|O_j) delta_w^2 u_j nu(dw)
         -int P_j int [E(k(w)|O_j)-A_*]
                                     (Delta_w u_j)^2nu(dw).       (VSW15)

The actual joint copy retains amplitude A. The increase to A_*
in VSW15 pays the original-row live jump cross by NBR's constant-
piece Young inequality. It is not a new copy law.

For a physical source channel K_H equal to either p_H^+ or Gamma_H,
its contribution from the three live jump terms at level j is EXACTLY

    -f_K Q_K^j,
    Q_K^j=E int K_H(w)
                 [Delta_w u_j(O_j)-Delta_w F(t,Z)]^2dw.            (VSW16)

This retains the true physical receiving value F(t,Z+w), with the
same observation noise kept during the jump. The complete B^F in
VSW4 includes the field's drift caused by BOTH sources. That drift
and the clipping compensators are not omitted or counted again.

The elementary comparison

    -f_K Q_K^j<=-(3/4)f_K D_K^j
                      +3f_K E int K_H(w)|Delta_w F|^2dw            (VSW17)

costs only the actual source's jump bracket. It never creates
f_K E|F-I|.

Use VSW17 for the weighted Student source a f_p Q_p^0 and for
the Pearson source f_G Q_G^1. The OTHER two source terms,
-a f_G Q_G^0 and -f_p Q_p^1, are already nonpositive and may
be retained or dropped without a positive error. Their field
drifts remain inside the complete native B^F.

The original-row cross at each level costs a fixed multiple of
its actual field jump energy and leaves precisely T_j. All
continuous martingale brackets retain their favorable sign.
The continuous predictable BV terms cost their true total variation.
Since a<=1, the sum of all positive native errors is a reflected
diagonal measure E_L with

    E_L([0,tau_c])<=C D_alpha(3).                      (VSW18)

No source-count moment or old/new terminal likelihood comparison
is used in VSW18.

## VSW5. Pearson transport has an integrable debit

There is no extra vertical-observation transport term at level zero.
At level one, PGT gives for the SAME true Pearson channel

    |W_1|<=C H sqrt[D_G^1 F_x^G(u_1)].                 (VSW19)

The common-field version of NBR's bounded-label estimate is

    F_x^G(u_1)<=C tau^(-2-2/sigma)
                         [r_1+D_G^1+a_F(t,L)],
    a_F(t,L)=E[F_t(1-F_t)]<=C D_alpha(3).              (VSW20)

One may prove VSW20 by a one-time Bernoulli completion with success
probability F_t. Its posterior is u_1. This is a pointwise algebraic
bound, not an additional physical immutable tag.

Young with a fixed fraction of f_G D_G^1, followed by a sufficiently
small fixed choice of epsilon_0, yields

    |W_1|<=f_G D_G^1/4
                      +g(tau)[r_1+a_F(t,L)],           (VSW21)

where

    g(tau)=C epsilon_0^(sigma+2)/
                     [tau ell(tau)^(p(sigma+2))],
    int_0^(tau_c)g(tau)d tau<infinity.                 (VSW22)

The small D_G coefficient produced by VSW20 has been absorbed into
the allowed fraction of f_G D_G^1. Its ratio to f_G is bounded by
C epsilon_0^(2sigma+2), so one fixed epsilon_0 suffices.

Combining the exact live variance identities, VSW14 and VSW16--21
therefore gives, at positive floors,

    d_tau R <= [T_1+a T_0]d tau
          -(a f_p/4)D_p^0 d tau-(f_G/4)D_G^1 d tau
          +g(tau)[r_1+a_F]d tau+a' r_0 d tau+dE_L.      (VSW23)

Both true source penalties are retained. Every earlier physical
protocol is fixed by L=t+tau; there is no past-law reselection
term hidden in this formula.

## VSW6. The entire less observed collision current is now paid

The pointwise CBR positive-current estimate gives

    T_0<=C [r_0+a_F(t,L)]/tau.                         (VSW24)

Here the reference in the current is A_*<lambda_*, whereas the
kernel scores come from the actual copy amplitude A. The CBR proof
uses only this positive lower bound for E k-A_* and the copy's
relative first/second velocity scores, so the two constants need
not coincide.

For completeness, its bounded-label justification uses the same
one-time Bernoulli completion: conditional on the actual phase,
field and row history, give a binary variable success probability
F_t. Its posterior is u_0 and its coefficient covariance equals
Cov(F_t,k|O_0). Thus its frozen current is exactly T_0, while its
Bayes risk is

    int P_0 u_0(1-u_0)=r_0+E F_t(1-F_t)=r_0+a_F.

The paired CBR bound therefore proves VSW24. No physical evolution
or conservation of this artificial variable is invoked.

Multiply VSW24 by a. Because r_0<=R, its normalized first part
costs C a/tau, NOT C/tau. By VSW11 that clock is finite. The
a_F part has the same finite clock and costs O(D_alpha/eta)
after normalization.

Set

    h(tau)=g(tau)+C a(tau)/tau+a'(tau).
    H_0=int_0^(tau_c) h(tau)d tau<infinity.              (VSW25)

Equations VSW23--24 yield the reduced native inequality

    d_tau R <= T_1 d tau
          -(a f_p/4)D_p^0 d tau-(f_G/4)D_G^1 d tau
          +h(tau)R d tau
          +[g(tau)+C a(tau)/tau]a_F d tau+dE_L.         (VSW26)

This is the all-order improvement: no original current from the
less observed population remains unpaid. Both the changing scale
and the Pearson transport have finite total positive debit.

## VSW7. Native moving faces and the remaining single collision current

The two-source row has uniform moments and retains the initial
tag masses. At the fixed positive coarse copy tau_c, the genuine
joint-copy risk of I has a structural positive floor. Extra
Student observation cannot lower it. VSW4 then gives a positive
floor for r_1 and hence R when alpha is small.

For fixed alpha, the terminal phase exists and both observations
tend to that same phase as tau decreases to zero. The continuous
bounded estimator F_alpha(t,O_j) gives

    lim_(tau->0) int_2^3 r_j(L-tau,tau)dL=0,
                                              j=0,1.  (VSW27)

The measurable actual Q^L family and its terminal extension are
those used in VSW3. The later physical strip is [2-tau,3-tau];
the coarse strip here is [3/2,5/2]. Neither is replaced by a
launch-time population.

Let eta=alpha^theta with 0<theta<1. Choose a positive fine floor
tau_0(alpha) after alpha so the averaged fine R is at most eta^2.
The continuous BV chain rule at positive floor and VSW26 give

    int_2^3 int_(tau_0(alpha))^(tau_c)
                   T_1/(R+eta)d tau dL
       >=theta log(1/alpha)-C-C alpha^(1-theta)
          +(1/4)int_2^3 int_(tau_0(alpha))^(tau_c)
                [a f_p D_p^0+f_G D_G^1]/(R+eta)d tau dL.           (VSW28)

The constant includes H_0 and is independent of the fine floor.
All non-collision positive costs are now finite or vanish.
There is no residual log(1/tau_0) from the less observed current,
weight selection, old field error, scale derivative, or transport.

The formula is first used at positive floors. It does not assert
absolute convergence of the remaining signed collision current.
A rectangular rewrite must retain both physical-time faces in
addition to these moving copy faces.

## VSW8. One finite receiving mark law at every stable order

The surviving T_1 is the full original-k current after the Student
observation, with reference A_*<lambda_*. PSR applies to precisely
this observed population. For a bounded live label, disintegrate
the frozen incoming law by y=F_t in [0,1], apply LAR/PSR separately
with uniform constants, and integrate y. The full receiving rows
have the form

    k_y^rec nu=a_0 nu+H^(-sigma)eta_y(z,w)Gamma_H(w),
    0<=eta_y<=C,             A_*<a_0<lambda_*.          (VSW29)

All outer marks remain present. These are analytic receiving rows
and are not substituted for the actual physical law.

Let

    bar eta=E[eta_y|observed z],
    c_F=E[y eta_y|observed z]-u_1(z)bar eta.

The retained quarter of the TRUE Pearson source in VSW28 combines
with T_1 into the exact finite-mark expression

    T_1-(f_G/4)D_G^1
      =-(a_0-A_*)D_nu(u_1)
       +H^(-sigma)int P_1 Gamma_H
             [2 c_F Delta_wu_1-(bar eta+c_G/4)(Delta_wu_1)^2].
                                                               (VSW30)

Completing the square leaves the positive residual

    H^(-sigma)int P_1 Gamma_H
                          c_F^2/(bar eta+c_G/4),        (VSW31)

together with both favorable squares. Formula VSW30 is valid at
EVERY 0<sigma<2. The order-one Student scale kernel has not been
dominated by an order-sigma kernel below sigma=1; its cost was
instead paid by the weighted level-zero physical source.

A sufficient remaining theorem would bound the signed normalized
integral of VSW30, or exploit its two negative squares and the
additional Student source penalty in VSW28 to pay VSW31, using
the native common-field temporal structure. The generic bound
C H^(-sigma)r_1 is still nonintegrable and does not do so.

The completed reduction preserves one actual physical history,
the same native field, both true sources, exact full colored
receiving actions, all tails, and the genuine moving faces.
The unrestricted target remains unresolved.

## Frozen provenance

- SIG, student_scale_gap_and_critical_source_absorption.md,
  ce0b988bc4a8610a0a142d56f734527449d4c254.
- PGT, student_pearson_weighted_transport_payment.md,
  42658aa4cde94cdd0dc7d3535fe2d06dadcc18ab.
- PSR version 2, positive_student_pearson_source_and_receiving_row.md,
  b977412115d5499523cc2c73fcad1b98b5ebd48a.
- NBR, native_bessel_refit_finite_transport_debit.md,
  e7761ba4d18d6a289d76f0964aa4f490f88d4ea7.
- CSP, critical_smooth_source_projective_native_law.md,
  b23244dc5c1cf244dd4b8c84efc73e8c115f9217.
- CBR, ../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md,
  5dd3b3572b229db29b7b87e036d95964a0d24507.
- LCV, live_common_field_variance_and_temporal_covariance_reduction.md,
  f066d819b4eb1a71c447b6ac84d110b2e2c0553c.
- HAR, hard_annular_positive_receiving_refit.md,
  f62fe6ce7a7eccd25857cd44ea588e9476f0b638.

The new feature is the vanishing weight a and the exact use of
r_0<=r_1 in its normalized costs. The underlying source, scale,
transport, native-field, and receiving-row identities are credited
to the frozen inputs above.

