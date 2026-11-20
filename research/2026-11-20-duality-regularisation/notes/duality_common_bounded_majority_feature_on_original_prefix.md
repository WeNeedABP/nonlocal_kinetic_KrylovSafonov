# One common bounded native feature on both original majority prefixes

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **CMF34**.
Status: exact localized source/energy compatibility lemma. It converts
the two own exponential features into ONE bounded state function on
the same summed original-prefix carrier. The original coefficient-row
residual remains unpaid.

Complete inputs: NMP34 **75902ae8b2e1f86589aef94864a9748420ce5ddd**,
audited **ac95069eaac3e9530b14122ff6c8742c16ed88ac**; SJE34
**035e939159c15f5bb1ca0fa87d293f613691659d**, covered by full audit
**a429a1a0bdc325a19e54b3a86d326fe7a67b3dfd** and addendum audit
**a442d5f3c31f5980a722b774b3739aafad492581**; literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**. The complementary-product
idea was supplied by `/root`; the proof and full receiver order below
were independently reconstructed here.

The preliminary ordered-limit source
**b109a528a4bf9050b917561eb35a28c4adec0619** is preserved in
`versions/duality_common_majority_feature_b109a528.md`. Section 6 adds
the quantitative polynomial receiver choice supplied by `/root` and
independently verified below.
The quantitative source **246fa7206c39f34b5df0dbe8d243c191e3cf2f50**
is also preserved in `versions/duality_common_majority_feature_246fa720.md`;
the final wording makes the fixed growth ceiling 2alpha<=alpha_0 explicit.

## 1. Declare the common carrier, stop, and full receiving fields

Start from NMP's nonnegative majority sender cohorts, freeze their
tags, and evolve the SAME bounded original finite-annulus reference
at the original calendar time. Restrict initial phases to a fixed ball
B_(R/2), and stop at the true phase exit from B_R or the declared prefix
horizon, whichever occurs first. The native source box is larger than
these fixed balls once j is large. Sender times and h stay inside the
source-valid physical horizon.

Every exit jump uses its full receiving feature. After the exit, freeze
that feature and continue the phase with the constant reference row if
a conservative SCT realization is desired. This is a declared actual
feature on a continued history, not a zero-value exit convention.

Set

    G_i=exp(-alpha F_i/2),
    c=G_0 G_1=exp[-alpha(F_0+F_1)/2],
    g=G_0/(G_0+G_1)=logistic(r),
    r=alpha(F_1-F_0)/2.                              (C1)

The SAME bounded g in [0,1] is used for both cohorts. Literal ZBU gives

    r=[1-2W_j+Gbarrier_1-Gbarrier_0]/2,             (C2)

so both the outer common correction E_j and the coercive P cancel
exactly from r. The barriers in C2 are ZBU's original G_i barriers,
not the exponential features in C1.

At original live sources, |(Y+L_k)r|<=C alpha+o_stage. For each fixed
compact, alpha(F_0+F_1)=1+O_R(alpha)+o_j(1), and its velocity derivatives
are O_R(alpha). In particular c has a positive structural lower bound
on that compact, and its first velocity derivative is O_R(alpha).

## 2. Transfer own energy to both features on the summed source

Fix a receiving radius R'>2R. For source and receiver both in B_(R'),
c is bounded below and 0<G_i<=1 implies G_i>=c. The identity
G_0=c/G_1 therefore yields

    |delta G_0|^2<=C_(R')(|delta G_1|^2+|delta c|^2), (C3)

and conversely. The squared increment of g is bounded by the sum of
the squared increments of G_0,G_1 on this compact. Moreover

    int_(receiver in B_R') |delta c|^2 k nu
                                            <=C_(R') alpha^2+o_j(1). (C4)

This uses the smooth local derivative of c and the integrability of
min(|w|^2,1)nu; W_j has cancelled from c, so no derivative of the rough
native profile is being bounded here.

On cohort i, SJE pays its own full original Gamma_k(G_i) by C alpha.
C3--4 therefore transfer that estimate to g on the SUMMED stopped
source. For receivers outside B_(R'), boundedness of g and the original
upper row give a tail at most C(R'-R)^(-sigma). Thus

    E int_before_stop Gamma_k(g)
       <=C_(R,R') alpha+C_(R,R')alpha^2
                           +C(R'-R)^(-sigma)+o_stage. (C5)

First take the declared j/stage limits at fixed alpha,R,R', then
alpha to zero at fixed R,R', and only then R' to infinity. It follows
that for every fixed true source stop R,

    E int_before_stop Gamma_k(g) ->0.                (C6)

No uniform-in-R' small-alpha coefficient or pointwise posterior bound
has been used. The receiving tail is taken after the source-energy
limit, not discarded at fixed alpha.

## 3. The SAME bounded feature has vanishing total drift

Use the exact original chain for g=logistic(r). Its linear source term
is O(alpha), because the derivative of logistic is bounded and the
source of r in C2 is O(alpha). On bounded source and receiving phases,
the derivative of logistic has a positive lower bound on the relevant
bounded r-range. Its Taylor remainder is therefore bounded by

    |D_logistic(r',r)|<=C_(R')|g(r')-g(r)|^2.         (C7)

For a far receiver it is instead bounded by C_R(1+|r'|). Literal ZBU
and C2 give, uniformly in the native stage with 2alpha<=alpha_0 for a
fixed alpha_0<sigma,

    |r'(x,v+w)|<=C_R(1+|w|)^alpha_0.                 (C8)

The original cutoff-bound M_j is consistent with this estimate outside
the approximation box; inside it the sharp profile and barrier growth
give the same bound. P has cancelled, which is useful here.

The far-receiver drift remainder is consequently at most
C_R(R'-R)^(alpha_0-sigma). First keep this drift receiver radius fixed
and use the already proved full energy limit C6 in C7; then send the
drift receiver radius to infinity. This proves

    E int_before_stop |drift_g| ->0.                 (C9)

This is total variation of the actual finite-variation part of g on the
original stopped prefixes. It is not a statement about separate
unbounded material and collision terms. True receiving jumps remain
in C5--9, and no derivative of the selector J_0 is taken.

## 4. The two colours remain distinguishable by this common feature

On cohort i, the structural own-height estimate gives
1-G_i<=alpha F_i/2 in mean. On a fixed compact,
c tends to exp(-1/2). Therefore, on the respective original cohorts,

    g -> gamma_0=1/(1+exp(-1/2))     on cohort 0,
    g -> gamma_1=1/(1+exp(1/2))      on cohort 1,       (C10)

in the integrated source L1 sense. The constants are distinct and
gamma_0+gamma_1=1. Thus a single bounded feature, with vanishing original
source energy and drift, tracks the two new majority tags.

The fixed compact localization is honest. NMP's structural P occupation
controls deleted initial mass, and the bounded original row controls
the probability of leaving B_R from B_(R/2) during a fixed prefix.
These discarded positive masses may be taken small by R to infinity
AFTER the fixed-R argument. No original rate measure is renormalized.

## 5. Exact regularization scope

SCT applies to this one common g: its signed carre-current and drift
images vanish, with the kinetic translation estimates stated in SJE.
This removes a possible incompatibility between using G_0 on one
cohort and G_1 on the other. It does not remove the complete coloured
row term

    (1/2) int S^* E[g(k-ell) delta_w^2(test)]nu(dw)ds. (C11)

The common feature takes two nonzero structural values; g(k-ell) is
not a small perturbation merely because its jump energy is small.
A source-relative kinetic estimate for C11, or for the corresponding
same-time original communication, remains the substantive obligation.
Neither exact coalescence nor the target Holder theorem is inferred.

## 6. A polynomial receiving radius gives the full O(alpha) rate

There is a stronger choice than the sequential receiver limit above.
Keep the true source stop R fixed and choose

    R_alpha'=alpha^(-1/sigma),
    0<beta_P<min(1,sigma),    alpha sufficiently small. (C12)

At this fixed alpha, take j so large that the complete receiving ball
lies in the constant-cutoff approximation region. All classical source
and derivative errors are chosen below the displayed alpha costs.
This is the allowed alpha-first, j-after-receiver-choice diagonal.

On B_(R_alpha'), the native barriers satisfy
|Gbarrier_i|<=C alpha[1+log R_alpha'](R_alpha')^alpha
=O(alpha log(1/alpha)), while alpha P<=C alpha^(1-beta_P/sigma).
Consequently alpha(F_0+F_1)=1+o(1) uniformly on this ball, and both
exponential features and their product have a positive lower bound
independent of alpha. The constants in the compact quotient estimate
C3 are therefore STRUCTURAL, rather than arbitrary C_(R').

For a source in B_R, the native barrier increments have squared stable
integral O_R(alpha^2): use their O(alpha) local derivative for small
marks and alpha log(2+|w|)(1+|w|)^alpha for larger marks. The coercive
increment obeys |delta P|<=C_R|w| for |w|<=1 and
|delta P|<=C_R(1+|w|)^beta_P otherwise. Since the exponential is Lipschitz
on its nonnegative argument, these literal increments give

    int_(receiver<=R_alpha') |delta c|^2 k nu
      <=C_R alpha^2[1+log R_alpha'
                         +(R_alpha')^max(2beta_P-sigma,0)]
      =o(alpha).                                      (C13)

When 2beta_P>sigma the last power is
alpha^(3-2beta_P/sigma), whose exponent exceeds one because beta_P<sigma.
The other cases cost alpha^2 or alpha^2 log(1/alpha).
The full far-receiver contribution to Gamma(g) is at most
C(R_alpha'-R)^(-sigma)<=C alpha. SJE's own-feature energy and C3 now
prove the QUANTITATIVE common-source bound

    E int_before_stop Gamma_k(g)<=C_R alpha+o_stage. (C14)

For the drift, C2 and the sharp bounds -Gbarrier_0<=U<=1+Gbarrier_1
show that r is uniformly bounded on the same polynomial ball.
The logistic derivative there has a uniform positive lower bound,
so the compact chain remainder in C7 costs at most C Gamma(g), with
a structural constant. For all far receivers the actual native growth
and the cancellation of P and E_j give

    |r'(x,v+w)|<=C_R(1+|w|)^(2alpha).

This includes receivers beyond the classical box, since the global
cutoff bound M_j<=C(1+R_j)^alpha is then bounded by the same receiver
growth. Thus the far drift remainder costs at most

    C_R (R_alpha')^(2alpha-sigma)
       =C_R alpha^(1-2alpha/sigma)<=C_R alpha.        (C15)

Together with the original O(alpha) source of r, this proves

    E int_before_stop |drift_g|<=C_R alpha+o_stage.  (C16)

Hence SCT's signed current for this ONE common bounded feature is
O_R(sqrt(alpha)) in L2 prefix time and L1 phase, with velocity
translation order sigma/2 and spatial order sigma/[2(1+sigma)]. Its
drift image is O_R(alpha) in L1. These are on the same original summed
prefix law, with true exit freezing and the stated receiver/stage order.
The coefficient residual C11 remains of structural size; neither the
quantitative improvement nor the common feature makes it disappear.

