# Asymmetric Hellinger matrix currents and their sharp all-contrast interval

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **AHD27**, version 2.
Status: exact matrix auxiliary identity, full-score inequality, and scoped
sharpness test. Independent audit requested; the target remains open.

Root proposed taking a small asymmetric Hellinger exponent to reduce the
critical clock. HSC supplies the scalar general-exponent heat formula,
and MHD supplies a positive matrix covariance divergence at exponent 1/2.
This note combines them exactly. The natural positive coefficient
potential works at every contrast for beta in [1/3,2/3]; taking beta to
zero is not an available small-clock parameter for this potential.

## 1. Same-prior convention and the exact matrix identity

Use MHD's actual Gaussian covariance 2C and physical map L. Keep the
same prior, original bit, and latent symmetric coefficient matrix
`lambda Id<=A_lat<=Lambda Id`. Let

    alpha=1-beta, 0<beta<1,
    h_beta=P_0^alpha P_1^beta, H_beta=int h_beta,
    A_i=N_i/P_i, Delta=A_1-A_0,
    D_for=alpha A_0+beta A_1,
    D_rev=beta A_0+alpha A_1,
    M_beta(C)=int h_beta D_for,
    d=D log(P_1/P_0), g_beta=D log h_beta.            (AHD1)

Here D_j=L_j dot grad_y and `Div_L M=sum_ij partial^L_ij M_ij`, with
the symmetric half-direction convention of MHD. Let the backward copy
subtract a constant matrix Theta. The exact physical current is

    J_beta=-alpha beta int h_beta [
       (div_D Delta+Delta g_beta) dot d
                       +d^T(D_rev-Theta)d ].        (AHD2)

Common heat of all fixed-label numerators gives

    partial^L_kl (M_beta)_ij
      =alpha beta int h_beta [ (D_for)_ij d_k d_l
              +d_k D_l Delta_ij+d_l D_k Delta_ij ],

    Div_L M_beta=alpha beta int h_beta [
                 d^T D_for d+2(div_D Delta) dot d]. (AHD3)

Therefore the ENTIRE coefficient-divergence term cancels in

    J_beta+(1/2)Div_L M_beta
      =-alpha beta int h_beta [ g_beta^T Delta d
                +d^T(D_rev-D_for/2-Theta)d ].      (AHD4)

All coefficients are conditioned from the same original prior. No
coefficient-time derivative, independent refit, or full-amplitude
replacement of this covariance divergence is used.

One derivation of AHD3 uses the common-heat perspective formula:
`h_beta` has source `alpha beta h_beta d_kd_l`, and the coefficient
means have their respective colored heat drifts. The linear weights
alpha,beta make their cross terms exactly the two derivatives of Delta
shown above. Alternatively it follows by adding the exact heat of
`int h_beta A_0^alpha A_1^beta` to HSC's AM--GM deficit formula in the
scalar case; the coefficient-linear proof does not require matrix
powers or commutativity.

## 2. The full Gaussian score at every contrast

The matrix potential is positive and has the exact risk bounds

    lambda H_beta Id<=M_beta<=Lambda H_beta Id.     (AHD5)

Also `log h_beta=alpha log P_0+beta log P_1` is Gaussian-log-semiconvex.
Thus the same cutoff proof as HSC gives

    int h_beta |g_beta|^2 <= tr(Kappa) H_beta,
    Kappa=L^T(2C)^(-1)L.                           (AHD6)

The residual matrix has the explicit coefficient representation

    D_rev-D_for/2
       =[(3beta-1)/2]A_0+[(2-3beta)/2]A_1.         (AHD7)

For beta in [1/3,2/3], these coefficients are nonnegative and sum to
1/2. Consequently `D_rev-D_for/2>=lambda Id/2`. If
`0<=Theta<=lambda Id/4`, Young's inequality in AHD4 yields

    J_beta <= -(1/2)Div_L M_beta
       -(alpha beta lambda/8) int h_beta |d|^2
       +[2alpha beta (Lambda-lambda)^2/lambda]
                                      tr(Kappa)H_beta

      = -(1/2)Div_L M_beta
         -(lambda/8)partial^L_Id H_beta
         +[2alpha beta (Lambda-lambda)^2/lambda]
                                      tr(Kappa)H_beta.     (AHD8)

Here `partial^L_Id H_beta=alpha beta int h_beta|d|^2` is positive.
At beta=1/2, AHD4 and AHD8 are exactly MHD6 and MHD8. The factors
alpha beta cannot be made arbitrarily small in the all-contrast
interval: they range from 2/9 to 1/4.

For a fixed contrast outside that interval, AHD7 can still be positive.
Its exact lower bound is obtained by assigning Lambda to every negative
coefficient in AHD7 and lambda to every positive coefficient. Keeping
that actual lower bound gives the corresponding narrower-contrast
version of AHD8. No further coefficient regime is claimed here.

The identities and bound hold on each positive Gaussian floor without
latent phase moments. For general beta, weighted Gaussian moment
integrability follows by Holder with exponents 1/alpha and 1/beta:
for example, `int h_beta E_0[|xi|^q|Y]` is bounded by a constant times
`(E|G|^(q/alpha))^alpha`; conditional Jensen supplies the moment.
The constant may depend on beta. This is sufficient for every fixed
beta in the stated compact interval and for the following fixed-beta
sharpness test.

## 3. The interval is sharp for this potential uniformly over contrasts

Suppose beta<1/3. Fix positive scalar coefficients a_0=Lambda and
a_1=lambda with contrast large enough that

    D_rev-D_for/2-theta<0,                         (AHD9)

where theta can be zero. This is possible because AHD7's a_0
coefficient is negative. For beta>2/3 exchange the two labels.

Take two equally weighted latent atoms at 0 and R in one physical
direction, observed with actual Gaussian variance one. The labels
are the two fixed values above, extended to one common bounded
smooth latent coefficient if desired. For this fixed prior,

    H_beta=(1/2)exp[-alpha beta R^2/2],
    d=R, g_beta=-(y-beta R),
    int h_beta g_beta=0,
    M_beta=D_for H_beta,
    partial_heat H_beta=alpha beta R^2 H_beta.      (AHD10)

The auxiliary heat convention increases the actual variance by 2tau.
The exact residual is consequently

    J_beta+(1/2)partial_heat M_beta
       =alpha beta [theta-D_rev+D_for/2]
                                      R^2 H_beta >0.       (AHD11)

The Gaussian leverage is one. For the SAME fixed coefficients and
beta, no finite constant C_* makes

    J_beta<=-(1/2)partial_heat M_beta+C_* H_beta

hold as R increases. Hence outside [1/3,2/3] an all-contrast completion
of this precise form by only a leverage-times-affinity remainder is
false. This does not rule out another nonlinear coefficient potential
or a current retaining additional energies.

The countertest can be rescaled to fixed latent support {0,1}: the
actual noise variance becomes R^(-2), the leverage becomes R^2, and
the residual divided by leverage times H_beta still grows like R^2.
It remains a static auxiliary test, not an actual positive-age native
family and not a counterexample to the repository's target.

## 4. General positive coefficient potential behind the identity

There is a useful risk-level formula underlying AHD. Let h be a
finite concave binary function, C^3 locally on (0,1), with zero endpoint
values, and write w=-h''>0. Define

    f_0(u)=(1-u) int_0^u t w(t)dt,
    f_1(u)=u int_u^1 (1-t)w(t)dt.                  (AHD12)

The Green-function representation of h gives
`f_0,f_1>=0`, `f_0+f_1=h`. Thus

    M_h=int P[f_0(u)A_0+f_1(u)A_1]

is a positive matrix between lambda H_h Id and Lambda H_h Id.
For one physical direction, let A=(1-u)A_0+uA_1,
C_I=U Delta and g=D log P. Its exact scalar current obeys

    J_h+(1/2)partial_heat M_h
      =-(1/2)int P w {
          [A-2theta-(w'/w)C_I](Du)^2
                                  +2 C_I g Du }.          (AHD13)

To verify this, note

    f_0'+f_0/(1-u)=wU,
    f_1'-f_1/u=-wU,
    f_0'' A_0+f_1'' A_1
         =-w' U Delta+w(A-2D_rev).

The mixed coefficient derivatives in common heat cancel the physical
ones exactly, leaving AHD13. This agrees with BCC's general-risk
current; its g is the TOTAL-density score, not the score of P h(u).
For this GENERAL h, AHD13 is asserted on a smooth approximation or
positive observation floor where its displayed signed terms are
integrable; compact latent priors together with sufficient endpoint
regularity are one admissible starting setting. Arbitrary endpoint
singularities are not covered just by h being finite and concave.
The fixed asymmetric Hellinger family in Sections 1--3 has the separate
Gaussian mixed-moment justification already given there. The positive
Green-function representation and bounds on M_h itself require only
the stated finite concavity and do not presume those current terms
integrable.

For h=U, `M_h=int P U D_rev`. For Shannon h,
`M_h=-int P[(1-u)log(1-u)A_0+u log u A_1]`.
For h=u^beta(1-u)^alpha, `f_0=alpha h`, `f_1=beta h`, giving
M_beta above. Rewriting the last case with
`g_beta=g+(beta-u)D log(P_1/P_0)` recovers AHD4. Confusing those
two scores would give the wrong residual matrix and interval.

Positivity and a fine-vanishing size of M_h do not themselves imply
that the right side of AHD13 has a favorable sign. In particular the
Brier or Shannon choices do not inherit AHD8 by replacing h_beta.

## 5. Fine and covariance geometry are still separate obligations

For r_beta=min(alpha,beta), the same-prior subprobability risk satisfies

    H_beta<=C_beta B^(r_beta).                     (AHD14)

Indeed `u^beta(1-u)^alpha<=C_beta U^(r_beta)` and apply concavity to
the P-weighted integral. Thus every fixed beta in [1/3,2/3] retains a
vanishing full unkilled native fine face. Its interior logarithmic-width
budget is still a fractional-power budget, not SFF's linear B budget.

The covariance divergence has the signed MHD boundary formula with
M_beta in place of M. CAS shows why a compact-aperture radial domain
introduces non-free sides and why a rotating domain has a shear term.
Neither AHD8 nor AHD14 pays these terms, the normalized small-mark
label variation, the exact nonlocal remainder, or the remaining marks.

## Provenance and next action

- HSC27 v1 `74dc261aae2f3241feed7219812d251b64e96b85`: scalar
  asymmetric Hellinger current, coefficient heat, and geometric score.
- MHD27 v1 `c2e0d07b80642e25a6ac6931f9572e9bb28002da`: matrix
  covariance divergence and signed boundary convention.
- BCC27 v2 `7e444b68ceab39e7e52c1dbd160fb50c2c6e5955`: exact
  general concave-risk physical current used in AHD13.
- SFF27 v1 `320742338a112dfbad318460c9729acc6d46aacc`: actual
  original-law fine-family scope.
- CAS27 v1 `0c2ff526ce761e9809a6dc9e3e0a24a1252fac06`: covariance
  side and physical-time weight ledger.

The next substantive action is a genuinely new joint covariance/time
payment or coefficient potential; sending beta to zero in the natural
AM--GM/positive-linear potential is not such a payment.

Version 1 (`9c20cc0c71903d0c1285c7296e9b3227a7e9294f`) is preserved in
`versions/alternative_asymmetric_hellinger_matrix_clock_and_exponent_interval_v1.md`.
Independent review by joint_current requested the explicit local C^3
and integrability hypotheses for the general-h identity in Section 4.
Version 2 adds them; Sections 1--3 and their fixed-beta theorem are
unchanged. The coefficient-linear Green construction also agrees with
joint_current's contemporaneous BMD27 first-variation construction.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
