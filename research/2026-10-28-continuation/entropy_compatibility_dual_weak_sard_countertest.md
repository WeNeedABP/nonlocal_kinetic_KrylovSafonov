# The full dual Airy inclusion does not imply weak Sard

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: exact geometric countertest, independent audit requested.
It preserves convex rank-one W2,1 Airy geometry and superquadratic dual
regularity. It does NOT supply an actual stable law or positive finite
hinge-source identities.

## EWS1. Statement

There exists a strictly convex C1 Airy potential U, locally W2,p for
some p>1, with rank D2U<=1 almost everywhere, for which the full MDI
construction Phi=(U+y^2/2)^* and F=Phi_eta has the following properties
on a suitable dual open set:

* all of MDI's convexity, binary-Hessian and strict ordinary-pressure
  identities hold;
* F belongs locally to W^{1,2+q} for a fixed q>0;
* there is a Borel set Z of positive finite area on which grad F=0
  almost everywhere, but F_#(1_Z dh deta) is a nonzero measure with
  an L2 density on the physical y axis;
* points of Z lie on connected components of F-level sets with
  positive length.

Thus even the weak-Sard critical-pushforward property fails in this
full geometric class. This rules out deducing it solely from MDI's
convex compatibility and one-threshold superquadratic estimate.
Every-threshold actual-law estimates and the positive original hinge
source are not supplied by this example.

## EWS2. Primary input and a quantitative Monge--Ampere measure

Primary source checked directly: Z. Liu and J. Maly, A strictly convex
Sobolev function with null Hessian minors, Theorem 1, Section 8
Corollary 2, and Section 10 Theorem 3:
https://www2.karlin.mff.cuni.cz/kma-preprints/2015-pap/2015-499.pdf

In dimension two their theorem gives a strictly convex U in W2,p,
1<p<2, with rank D2U<=1 a.e., and with grad U Holder continuous of
any chosen exponent alpha<1. Its gradient is a homeomorphism onto
its image, and its Monge--Ampere measure is singular. Fix, for example,
alpha=3/4 and p=3/2. No stronger simultaneous Sobolev assertion is used.

Choose a closed ball K strictly inside the original domain, with
nonempty interior. Its Monge--Ampere measure is

    mu(A)=Lebesgue_area(grad U(A)),       A subset K.

It is nonzero: grad U is a continuous injective map, hence maps the
interior of K to an open nonempty set. Let mu_K denote this finite
restriction. The Holder bound gives, for every sufficiently small ball,

    mu_K(B(z,r)) <= C r^(2 alpha).                     (EWS2.1)

Indeed the gradient image of the ball has diameter at most C r^alpha.
Consequently I_s(mu_K)<infinity for every 0<s<2alpha, by the layer-cake
formula for the energy. In particular I_1(mu_K)<infinity.

The elementary Fourier projection argument now applies. The Riesz
energy identity and polar coordinates give

    integral_{S1} integral_R |mu_K_hat(t e)|^2 dt de
          = C I_1(mu_K) < infinity.

The Fourier transform of the projection onto e is mu_K_hat(t e).
Plancherel therefore shows that for almost every direction e the
projected measure has an L2 density. It is nonzero, since projection
preserves its positive total mass. This proves the needed projection
claim directly, without assuming that the singular measure has a density
in the plane.

## EWS3. One rotation pays both the projection and inverse-gap conditions

Use an orthonormal coordinate frame (t,y), with the y axis in a generic
projection direction. Write the rank-one Hessian, where it is nonzero,
as A=lambda n tensor n, with lambda=trace A integrable and n a unit vector.
For almost every rotation, A22>0 and A11>0 at almost every nonzero-Hessian
point: each fixed n has only finitely many exceptional rotations, and
Fubini applies to the finite Hessian trace measure.

Set rho=A22 and b=-A12/A22 where rho>0. Then

    A=[[rho b^2,-rho b],[-rho b,rho]]

almost everywhere, with zeros on the zero-Hessian set. Thus the full
local pressureless Airy algebra is preserved, including both moment
compatibility identities. Its weighted second moment rho b^2=A11 is
locally integrable.

For any fixed 0<q<1, angular integration gives

    integral_rotations integral rho |b|^(-q) dt dy
       <= C_q integral trace A dt dy < infinity.       (EWS3.1)

To see the bound pointwise, the integrand is
lambda |n_y|^(2+q)|n_t|^(-q); its angular integral is finite exactly at
the only relevant singularities n_t=0 because q<1. Work on a fixed
larger compact ball containing K before rotating. We may therefore
choose one rotation for which both (EWS3.1) is finite and the spatial
projection of mu_K has an L2 density. Choose q=1/2, for definiteness.
MDI3 then gives F in W^{1,5/2} locally. This is a geometric Fubini
choice, not a structural estimate from stable jump production.

## EWS4. Exact transport of the singular curvature into the critical set

Use MAR's convex Lipschitz extension agreeing with U near a larger
compact ball and its resolvent maps

    G(s)=(Id+partial U)^(-1)(s),       P(s)=s-G(s).

Over the original region U is C1, so G^{-1}(z) is the singleton
z+grad U(z). Moreover P is injective on the inverse image of K, because
grad U is injective there. MAR gives det DP=0 on its ordinary region R
and DP=Id on E={det DG=0}, up to null sets.

The ordinary Lipschitz area formula for P, restricted to this injective
piece, proves for every Borel A subset K that

    mu_K(A)=integral_{G^{-1}(A)} det DP(s) ds
           =Lebesgue_area(E intersect G^{-1}(A)).      (EWS4.1)

This uses only Lipschitz P and its exact gradient relation; it does not
assume a Lusin property for the rough forward gradient of U.
Put E_K=E intersect G^{-1}(K). Then G_#(1_{E_K}ds)=mu_K.

Now make MDI's partial change L(s1,eta)=(P1(s1,eta),eta). It is
Lipschitz and its Jacobian a=partial_1 P1 equals 1 on E. On almost
every vertical eta line P1 is nondecreasing; points where its derivative
is 1 cannot share a value with another such point. Thus L is one-to-one
on E_K up to a null set, and its area formula gives

    L_#(1_{E_K}ds)=1_Z dh deta,       Z=L(E_K)          (EWS4.2)

up to null sets. Noncritical points of this partial map lie in active
inverse charts; countably many such charts cover the relevant set.
The strict convexity and C1 regularity of U+y^2/2 also make its gradient
a homeomorphism onto an open set, so the compact physical localization
lies inside the legitimate dual domain. If needed, restrict to one
compact chart piece of positive area; its pushed measure remains
nonzero and is dominated by the same L2 projection density.

MDI gives grad F=0 almost everywhere on Z, and its conjugacy gives

    F(L(s))=the physical y coordinate of G(s).

Combining (EWS4.1)--(EWS4.2) therefore yields the exact identity

    F_#(1_Z dh deta)=pi_y#mu_K.                        (EWS4.3)

The right side is nonzero and has an L2 density. Removing the
area-null set where grad F is undefined changes neither side.

## EWS5. The positive-length-level refinement and the remaining scope

For any interior physical point (t0,y0), the map

    t -> (U_t(t,y0), y0+U_y(t,y0))

is continuous and injective on a short interval around t0. It is the
restriction of the homeomorphism grad(U+y^2/2). Its image is a
nondegenerate connected curve contained in {F=y0}; hence that connected
component has positive H1 length (at least its diameter). Choosing K
inside the physical interior ensures this property for the critical
piece Z. Thus (EWS4.3) also disproves the weaker critical pushforward
property restricted to positive-length level components, the convention
used in Alberti--Bianchini--Crippa, Section 4, equations (4.1)--(4.2):
https://cvgmt.sns.it/media/doc/paper/1475/abc-LipSard-final.pdf

This is stronger than a generic Sobolev counterexample: it retains the
actual convex Airy W2,1 condition, the rank-one Hessian, the MDI binary
inclusion, and a superquadratic tangential inverse moment at the chosen
threshold. It does not show that the canonical hinge current has finite
physical divergence, let alone the positive absolutely continuous source
required by HHE for an actual stable law. It also gives no every-threshold
uniform inverse-gap bound and no martingale path representation. Those
remain substantive possible sources of rigidity. The unrestricted
Holder problem and the actual-law graph exclusion remain unresolved.
