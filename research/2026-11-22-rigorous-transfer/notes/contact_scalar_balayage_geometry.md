# Canonical one-dimensional velocity resets are Brownian balayage

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SBG35-contact**.
Status: **written auxiliary geometry; independent review invited**.
This identifies extra structure in the genuine reset kernels. It is not
a spatial overlap or source-transfer theorem.

## 1. Fixed scalar obstacle and canonical reset

Fix one calendar time and one physical position, dimension d=1, q>0,
and a continuous bounded field 0<G(v)<=1, smooth on the finite region
used below. Put

    p(v)=q v^2/2,
    Gamma=conv(p-G),    U=p-Gamma,    W=U-G>=0,
    A={v:W(v)=0}.

The same statement applies to the finite-receiving-box variant of VCR,
provided that box contains all possible contacts and intervening intervals.
Do not infer attainment from arbitrary far-exterior Borel values without
that localization premise.

The contact set A is closed. On each connected component (a,b) of its
complement, the scalar convex envelope Gamma is affine. Both endpoints
are finite genuine contacts, by coercivity, boundedness and the usual
one-dimensional convex-envelope formula. In particular

    U(v)= [(b-v)G(a)+(v-a)G(b)]/(b-a)
                                      -(q/2)(v-a)(b-v),
                       a<v<b.                    (S1)

Choose the identity reset at a contact. In a noncontact interval choose

    kappa_v={(b-v)/(b-a)} delta_a
                   +{(v-a)/(b-a)} delta_b.        (S2)

This is an attained active representation with mean v. It is Borel in
the source parameters when G and q have the fixed-stage continuity of
VCR/BCR: the open strict-gap set and its two boundary endpoints are
measurable, with the identity on its closed complement.

The interval length is at most sqrt(8/q). Indeed S1 at its midpoint,
U>=G>=0, and G(a),G(b)<=1 imply
0<=1-q(b-a)^2/8. This also supplies a finite Brownian exit interval.

## 2. Minimality among all contact-supported martingale resets

Let v lie in a noncontact interval (a,b), and let mu be ANY probability
supported on A with mean v and the required convex moment. For a convex
function phi, its affine chord through (a,phi(a)) and (b,phi(b)) lies
below phi outside (a,b). Since A has no points inside that interval,

    int phi(u) mu(du)
       >=[(b-v)phi(a)+(v-a)phi(b)]/(b-a).           (S3)

Thus S2 is the least spread contact-supported law in convex order. It
minimizes the quadratic reset variance, and in fact every convex cost,
among such mean-preserving kernels. For the active kernels of the envelope,
the exact native feature gain is

    int G(u) kappa_v(du)-G(v)
       =W(v)+(q/2)(v-a)(b-v).                      (S4)

Choosing this canonical kernel is therefore legitimate in VCR and BCR;
their ledgers do not require a more spread contact representation.

## 3. Exact Brownian realization and positive occupation potential

Let B_s be standard one-dimensional Brownian motion, with generator
(1/2)partial_vv, started at v in (a,b), and stop at its first exit theta
from that interval. Bounded stopped-martingale identities give

    P(B_theta=a)=(b-v)/(b-a),
    P(B_theta=b)=(v-a)/(b-a),
    E theta=(v-a)(b-v)=E|B_theta-v|^2.              (S5)

The exit law is exactly the canonical contact reset S2. Its Green density
is

    H_(a,b)(v,u)
       =2 [(min(v,u)-a)(b-max(v,u))]/(b-a),
                         a<u<b,                   (S6)

and zero outside. It is nonnegative and integrates to E theta. For every
smooth test phi on the interval,

    E phi(B_theta)-phi(v)
       =(1/2) int H_(a,b)(v,u) phi''(u) du.        (S7)

In particular S4 equals this signed curvature pairing with phi=G.
No absolute curvature estimate inside the Brownian excursion is inferred
from that signed identity.

As a distribution in u,

    kappa_v-delta_v=(1/2)partial_uu H_(a,b)(v,u).   (S8)

This is exactly the positive segment-stress identity for the scalar
barycentric reset, now with an explicit potential. Its stress density is
H/2. The two descriptions agree directly: on u>=v the stress is
(v-a)(b-u)/(b-a), and on u<=v it is (b-v)(u-a)/(b-a).

## 4. Consequence for the actual finite hybrid

Realize each canonical reset by a fresh conditional Brownian exit
experiment of the form above, freezing its physical time and position
during that auxiliary experiment. The actual hybrid still uses only the
exit endpoint; the Brownian excursion is a representation of its kernel,
not an original segment and not elapsed physical time.

For VCR35 or BCR35, the sum of its conditional expected Brownian clocks
is exactly the total expected squared velocity-reset displacement. Hence
the corresponding normalized ledger gives

    E sum_j theta_j<=2 E_resource,                 (S9)

with E_resource=E_alpha+err_Delta for VCR or E_B for BCR. The same estimate
holds after the declared source/time/feature stops, with an exit reset
included. Every Brownian path stays between that reset's two contact
endpoints, so if the entire interval lies in the legal velocity source
box it is also geometrically inside that box.

The representation supplies a positive off-contact VELOCITY potential
of small total mass, supported on the actual noncontact gaps. It does
not supply small native field values or original source payment on that
potential. In particular S7 controls a signed second derivative, while
the original kinetic material derivative would be evaluated at frozen
physical time and position. Treating these auxiliary Brownian clocks as
ordinary original kinetic occupation would change the law and clock.

## 5. A concrete remaining test

The generic FLR/FLV lattice countertests do not require this canonical
contact potential or the same native field across time. The relevant
next estimate is therefore not a generic small-variance stability claim.
One can test whether the positive gap potential S6, the full actual-law
curvature/material budgets of BCR, and the maximal native tag can jointly
pay its off-contact kinetic action. Any such estimate must retain the
time and position dependence of the moving intervals (a,b); differentiating
their endpoints without a proved regularity or current identity is not
permitted by S1--9.
