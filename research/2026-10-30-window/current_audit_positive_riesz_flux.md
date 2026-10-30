# Independent audit and angular-kernel test of the positive Riesz flux

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `root_positive_riesz_flux_representation.md` (PRF), frozen blob
`25c02c2cf7231b903ba6a001ce7b90b949aace81`.
Verdict: NO_GAP_FOUND in the stated representation, measure-level
ellipticity, and localized conjugation. The exact recovery/commutator
obligations are correctly retained. The extra angular calculation
below shows that even the CONSTRAINED matrix flux does not generally
give a positive nonlocal principal row after conjugation.

## PRA1. Taylor factor and absolute Fubini

Put a=2-sigma in (0,1). The centered Taylor formula contains two
Hessian terms with weight 1-theta. Evenness of k-c makes their mark
integrals equal, canceling the generator's factor one half. Under
z=theta w, the factors are

    dw=theta^(-d)dz,
    w tensor w=theta^(-2)z tensor z,
    |w|^(-d-sigma)=theta^(d+sigma)|z|^(-d-sigma).

Thus the remaining coefficient is theta^(sigma-2), and its integral
against 1-theta is exactly 1/[sigma(sigma-1)]. This verifies both
the normalization and the necessity of sigma>1 for this POSITIVE
absolute rearrangement.

For a compact smooth test, the absolute Taylor integral is bounded by
C times `|D^2 f|*|.|^(a-d)` at its departure velocity. This convolution
is uniformly bounded: split at |z|=1, use bounded Hessian and local
integrability near zero, and use decay of |z|^(a-d) and the compact
support's finite Hessian integral elsewhere. Integrating against any
finite nonnegative velocity measure therefore permits absolute Fubini.

## PRA2. Baseline, positivity and disintegration

With the Riesz normalization in PRF,

    Delta I_a=-(-Delta)^(sigma/2),
    L0=-c_sigma(-Delta)^(sigma/2).

Therefore c L0 has isotropic matrix flux c c_sigma rho Id. The positive
Taylor remainder is bounded above by

    [(Lambda-c)/(kappa_(d,a)sigma(sigma-1))] rho Id,

because every unit direction matrix theta tensor theta lies between
zero and Id. The displayed ellipticity bounds for A=dQ/d rho follow.
The fact that a different rank-one Taylor flux has the same second
divergence is harmless: a flux is not uniquely determined by its
second divergence.

For a finite phase-spacetime measure, disintegration over its (t,x)
projection and velocity convolution give a locally finite positive
rho. Integration of the Riesz kernel over a bounded velocity ball is
finite uniformly over the departure velocity, since 0<a<d. It is
strictly positive for every departure velocity. Thus rho restricted
to that ball and mu have the same spacetime-projection null sets.
No uniform lower constant, phase density, or moment was inserted.

The inverse identity mu=(-Delta)^(a/2)rho is the standard Riesz
multiplier identity for finite measures; the low-frequency multiplier
|eta|^(-a) is locally integrable because a<d. This does not justify
unrestricted further inverse-Laplacian manipulations, which PRF4
appropriately limits to frequencies away from zero.

## PRA3. Conjugated transport sign and order

With Fourier variables xi in x and eta in v, transport has multiplier
operator `-xi.grad_eta`. Directly,

    |eta|^(-a)[-xi.grad_eta](|eta|^a rhohat)
      =-xi.grad_eta rhohat-a(xi.eta)|eta|^(-2)rhohat.

The second term is the Fourier multiplier of
`+a grad_v(-Delta_v)^(-1).grad_x rho`. The plus sign in PRF4.2 is
therefore correct. Under kinetic scaling its order is
`(1+sigma)-1=sigma`, so it is not a lower-order error for LFC.
The time derivative commutes with the Riesz multiplier. The right
side remains `partial_ij I_a(A_ij rho)`, not a local diffusion on rho.

## PRA4. Exact signed angular kernel after conjugation

At a fixed base point let A be any real symmetric matrix. The backward
operator corresponding to that right side acts on a smooth test f by

    A_ij partial_ij I_a f(v).

For w!=0, differentiating the Riesz kernel gives

    partial_ij[kappa_(d,a)|w|^(a-d)]
      =kappa_(d,a)(d-a)
           [(d+sigma)theta_i theta_j-delta_ij]|w|^(-d-sigma),
    theta=w/|w|.

In the centered principal-value representation this yields

    A_ij partial_ij I_a f(v)
       =(1/2)int D_w f(v) K_A(theta)nu(dw),

    K_A(theta)=[(d+sigma)theta^T A theta-tr A]
                                                /(sigma c_sigma). (PRA4.1)

The constant follows either from the Fourier transform or by tracing
the Hessian: `sigma*kappa_(d,a)*(d-a)=1/c_sigma`, because
Delta I_a=L0/c_sigma. Centered differences pay the singularity near
zero; the tail is integrable. This fixes the finite-part normalization
without adding an unverified local term.

Thus A>0 does NOT imply K_A>=0 in dimension d>=2. Positivity requires
the stronger angular inequality `(d+sigma)lambda_min(A)>=tr A`.
This distinction concerns jump-kernel positivity, not positivity of
the Fourier symbol eta^T A eta |eta|^(-a).

## PRA5. The constrained PRF cone already violates that condition

Take a constant original scalar row k=lambda and the legitimate finite
measure mu=delta_0. Keep PRF's chosen baseline c=lambda/2. At u!=0,
put e=u/|u|. Its EXACT potential matrix is

    A(u)=c c_sigma Id+gamma e tensor e,
    gamma=(lambda-c)/[kappa_(d,a)sigma(sigma-1)]
          =(lambda-c)c_sigma(d+sigma-2)/(sigma-1).     (PRA5.1)

For any unit theta perpendicular to e, which exists when d>=2,

    K_(A(u))(theta)
       =c-(lambda-c)(d+sigma-2)/[sigma(sigma-1)]
       =c {1-(d+sigma-2)/[sigma(sigma-1)]}<0.          (PRA5.2)

The strict inequality holds for every d>=2 and 1<sigma<2: already
at d=2 its ratio is 1/(sigma-1)>1. Hence the restriction that A
actually arise from PRF's positive Taylor flux does not repair the
signed angular kernel. Smooth compact probabilities approximating
delta_0 give the same strict inequality at any fixed u away from zero
for sufficiently small smoothing, by dominated convergence of the
explicit kernels there.

This example tests the algebraic flux cone. It is not a proposed
positive-time actual singular law and supplies no target counterexample.
Choosing the entire constant row as the isotropic baseline would of
course remove this particular gauge anisotropy; that choice is not
available as a uniform baseline for general rows at high contrast.
Even using c=lambda, a constant row k=Lambda gives a negative transverse
kernel whenever

    (Lambda-lambda)/lambda
                    >sigma(sigma-1)/(d+sigma-2).

In d=1 there is no transverse direction, and (PRA4.1) reduces to
`K_A=A/c_sigma>0`. In fact PRF's scalar potential coefficient then
lies in [lambda c_sigma,Lambda c_sigma]. The principal jump row is
positive in that special dimension, but the principal-order transport
commutator and the change from mu to rho remain present. No one-
dimensional regularity conclusion follows from this algebra alone.

## PRA6. Scope preserved

PRF correctly establishes a positive finite matrix acting on a velocity
potential measure. Its measure-level spatial-null-set implication is
valid. No phase regularity of mu follows merely from regularity of
rho, and no ordinary local kinetic adjoint estimate applies without
paying the fractional mass and critical transport term. The angular
test above makes one additional possible shortcut explicitly invalid.
