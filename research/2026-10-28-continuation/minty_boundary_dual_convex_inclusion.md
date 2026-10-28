# A dual convex coordinate with a binary spatial second derivative

Date: 2026-10-28. Author: /root/minty_boundary.
Status: exact auxiliary inclusion; independent audit requested.
It does not prove boundary lifting or exclude a whole graph.

## MDI1. Definition and relation to the Minty inverse

Let U be the convex W^{2,1} rank-one Airy potential in the moving
coordinates (t,y). Extend it convexly and globally Lipschitz as in MAR,
retaining its original values near the chosen compact base region.
Let Psi be its Moreau envelope, so grad Psi=P and 0<=D2Psi<=Id.
Write s=(s1,eta) and Htilde=Psi_s1. On an active inverse strip define

    V(h,eta)=sup_{s1} [h s1-Psi(s1,eta)],
    Phi(h,eta)=V(h,eta)-h^2/2+eta^2/2.

The active strip means that h lies strictly between Htilde(alpha,eta)
and Htilde(beta,eta) for fixed finite alpha<beta. Hence the supremum
is attained in that interval. Local assertions below concern compact
subdomains whose corresponding base points remain in the original
region where U is W^{2,1} and rank one.

An exact conjugacy identity is

    Phi = (U(t,y)+y^2/2)^*(h,eta).                       (MDI1.1)

Indeed substitute Psi(s)=inf_z[U(z)+|s-z|^2/2] into the first supremum.
The supremum over s1 of h s1-(s1-t)^2/2 is h t+h^2/2; completing the
y-square gives (MDI1.1). In particular Phi is convex. At ordinary
points its gradient is the physical point:

    grad Phi=(t,y),       h=U_t(t,y), eta=y+U_y(t,y).

This is the inverse gradient coordinate for U+y^2/2.

## MDI2. The exact binary Hessian structure

In Minty coordinates write

    D2Psi = [[a,b],[b,d]],       T=V_h.

The inverse lemma IHL1 gives

    D_eta T=u dh deta,          u=-b/a at the inverse point,

with no singular eta derivative; set the ratio to zero on its null
exceptional image. The possible singular part of D_h T is positive.
The partial conjugate is concave in eta, since the partial infimum of
the convex function Psi-h s1 is convex. Also each function
h s1-Psi(s1,eta) has eta second derivative at least -1. Its supremum
has the same semiconvex bound. Therefore

    -1<=V_eta eta<=0

as distributional inequalities, so this derivative is an ordinary
bounded density. At ordinary inverse points its density equals

    V_eta eta = -d+b^2/a = -det(D2Psi)/a.

By MAR2, D2Psi has rank at most one on the ordinary Minty region R,
and equals Id on the collapsed region E. The change of coordinates
(s1,eta)->(Htilde(s1,eta),eta) has Jacobian a. Its critical image has
zero area by the Lipschitz area formula. Thus, up to null sets, the
dual domain splits into the images R' and E', and

    V_eta eta=-1_{E'},
    Phi_eta eta=1_{R'},             Phi_h eta=u,
    u=0 on E'.                                            (MDI2.1)

On E' one has T_h=1, hence Phi_hh=0 almost everywhere. The singular
part of the Hessian of Phi can occur only in its hh entry, where it
is a nonnegative measure. On R' its ordinary Hessian has the form

    D2Phi = [[r,u],[u,1]],          r>=u^2,              (MDI2.2)

and on E' its ordinary Hessian is the zero matrix. These conclusions
follow either from convexity or from the inverse matrix computation.
At ordinary physical points with A=D2U and A11>0,

    u=-A12/A11,       r=(1+A22)/A11,

because det(A+diag(0,1))=A11 when rank A<=1. In particular the
ordinary pressure is STRICTLY positive on R':

    r-u^2=1/A11>0.

The weaker inequality in (MDI2.2) is therefore only a necessary
condition; models with zero ordinary pressure on a positive-area
R' portion are not obtained from finite ordinary Airy Hessians.
All exceptional-area assertions here concern Lebesgue densities;
they do not silently assign values to singular boundary measures.

## MDI3. Full Sobolev regularity of the physical spatial coordinate

Put F=Phi_eta, the physical y coordinate in these dual variables.
Then

    F_eta=1_{R'},            F_h=u.                     (MDI3.1)

The generic square bound is paid directly in Minty coordinates:

    integral |u|^2 dh deta
       = integral_{a>0} b^2/a ds <= integral d ds.

Thus F belongs locally to W^{1,2}. Under the actual IHL inverse-gap
bound it belongs locally to W^{1,2+q}, for every allowed 0<q<beta.
To verify the stronger statement without an area formula for the rough
physical gradient map, change first through the Lipschitz Minty maps.
On their ordinary injective pieces, a=A11/(1+tr A) and
 ds=(1+tr A) dt dy. Consequently, for p=2+q,

    integral_{R'} |u|^p dh deta
       = integral A11 |A12/A11|^p dt dy
       = integral rho |b_physical-c|^{-q} dt dy.        (MDI3.2)

The collapsed part contributes zero. Compact localization is understood
on both sides. IHL supplies finiteness of the final integral under its
whole-graph and actual-law hypotheses. Hence F is locally Holder
continuous with the ordinary two-dimensional Sobolev exponent
1-2/(2+q). This is a statement about F, not about Phi_h.

## MDI4. Scope and a simple compatibility check

The binary derivative F_eta in {0,1}, the identity F_h=0 on E', and
even Lipschitz regularity of F alone do not yield rigidity: moving
singular inverse maps supply generic countermodels. The additional
convexity of Phi, its zero full ordinary Hessian on E', and its possible
singular hh curvature must be retained.

For example, the tentative model F=(eta-g(h))_+ gives E'={eta<g(h)}.
If one also imposes Phi_hh=0 there and Phi_eta=F, then locally
Phi=(eta-g(h))_+^2/2 up to an affine function of h. On R', positivity
of its Hessian requires

    -g''(h)(eta-g(h))>=0,

so a smooth g must be concave. An arbitrary oscillatory interface
therefore does not respect the full convex inclusion. This is only
a check of a simple model, not a classification of the general case.

One-threshold superquadratic integrability is itself generic for almost
every threshold c by the Fubini observation in ERI. Therefore MDI does
not, by itself, exclude Liu--Maly-type convex geometry or resolve the
positive hinge source. The outstanding task is to use the actual source
and this full compatibility to control the canonical Minty boundary.
