# A common maximum potential pays contact cascades and every label switch

Date: 22 November 2026. Author: `/root/contact_envelope`.
The majority-cascade repair was suggested by `/root`; the maximum
potential and exact positive receiving-gap simplification are derived here.
Identifier: **CMC35-contact**.
Status: **written finite-law theorem; independent audit requested**.

This constructs ONE common phase-state Markov law, with an unchanged
strict positive constant stable floor between resets. It has the full
RSC expected source/curvature/material resources, small expected reset
variance, and a paid number of changes of the native majority. No direct
majority-changing jump is artificially killed. Only the actual physical
exit and a common gray-region exit are used. Spatial communication is
still an open consequence, not a conclusion of this theorem.

## 1. Exact fields, product separation, and finite-stage conventions

Use the two ORIGINAL bounded native exponential fields

    G_i=exp(-alpha F_i/2),    0<G_i<=1,    i=0,1,

on the same original source box and calendar time. They satisfy, at
legal sources in the original pointwise or a.e. sense,

    (Y+L_k)G_i>=B_i-A alpha,    B_i>=0,
    Gamma_k(G_i)<=4 B_i,    lambda<=k<=Lambda.       (M1)

Here Y=partial_r+epsilon v dot grad_x and all receiving integrals are
full. The fixed-source original row k and each B_i are evaluated at the
actual source of the new law, never at an auxiliary displaced source.

The finite classical source/receiver assumptions, attained Borel
velocity contact kernels kappa_i, all-contact localization, rough far
exterior, and true-exit conventions are EXACTLY those of VCR35
`contact_velocity_only_reference_resets.md`, exact
`dad8a999edbd182351d28f9c40f3757328e8672c`. Keep q in [q_0,q_f].
For a contact reset from v with field i,

    E_i[G_i(u)-G_i(v)]=W_i+(q/2)E_i|u-v|^2,
    W_i>=0,    E_i[u]=v.                            (M2)

Assume on the common live source region O the product bound

    G_0 G_1<=c_+<1.                                (M3)

Choose once sqrt(c_+)<g_*<1, and set

    M=max(G_0,G_1),    delta=1-M,
    M_i={z in O:G_i(z)>g_*},
    d_*=g_*-c_+/g_*>0.                             (M4)

The two open majority regions M_i are disjoint. At a live point with
M>g_*, its index i is uniquely determined by the current phase and
G_i-G_(1-i)>=d_*. Thus M is the same smooth field G_i in a neighborhood
of every live source. At a gray-region exit M<=g_*, the actual delta is
at least 1-g_*.

M3 is a literal native input, not an added target restriction. For
F_i=h_i+P from ZBU32/NMP34, with the actual nonnegative common P,

    alpha(F_0+F_1)
       =1+barrier_0+barrier_1+2E_j+2alpha P
       >=2 exp(-c_0 alpha)-1.

ZBU32 has exact blob `13364903477669cc33c67f721b252a011b191c57`;
its barrier lower bound and E_j,P>=0 give this inequality globally.
Hence G_0G_1<=exp[-(2 exp(-c_0 alpha)-1)/2], converging to exp(-1/2).
One fixed c_+ strictly between exp(-1/2) and 1 is valid for all small
alpha. No removal of P, change of native field, or product derivative
estimate is used below.

## 2. The full receiving gap for the common maximum

Fix a strict lower constant reference c in (0,lambda), and put
eta=lambda-c. At a live i-source define

    R_i(t,x,v;w)=M(t,x,v+w)-G_i(t,x,v+w)>=0,
    D_i=c int R_i(w) nu(dw).                       (M5)

M=G_i at the source, and their local equality makes R_i zero for all
sufficiently small marks at each finite classical stage. Thus D_i is
well defined with EVERY original receiver retained. At live sources,

    (Y+L_c)M=(Y+L_c)G_i+D_i
       >=B_i+eta N_i+D_i-A alpha-(Lambda-c)P_i,     (M6)

where P_i,N_i are the full positive/negative paired-curvature integrals
of the SAME original G_i. Set

    H_i=B_i+eta N_i+D_i>=0.                         (M7)

M6 is the RSC strict-reference split plus an exact positive receiving
gap. It holds in precisely the same pointwise/a.e. sense as M1. The
new law will retain c>0, so positive-age constant stable densities
legally evaluate an a.e. source during every between-reset segment.

If a stable jump starts in M_i and ends in the opposite majority while
remaining inside O, then

    R_i(receiver)>=d_* .                          (M8)

Indeed the receiving G_(1-i)>g_* and its product with G_i is at most
c_+, so G_i(receiver)<c_+/g_*. Thus D_i pays the ACTUAL rate of such
label changes, including their entire receiving values.

## 3. A contact cascade is a common barycentric kernel

At a deterministic mesh time with live source in M_i, sample kappa_i.
There are three possibilities for its actual receiver:

1. physical or gray exit: stop at that receiver;
2. receiver still in M_i: finish this cascade;
3. receiver in M_(1-i): immediately sample the contact kernel of that
   NEW current majority, at the same physical time and position, and
   repeat this rule.

At each individual step the exact maximum gain is

    E[M_after-M_before | source]
       =W_i+(q/2)E|Delta V|^2+E R_i(receiver).      (M9)

Here R_i(receiver)=M_after-G_i(after), with no stable factor c; the
notation distinguishes this reset receiving gap from the integral D_i.
All terms are nonnegative. This follows from M2 and M_before=G_i(before),
without a product-floor or Taylor approximation.

For a cascade stopped after at most n steps, conditional telescoping of
M9 yields

    E delta_final
       +E sum_steps [W_i+(q/2)|Delta V|^2+R_i(receiver)]
       <=delta_initial.                           (M10)

Every step that is followed by another step is a majority flip and has
R_i(receiver)>=d_* by M8. Therefore

    E(number of cascade flips)<=delta_initial/d_*,
    E(number of steps)<=1+delta_initial/d_*,
    E sum_steps |Delta V|^2<=2 delta_initial/q.      (M11)

The first bound, initially for truncated cascades, proves almost-sure
termination. Monotone convergence gives the resource bounds for the
completed cascade. The successive velocity increments are martingale
differences. Their uniformly bounded expected sum of squares makes the
stopped martingale uniformly integrable in L2; hence the total cascade
increment has conditional mean zero and

    E|V_final-v|^2=E sum_steps |Delta V|^2.          (M12)

Consequently the completed cascade is one common Borel Markov kernel
fixing x and preserving v. It is obtained by a countable composition of
the Borel step kernels and their Borel termination tests. Its live
receiver is a genuine contact for the CURRENT majority field: the last
step used that same field. A source/gray exit is retained in full even
if it occurs at an intermediate step.

There is no external initial color in this algorithm. The temporary
index is always read from the current phase. Intermediate steps can be
recorded in the finite cascade history for the resource sums; the
physical phase process may equivalently use the final composite jump.
M12 identifies the expected composite variance with the paid sum of
the inner variances.

## 4. Between cascades the native positive curvature has the old price

Run the exact c-stable kinetic reference between these finitely many
deterministic mesh times. Stop at the actual physical source/time exit
or the first gray entry M<=g_*. Direct stable majority flips continue;
they are not killed. Let i(r) be the current majority index while live.

At each live completed cascade endpoint, that index's contact satisfies

    P_i<=C_(d,sigma) q^beta (1-G_i)^gamma
       =C_(d,sigma) q^beta delta^gamma,
    beta=sigma/2,    gamma=1-beta.                 (M13)

Use VCR's finite receiving truncation P_i^R, with R above the uniform
contact-radius bound, and 0<=P_i-P_i^R<=C R^(-sigma). At a fixed finite
classical stage both fields and P_i^R are uniformly continuous on the
relevant compact region, and max_i P_i^R is bounded there.

The following check is necessary because the current majority can
change between mesh times. On an interval of length Delta, if the
reference stable increment remains below a fixed eta_0 and the source
is live, its phase displacement from the previous contact is at most
C_R Delta+C eta_0. Choose this displacement inside the finite-stage
continuity radius that changes either G_i by less than d_*/2. The
current majority is then the SAME as at the preceding contact: an
opposite majority would change that old G_i by at least d_*.
If a continuous evolution reaches gray first, the source has already
stopped. On the complementary large-increment event, use the bounded
max_i P_i^R and the stable maximal estimate C Delta eta_0^(-sigma).

The literal VCR modulus argument consequently gives

    E int_0^tau [P_(i(r))^R
                 -C q(r)^beta delta(r)^gamma]_+ dr
                         <=e_Delta^R ->0           (M14)

at every fixed stage, q range and R, first choosing eta_0 small and then
Delta small. It is uniform under additional honest stops. Cascade
length does not enter this estimate: only its completed live contact
and the next c-stable segment are used.

Thus allowing a stable majority flip has not silently transplanted the
old contact estimate to a different field. Such a flip on a live
interval is included in the paid large-displacement error in M14.

## 5. The common normalized ledger

Choose q(r)=q_f exp[-l+(l/T)r], q_0=q_f exp(-l), v_q=l/T, and define

    I_q=(1-exp(-l))/(q_0 v_q),
    C0=C_(d,sigma)(Lambda-c),
    K=beta C0^(1/beta) gamma^(gamma/beta),
    E_*=D_0/q_0+(A alpha+C R^(-sigma))I_q
             +K T^(1/beta)l^(-gamma/beta)
             +(Lambda-c)e_Delta^R/q_0,             (M15)

where D_0=E[1-M(initial)] and the structural tail constant includes
Lambda-c. An already declared native-stage source error is added to
A alpha before forming M15.

At a live source, M6 and M14 imply for a=delta/q the drift inequality

    (Y+L_c)a
       <=A alpha/q+C0 a^gamma-v_q a-H_i/q
                           +the paid tail/mesh error.

Use max_{a>=0}(C0 a^gamma-v_q a)=K v_q^(-gamma/beta).
At each inner contact step M9 is an exact favorable normalized jump.
Stopped Dynkin therefore yields, for every bounded honest stop rho,

    E[delta(rho)/q(rho)]
      +E int_0^rho [B_i+eta N_i+D_i]/q dr
      +E sum_(sampled contact steps before rho)
             [W_i/q+(1/2)|Delta V|^2+R_i(receiver)/q]
       <=E_*.                                      (M16)

All true source, gray and time exits keep their actual receiving M and
q at the exit time. A contact step causing exit is included. The sum
contains only sampled contact-reset increments, not stable jump squares.
For rigorous passage through random cascade lengths, apply M16 to
finite step caps, stop an unfinished capped cascade at its actual
receiver, and then remove the cap at the fixed finite mesh. M11 makes
the additional cap-exit probability vanish; nonnegative resources pass
by Fatou. Terminal boundedness and the same finite-stage construction
give the uncapped identity. No limiting original-row identification is
involved.

## 6. Full curvature, material action, and shared-noise coupling

M16 at each deterministic live horizon and Jensen imply

    E int_0^tau P_i/q dr
       <=C T E_*^gamma+e_Delta^R/q_0+C T R^(-sigma)/q_0
       =:Pi_*.                                      (M17)

The selected ORIGINAL negative curvature and jump energy satisfy

    E int N_i/q<=E_*/eta,
    E int Gamma_k(G_i)/q<=4 E_*.                    (M18)

The common maximum itself has paid full curvature. At a live i-source,
its paired second difference is that of G_i plus
R_i(w)+R_i(-w)>=0. Hence pointwise

    N_M<=N_i,    P_M<=P_i+D_i/c,
    E int (P_M+N_M)/q
                        <=Pi_*+E_*/c+E_*/eta.       (M19)

These are complete receiving integrals. The normalized signed Dynkin
identity for M, including all its favorable reset gains, gives
E int (Y+L_c)M/q<=D_0/q_0. Since the negative part of its source in M6
is at most A alpha+(Lambda-c)P_i,

    E int |(Y+L_c)M|/q
       <=D_0/q_0+2A alpha I_q+2(Lambda-c)Pi_*,
    E int |YM|/q
       <=D_0/q_0+2A alpha I_q+2(Lambda-c)Pi_*
                                  +c Pi_*+E_*+c E_*/eta. (M20)

At every live source YM=YG_i. Together with the selected original
curvature bounds, this pays its full original absolute material and
collision action, as in RSC. No signed derivative of a changing label
is introduced: the single globally defined M is used in Dynkin.

The exact chain for M^2 also pays

    E int Gamma_c(M)/q
       +E sum_steps |M_after-M_before|^2/q<=E_*^(2), (M21)

where E_*^(2) is M15 with D_0, source/tail and mesh terms doubled and
C0 replaced by 2C0 in the scalar maximum. M is locally the smooth
selected field before stopping, so the chain is legal despite its
irrelevant possible nonsmoothness in the stopped gray region.

Let J^c be the SAME stable noise for the hybrid and an untouched
reference from the same initial state. The sum of the reset martingale
increments, or equivalently their completed cascade increments, is N.
Then at the same common stopping horizon

    V=V^ref+N,    X=X^ref+epsilon int_0^r N_s ds,
    E sup_{r<=tau}|N_r|^2<=8 E_*.                  (M22)

A stable exit mark is shared and cancels; no finite second moment for
that stable mark is asserted. Position is never reset. All expected
resources in M16--22 hold for this ENTIRE common stopped law, with no
uncontrolled classifier-error continuation branch.

## 7. Gray exits and genuine majority changes have vanishing mass

Stopping M16 on delta reaching zeta gives

    P(sup_{r<=tau} delta>=zeta)<=q_f E_*/zeta.       (M23)

In particular the additional common gray-exit probability is at most
q_f E_*/(1-g_*). Every live stable majority flip has receiving gap at
least d_* and is counted by the compensator D_i. Every cascade flip
has reset receiving gap at least d_*. Since these two nonnegative
resources occur together in M16,

    E[number of all live majority flips]
                          <=q_f E_*/d_*.           (M24)

Continuous majority changes require gray entry, because M3 separates
the two regions. Thus M23--24 pay the entire loss of an initial native
majority tag, apart from the separately declared physical exit.

For initial color-i mass with E(1-G_i)<=C alpha, the initial class-i
failure costs at most C alpha/(1-g_*), and D_0<=C alpha. On a fixed
source compact the native product tends uniformly to exp(-1/2), so
M23--24 also retain the SAME CMF ratio g=G_0/(G_0+G_1) near its two
distinct constants along the full live paths. No statement about that
ratio at unbounded physical exit receivers is needed.

## 8. Native limit order and exact surviving obligation

Choose q_f=alpha^(r_*), l=c_log log(1/alpha), with r_*>=0,
c_log>0 and r_*+c_log<1. First fix alpha and the q range; choose the
finite receiver radius large enough for contact attainment and for
T R^(-sigma)/q_0 to have the desired small size; choose the classical
stage containing that full receiver/contact box; then choose a finite
mesh for M14. Construct or remove finite cascade caps at those fixed
parameters. The native stage errors are chosen below the displayed
source costs. This is the same legal receiver/stage order as VCR/RSC.

Then E_*,Pi_* and E_*^(2) tend to zero at their stated inverse-log
rates, as do every expected resource in M16--22 and the additional
gray/flip probabilities in M23--24. The construction is genuinely
common: each completed cascade is one phase-state Markov channel,
fixes x, preserves the velocity mean, and adds positive velocity
stress. CSK35's exact colored flux and Bayes-risk data processing
therefore apply before restricting to the live part; gray and physical
exit defects remain explicit.

This is a stronger common-law reduction than merely coupling two
color-specific algorithms on likely classifier agreement. It still
requires a quantitative same-clock spatial communication or
information-production argument for this actual common channel. The
small velocity quadratic variation alone is not that argument, as
FLR/FLV show. The new exact resources available for such a proof are
the common maximum, full stable receiving-gap payment, common
barycentric contact cascades, and maximal retained native labels.
