# A relative-risk dyadic budget for a bounded coefficient-colour covariance

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **NCC34**.
Status: exact auxiliary estimate for a FIXED common tagged prior.
It regularises the normalized coefficient-colour covariance with a
coarse-risk bound rather than an uncoloured mass bound. Ordinary
flux divergence and a moving physical variance profile remain distinct.

Input: SDP34 version 2,
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**, whose full source and
primary stable-kernel input were checked. The weighted dyadic identity
below is derived explicitly, following the root's DPW calculation.

## N1. A bounded noisy observation of one coefficient tag

Let mu be a fixed finite common source measure carrying a colour
I in {0,1} and a bounded scalar coefficient tag a in [-1,1]. Neither
tag is changed as the auxiliary kinetic stable observation K_h varies.
Define

    n_h=K_h*mu,
    pi_h=K_h*(I mu)/n_h,
    A_h=K_h*(a mu)/n_h,
    B_h=K_h*(I a mu)/n_h,
    c_h=B_h-pi_h A_h.                              (N1)

Thus c_h is the normalized conditional coefficient-colour covariance.
Fix 0<epsilon<1, for example epsilon=1/2. Extend the same prior by a
binary tag J with conditional probabilities

    P(J=+|source)=(1+epsilon a)/2,
    P(J=-|source)=(1-epsilon a)/2.                  (N2)

This is an auxiliary observation of a fixed tag; no new physical law
or physical mark is introduced. Let n_h^+ and n_h^- be the two J
populations and pi_h^+,pi_h^- their colour-I posteriors. Then

    r_h^+=(1+epsilon A_h)/2, r_h^-=(1-epsilon A_h)/2,
    n_h^+=r_h^+ n_h, n_h^-=r_h^- n_h,
    pi_h^+=(pi_h+epsilon B_h)/(1+epsilon A_h),
    pi_h^-=(pi_h-epsilon B_h)/(1-epsilon A_h).      (N3)

All r_h^+ and r_h^- lie in [(1-epsilon)/2,(1+epsilon)/2]. Therefore
there is no small-colour floor in the following argument.

## N2. Comparable risks and their exact coefficient information gap

Write

    M(h)=int n_h pi_h(1-pi_h),
    M^a(h)=sum_(J=+,-) int n_h^J pi_h^J(1-pi_h^J).

Both are nondecreasing in h by the same convolution data processing.
The second is the colour risk after additionally observing J. Direct
subtraction, or conditional variance, gives

    M(h)-M^a(h)
      =int n_h epsilon^2 c_h^2/(1-epsilon^2 A_h^2)>=0. (N4)

Also

    (1-epsilon)M(h)<=M^a(h)<=M(h).                 (N5)

For the lower bound, each of the two colour populations conditioned
on J dominates (1-epsilon)/2 times its unconditioned population;
the quadratic perspective M is monotone in each positive coordinate
and homogeneous of degree one. Sum the two inequalities.

## N3. Eliminate the uncoloured coefficient derivative algebraically

Suppress h and put Delta pi=pi^+-pi^-. From N3,

    c=(1-epsilon^2 A^2)Delta pi/(2epsilon),
    pi=r^+pi^++r^-pi^-.                            (N6)

Differentiate the second identity:

    (epsilon/2)Delta pi grad A
                  =grad pi-r^+grad pi^+-r^-grad pi^-.

Substituting into the first derivative of N6 yields the exact formula

    grad c=(1-epsilon^2 A^2)(grad pi^+-grad pi^-)/(2epsilon)
             -2A[grad pi-r^+grad pi^+-r^-grad pi^-].          (N7)

The derivative of the arbitrary coefficient posterior has canceled.
All coefficients in N7 are bounded by C/epsilon. Hence

    n|D_v c|^2<=C_epsilon [n|D_v pi|^2
                           +n^+|D_v pi^+|^2+n^-|D_v pi^-|^2]. (N8)

Each of these three is the derivative of the posterior of the SAME
binary colour under a fixed positive prior. Apply SDP's dyadic
Pearson estimate separately and sum. If Delta_h M=M(h)-M(h/2),

    int n_h |D_v c_h|^2
      <=C_epsilon h^(-2/sigma)[Delta_h M+Delta_h M^a]. (N9)

The same formula holds for spatial derivatives at their kinetic scale.

There is also a Hessian version. Differentiating N6 twice and using
the second derivative of its mixture identity cancels the terms
containing D_v^2 A. What remains is

    D_v^2 c=(1-epsilon^2 A^2)D_v^2(Delta pi)/(2epsilon)
         -2A[D_v^2 pi-r^+D_v^2 pi^+-r^-D_v^2 pi^-]
                                      -epsilon Delta pi D_v A tensor D_v A. (N10)

The last term is bounded using the first mixture derivative and
|D_v A_h|<=C h^(-1/sigma), which follows from the stable kernel's
relative first derivative and |a|<=1. Thus SDP's gradient and Hessian
bounds give

    int n_h |D_v^2 c_h|^2
      <=C_epsilon h^(-4/sigma)[Delta_h M+Delta_h M^a]. (N11)

No LSI for a stable posterior and no differentiability of a at its
source are assumed.

## N4. Weighted dyadic integration is relative to the actual colour risk

Fix 0<ell<H and let w(h)=(H/h)^delta, delta>=0. For any nondecreasing
nonnegative risk F, direct substitution in the second term gives

    int_ell^H w(h)[F(h)-F(h/2)]dh/h
       =(1-2^(-delta))int_ell^H w(h)F(h)dh/h
        +2^(-delta)int_(H/2)^H w(h)F(h)dh/h
        -2^(-delta)int_(ell/2)^ell w(h)F(h)dh/h.    (N12)

The last term is favorable. Monotonicity and
(1-2^(-delta))/delta<=log 2 yield, with the continuous delta=0
interpretation,

    int_ell^H w(h)Delta_h F dh/h
       <=log(2)[F(H)+delta int_ell^H w(h)F(h)dh/h]. (N13)

Apply N13 to M and M^a, and use M^a<=M. The derivative estimate is

    int_ell^H w(h)h^(2/sigma-1)
                         int n_h|D_v c_h|^2 dh
       <=C_epsilon [M(H)+delta int_ell^H w(h)M(h)dh/h]. (N14)

The Hessian has weight h^(4/sigma-1) with the same right side. There
is no supremum of w and no uncoloured mass remainder. These formulas
remain valid when the right side is infinite; on each finite native
age window all terms are literal.

For a bounded matrix coefficient, apply this argument to its finitely
many normalized entries. The constant then includes the corresponding
structural matrix bound and dimension. The result remains a
colour-weighted covariance derivative budget.

## N5. Exact relevance and limits for the physical matrix flux

At a FIXED finite-flux radius R one may take the receiving prior
rho_R and its bounded matrix tag F_R/rho_R, with the receiving
colour posterior as the colour law (an auxiliary Bernoulli draw with
that conditional mean is equivalent). The kernel K_h then produces
the mixing covariance

    K_h(A_R b_R rho_R)-theta_h K_h(A_R rho_R),
    A_R=F_R/rho_R,       b_R=rho_(R,1)/rho_R.

The actual TCM covariance also contains
K_h[F_(R,1)-b_R F_R]. That pre-observation defect must be retained
or paid by its separately proved native source estimate; it is not
part of the fixed tagged prior above. N14 bounds derivatives of the
displayed mixing covariance divided by K_h rho_R, relative to that
prior's own coarse colour risk.

Two distinctions remain essential. First, the ordinary flux is
n_h c_h, so

    div(n_h c_h)=n_h div c_h+c_h grad n_h.

N14 does not delete or pay the second common-score term. Second,
if R is chosen as a function of h, then rho_R and its coefficient
tag themselves change. They are not the fixed prior in N1, and
their true profile derivatives or cross-scale transfers must be
retained. This note gives neither of those missing payments and
does not sign the full original residual matrix action.
