# Positive finite-rank mark projection with a second-order observation error

Date: 2026-11-17 UTC. Author: /root.
Identifier: **JOP28**, version 1.
Status: written auxiliary approximation theorem; independent audit requested.
The exact target and the common integrated-current obligation remain unresolved.

OGQ28 uses cell averages and a first-order comparison of Gaussian mark
kernels. This note uses a positive self-adjoint finite-rank averaging
operator INSIDE each fixed dyadic shell. Its second-order approximation
acts on the smooth observation kernel, not on the arbitrary measurable
row. The approximated row stays in the ORIGINAL interval [lambda,Lambda].
The actual process is unchanged and the observed signed residual remains.

## 1. Exact statement

Let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2, and let the actual predictable
latent row satisfy lambda<=q(zeta,w)=q(zeta,-w)<=Lambda. Let mu be a
finite positive latent measure with physical coordinate Z in R^n.
For a positive Gaussian covariance C and linear L:R^d->R^n put

    J_w f(y)=[f(y+Lw)+f(y-Lw)-2f(y)]/2,
    kappa=||C^(-1/2)L||,
    A^q mu=int mu(dzeta) int q(zeta,w) J_w p_C(y-Z)nu(dw).

Fix a declared family kappa in [kappa_0,kappa_1], an integer N>=2,
and 0<tau<=1/8. There is one fixed finite family of mark features,
chosen before the latent prior and the member of that observation family,
and a row q_N formed by a positive averaging of q, such that

    lambda<=q_N(zeta,w)=q_N(zeta,-w)<=Lambda,                (JOP1)

    ||A^q mu-A^(q_N) mu||_1
       <=C Lambda mass(mu) kappa^sigma [tau+N^(-sigma)],   (JOP2)

    rank(q_N)<=1+C J N^d,
    R_H(q_N)<=C Lambda sqrt((J+1)N^d),                    (JOP3)

where

    J<=C_[d,sigma][1+log(kappa_1/kappa_0)+log(1/tau)].     (JOP4)

Here rank and R_H refer to an explicit real finite Hilbert factorization
q_N=<b(zeta),c(w)>. The factors may depend measurably on physical time
through the original row; the mark features are fixed over the declared
observation family. Fourier/harmonic features can have either sign: this
is a finite HILBERT factorization, not automatically a decomposition into
positive scalar Markov channels with positive coefficient potentials. No approximation of q in a pointwise or total-variation
norm is claimed. All receiver tails are retained in JOP2.

At comparable feature count this improves OGQ's epsilon rate to a
second-order averaged mark error, giving N^(-sigma) instead of N^(-1)
when 1<sigma<2, and removes the borderline log at sigma=1. For sigma<1
the power agrees with OGQ's tail-limited rate.

## 2. A positive finite Fourier kernel, with its moment proved

For an integer N>=2 define the nonnegative trigonometric polynomial

    F_N(theta)=[sin((N+1)theta/2)/sin(theta/2)]^2,

with the continuous value (N+1)^2 at zero. It has degree N because

    F_N(theta)=(N+1)+2 sum_(j=1)^N (N+1-j)cos(j theta).

Fix an integer m>d+3. On the circle use the probability convolution
kernel K_N proportional to F_N^m. It is even, nonnegative, has Fourier
degree mN, preserves constants and Lebesgue measure, and is self-adjoint.
Its circle-distance second moment satisfies

    int_(−pi)^pi theta^2 K_N(theta)dtheta<=C_m N^(-2).  (JOP5)

Indeed F_N<=C min(N^2,theta^(-2)) and F_N>=cN^2 on |theta|<=c/N.
Thus its normalizing integral is between positive multiples of N^(2m-1).
The normalized kernel is bounded by
C N(1+N|theta|)^(-2m); integrating theta^2 proves JOP5.
These estimates include the zeros and oscillations of the numerator;
only an upper bound and the small central lower interval are used.

For d>=2 define a zonal probability kernel on the sphere S^(d-1) by
the SAME nonnegative polynomial F_N(angle(theta,phi))^m, normalized
with respect to normalized surface measure in phi. Rotational invariance
makes the normalizer independent of theta. This operator is positive,
constant-preserving, self-adjoint and an L2 contraction. Its angular
second moment is at most C_(d,m)N^(-2). To see this, the angular volume
element is a constant times sin(t)^(d-2)dt. The central interval gives
a normalizer comparable to N^(2m-(d-1)); the upper bound
C N^(d-1)(1+Nt)^(-2m), integrated against that volume element and t^2,
gives the claim. The chosen m is more than sufficient.

The spherical range is finite dimensional: cos(j angle)=T_j(theta.phi)
is a polynomial of degree j in theta.phi. Thus the kernel has degree
at most mN in that inner product, and its range lies in the spherical
polynomials of degree at most mN. That space has dimension at most
C_d N^(d-1). This elementary dimension bound follows either by counting
homogeneous harmonic degrees, or by restricting ambient polynomials and
using |theta|^2=1 to reduce the radial powers.

The sphere operator preserves antipodal evenness. In d=1 the angular
space consists of two points; on even rows no angular approximation is
needed. All later angular estimates are then omitted.

## 3. One reversible finite-rank operator on a radial shell

Choose

    r=tau^(1/(2-sigma))/kappa_1,
    R=tau^(-1/sigma)/kappa_0.                            (JOP6)

Divide r<=|w|<=R into shells a_j<=|w|<=b_j, with b_j/a_j<=2,
using dyadic shells and one possible shortened final shell. There are
J bounded by JOP4. Null boundaries can be assigned arbitrarily once.

On one shell put

    m_j=int_(a_j)^(b_j) u^(-1-sigma)du,
    theta_j(u)=pi m_j^(-1)int_(a_j)^u t^(-1-sigma)dt.

The normalized radial measure is exactly dtheta/pi on [0,pi]. Extend
functions evenly across 0 and pi to a 2pi-periodic function. Apply the
circle convolution K_N from Section 2, then restrict back to [0,pi].
This is a positive constant-preserving self-adjoint operator for the
original normalized radial measure, with range the cosines of orders
0,...,mN in theta_j(u). It does not identify the two physical shell
endpoints; the even reflection implements the interval operation.

Take its product with the spherical operator. Call the resulting shell
operator S_(j,N). It is positive, constant-preserving, self-adjoint for
the normalized stable measure on that shell, an L1 and L2 contraction,
and finite rank D_N<=C_(d,m)N^d. It preserves increment evenness.
Define

    q_N(zeta,w)=S_(j,N)[q(zeta,.)](w) on shell j,
               lambda outside r<=|w|<=R.                (JOP7)

Every assertion in JOP1 follows directly from positivity and preservation
of constants. In particular a truncated Fourier SERIES of q has not been
used: its positive averaging kernel is essential to this ellipticity claim.

## 4. Second-order error on the observation, including shell endpoints

For a centered Gaussian, directional differentiation and whitening give

    ||J_w p_C||_1<=C min(kappa^2|w|^2,1),
    ||D_w J_w p_C||_[op,L1]<=C kappa min(kappa|w|,1),
    ||D_w^2 J_w p_C||_[op,L1]<=C kappa^2.                (JOP8)

The first derivative vanishes at w=0, explaining the extra small-mark
factor in the middle line. The estimates are uniform in anisotropy.

Write u=u_j(theta) for the inverse radial coordinate. Since b_j/a_j<=2,

    |u_j'|+|u_j''|<=C_sigma a_j.                         (JOP9)

Indeed u'=m_j u^(1+sigma)/pi and
u''=(1+sigma)(m_j/pi)^2 u^(1+2sigma), while
m_j<=C_sigma a_j^(-sigma). These estimates remain valid for a shortened
shell and do not divide by its possibly small logarithmic length.

For fixed angular direction omega, consider the L1(dy)-valued function
f(theta)=J_(u_j(theta)omega)p_C(y-Z). JOP8--9 imply

    sup ||f'||_1+sup ||f''||_1<=C (kappa a_j)^2.          (JOP10)

In the even periodic extension, f' can jump at the reflected endpoints.
Those two jumps have L1 norms bounded by the same quantity. Consequently
the total variation of its distributional second derivative on the circle,
as a measure with values in L1(dy), is at most C(kappa a_j)^2.

For completeness the required translation estimate follows by integrating
that second-derivative measure twice:

    int ||f(theta+h)+f(theta-h)-2f(theta)||_1 dtheta
           <=h^2 TV(f'').                              (JOP11)

Equivalently convolve the measure with the triangular kernel of mass h^2.
Evenness of K_N, JOP5 and JOP11 therefore give

    ||f-S_rad f||_[L1(theta;L1(y))]
           <=C N^(-2)(kappa a_j)^2.                    (JOP12)

This is an INTEGRATED interval estimate. It does not claim a pointwise
second-order rate at a reflecting endpoint with nonzero normal derivative.

For the angular operator, Taylor expand along each unit-speed great circle.
The first angular derivative term averages to zero over the tangent sphere,
because the zonal kernel treats every tangent direction symmetrically.
Its second covariant derivative is bounded in L1(dy) by

    C[kappa^2 u^2+kappa u min(kappa u,1)]
       <=C(kappa a_j)^2.

Here the second derivative of the embedded great circle supplies the first
mark derivative term. Its apparent curvature term is included in the bound.
The angular second-moment estimate thus gives the same N^(-2) bound.
This argument also holds on the circle S^1, with its two tangent directions.

The product operators commute and are L1 contractions. Their two errors add.
A separate constant bound follows from ||J_w p_C||_1<=C and contraction.
Combining the two estimates proves

    int_shell ||J_w p_C-S_(j,N)[J_.p_C](w)||_1 nu(dw)
       <=C nu(shell j) min((kappa a_j/N)^2,1).          (JOP13)

The original latent center Z is only a translation and does not enter C.

## 5. Full stable observed-generator error

Self-adjointness of S_(j,N) gives an EXACT cancellation for every latent
sender separately:

    int_shell [q-q_N] J_w p_C nu(dw)
       =int_shell q(w)[J_w p_C-S_(j,N)(J_.p_C)(w)]nu(dw).
                                                               (JOP14)

It is the test kernel that is approximated. Arbitrary roughness of q in
either the sender or the mark does not enter JOP13.

Use |q|<=Lambda, integrate the absolute L1 error, then sum JOP13. Since
nu(shell j)<=C a_j^(-sigma), geometric summation on the dyadic radii gives

    sum_j a_j^(-sigma) min((kappa a_j/N)^2,1)
                 <=C_(d,sigma) kappa^sigma N^(-sigma).  (JOP15)

Split at a_j=N/kappa: the small-radius sum has positive exponent 2-sigma,
and the large-radius sum has negative exponent -sigma. Adding a shortened
last shell does not change the estimate. This proves the middle-mark error.

For the complementary small ball and large tail, JOP8 gives respectively
C Lambda mass(mu) kappa^2 r^(2-sigma) and
C Lambda mass(mu) R^(-sigma). Both are at most
C Lambda mass(mu) tau kappa^sigma by JOP6 and the declared kappa interval.
This proves JOP2. All limiting operations use nonnegative majorants; no
uncompensated first-order integral or remote receiving tail is dropped.

## 6. Explicit bounded Hilbert factorization

On each normalized shell use an orthonormal real product basis for the
radial cosine space and the spherical polynomial space. Denote it phi_l.
The squared point-evaluation norm is bounded uniformly by

    sum_l |phi_l(w)|^2<=C N^d.                          (JOP16)

For the radial factor each normalized cosine is bounded by sqrt(2).
For the sphere factor the sum of squares is a constant by rotation
invariance, and its integral is the dimension, at most C N^(d-1).
This proves JOP16 without a basis-dependent supremum bound.

Let beta_(j,l)(zeta) be the exact coefficients of q_N on shell j.
L2 contraction and q<=Lambda imply

    sum_l |beta_(j,l)|^2<=Lambda^2.                    (JOP17)

Take b=(lambda,{beta_(j,l)}) and c(w) equal to the matching basis on
the ONE active shell, or its outside coordinate 1 off the shells.
Then ||b||<=Lambda sqrt(J+1) and ||c(w)||<=C N^(d/2), proving JOP3.
The odd angular coefficients vanish for an even original row; keeping
their zero coordinates is harmless. Factors are measurable because
they are finite integrals of the measurable original row.

## 7. Same-law time integration and the padded source interface

For actual colored or uncolored priors mu_t, retain the original q-law
and write its observed equation as the q_N term plus its literal signed
residual. With one declared shell/feature family,

    int ||residual_t||_1 dt
       <=C Lambda [tau+N^(-sigma)]
                    int mass(mu_t) kappa_t^sigma dt.    (JOP18)

For the SGC backward Gaussian family, the last integral is at most C Z
on a branch whose maximal log width is Z. On a whole declared finite-floor
family with log(kappa_1/kappa_0)=O(Z), take N=ceil(Z^r0), tau=N^(-sigma).
Then

    residual<=C Z^(1-r0 sigma),
    rank<=C Z^(1+r0 d) (up to a harmless logarithm),
    R_H<=C Z^((1+r0 d)/2),                            (JOP19)

and r0>1/sigma makes the residual vanish.

Using RPS28's exact positive reference padding with epsilon_pad=Z^(-u)
turns this into the legal weighted sublinear first-variation error

    C epsilon_pad^(p/2-1) Z[tau+N^(-sigma)].            (JOP20)

Thus the sufficient source inequality becomes

    r0 sigma>1+u(1-p/2),                              (JOP21)

with RPS's separate reference and native live-label costs still retained.
This strengthens its OGQ tolerance schedule for sigma>=1. It does not
price an arbitrary subsequent rank-dependent prefactor. Selected width z
and maximal declared width Z must still be distinguished exactly as in
OGQ28 v2; no endpoint power is inferred at z<<Z from a bound at Z.

If shells are changed with a PHYSICAL time parameter, that is a distinct
allowed time-dependent factor representation only when every auxiliary
derivative really freezes that time. Changing them with an observation
parameter during a covariance/auxiliary derivative adds moving-label terms.
JOP18--21 use the one fixed declared family and do not omit such terms.

## Provenance and remaining obligation

OGQ28 v2 (145d6b46de510e0bc0c8dd5dad341936d9149aab) supplies the earlier
same-law observed-generator interface and the selected/maximal-width caveat.
RPS28 v1 (2c59307f40489142159437438eb8b049ea892435) supplies the actual
padded source pairing and its explicit compensation; neither is replaced.

The older BMA construction, root_barycentric_mark_approximation.md,
blob e144b94527fa310f1678fcc5f351b47e1fc720f8, with independent audit
5fba57d5888cf2561ae89be8285c4ecb20fb74a6, was read completely. It already
uses conditional barycentric centering for quadratic smooth-test errors
on an ACTUAL NEW law with a structurally enlarged ellipticity interval.
JOP is instead a positive finite-rank row averaging at the observed-generator
level, in the original interval, on the unchanged law; it retains its signed
residual. These are distinct interfaces, not competing novelty claims.

The full current still needs its same-prior mark alignment, every auxiliary
boundary, actual source weights and physical clock. FND28 and PCJ28 show why
finite rank, positivity and simple cross-derivative assertions alone do not
provide that conclusion. No Holder estimate, phase density theorem, or
fixed-tuple counterexample is asserted here.
