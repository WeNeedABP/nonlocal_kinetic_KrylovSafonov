# A finite-difference replacement of the local power-perspective estimate

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete algebraic and smoothing identities, author checked;
independent review pending. These are auxiliary results, not a closure of
the unrestricted target.

The local source is Hao--Zhang, [arXiv:2609.15534v1, Section 2.1](https://arxiv.org/html/2609.15534v1),
Lemmas 2.3--2.5 and Theorem 2.7. Its argument uses a power close to one,
Gaussian posterior coefficient information, and a smoothing-scale
telescope. The calculation here replaces its differential power estimate
and de Bruijn identity by exact jump identities. It isolates the remaining
diagonal jump-label budget instead of assuming that the local matrix
argument already covers it.

## NPP1. The convex perspective and its exact Hessian

Fix 1<gamma<=3/2 and define, for p>0,

    F_gamma(p,q)=q^2 p^(gamma-2).

For two points U=(u,au), V=(v,bv), u,v>0, write

    D_gamma(U,V)=[grad F_gamma(V)-grad F_gamma(U)] dot (V-U).

This is the symmetric Bregman divergence. Along the affine segment
(p_theta,q_theta)=(1-theta)U+theta V, let a_theta=q_theta/p_theta.
Direct differentiation, using a_theta''=-2p_theta'a_theta'/p_theta,
gives

    d_theta^2 F_gamma(p_theta,q_theta)
      = [2(2-gamma)/gamma] p_theta^gamma (a_theta')^2
        +gamma(gamma-1)p_theta^gamma
                    [a_theta p_theta'/p_theta+2a_theta'/gamma]^2,
    a_theta'=uv(b-a)/p_theta^2.                         (NPP1.1)

Consequently F_gamma is convex. Integrating NPP1.1 over theta gives
D_gamma. If max(u,v)/min(u,v)<=R, R>=1, then

    D_gamma(U,V)>=(1/3) R^(-4)
                         (u^gamma+v^gamma)(a-b)^2.    (NPP1.2)

Indeed 2(2-gamma)/gamma>=2/3; if P=max(u,v), then
u^2v^2>=P^4/R^4 and p_theta^(gamma-4)>=P^(gamma-4).
This proof uses no bound on a or b. At gamma=1 the continuous limiting
formula is exactly

    D_1((u,au),(v,bv))=(u+v)(a-b)^2.                   (NPP1.3)

## NPP2. The nonlocal power inequality retains gamma-1

Let a,b>=m>0. No upper bound on a,b is needed. For every u,v>0,

    -(v^(gamma-1)-u^(gamma-1))(bv-au)
      <= -(m/2)(v-u)(v^(gamma-1)-u^(gamma-1))
          +(gamma-1)/m D_gamma((u,au),(v,bv)).        (NPP2.1)

Here is a pointwise Hessian proof, which improves the bounded-contrast
argument obtained first. Put r=gamma-1 in (0,1/2]. At a point
(p,q)=(p,cp), c>=m, and in a direction (x,y),

    D^2F_gamma[(x,y),(x,y)]/p^(gamma-2)
      =(1-r)(2-r)c^2 x^2-4(1-r)c xy+2y^2.           (NPP2.2)

Adding mxy-(m^2/2)x^2 to this quadratic form leaves a positive
definite form. Its x^2 coefficient is at least m^2/4, its y^2
coefficient is 2, and the discriminant gap 4AC-B^2 is

    8r(1-r)c^2+8m(1-r)c-5m^2
       >=m^2(3-8r^2)>=m^2>0.                       (NPP2.3)

The affine segment between U=(u,au) and V=(v,bv) stays in the
cone q>=mp. Set x=v-u and y=bv-au. The quadratic inequality,
multiplied by r p_theta^(gamma-2)/m and integrated over theta,
gives NPP2.1 because

    v^(gamma-1)-u^(gamma-1)
                    =r(v-u) integral_0^1 p_theta^(gamma-2)dtheta,
    D_gamma(U,V)=integral_0^1
                    D^2F_gamma(U_theta)[V-U,V-U]dtheta.

Zero-density endpoints can be handled by limits whenever the
corresponding perspective divergence is finite; the smooth applications
below have strictly positive p. This proves that jump pair algebra
itself does retain the small gamma-1 factor with only the lower label
bound. It does not supply a finite sum over infinitely many labels.

## NPP3. Exact stable kinetic smoothing identity

We first record a shift comparison that will keep the original source
labels fixed under auxiliary smoothing. If a,b>=lambda>0 and
0<=epsilon<=lambda/2, then

    D_gamma((u,(a-epsilon)u),(v,(b-epsilon)v))
                       <=2D_gamma((u,au),(v,bv)).    (NPP3.0)

To verify it, use NPP1.1 along the affine segment and write
S=a_theta p_theta'/p_theta+2a_theta'/gamma. The shifted square is

    S_shift=(1-c)S+c(2a_theta'/gamma),
    c=epsilon/a_theta in [0,1/2].

Convexity of the square gives S_shift^2<=S^2+2(a_theta')^2/gamma^2.
Consequently the coefficient of p_theta^gamma(a_theta')^2 in the
shifted Hessian is at most 2/gamma, at most twice its original
coefficient 2(2-gamma)/gamma because gamma<=3/2. The other square
coefficient has not increased. Integrating proves NPP3.0.

Use sheared coordinates z=(y,v)=(x-sv,v), and write
L_s w=(-sw,w). Let nu(dw)=c_(d,sigma)|w|^(-d-sigma)dw,
0<sigma<2. Suppose first that a smooth actual forward law mu_s has
the sheared increment-even generator with labels a_(s,w)(z) in
[lambda,Lambda]. Smooth approximations or symmetric finite-rate
truncations may be used while checking the identities below.

For s<t and epsilon>0, let P_(s,t)^epsilon be the probability
convolution with characteristic function

    exp[-epsilon integral_s^t |L_r^T xi|^sigma dr].

Set

    p=mu_s*P_(s,t)^epsilon,
    q_w=(a_(s,w)mu_s)*P_(s,t)^epsilon,
    a_bar_w=q_w/p,
    A_w=a_bar_w-epsilon.

The normalization of nu is chosen so its stable exponent is |eta|^sigma.
Differentiating the lower endpoint of the reference convolution gives
the EXACT structure-preserving equation

    partial_s p=(1/2) integral delta_(L_s w)^2(A_w p)nu(dw).
                                                               (NPP3.1)

Here the derivative acts on the actual forward law and on the reference
kernel; it does not differentiate the measurable coefficient labels in
s. If epsilon<=lambda/2, then lambda/2<=A_w<=Lambda. Spatial translation
in the jump form gives

    d_s integral p^gamma
      =-(gamma/2) integral nu(dw) integral
           [p(z+L_sw)^(gamma-1)-p(z)^(gamma-1)]
           [A_w(z+L_sw)p(z+L_sw)-A_w(z)p(z)]dz.       (NPP3.2)

Applying NPP2 with m=lambda/2 and then NPP3.0 yields

    d_s integral p^gamma
      <=-gamma lambda/8 integral nu(dw) integral
             delta_(L_sw)p delta_(L_sw)(p^(gamma-1))dz
          +C(gamma-1) D_diag(s,t,epsilon),           (NPP3.3)

where

    D_diag=integral nu(dw) integral
      D_gamma((p(z),q_w(z)),
              (p(z+L_sw),q_w(z+L_sw)))dz.

All normalizations, including the factor 1/2 in the symmetric integration
by parts, are retained. These formulas hold whenever the displayed
derivatives and integrals are justified; their use under an infinite-rate
limit requires the stated quantities to converge or an appropriate lower
semicontinuity argument. No such limiting input is asserted for arbitrary
rough forward laws merely from the formula.

## NPP4. Exact jump de Bruijn identity for each frozen label

Let B be any symmetric conservative convolution generator with Levy
measure M(dell), and let p_theta,q_theta solve the SAME equation
partial_theta p=Bp, partial_theta q=Bq. Then

    -d_theta integral F_gamma(p_theta,q_theta)
       =(1/2) integral M(dell) integral
          D_gamma((p_theta(z),q_theta(z)),
                  (p_theta(z+ell),q_theta(z+ell)))dz. (NPP4.1)

This follows by differentiating the integral and symmetrizing
integral grad F(U) dot B U. It is not an asserted quadratic chain rule
for the jump operator. The complete symmetric Bregman divergence is
the exact jump remainder.

For the kinetic smoother in NPP3, auxiliary variation in epsilon has
generator B_(s,t)=integral_s^t L_(L_r)dr. Thus for each coefficient
label w frozen at physical time s, its perspective dissipation integrates
ALL reference jump directions L_r u, with r in [s,t] and u in R^d.
The physical error D_diag instead uses that SAME label w only across
the endpoint-direction edge L_s w.

The error in NPP3.3 uses q_w with the ORIGINAL source label a_(s,w).
That label is frozen while epsilon varies, so NPP4.1 applies without
an extra derivative. If one instead differentiated the perspective
of A_w p=q_w-epsilon p directly, the subtraction would contribute
another term. NPP3.0 is the justified step that avoids that term.

## NPP5. The exact unpaid interface and the signed cancellation it loses

NPP2--4 execute two local ingredients without replacing the stable
operator by a covariance matrix. They do NOT prove the remaining
scale budget for D_diag. There are two distinct issues:

1. The unweighted Fourier comparison
   |L_s^T xi|^sigma<=C/(t-s) integral_s^t |L_r^T xi|^sigma dr
   is a quadratic, unweighted multiplier statement. It is not by itself
   a comparison of the density-weighted nonlinear Bregman forms in
   NPP3.3 and NPP4.1. In particular, a path decomposition introduces
   intermediate-density weights. At gamma=1, endpoints with densities
   1,delta,delta and labels a,a,b have endpoint cost
   (1+delta)(a-b)^2, whereas the two-edge label cost is
   2delta(a-b)^2. Thus an unrestricted weighted path triangle inequality
   is false. This three-point test is NOT claimed to occur in the
   actual kinetic-smoothed class; exploiting that class could still
   establish a valid comparison.
2. Even a valid comparison for each frozen label would leave an
   infinite diagonal label family. Integrating their bounded
   perspectives against nu(dw) gives an infinite bound. Normalizing a
   scale-dependent label measure introduces its derivative, exactly
   the charge in `local_source_radial_interface_20261025b.md`.

There is an especially relevant warning from the actual-law construction
in `actual_law_radial_information_obstruction_20261025c.md`: its positive
diagonal squared-label budget grows with the number of shells although
the laws have uniformly bounded densities and the kernels are exactly
transpose-balanced. On an exactly constant prior the signed expression
in NPP3.2 is ZERO because delta(p^(gamma-1))=0, while its Bregman
majorant can remain positive. Thus the new power inequality alone does
not remove that cancellation loss. A full-class continuation must keep
enough of the signed density-label interaction, use a source-specific
solution label, or prove another finite budget; simply choosing gamma
closer to one does not pay an arbitrarily large number of radial labels.

The precise next mathematical question is whether a signed, projected
version of NPP3.2 has a physical-time estimate that bypasses D_diag.
The unmodified local finite-matrix argument and the Riesz transformation
in `fractional_potential_transport_commutator_20261025c.md` do not supply it.
