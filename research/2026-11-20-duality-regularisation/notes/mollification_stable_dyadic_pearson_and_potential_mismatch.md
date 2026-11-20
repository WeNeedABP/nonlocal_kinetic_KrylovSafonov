# Stable dyadic Pearson regularisation pays the finite-potential colour mismatch

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **SDP34**.
Status: exact auxiliary two-solution derivative budget and a tunable
same-observer bound for ONE term in the finite-flux colour identity.
The moving-radius profile, physical tail, remaining matrix covariance
and full kinetic rectangle are not discharged.

Version 2 makes the physical baseline allocation explicit, following
the independent audit: the once-paid common stable branch is removed
from the row BEFORE forming the residual SFG flux. Exact prior bytes
**7f003fe727d098bcdeb3708811eeb7e1602f1fdc** are preserved under versions.

The complete SKR28 v2 **d6d1362764f835a282ded962c6af64925e17fe31** was
retrieved and read. Its primary input, Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*,
<https://arxiv.org/html/2410.18614v2>, Theorem 1.1, was independently
opened at the stated version. Only its autonomous isotropic kinetic
stable kernel, with fixed-order relative derivatives and polynomial
shift ratios, is used. No heat-kernel theorem for the original rough
physical rows is inferred.

Other complete inputs: SFG34 **b715ed6c7c674e64fbdeef3a071d94cff10c7f6d**
and TCM34 **307fc8cd6a3eb7f8a852e707097c9946581b17b1**.

## D1. One deterministic stable kinetic observation and its true increments

Fix a structural positive stable amplitude. Let K_h be the even
phase density with Fourier transform

    Khat_h(xi,eta)=exp[-c int_0^h |eta-r xi|^sigma dr],
    h>0.                                          (D1)

It is a common auxiliary observation, not the original physical
transition density. Its independent increment L_h between h/2 and h
has Fourier exponent integrated over [h/2,h]. Hence

    K_h=L_h*K_(h/2),
    L_h(x,v)=K_(h/2)(x+(h/2)v,v).                  (D2)

The primary fixed-order relative derivative estimates, after this
explicit shear, give for every fixed mixed derivative of kinetic
order j (a velocity derivative counts one and a spatial derivative
has scale h^(-1-1/sigma)) the corresponding relative bound. In
particular

    |D_v^j L_h|<=C_j h^(-j/sigma)L_h, j=1,2,
    |D_x L_h|<=C h^(-1-1/sigma)L_h.                (D3)

The same bounds hold for K_h. They are pointwise on the full phase
space, including the polynomial receiving tails. The constants depend
on fixed derivative order, not on a source measure.

## D2. An integrated two-solution gradient/Hessian budget

Let mu be a fixed finite positive phase measure and let b be a bounded
real or finite-dimensional vector/matrix tag on its literal source
carrier. Define

    f_h=K_h*mu,       g_h=K_h*(b mu),
    beta_h=g_h/f_h,   P(h)=int |g_h|^2/f_h.         (D4)

For vector/matrix b all norms and derivatives below are componentwise
Euclidean/Frobenius. If mu has positive mass, f_h is positive. The
actual intermediate carrier at h/2 is f_(h/2)(y)dy, and D2 gives

    beta_h(z)=E[beta_(h/2)(Y)|Z=z],
    P(h/2)-P(h)
      =int f_h(z) Var(beta_(h/2)(Y)|Z=z)dz.         (D5)

This is the ordinary conditional-variance identity on the same
convolution channel. In particular P is nonincreasing and bounded by
P(0):=int |b|^2 dmu; no density of mu is assumed.

Differentiating D5's quotient gives

    D beta_h=E[(beta_(h/2)-beta_h)D log L_h|Z].

D3 and conditional Cauchy--Schwarz imply

    int f_h |D_v beta_h|^2
          <=C h^(-2/sigma)[P(h/2)-P(h)].           (D6)

For the Hessian, differentiating the quotient once more yields

    D_v^2 beta_h
      =E[(beta_(h/2)-beta_h)(D_v^2 L_h/L_h)|Z]
                  -2 sym(D_v log f_h tensor D_v beta_h).

Since |D_v log f_h|<=C h^(-1/sigma), the same variance gives

    int f_h |D_v^2 beta_h|^2
          <=C h^(-4/sigma)[P(h/2)-P(h)].           (D7)

The argument also gives the corresponding spatial and mixed
derivative estimates with their declared kinetic scales. It is not
an assertion that an arbitrary stable posterior has a uniform LSI.

For every H>0, the exact dyadic telescoping calculation is

    int_0^H [P(h/2)-P(h)] dh/h
      =log(2) P(0+) -int_(H/2)^H P(h)dh/h
      <=log(2)int |b|^2dmu.                        (D8)

One proves the equality first on [epsilon,H] and then lets epsilon
decrease to zero. P(0+) exists by monotonicity and may simply be
bounded by int |b|^2dmu. Thus D6--8 give the genuine finite budgets

    int_0^H h^(2/sigma-1) int f_h|D_v beta_h|^2 dh
                                    <=C int |b|^2dmu,
    int_0^H h^(4/sigma-1) int f_h|D_v^2 beta_h|^2 dh
                                    <=C int |b|^2dmu.         (D9)

Likewise the spatial gradient has weight h^(1+2/sigma). This is a
two-solution regularisation estimate at the natural kinetic scale,
not an uncoloured adjoint Lp estimate for the original equation.

## D3. A higher soft cutoff makes the finite potential relatively close

For this application use SFG's same construction with the fixed
structural exponent L in place of 4:

    chi_R(theta)=(1+theta/R^2)^(-L),
    L>d+sigma/2+2.                                 (D10)

For example L=d+4 suffices. All positive physical split and matrix
comparison arguments in SFG are unchanged. Their constants may now
depend on this fixed L. The scalar mass is

    Z_R=R^(2-sigma) Beta(1-a,L-1+a), a=sigma/2.

The normalized scalar observation Psi_R=J_R/Z_R is even, scales at R,
and has finite moments of every order q<sigma+2L-2. This follows from
its Gaussian mixture, equivalently from its tail
Psi_R(w) comparable to R^(sigma+2L-2)|w|^(-d-sigma-2L+2).
Its original-kernel domination is

    Psi_R(w)<=C R^sigma |w|^(-d-sigma).            (D11)

SKR's polynomial shift exponent can be taken as M=2(d+sigma).
D10 ensures the moment M+2 is finite. With

    R=varrho h^(1/sigma),        0<varrho<=1,

evenness, a second-order Taylor formula, and SKR's full shifted
relative derivative estimate give

    |Psi_R*_v K_h-K_h|<=C varrho^2 K_h.            (D12)

Indeed the integrand is bounded by
C h^(-2/sigma)|w|^2(1+h^(-1/sigma)|w|)^M K_h, whose Psi_R
integral is at most C varrho^2. The same argument with j extra
derivatives gives a relative difference bounded by
C_j varrho^2 h^(-j/sigma)K_h in the declared velocity directions.

Consequently, for EVERY finite positive prior mu,

    (1-C varrho^2)f_h<=mbar_h:=Psi_R*_v f_h
                                      <=(1+C varrho^2)f_h.   (D13)

Choose varrho below a fixed structural threshold when a positive
lower bound is needed. Unlike a Gaussian observer, this relative
comparison has no unbounded receiving-tail ratio. SFG's exponent 4
alone does not provide the M+2 moment in arbitrary dimension; it is
not silently used in D12.

## D4. The same-output ratio mismatch is paid by the physical common action

Let mu_1<=mu be the actual passive tag-one measure, take
b=dmu_1/dmu in D4, and write

    pi_h=(K_h*mu_1)/f_h,
    theta_h=(Psi_R*_v(K_h*mu_1))/mbar_h.

At the SAME receiving output, conditional Jensen gives

    int mbar_h |theta_h-pi_h|^2
      <=int f_h(y)int Psi_R(w)
                           |pi_h(y+D_0w)-pi_h(y)|^2dw dy,
    D_0w=(0,w).                                   (D14)

Define the full stable quadratic colour action on this actual observer

    A_sigma(h)=int f_h(y)int |w|^(-d-sigma)
                           |pi_h(y+D_0w)-pi_h(y)|^2dw dy.

Then D11 yields

    int mbar_h |theta_h-pi_h|^2
                                      <=C R^sigma A_sigma(h). (D15)

This is precisely a once-paid common physical stable-branch tangent,
up to its original baseline coefficient. Indeed, for
M(a0,a1)=a0a1/(a0+a1), its two first variations are pi^2 and
(1-pi)^2. Applying a common state-independent jump kernel and
expanding the two squares gives exactly the action in D14.
The same statement with |w|^(-d-sigma) is its stable full-mark limit.
No native height source is used to pay a quantity which TCM showed
can be nonzero at zero height source.

There is also an exact outgoing concavity identity. For the common
Psi_R channel, its quadratic tangent X_Psi splits as

    X_Psi=M(Psi_R*a0,Psi_R*a1)-M(a0,a1)+D_Psi,
    D_Psi=int mbar_h |theta_h-pi_h|^2.

The first term is nonnegative by data processing. Thus D14 is also
the exact bound D_Psi<=X_Psi, not merely a comparison of unrelated
posterior masses.

## D5. A tunable, integrated payment of the TCM Hessian pairing

For allocation in the physical equation, FIRST split the original
row as k_z(w)=lambda_0+[k_z(w)-lambda_0], with a fixed
0<lambda_0<lambda, for example lambda_0=lambda/2. Keep the original
constant branch lambda_0 |w|^(-d-sigma) as its actual physical common
stable action. Apply the finite SFG representation ONLY to the
residual row k_z-lambda_0, which is still even and uniformly positive.
Let B_h=K_h*F_R be this actual residual uncoloured finite matrix flux
of mu, with its true measurable source rows. SFG positivity gives

    0<=B_h<=C Z_R mbar_h I.                        (D16)

The particular mass/potential term in TCM is

    E_mismatch(h)=int (theta_h-pi_h) B_h:D_v^2 pi_h.

Using D15, D13 and D7, all on the same current observer,

    |E_mismatch(h)|
      <=C Z_R R^(sigma/2) h^(-2/sigma)
                      sqrt[A_sigma(h)(P(h/2)-P(h))]
      =C varrho^(2-sigma/2)h^(-1/2)
                      sqrt[A_sigma(h)(P(h/2)-P(h))].          (D17)

Therefore, for every epsilon>0,

    int_0^H |E_mismatch(h)|dh
      <=epsilon int_0^H A_sigma(h)dh
                 +C epsilon^(-1)varrho^(4-sigma)mu(R^(2d)).  (D18)

Here D8 and 0<=b<=1 give P(0)<=mass(mu). With a common physical
baseline lambda_0, choose epsilon as an actual allocated fraction of
lambda_0; the baseline is not normalized away. It is not simultaneously
included in B_h. The standalone analytic bound D18 would also hold for
a full-row B_h, but that version does not create a second copy of the
physical baseline reserve. The remaining term can
be made arbitrarily small by varrho. At each physical t the prior is
fixed during the auxiliary h integration, so D18 can be integrated
over physical time with its genuine weight and total mass.

D18 bounds exactly the mass/potential colour Hessian term. It does
not bound the separate matrix/colour covariance R_pot in TCM, does
not compare a Gaussian observer to this stable one, and does not
delete the physical tail or moving R(h) profile derivative.

## D6. Weights and the remaining kinetic obligations

The clean telescoping in D8 is for dh/h. On a fixed finite interval
with an additional nonnegative age weight w(h), the same proof gives
the bound with sup w multiplying the residual mass term. A uniform
weighted endpoint limit for a diverging w must be proved separately;
it is not licensed by unweighted telescoping. In a native finite-age
diagonal one may choose varrho after that actual finite weight, but
the associated tail rate and profile terms must also keep that choice.

The positive soft physical tail has rate O(R(h)^(-sigma)). Its bare
density-power estimate would contain O(h^(-1)), and cannot be
integrated to zero auxiliary age merely because its coefficient is
small. Similarly F_R and rho_R change with h when R(h) is used;
the fixed-tag Pearson argument in D4--9 cannot be applied to such a
moving numerator by pretending it is a fixed initial measure.

What is now established is a fixed-carrier dyadic derivative budget
and an exact common-action payment of one previously explicit
two-carrier mismatch. The full physical kinetic equation, its true
transport commutator, finite tail and radius-profile changes remain
necessary for a complete duality/Hormander argument. No generic
full-phase adjoint Lp conclusion, already excluded by repository
examples, is claimed.
