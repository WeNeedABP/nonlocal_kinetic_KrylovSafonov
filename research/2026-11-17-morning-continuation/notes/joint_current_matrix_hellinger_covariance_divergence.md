# Matrix Hellinger current as an exact covariance divergence

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **MHD27**, version 1.
Status: proved matrix auxiliary identity and signed covariance-boundary
formula; independent audit requested. The kinetic rectangle is not closed.

HSC27's full scalar score payment extends directly to all matrix
coefficients. A finite frame or matrix geometric mean is unnecessary for
this extension. The relevant potential is MATRIX valued, and its paid
derivative is a covariance divergence. Replacing that divergence by one
amplitude derivative remains unjustified; HOC27 explicitly tests that
distinction.

## 1. Same-prior matrix labels and conventions

Let a finite prior of mass at most one carry its original bit I, latent
phase Z in R^n, and a symmetric matrix label A_lat satisfying

    lambda Id_D <= A_lat <= Lambda Id_D.

At this one fixed prior and label, observe Z plus a centered Gaussian
with ACTUAL covariance 2C, C positive definite. Define

    P_i=mu_i*p_(2C), N_i=(A_lat mu_i)*p_(2C),
    A_i=N_i/P_i, h=sqrt(P_0 P_1), H=int h,
    D=(A_0+A_1)/2, Delta=A_1-A_0,
    M(C)=int h D.                                      (MHD1)

All numerator matrices are conditioned from the SAME original latent
label. Zero-color cases are zero throughout. Otherwise

    lambda H Id <= M(C) <= Lambda H Id.                (MHD2)

Fix a rank-D physical map L:R^D->R^n, write
`D_j=L_j dot grad_y`, and put

    d=D log(P_1/P_0), g=D log h,
    Kappa=L^T(2C)^(-1)L.

Here the letter D in `D_j` denotes a derivative; the unindexed matrix D
in MHD1 is the arithmetic coefficient mean.

For symmetric K, auxiliary heat in the physical directions means
`C_tau=C+tau L K L^T`, with generator `sum K_ij D_i D_j`.
Indefinite K is permitted for a derivative at an interior positive C;
it is not a Markov heat for positive time. Define

    partial^L_ij F
      = derivative of F(C+tau (L_iL_j^T+L_jL_i^T)/2) at tau=0.

Its generator is `D_i D_j`, including when i=j. Thus
`partial^L_K F=sum_ij K_ij partial^L_ij F`.

## 2. Exact matrix current and divergence identity

Suppose the local colored physical flux at this observation is
`sum_ij D_i D_j N_i,ij`, and a backward copy subtracts the constant
matrix Theta, with `0<=Theta<=lambda Id/4`. The copy-minus-physical
Hellinger current is exactly

    J_H=-(1/4)int h [
           (div_D Delta+Delta g) dot d
                         +d^T(D-Theta)d ].            (MHD3)

For example, differentiate the first variations
`(1/2)sqrt(P_1/P_0)` and its reciprocal twice. Before integrating once
more, the physical derivative is
`-(1/4)int h Delta:D^2 log(P_1/P_0)+(1/4)int h d^TDd`.
This yields MHD3, with no commutation or symmetry of the original
source/receiver row.

Common heat applied to all the fixed-label numerators gives

    partial^L_kl M_ij
      =int h [ (1/4)D_ij d_k d_l
          +(1/4)(d_k D_l Delta_ij+d_l D_k Delta_ij) ]. (MHD4)

This follows either by posterior differentiation or by taking the
coefficient-linear case of the common-heat perspective formula. In
particular, define the exact covariance divergence

    Div_L M=sum_ij partial^L_ij M_ij.

Symmetry of Delta gives

    Div_L M=int h [ (1/2)(div_D Delta) dot d
                                      +(1/4)d^TDd ]. (MHD5)

Combining MHD3 and MHD5 therefore yields the signed matrix identity

    J_H+(1/2)Div_L M
      =-(1/4)int h [g^T Delta d+d^T(D/2-Theta)d].    (MHD6)

The derivatives in this formula keep the latent prior, label and
physical map L fixed. It is not a derivative of the physical row in
time or space.

## 3. Gaussian score payment without a finite frame

The log-Hessian of h is at least `-(2C)^(-1)`. Cutoff integration by
parts, first proving Fisher finiteness as in HSC4, gives

    int h |g|^2 <= tr(Kappa) H.                      (MHD7)

Since `||Delta||_op<=Lambda-lambda` and
`D/2-Theta>=lambda Id/4`, Young's inequality gives

    J_H <= -(1/2)Div_L M
            -(lambda/32)int h|d|^2
            +[(Lambda-lambda)^2/(2lambda)]tr(Kappa)H

        = -(1/2)Div_L M
            -(lambda/8)partial^L_Id H
            +[(Lambda-lambda)^2/(2lambda)]tr(Kappa)H. (MHD8)

Every ellipticity contrast is allowed. The constant is explicit and
the leverage clock remains. HSC's scalar positive-channel square gives
additional information; MHD8 instead supplies a direct matrix identity
without multiplying constants by a finite-frame size.

These expressions are legitimate for arbitrary finite priors on every
positive covariance floor. One useful uniform differentiation bound is

    int h E_i[|xi|^q | Y=y] dy
       <=sqrt(pi_0 pi_1) (E|G|^(2q))^(1/2),           (MHD9)

where xi is the standardized Gaussian noise and G is a standard
Gaussian. This is Cauchy--Schwarz between P_i and the other color,
followed by conditional Jensen. Bounded coefficient labels and Gaussian
score formulas then control the displayed first and second derivatives
on a positive floor. Compact latent truncation followed by these bounds
justifies the identities without a latent phase second moment.

## 4. A genuine signed boundary formula in covariance space

View Sym(n) as a Euclidean space with the Frobenius inner product, and
define the positive matrix vector field

    T(C)=L M(C) L^T.

With the half-covariance convention C above, its ordinary Euclidean
divergence is EXACTLY

    div_C T(C)=Div_L M(C).                            (MHD10)

For clarity, using an orthonormal basis of Sym(n) counts each diagonal
entry once and the off-diagonal contributions twice. This is the same
sum over all ordered i,j in MHD5; there is no missing factor two.

On any bounded Lipschitz covariance domain Omega with closure inside
the positive cone, the divergence theorem gives

    int_Omega Div_L M(C)dC
       =int_(boundary Omega) T(C):n(C) dS(C).         (MHD11)

In particular take a strict Loewner order interval
`Omega={C:C_-<C<C_+}`, with positive C_- and C_+-C_-. Except on its
lower-dimensional intersection strata, its lower boundary has
negative-semidefinite outward normal and its upper boundary has
positive-semidefinite outward normal. Since T is positive semidefinite,

    int_Omega J_H
      <= (1/2)int_lower T:(-n) -(1/2)int_upper T:n
          -(lambda/8)int_Omega partial^L_Id H
          +C_(lambda,Lambda)int_Omega tr(Kappa)H.     (MHD12)

This is a legal signed matrix boundary relation even though no scalar
entry of M is asserted heat-monotone. The nonnegative upper flux is
discardable only after its negative sign has been displayed. The lower
flux, the covariance-domain surface measure, and the clock remain.
Normals orthogonal to range(L) may have zero flux; positivity of M
does not create missing spatial directions.

## 5. Exact native interfaces and remaining geometry

For the original full nonlocal law, fix physical s, terminal T and
cutoff delta R. The normalized small-mark matrix is the SAME latent
label

    A_R(z)=(1/2)R^(sigma-2)
               int_(|w|<=delta R) ww^T q_s(z,w)nu(dw).

Its structural interval is proportional to `delta^(2-sigma)`. The
local flux is multiplied by `R^(2-sigma)`. MHD3--8 apply to that local
part after the backward copy has the same factor. The COMPLETE
nonlocal current still contains its fourth-order Taylor remainder and
EVERY original mark outside the cutoff. In an exact pairing these are
the first variations `(1/2)h/P_i` against their respective full colored
source terms. MHD does not bound them by an absolute Brier estimate or
drop their signs. No Hellinger Taylor bound is imported from the power
remainder theorem without a separate argument.

For the actual kinetic covariance

    C_(s,T,theta)=theta int_s^T (T-u)^((2-sigma)/sigma)
                                         L_uL_u^T du,

physical differentiation indeed supplies the required rank-D backward
copy. But differentiating theta supplies the FULL kinetic covariance
direction, not the individual physical `L_s K L_s^T` coordinates of
MHD10. Thus MHD11 cannot be inserted into the theta integral without
constructing and paying a genuine covariance-domain integration.

A constant extra covariance floor is a legal additional observation
and does not alter the physical copy derivative. Integrating such
floors over a fixed Omega makes MHD11 available, but its lower boundary
and surface/volume factors remain. If Omega is varied with lag to
match the kinetic scale, its moving-domain term and the physical
derivative of that observation must both be retained. They are not
zero by the divergence theorem. HOC27's all-mark static example rules
out replacing this bookkeeping by a negative full-amplitude derivative
plus a universal bounded leverage-times-H remainder.

The scale label A_R also changes. For a declared differentiable latent
label with operator derivative bounded by M1, the PURE label part has
`||partial_label M||_op<=M1 H`. This does not price a physical
time derivative of a merely measurable row. At the selected SFF fine
face, `||M||_op<=Lambda H<=Lambda sqrt(B)` vanishes. Its unnormalized
interior logarithmic-width budget is not supplied by `int B_z dz<=C`;
HGF27 records the corresponding square-root loss.

## Provenance and next action

- HSC27 v1 `74dc261aae2f3241feed7219812d251b64e96b85`: scalar full-score
  completion and Gaussian geometric-density Fisher payment.
- MCO27 v1 `784b21eaa8c3a0a1192b186dc2c28b0ed0d7609a`: legal positive
  coefficient channels and explicit extra-direction heat terms.
- HOC27 v1 `64ab80bffccc82b75bd37881726c4b0992c20ee4`: complete-mark
  obstruction to the direct negative full-covariance replacement.
- GSP27 v2 `094d26f47151a5b4b26024487a78dfb04cc01000`: actual normalized
  small-mark label, kinetic covariance, and changing-label limitation.
- SFF27 v1 `320742338a112dfbad318460c9729acc6d46aacc` and HGF27 v1
  `15856c3b104f00bd29926dd7fe3ce26d971e369d`: same-law fine faces and
  their exact normalization/width scope.

The next concrete task is to choose an admissible covariance domain
and physical-time/horizon integration for MHD12 that pays its lower
surface, moving-domain term, leverage clock, changing mark label and
remaining original marks together. MHD8 closes only the algebraic
matrix extension of HSC, not those analytic obligations.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
