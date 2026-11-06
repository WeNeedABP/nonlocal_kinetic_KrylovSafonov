# Gaussian-center cofactors convert the signed Gibbs mean into a center face

Date: 2026-11-05. Author: `/root/receiving_pressure`, incorporating
independent formulas and checks communicated by `/root`.
Abbreviation: GCF.

Claim status: **WRITTEN EXACT-IDENTITY PROOF; independent audit requested.**
The center faces, actual transformed center drift, and inverse-covariance
cost remain explicit. No endpoint coverage or target estimate is claimed.

## 1. Setup and identities special to the actual Gibbs center

Use the fixed smooth finite-index setting of GSP,
`receiving_geometry_gibbs_spacetime_pressure_ledger.md`, blob
`b674c48c4331bec15f12d402691763c778790ac4`, and its actual compact
velocity prior `chi`. The source weights retain the original full
receiving operator. Write

\[
 a=\frac{2b}{\theta},\qquad J=\det\Sigma,
 \qquad \operatorname{cof}\Sigma=J\Sigma^{-1}.
\]

Here the covariance is symmetric positive definite. Center
differentiation acts only on the Gibbs weight, so it does not
differentiate the original measurable row. Direct differentiation gives

\[
 H_c=2b(c-\beta),\qquad D_c\beta=a\Sigma,
 \qquad \partial_{c_k}\Sigma_{ij}=a C_{ijk},
 \qquad \nabla_c\rho=a\rho(\beta-c).                   \tag{GCF1}
\]

All indexed sums below run from one to `d`.

The matrix `Sigma` is a constant multiple of a Hessian in `c`:

\[
 \Sigma=a^{-2}D_c^2\log
     \int\chi(v)e^{-[h+b|v|^2]/\theta}e^{a c\cdot v}dv.
\]

Consequently its cofactor satisfies the Piola identity

\[
 \partial_{c_i}(\operatorname{cof}\Sigma)_{ij}=0.
                                                               \tag{GCF2}
\]

For a direct algebraic proof, write each cofactor with two alternating
epsilon tensors and `d-1` Hessian factors. Differentiating one factor
produces a third derivative symmetric in the differentiating index
and that factor's row index; antisymmetry of the first epsilon tensor
cancels the corresponding sum. In dimension one the cofactor is the
constant one. Thus (GCF2) requires no field equation or coefficient
regularity.

## 2. Exact removal of the signed multiplier, with its center face

Let `A(t,x,v)` be independent of the center. Assume the displayed
Gibbs integrals are finite; the original source and collision terms
on a fixed classical source compact have this property whenever
their full absolute receiving integrals are finite. Put

\[
 f_A=E[A],\qquad
 Q=(v-\beta)^T\Sigma^{-1}(v-\beta),\qquad
 \omega=1+\frac d2-\frac Q2.
\]

The exact first and second center derivatives are

\[
 \nabla_c f_A=a\operatorname{Cov}(v,A),\qquad
 \partial_{c_i c_j} f_A
       =a^2 E[((v_i-\beta_i)(v_j-\beta_j)-\Sigma_{ij})A].
                                                               \tag{GCF3}
\]

It follows both pointwise and in divergence form that

\[
 E[\omega A]
    =f_A-\frac1{2a^2}\Sigma^{-1}:D_c^2f_A,
\]
\[
 J E[\omega A]
    =J f_A-\frac1{2a^2}\operatorname{div}_c
                ((\operatorname{cof}\Sigma)\nabla_c f_A)
\]
\[
 \phantom{J E[\omega A]}
    =J E[A]-\frac1{2a}\operatorname{div}_c
                ((\operatorname{cof}\Sigma)\operatorname{Cov}(v,A)).
                                                               \tag{GCF4}
\]

The divergence-free cofactor in (GCF2) is essential to the second
line. Equivalently the pointwise conditional density `pi=q/rho`
satisfies

\[
 J\omega\pi
   =J\pi-\frac1{2a}\operatorname{div}_c
          ((\operatorname{cof}\Sigma)(v-\beta)\pi).
\]

For a bounded smooth center domain `Omega`, the exact integrated
formula is therefore

\[
 \int_\Omega J E[\omega A]dc
   =\int_\Omega J E[A]dc
    -\frac1{2a^2}\int_{\partial\Omega}
       ((\operatorname{cof}\Sigma)\nabla_c f_A)\cdot n\,dS.
                                                               \tag{GCF5}
\]

This applies to `A=Th`, to the exact source, and to the literal
original-row `A=L_kh`, with their original source conventions. It
replaces the signed conditional multiplier by a positive center
weight **plus a center boundary term**. It does not make
`E[L_kh]` nonnegative: increment evenness is not source--receiver
symmetry, and no invariant velocity measure has been introduced.

## 3. The same algebra reconstructs the transformed center drift

The third flux in GSP can be reorganized using (GCF1)--(GCF2). In
index notation,

\[
 \frac J\rho(\Sigma^{-1})_{ij}\partial_{x_k}(\rho C_{ijk})
  =\frac1a\operatorname{div}_c
      \left[(\operatorname{cof}\Sigma)\operatorname{div}_x\Sigma
                         +J\nabla_x\log\rho\right]
       -J\operatorname{div}_x\beta.                   \tag{GCF6}
\]

Here `(div_x Sigma)_i=partial_{x_k}Sigma_{ik}`. To check the formula,
replace `C_{ijk}` by `a^(-1)partial_{c_k}Sigma_{ij}`. Hessian symmetry
permits replacing this last derivative by
`a^(-1)partial_{c_i}Sigma_{jk}`. The derivative of the cofactor in
that index vanishes. In the term containing `grad_x log rho`, use
`cof(Sigma) Sigma=J I`; differentiating `grad_x log rho` in `c`
then gives `a div_x beta`, which produces the last term with its
displayed coefficient one.

Substitute (GCF6) and (GCF4) into the covariance determinant equation
GSP6. The result is the exact joint continuity equation

\[
 \partial_tJ+\operatorname{div}_x(J\beta)
                         +\operatorname{div}_c(J\mathcal A)=0,
                                                               \tag{GCF7}
\]

where the required center drift is

\[
 \mathcal A
   =\frac1a\Sigma^{-1}\rho^{-1}
                             \operatorname{div}_x(\rho\Sigma)
       +\frac1{a\theta}\Sigma^{-1}\operatorname{Cov}(v,Th).
                                                               \tag{GCF8}
\]

This is also checked independently from the mean-coordinate map:
the first-moment equation in GSP gives

\[
 \mathcal A=-(D_c\beta)^{-1}
                       (\partial_t+\beta\cdot\nabla_x)\beta.
                                                               \tag{GCF9}
\]

Thus original free trajectories `x'=u, u'=0`, expressed in coordinates
`u=beta(t,x,c)`, have `x'=beta, c'=mathcal A`. Their Jacobian density
is `det D_c beta=a^d J`; (GCF7) is precisely phase-volume preservation
under this coordinate change. The historical hard-envelope counterpart
is LJB, `../../2026-11-02-window/current_legendre_jacobian_balance.md`,
blob `68b5987ca80d97481fdbbdb2e6ebe62a4d53c182`, §§LJB1--2.

The explicit center drift is substantive. Omitting it changes the
flow. Its inverse covariance, spatial moment gradient, and conditional
transport covariance have not been paid by the selected NET ledger.
The cofactor calculation organizes the third flux into a divergence;
it does not cancel those quantities for a flow with fixed or freely
prescribed center.

## 4. Center mass is finite, but height moments and faces are separate

For example assume `chi` is positive on the interior of a fixed
compact convex body `K` and zero outside `K`, with nonempty interior.
For each fixed smooth finite profile, the map

\[
 c\longmapsto\beta(t,x,c)
\]

is a diffeomorphism from `R^d` onto `int K`. Strict positivity of the
Hessian gives local invertibility and injectivity. For any `u in int K`,
the convex function

\[
 \log\int\chi(v)e^{-[h+b|v|^2]/\theta}e^{a c\cdot v}dv-a c\cdot u
\]

is coercive: choose a small velocity ball beyond `u` in each direction
inside `K`, then use a finite directional cover and the positive
prior mass of those balls. It has a unique minimizer, where `beta=u`.
This proves the asserted range without a uniform bound for its inverse.

Change of variables now gives the legitimate nonnegative identity

\[
 \int_{\mathbb R^d}J(t,x,c)dc=a^{-d}|K|.               \tag{GCF10}
\]

This finite total mass does not justify removing center faces in
(GCF5) or (GCF7), nor prove integrability of `JH`. For compact velocity
support, `H(t,x,c)=b|c|^2+O(|c|)+O_{t,x,h}(1)` as `|c|` grows.
A finite zeroth moment of `J dc` supplies no quadratic moment.

The relative free energy `H-H_prior(c)`, obtained by replacing `h`
with zero in the reference partition function, lies between the
minimum and maximum of `h` on the velocity support at that fixed
source. It may therefore be useful for a separate boundary analysis.
Under the joint center drift its equation acquires
`-mathcal A dot grad_c H_prior`, and under center diffusion it acquires
the corresponding reference generator term. These terms cannot be
discarded when using that normalization. This note retains bounded
center domains for all signed integrated identities.

## 5. Two apparent closures retain an exact extra cost

### An elliptic center operator

Formula (GCF4) uses the positive elliptic operator

\[
 \mathscr D_c f=\frac1{2a^2}\Sigma^{-1}:D_c^2 f.
\]

Its formal divergence weight is `J`, by (GCF2). A center diffusion
with this generator would nevertheless incur the actual soft-height
cost

\[
 \mathscr D_c H
   =\frac{\theta^2}{4b}\operatorname{tr}\Sigma^{-1}
                         -\frac{\theta d}{2},         \tag{GCF11}
\]

because `H_cc=2b I-(4b^2/theta)Sigma`. Its large positive inverse
covariance term is not removed by the mean-one property of `omega`.
Introducing this diffusion without paying (GCF11) is therefore not
a source-controlled construction.

### The mean-coordinate Legendre height

Use the inverse center `c=c(t,x,u)` with `u=beta(t,x,c)` and define

\[
 \Phi(t,x,u)=H(t,x,c(t,x,u))-b|c(t,x,u)-u|^2.
\]

The center first-order identity in (GCF1) gives
`Phi_t=H_t`, `Phi_x=H_x` at the inverse center, and
`Phi_u=2b(c-u)`. Thus SSI's transport identity becomes

\[
 (\partial_t+u\cdot\nabla_x)\Phi
      =E[Th]-\Sigma:\Phi_{xu}.                        \tag{GCF12}
\]

To check the last term, `D_c beta=a Sigma` implies
`H_xc=Phi_xu (a Sigma)` in the row-x/column-c matrix convention, while
`theta div_x beta=-(theta/(2b))tr H_xc`.
The resulting kinetic covariance commutator is retained exactly.
Changing to the mean velocity does not make the original receiving
mean into a closed source equation for `Phi`.

## 6. What has and has not been gained

The actual Gaussian-center structure supplies a divergence-free
cofactor and a precise center-face formula for the signed Gibbs
multiplier. It also identifies the full transformed center drift
and a finite profile-independent center-Jacobian mass. These are
additional exact structures unavailable for arbitrary conditional
moment fields.

The next admissible test is on a **fixed finite center domain**:
combine its true boundary flux with the CML common receiving-fiber
bound and determine whether the original receiving curvature pays
the image debit. Dropping the center face, using finite center mass
as a height moment, inserting an inverse-covariance diffusion for
free, or discarding the commutator in (GCF12) would each leave the
original overlap gap unresolved.
