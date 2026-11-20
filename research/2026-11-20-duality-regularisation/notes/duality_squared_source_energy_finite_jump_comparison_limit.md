# Squared native source energy survives a finite jump change, but not a rough path substitution

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **SJE34**.
Status: exact bounded-feature source-energy comparison and the precise
remaining order obstruction in the last FJR/NMP probe. No phase density
or target resolution is claimed.

Complete sources read: FJR34
**a0af6c20a9a60f2af23ddf1748d4f48c4c046728**, NMP34
**75902ae8b2e1f86589aef94864a9748420ce5ddd**, literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**, NSW34
**6bc2fc1ac33733a9c7648e3db8fc3568e0d1b5c0**.

The preferred exponential-height proof was supplied by `/root` and
independently reconstructed here. The earlier unreviewed W-square
formulation, exact **a6ce11ae665dd1406ab21210343232f122570df8**, is
preserved in `versions/duality_squared_source_jump_comparison_a6ce11ae.md`.
No unbounded W-square estimate is needed for the present result.

The independently audited bounded-feature version
**d1ae0f4927cec0a9d0aa8304b9955d8ab4855141** is preserved in
`versions/duality_squared_source_jump_comparison_d1ae0f49.md`.
The current additions are the direct maximal bound J8a and the exact
SCT current consequence in section 5; the earlier source and order
calculations are unchanged.

## 1. A bounded feature has vanishing full original jump energy

Use NMP's physical majority sender J_0 and freeze it throughout each
original bounded-row prefix. Sender times lie in a fixed interior
interval whose h-shifts remain in the source-valid horizon. Equivalently
sample that sender time first; all following expectations include this
normalized source mixture. The original reference row is in [ell,Lambda],
and its full native source discrepancy tends to zero in the declared
finite-stage order. NMP gives

    E F_(J_0)(start)<=C,
    E F_(J_0)(s wedge exit)<=C+C s.                     (J1)

Its full coercive moment is also bounded. The tag is a genuine physical
Borel relabelling, not a signed inverse channel.

At a finite native stage define

    R_i=alpha F_i,j>=0,      G_i=exp(-R_i/2),
    eta(r)=1-exp(-r).

Use the frozen G_(J_0) on the prefix. Its original source obeys
|(Y+L_k)R_i|<=C alpha+o_stage. The concave remainder is exactly

    D_eta(r,r')=exp(-r)[exp(-(r'-r))-1+(r'-r)]
                   >=[exp(-r/2)-exp(-r'/2)]^2.          (J2)

The last inequality is exp(-x/2)>=1-x/2. Stopped Dynkin for eta(R),
the nonnegative true exit value, and J1 give

    E int Gamma_k(G_(J_0))<=E int D_eta(R,R')
       <=E R(start)+C alpha h+o_stage
       <=C alpha+o_stage,                             (J3)

where Gamma_k(G)=int |G(z+(0,w))-G(z)|^2 k(z,w)nu(dw).
Every original mark and true receiving point remains in this estimate.

The positive convex birth B_G in the exponential chain also satisfies

    (Y+L_k)G=-G (Y+L_k)R/2+B_G,       B_G>=0,
    E int B_G<=1-E G(start)+C alpha h+o_stage
                                      <=C alpha+o_stage. (J4)

Thus both the squared jump energy and the total absolute original
finite-variation source of this BOUNDED feature vanish. This does not
prove that int |delta_w^2 W_j|nu/alpha vanishes; FJR's normalized
absolute-curvature resource is different.

## 2. A fixed finite change transfers this energy and feature constancy

Fix epsilon>0 and FJR's even additive finite increment channel g,
with g<=B_g nu. For the original kernel K=k nu use

    K_epsilon=1_(|w|<=epsilon)K+g,    theta=dK_epsilon/dK.

The original law is P and the changed comparison law Q. Evenness keeps
the truncation drift unchanged. FJR's actual finite likelihood gives

    0<=theta<=Theta,
    int (theta-1)^2 K<=C_epsilon,
    E_P L_h^2<=exp(h C_epsilon),
    C_epsilon<=C epsilon^(-sigma)+C_g.                  (J5)

At fixed epsilon these constants are independent of alpha. The extra
drift of the frozen feature G is exactly

    B_change=int (theta-1)[G(z+(0,w))-G(z)]K(dw),

and Cauchy--Schwarz on that SAME source proves

    |B_change|<=sqrt(C_epsilon) sqrt(Gamma_k G).         (J6)

Stop when the accumulated Gamma_k G+B_G exceeds eta>0. The original
budget J3--4, Markov inequality and the actual likelihood give

    Q(energy/birth stop)
       <=exp(h C_epsilon/2)sqrt((C alpha+o_stage)/eta). (J7)

Before this stop, the changed martingale bracket is at most Theta eta.
The original feature drift costs eta+C alpha h, and the added drift
costs at most sqrt(h C_epsilon eta). Doob's inequality therefore bounds
the probability that G moves by more than a fixed delta from one by

    C_delta(Theta+h C_epsilon+1)eta
       +exp(h C_epsilon/2)sqrt((C alpha+o_stage)/eta)
       +C_delta alpha+o_stage.                        (J8)

Here eta<=1, so the drift-square eta^2 is included in eta. The initial
feature error obeys E(1-G(start))<=E R(start)/2=O(alpha).
Every finite-stage source localization and true exit is retained.
The changed kernel has a structural upper stable bound Lambda+B_g,
so its subcritical moment and expanding-box exit estimates are uniform
in epsilon. No source identity is used outside its valid box.

The order is legitimate: fix epsilon, choose eta small, and then send
the classical errors and alpha to zero. Thus the two changed actual
cohorts can keep their own separated native features close to one.
Unlike a direct likelihood transfer of an O(1/M0) height tail, this
payment multiplies a genuinely vanishing native source quantity.

There is a SIMPLER stronger proof of this finite-change feature
constancy, supplied by `/root`. If the original stopped height has
source at most A, then

    F_(s wedge exit)+A(h-s),       0<=s<=h,

is a nonnegative supermartingale. Its maximal inequality and J1 give
P(sup F>=L)<=(E F(start)+Ah)/L. For a fixed 0<delta<1, the event
sup(1-G)>delta is exactly sup F>[-2 log(1-delta)]/alpha. Hence

    P(sup(1-G)>delta)<=C_delta alpha+o_stage,
    Q(sup(1-G)>delta)
       <=exp(h C_epsilon/2)sqrt(C_delta alpha+o_stage). (J8a)

This argument needs no energy stopping and improves the displayed
alpha rate. J3--4 remain useful for the signed-current regularization
below. J8a still gives only alpha F small, not F bounded at a structural
height. Thus it does not supply FJR's fixed-height phase gap. Direct
height transfer instead gives exp(h C_epsilon/2)sqrt(C/M0); its required
gap decreases like exp(-C M0), recreating the M0/epsilon circularity.

## 3. The common reference is a different phase path

Couple Q with FJR's pure compound-Poisson g reference R using the same
added jumps. The difference is the retained small-jump martingale:

    E_Q sup_(s<=h)|V_s^Q-V_s^R|^2<=C h epsilon^(2-sigma),
    X_s^Q-X_s^R=int_0^s(V_u^Q-V_u^R)du.                 (J9)

After two added jumps the two pure reference terminal laws have a
positive common phase part. At a common phase the native sum barrier
implies, for small alpha,

    G_0 G_1=exp[-alpha(F_0+F_1)/2]<=c_*<1.              (J10)

Thus both features cannot be close to one at that SAME phase.

But J8 controls G_i at Q's actual phases, not at R's common phases.
Using only the sharp native same-time modulus on the fixed compact
of the reference matching event bounds that substitution error by

    C_h epsilon^(c_sigma alpha)+C alpha,
    c_sigma=(2-sigma)/(2(1+sigma))>0,                 (J11)

with the corresponding localization/probability version if desired.
Indeed the kinetic distance is bounded at fixed h by the Euclidean
phase error to the power 1/(1+sigma); Jensen and J9 give the first term.
The native barriers and alpha P contribute the displayed O(alpha)
compact correction. The exponential is Lipschitz on nonnegative
arguments. This estimate does not assume any regularity of the row.

At fixed epsilon the first term does not tend to zero with alpha.
Making it smaller than a fixed separation tolerance by this bound
requires epsilon<=exp(-c/alpha). Substitution into the available
C_epsilon estimate then gives an exponential scale exp(c sigma/alpha),
and the factor exp(h C_epsilon/2) used in J7 is double exponential in
1/alpha. The proved O(alpha) energy cannot pay that bound.

Conversely, keeping the finite-likelihood use of O(alpha) effective
allows only a slowly shrinking epsilon in this estimate; then
epsilon^(c_sigma alpha) tends to one. This is an incompatibility of
THESE PROVED BOUNDS and limit orders, not a theorem that every source
comparison method must fail.

## 4. Exact remaining obligation

J2--8 genuinely transfer native feature constancy to the changed actual
paths. The remaining step is a source-energy estimate comparing the
native field on those paths with the pure reference, or a receiving/
transport regularization argument that makes such path substitution
unnecessary. Weak phase closeness cannot be tested against the changing
native field merely because the paths are close.

FJR avoided this issue by first obtaining fixed-height live cores with
a fixed positive phase gap. Its changed-law height bound was uniform
in epsilon because a normalized absolute-curvature cost was stopped
and proved to vanish. NMP and the bounded exponential energy currently
supply neither that normalized cost nor an epsilon-independent
fixed-height budget under Q. Transferring the old O(1/M0) tail through
the likelihood would recreate the M0/core-gap/epsilon circularity.

Consequently the last probe has a real positive output, the bounded
full-receiver energy J3--4 and its finite-change transfer J8, and a
precise unclosed output-to-reference transport step J11. No fixed
positive same-time overlap or target theorem is inferred from J8--10
alone.

## 5. The exact source-paid hypoelliptic current and the unpaid row term

The COMPLETE SCT34 source was read for this addition:
`notes/mollification_source_paid_carre_current_transfer.md`,
exact **1d7ef4aedf913034ef121127d760a5788049864f**. Its source-current
theorem applies directly to the bounded frozen-tag G above. On a
prefix of length h, retain the restart time as a passive history tag.
After the true exit, freeze G and continue the phase with the constant
reference row; this is the explicit conservative extension required by
SCT, not an unrecorded deletion of the exit source.

Let C_G be SCT's Duhamel image of the exact signed current

    <Xi_G,phi>=E int k delta_w G delta_w phi nu(dw)ds.

J3 and SCT S10,S13--14 yield, on the SAME actual original prefix source,

    ||C_G||_(L2_s L1_phase)<=C sqrt(alpha) h^(1/2),
    ||Delta_x C_G||_(L2_s L1_phase)
       <=C sqrt(alpha) min(h^(1/2),|x|^(sigma/[2(1+sigma)])),
    ||Delta_v C_G||_(L2_s L1_phase)
       <=C sqrt(alpha) min(h^(1/2),|v|^(sigma/2)).       (J12)

The corresponding inequalities may retain the passive restart tag
with its L1 norm, exactly as in SCT section 5. No output-dependent
posterior weight is moved through the convolution. J4 makes the total
variation of the original feature drift O(alpha), so its constant
semigroup Duhamel image has L1 space-time norm at most C h alpha.

These are genuine kinetic spatial and velocity regularization estimates.
However the complete coloured-law identity also retains

    R_G=(1/2) int S^* E[G(k-ell) delta_w^2(test)]nu(dw)ds. (J13)

This is SCT's exact coefficient-row residual, with the original source
coefficient at its sender. J12 does not estimate J13. On its own
cohort G is close to ONE, so G(k-ell) need not be small at all; even
a perfectly constant feature leaves that term. Consequently the new
bounded-feature energy does not make the whole coloured occupation a
small perturbation of the constant kinetic reference.

The precise remaining regularization task is to retain J13 in a
two-cohort source/entropy identity and pay it, or to control the
output-to-reference transport error in J11 by a new matched source
estimate. The current gain J12 is established without replacing the
original law, but neither missing term is silently removed.

