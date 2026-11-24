# Conditional-score variance and the exact regularized receiver Hessian

Date: 24 November 2026 UTC. Author: /root.
Identifier: **SVH38**.
Status: written auxiliary proof, awaiting an independent exact-version audit.
Scope: one fixed Gaussian prior and the genuine quadratic-envelope sources.
This is a local derivative identity, not the full stable estimate or a PDE theorem.

## 1. Objects and hypotheses

Let mu be a finite, nonzero, compactly supported positive measure on R^n,
K=K_Gamma a nondegenerate Gaussian, P=K*mu, and 0<p<=1/4, m=2/p.
For each nonzero slot let s be the actual QSE37 optimized source and set

    A=K*(s^m mu), R=A/P,
    B(z)=int K(y-z) R(y)^(p-1)dy,
    J(z)=int K(y-z) R(y)^pdy,
    C(z)=s(z)^m B(z), chi(z)=B(z)s(z)^(m-2).

On s=0 all C-weighted terms below are zero. We use a fixed direction D
in source/observation phase space and a fixed positive receiver penalty K0.
The latter is a scalar, not the Gaussian kernel. Finite-source priors,
positive nonzero source values and smooth native fields suffice. The
identities extend by any approximation for which the displayed positive
integrals and derivatives converge; no unproved uniform passage is claimed.

The original QSE/QSL stationarity is
chi=k(v/s-1). The source and receiving fields are not refitted during
the frozen-prior directional differentiation below. Instead the receiver
value is varied in the exact scalar envelope

    R_K0(z,h)=min_(x>=0) {
      (1-p)[J(z+hD)-J(z)]
      +p B(z+hD)x^m-pC(z)
      -2s(z)^(m-1)B(z)[x-s(z)]+K0[x-s(z)]^2 }.

At h=0 its unique minimizer is x=s(z).
This is the exact QRH37 receiver, not the native law's whole current.

Define the actual Euler conditional distribution and its joint by

    rho_z(dy)=K(y-z)R(y)^(p-1)dy/B(z),
    Pi(dz,dy)=C(z)mu(dz)rho_z(dy).

Its output marginal is P(y)R(y)^pdy. Write X(y)=D log R(y), and define

    V = p(1-p) int Pi(dz,dy) X(y)^2,
    V_var = p(1-p) int C(z) Var_(rho_z)(X) mu(dz),
    dV_mean(z)=p(1-p) C(z)[E_(rho_z)X]^2 mu(dz).

Thus V=V_var+V_mean, by the conditional variance identity. These quantities
can be summed over both slots without changing their individual priors.

## 2. Exact identity

Set

    f_p(a)=p(1+a)/(2-p+pa), a>=0.

Then the integrated local receiver curvature is exactly

    H_K0 := int [d^2/dh^2 R_K0(z,h)]_(h=0) mu(dz)
          = V_var + int f_p(K0/chi(z)) dV_mean(z).       (S1)

The full conditional variance survives with coefficient one. Only the
conditional-mean score is attenuated by the source response.

Proof. Implicit differentiation of the strictly convex scalar minimum gives

    R_K0''(z,0)
      =(1-p)D^2J+p s^m D^2B
        -[2chi/(K0+(m-1)chi)] C(D log B)^2.             (S2)

For clarity, the receiver second derivative is
2[K0+(m-1)chi], and its mixed source-displacement derivative is
2s^(m-1)DB. Their Schur complement gives the last term.

Gaussian convolution, Fubini and integration by parts imply

    int[(1-p)D^2J+p s^mD^2B]dmu
      =int[(1-p)D^2P R^p+pD^2A R^(p-1)]dy
      =p(1-p)int P R^(p-2)(DR)^2dy
      =V.                                             (S3)

Indeed the first integration by parts leaves
p(1-p)int(DA-R DP)R^(p-2)DR, and DA-R DP=P DR.
The positive Gaussian tail domination at each fixed p justifies these
operations for the stated compact/finite-source class.

Differentiating B by integration by parts in y yields

    D log B=(p-1) E_(rho_z)X,
    [p/(1-p)] C(D log B)^2dmu = dV_mean.                (S4)

Substitution into (S2)-(S3) gives V_var plus the mean coefficient

    1-2(1-p)/(p(m-1+K0/chi))
      = p(1+K0/chi)/(2-p+pK0/chi),

which is (S1). The zero-source terms follow by their zero Euler weight.

## 3. Quantitative consequences with exact failure tests

The function f_p is increasing, with

    f_p(0)=p/(2-p),  lim_(a->infinity)f_p(a)=1.

Consequently H_K0>=V_var+[p/(2-p)]V_mean. The free-source estimate is
sharp only when the conditional variance is negligible and K0/chi
is negligible on the mean-score mass.

For any L>0 define
T_L=int_(chi>L)dV_mean. Splitting (S1) gives the exact useful bound

    H_K0 >= f_p(K0/L)V
                  -[f_p(K0/L)-p/(2-p)]T_L.            (S5)

The improvement therefore needs a response tail measured with the
conditional-MEAN Fisher measure. A bound on the unweighted base mass,
Euler mass C mu, or total gray mass cannot simply replace T_L.

A second criterion follows from a convex function of chi. If
V_mean>0 and the mean-score weighted response

    chi_bar = (int chi dV_mean)/V_mean

is finite, Jensen's inequality gives

    H_K0 >= V_var
       + [p(chi_bar+K0)/((2-p)chi_bar+pK0)]V_mean.       (S6)

To verify convexity, write the fraction as
p/(2-p)+[2p(1-p)K0/(2-p)]/
                 [(2-p)chi+pK0].
It is convex on chi>0. If chi_bar is infinite, only the baseline
bound is asserted.

In particular if chi_bar<=L0, K0=theta*k with fixed theta>0,
k>=1 and pk<=c0, then

    H_K0 >= c(L0,theta,c0) p k V.                     (S7)

One can take the smaller of 1/c0 and
theta/[(2-p)L0+theta c0], with p<=1/4 replacing (2-p) by 2
for a uniform lower constant. This is a genuine restricted local
estimate; its Fisher-weighted response hypothesis is not supplied
by QSE, QSL, or the original PDE assumptions.

Conversely, a proposed local enhancement can be tested by measuring
both V_var/V and the distribution of chi under dV_mean. Large chi
alone does not establish a counterexample: a diffuse complementary
background can produce large conditional variance and restore the
gain. Nearly affine log R under the actual tilted Euler conditionals
is the adverse case that must be checked.

## 4. Limits of the result

S1-S7 neither integrate nonzero stable marks nor control a variable
source-dependent row. They do not pay the actual source selector,
the native material subtraction, or the deterministic covariance
copy. They identify an exact part of the unresolved bridge and
supply a quantitative test for proposed examples and allocations.

The prerequisite QRH37 algebra is at
research/2026-11-23-selected-repair/notes/root_quadratic_regularized_receiver_hessian_and_response_ratio.md
(blob 862284cea9f73b665837f936cc8092a7d61199ae, checked against
the immutable source inventory). QSE and QSL are
retained unchanged in their dated window. No new target regularity
range is claimed.
