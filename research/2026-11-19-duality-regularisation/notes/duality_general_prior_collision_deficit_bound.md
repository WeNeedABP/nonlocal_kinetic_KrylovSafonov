# Original-row collision: a general-prior Jensen-deficit upper bound

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary bound; independent audit requested. It controls
the adverse part of the exact original collision by a convexity deficit
and a small power parameter. It does not give unconditional collision
negativity. The fixed-contrast polynomial-tail obstruction in
`duality_polynomial_tail_small_power_obstruction.md`, blob
`e1495d92071d4759b9f9e90a4839819680715caf`, rules out that stronger claim.

## 1. Setting and exact sharp ratio bound

Use the notation and fixed Bessel/Gaussian kernels of
`duality_sharp_power_point_prior_collision_test.md`, blob
`67cec2e7f8a88c7f4d733191304df49202d98bbf`:

    0<sigma<2, b=1-sigma/2, m>0, p>=1,
    Q_p(h)=[[2h^(p+2)I,-h^(p+1)I],[-h^(p+1)I,h^p I]],
    S=G_(Q_p(h))*, epsilon=h^(p/2)/sqrt(2), m epsilon^2<=1,
    J=Psi_m *_v, phi=G_(epsilon^2), k=J phi,
    r0=phi(0)/k(0), q=1+a, 0<a<=1,
    W=M(epsilon)^a, M(epsilon)=integral_(B_epsilon)Psi_m.

Let mu be any finite positive original phase measure of mass M>0,
without a moment, density, or support assumption. Define

    f=S mu, g=Jf, r=f/g,
    F(mu)=W integral f^q g^(1-q), C0=W r0^a,
    alpha=S(r^a), beta=SJ(r^q), U=W[q alpha-a beta].       (G1)

The Gaussian mixture representation gives the exact pointwise bound

    k(y)>=phi(y)/r0.

Indeed each mixture Gaussian of covariance `epsilon^2+tau` is at
least its value at zero divided by `phi(0)`, times `phi(y)`.
Conditioning on the Gaussian spatial observation then gives, for every
prior,

                       0<r<=r0.                         (G2)

All first-variation functions in (G1) are bounded and smooth at fixed h.
The all-order small-ball comparison gives `c<=C0<=C`, uniformly in
`0<a<=1` and `m epsilon^2<=1`, with constants depending on d and b.

## 2. Point-prior maximum and its Jensen deficit

Let F_delta denote the common value F(delta_z). Translation invariance,
convexity of the power perspective, and positive homogeneity give

    F(mu)<=M F_delta,
    D(mu):=M F_delta-F(mu)>=0.                           (G3)

This also follows directly by applying pointwise Jensen to the mixture
of its positive component densities, so it is valid for arbitrary
finite measures. No approximation requiring prior moments is needed.

Since `k(y)<=k(0)` and (G2) holds for the point component,

    exp(-|y|^2/(2epsilon^2))<=phi(y)/(r0 k(y))<=1.

Integrating its a power against phi gives the useful q-uniform estimate

    C0 q^(-d/2)<=F_delta<=C0,
    0<=q C0-F_delta<=(1+d/2)a C0.                        (G4)

The original source deficit is itself nonnegative:

    d_mu(z):=F_delta-U(z)>=0,
    integral d_mu(z)mu(dz)=D(mu).                        (G5)

For the first statement, the supporting hyperplane inequality for F at
mu applied to delta_z, together with Euler homogeneity, gives
`F_delta>=U(z)`. There is also an exact positive representation. If
`f_z=S delta_z`, `g_z=Jf_z`, and `r_z=f_z/g_z`, then

    d_mu(z)=W integral g_z B_q(r_z,r),
    B_q(s,t)=s^q-q t^(q-1)s+(q-1)t^q.                   (G6)

The integrals are finite at every source because of (G2). Integrating
the first variation gives `integral U dmu=F(mu)`, proving the second
statement of (G5).

## 3. Positive-convolution semiconvexity

For any bounded nonnegative function H on phase space,

    delta_w^2(SH)(z)
       >=-2[1-exp(-|w|^2/(2epsilon^2))](SH)(z),          (G7)

where w is an original velocity shift. The same holds for nonnegative
H whenever the convolution is finite. To verify it, the two translated
Gaussian kernels sum to their original kernel times
`2 exp(-|w|^2/(2epsilon^2)) cosh(linear form)`. The relevant inverse
covariance block is `(Q_p(h)^(-1))_(vv)=epsilon^(-2)I`.

By (G2), `r0^a-alpha=S(r0^a-r^a)` is a positive convolution. Apply
(G7) to it and also to beta. Consequently,

    delta_w^2 U(z)
       <=2W[1-exp(-|w|^2/(2epsilon^2))]
                      [q(r0^a-alpha(z))+a beta(z)].     (G8)

Every actual original row remains increment even and satisfies
`lambda<=k(z,w)<=Lambda`, with the stable factor
`nu(dw)=|w|^(-d-sigma)dw`. Its generator is
`L_k U=(1/2)integral delta_w^2 U k(z,w)nu(dw)`.
The bracket in (G8) is nonnegative. Radial scaling therefore gives

    L_k U(z)<=C_(d,sigma) Lambda epsilon^(-sigma)
                                      [q C0-U(z)],      (G9)
    C_(d,sigma)=integral [1-exp(-|u|^2/2)]nu(du)<infinity.

This is a source-by-source estimate for the original row, including
all receiving marks. It uses no source-receiver symmetry, coefficient
continuity, or replacement coefficient mass.

## 4. Integrated upper bound and the exact reaction

Integrating (G9) and using (G3)--(G5) gives

    Collision(mu):=integral L_k U(z)mu(dz)
      <=C_(d,sigma) Lambda epsilon^(-sigma)
                                      [q C0 M-F(mu)]
      <=C_(d,sigma) Lambda epsilon^(-sigma)
                       [D(mu)+(1+d/2)a C0 M].          (G10)

Thus the departure from the point-prior maximum, rather than an
uncontrolled logarithm of the auxiliary scale, pays the additional
adverse row adaptation. Formula (G10) alone does not turn this upper
bound into negative work, even at D=0; the separate exact point-prior
argument uses its favorable receiving geometry.

The sharp weight has the actual derivative

    W'/W=(pa/(2h))epsilon M'(epsilon)/M(epsilon),
    0<=epsilon M'/M<=d.

Hence the critical reaction in the physical/auxiliary ledger obeys

                    0<=W' P_q<=pd a F(mu)/(2h).        (G11)

At the natural choice `p=2/sigma`,
`epsilon^(-sigma)=2^(sigma/2)/h`. Thus (G10) and (G11) have the
same inverse-h scale, with the small reaction proportional to a.
The reaction must retain its actual sign and location in the full
ledger. Neither (G10) nor (G11) controls the separate physical
transport term or licenses a change in the actual original law.

## 5. Concrete next use

The positive source deficit (G6) is a possible route to a near-maximum
dichotomy: if `D/M` is very small, most actual source points have small
point-component Bregman deficit. To transfer the quantitative
point-prior negative jump profile to those sources requires uniform
comparison of their first-variation tests on the relevant receiving
marks. That comparison is a further lemma, not asserted here.

An arbitrary prior need not have small D. In particular the smooth
polynomial-tail prior in the cited obstruction admits one fixed
ellipticity contrast with positive original collision for all
sufficiently small a. Any eventual coercive estimate must exploit
additional structure or pay for the non-near-maximum regime.
