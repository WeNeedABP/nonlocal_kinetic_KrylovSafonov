# Independent audit of JCR and ATP

Date: 2026-11-04. Auditor: /root/core_response.
Verdict: **NO_GAP_FOUND** for the stated auxiliary conclusions.

Frozen sources:
- challenge_coupled_deficit_logarithm.md (JCR),
  190197575e994ad06b7d97e9f23a8d0f7e003967.
- challenge_additive_time_space_positivity.md (ATP), corrected version
  37a3b5ea95e200f7536ecf76bb6f27d94f758088.

Read in support: NPL, LSCN, BGD and the complete IWB. The target
remains unresolved; neither audited note claims a closing contact
argument.

## A1. JCR exact marginal and sign reconstruction

For Delta=|v_0-v_1|>0, the common receiver density
m(c)=lambda min(|c-v_0|^(-d-sigma),|c-v_1|^(-d-sigma))
has finite mass comparable to Delta^(-sigma). Pairing the increment
(a_0,a_1)=(c-v_0,c-v_1) with its simultaneous negative gives the
i-th marginal density
[m(v_i+w)+m(v_i-w)]/2. Both summands are at most
lambda |w|^(-d-sigma). Thus the residual original marginal densities
are nonnegative and even, including at sigma>=1. Adding their
single-coordinate generators gives the exact original pair generator
on the additive deficit Z=w_0+w_1.

The native inequality (T_pair+L_pair)Z<=0 implies
T_pair(-log Z)>=L_pair Z/Z. At the velocity maximum of F-P, quadratic
upper support for P gives the paired lower ratio
e^(-b|a|^2) cosh(grad P.a)>=e^(-b|a|^2).
The total negative integral is at most C Lambda b^(sigma/2), because
1-e^(-b(|a_0|^2+|a_1|^2)) is at most the sum of the two marginal
versions.

On the selected common receiver ball, the actual paired integrand is
at least S_R/(2Z)-1. Its improvement over the quadratic baseline is
at least that quantity, and is also nonnegative by the contact bound.
Hence its positive part can be added exactly as in JCR7.
The receiver-ball mass is bounded below by c lambda Delta^(-sigma).

The sharp same-velocity comparison supplies
S_R>=e^(-C_*t)(1-R^(alpha/(1+sigma))). The native-index error is
correctly removed before using a positive lower bound. At the natural
power theta=1/(1+sigma), both collision and moving-center terms carry
R^(-sigma/(1+sigma)); the positive coefficient gains log(1/R) only
within the stated alpha log(1/R) range. The remaining intermediate
scales, ordered meeting face and time terms are explicitly conditional.

## A2. ATP positivity and source reconstruction

Writing x=sv+(1+s)y proves the additive AHB gauge estimate
R<=C[(2+s)^(1/sigma)+Y+V]. Since the logarithmic power range can be
split between these two summands and Psi_hat>=c(Y+V)^beta,
Q_alpha<=C(ell_alpha+Psi_hat), uniformly in the horizon.
This verifies the additive positivity instead of a product barrier.

Direct differentiation gives
T Psi_hat=-(M/(1+s)) chi Y^M V^(-(M-beta)).
Differentiating -log[W+K alpha(ell_alpha+Psi_hat)] directly from the
original native equation yields ATP7. No divergent artificial
generator is being subtracted.

For the unrestricted capped branch, the local product-difference
estimate and the original-range exterior cap give C V^(-sigma).
For the integrable branch, IWB's full absolute generator estimate is
available with M>sigma and M-beta<d, so the phase cost retains the
factor theta_Psi. The note correctly forbids carrying that factor
through a divergent capped exterior integral in the unrestricted
branch.

I found one literal wording error in the first frozen ATP version:
the exterior original range, which contains log|w|, was bounded by
a pure power alpha. The corrected frozen version uses
gamma=min(beta,sigma)/2 instead. Since alpha<gamma/4,
log r r^alpha<=C_gamma r^gamma, and gamma<sigma; the resulting tail
integral still costs C V^(-sigma). This is a scope repair, not a
change of the claimed estimate.

## A3. Future coercivity and its limits

The uniform lower bound u_i>=c alpha ell_alpha(s) proves
F_0+F_1<=2log(1/alpha)-2log ell_alpha(s)+C.
At each fixed alpha this tends to minus infinity after subtraction
of any uniformly bounded-below penalty. The logarithm of the sum
has the analogous single-log bound. The classical native index is
properly chosen only after the resulting finite contact strip.

In the integrable branch on x=sv, the phase source fraction is at
most C min(1,V^beta/ell_alpha), giving ATP11. If V~s^r remains in
the low-phase-fraction regime, r beta<=alpha/sigma and the resulting
power decay is at most alpha/beta<1. Thus it cannot automatically
pay a 1/s geometric rate. The repaired future face is not being used
to erase the inward-center or meeting-face obligations.
