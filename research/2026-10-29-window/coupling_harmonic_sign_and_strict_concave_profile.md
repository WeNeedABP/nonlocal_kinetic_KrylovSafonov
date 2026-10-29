# Signs of the local harmonic profile and a strict positive concave-power profile

Date: 2026-10-29. Author: `/root/coupling`.

**Status:** proved local auxiliary calculation, independent review
requested. Input read in full: LHH in
`coupling_local_harmonic_origin_hitting.md`, Git blob
`8b6d92dc0c40aa7438c561655c2caec07efb39fd`, with its exact ASN input.
No nonlocal perturbation claim is made in this note.

## HSP1. Exact tail constants

Use LHH's notation: kappa=gamma-2 in (0,1), a=a_ang, common adjoint
tail C, and C_H=3/C. Its positive harmonic profile satisfies

    aH''-(z^2/3)H'+(kappa z/3)H=0,
    H(z)=C_H|z|^kappa+D_pm|z|^(kappa-3)
                                     +O(|z|^(kappa-4)),
    D_+= a_+ C_H kappa(1-kappa)>0,
    D_-=-a_- C_H kappa(1-kappa)<0.                  (HSP1.1)

The expansion may be differentiated twice, with the corresponding
remainder orders. In particular

    H'(z)~ C_H kappa z^(kappa-1)       at +infinity,
    H'(z)~-C_H kappa |z|^(kappa-1)     at -infinity.

These signs and constants, not merely unspecified comparability,
are used below.

## HSP2. Exactly two zeros of H''

Define E(z)=zH'(z)-kappa H(z). The harmonic equation gives

    H''=zE/(3a).                                   (HSP2.1)

By (HSP1.1),

    E(z)=-3D_pm|z|^(kappa-3)+O(|z|^(kappa-4)).

Thus E is positive on the far negative tail, negative on the far
positive tail, and E(0)=-kappa H(0)<0. At any root z!=0,

    E'(z)=zH''(z)+(1-kappa)H'(z)
         =kappa(1-kappa)H(z)/z.                    (HSP2.2)

Every negative root is therefore a strict crossing from positive
to negative. There is at least one by the endpoint signs. There
cannot be a second: after the first negative crossing, returning
to a positive value would require a root that is not a strict
negative crossing. Hence there is exactly one root z_*<0.

Every positive root would instead be a strict positive crossing.
Both endpoint signs on (0,infinity) are negative, so the same
argument excludes every positive root. Consequently

    H''<0 on (-infinity,z_*),
    H''>0 on (z_*,0),
    H''<0 on (0,infinity),
    H''(z_*)=H''(0)=0.                             (HSP2.3)

The zero at z_* is nondegenerate: differentiating (HSP2.1) there
gives H'''(z_*)=z_*E'(z_*)/(3a(z_*))>0. The ASN coefficient is
smooth at every negative z, so this derivative is ordinary. At
zero, the one-sided slopes of H'' are
-kappa H(0)/(3a(0+/-)), both strictly negative. A jump in a at
zero does not alter the displayed signs or the value H''(0)=0.

## HSP3. A unique negative critical point of H

On the positive half-line H' is strictly decreasing by (HSP2.3).
Its far positive tail is strictly positive, so H'>0 throughout
[0,infinity), including H'(0)>0.

On (-infinity,z_*), H' decreases from a negative tail and remains
strictly negative. On (z_*,0), H' is strictly increasing, starts
negative and ends positive. Hence it has exactly one zero

    z_m in (z_*,0),

and H''(z_m)>0. This is the unique critical point of H on the
whole line. In particular no compact perturbation near z=0 is
needed to handle a possible zero of H'(0): such a zero does not
occur for the exact ASN profile.

## HSP4. A compact perturbation makes a concave power strictly superharmonic

Fix 0<theta<1 and put q=theta kappa, F=H^theta. For

    B_q=aD_z^2-(z^2/3)D_z+(qz/3),

the exact chain rule gives

    B_q F=a theta(theta-1)H^(theta-2)(H')^2<=0.      (HSP4.1)

Its only zero is z_m. Choose a smooth compactly supported psi in
(z_*,0) equal to -(z-z_m)^2 on a small neighborhood of z_m. Define

    K=F(1+delta psi),                              (HSP4.2)

with delta>0 sufficiently small. Positivity follows by requiring
delta||psi||_infinity<1/2. The product rule reads

    B_q K=(1+delta psi)B_q F
       +delta[2aF'psi'+aFpsi''-(z^2/3)Fpsi'].       (HSP4.3)

At z_m the bracket equals -2a(z_m)F(z_m)<0, because F'(z_m)=0
and psi'(z_m)=0. It remains strictly negative on a small compact
neighborhood. On the rest of the compact support, |H'| is bounded
below after excluding that neighborhood, so (HSP4.1) has a strict
negative margin. Choosing delta still smaller preserves that
margin there. Outside the support the profile is unchanged.

The tail of (HSP4.1) is

    B_q F=-a_pm theta(1-theta)C_H^theta kappa^2
                           |z|^(q-2)+O(|z|^(q-3)). (HSP4.4)

Both leading constants are strictly negative. Compactness on the
remaining pieces, including the finite positive one-sided coefficient
limits at zero, therefore gives one c>0 such that

    B_q K<=-c(1+|z|)^(q-2)                         (HSP4.5)

everywhere the ordinary angular equation is read, with the same
one-sided interpretation at zero. This is a strict quantitative
local profile inequality.

The perturbation vanishes near zero, and H''(0)=0. Thus

    K''(0)=theta(theta-1)H(0)^(theta-2)(H'(0))^2<0. (HSP4.6)

This strict sign is uniform on a sufficiently small neighborhood,
which is useful when a later coefficient approximation is only
bounded and positive near z=0.

## HSP5. Tail bookkeeping for a possible nonlocal comparison

Since psi has compact support,

    K=C_H^theta|z|^q
          +theta C_H^(theta-1)D_pm |z|^(q-3)
          +O(|z|^(q-4)),                           (HSP5.1)

again with two differentiated estimates. In particular the tail
transport contribution is positive on BOTH ends:

    (z/3)(qK-zK')
       =a_pm theta C_H^theta kappa(1-kappa)
                              |z|^(q-2)+O(|z|^(q-3)). (HSP5.2)

The negative local diffusion term has leading coefficient
a_pm C_H^theta q(q-1). Their sum is precisely (HSP4.4).
For kinetic power p=1+sigma, changing 1/3 to 1/p multiplies
the displayed transport by 3/p. This identity does not itself
bound a fractional collision operator: that nonlocal comparison,
its tail constant and its coefficient convergence must be checked
separately.
