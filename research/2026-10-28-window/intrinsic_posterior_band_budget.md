# Intrinsic posterior bands vanish for a sharp near-binary actual prior

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: proved static-prior information estimate and a precisely unpaid
actual-response criterion. Independent reconstruction requested.
This transfers the sub-L2 packet gain to arbitrary actual priors, but
does NOT identify a physical compensator with a martingale transform.

The motivation is AMV's additive/Haar estimate. Its Euclidean frequency
blocks cannot simply be used on an arbitrary singular actual prior.
The conditional-expectation bands below are instead contractions on
that prior by construction. Their missing link to the actual PDE is
stated explicitly in IPB5.

## IPB1. Arbitrary prior and a nested triangular observation

Let (U,Z) have ANY probability law on physical time and phase space.
Physical time U is always observed exactly. Let f(U,z) be a bounded
deterministic field with the uniform same-time kinetic modulus

    |f(t,z)-f(t,z')|<=K rho_0(z-z')^alpha,
    rho_0(x,v)=|v|+|x|^(1/(1+sigma)).

Fix a constant i and write m=E|f(U,Z)-i|. Assume
0<4alpha<=beta<sigma, with beta fixed independently of alpha.

Use the triangular convolution S_h with Fourier exponent
Phi_h(xi,eta)=c int_0^h (1-s/h)psi_s(xi,eta) ds, where
psi_s(xi,eta)=c_(d,sigma)|eta-s xi|^sigma and xi,eta are respectively
the spatial and velocity Fourier variables. This is the smoother in
the inherited `scalar_entropy.md`, SE4--7 (source blob
`b38f928464bd6784d3904bd2f47507a0cd29cb7c`). Since partial_h Phi_h is a positive
Levy exponent, the family is the marginal family of one independent-
increment additive noise process N_h, 0<=h<=1, starting at zero.
Equivalently construct it from its time-dependent positive auxiliary
generator B_h. All finite-dimensional increment laws are the positive
convolution transitions S_l/S_h already used by AE4. The resulting
process has a version tending to zero as h decreases to zero.

Take this whole auxiliary process independent of (U,Z), and put

    O_h=Z+N_h,  h_j=2^(-j sigma),
    G_j=sigma(U,O_h : h_j<=h<=1),
    Q_j=E[f(U,Z)|G_j].

The G_j increase with j. Future auxiliary increments after h_j are
independent of (U,Z,N_(h_j)), so the exact posterior identity is

    Q_j=E[f(U,Z)|U,O_(h_j)].                            (IPB1)

Also Q_j tends to f(U,Z) in every finite Lq, since O_(h_j) tends to Z
and the limiting observation sigma field contains (U,Z). Thus Q_j is
a genuine observation martingale in j. It is NOT the physical process
martingale, and its filtration is not an enlargement used to alter
the physical compensator.

## IPB2. The tail has both a small L1 norm and a sharp high-moment bound

Conditional expectation is an L1 contraction, hence

    ||f(U,Z)-Q_J||_1<=2m.                              (IPB2)

Exact kinetic scaling and a stable moment give

    E rho_0(N_h)^eta <=C_beta h^(eta/sigma),
                                 0<eta<=beta<sigma.   (IPB3)

The constant is uniform in eta: at h=1 use
rho_0^eta<=1+rho_0^beta. The velocity beta moment is finite, and the
spatial beta/(1+sigma) moment is finite; both follow directly from the
stable convolution construction. Scaling gives the displayed power.

The observable f(U,O_(h_J)) is G_J-measurable. Conditional Jensen and
the triangle inequality therefore give

    ||f(U,Z)-Q_J||_4
       <=2||f(U,Z)-f(U,O_(h_J))||_4
       <=C K 2^(-alpha J).                            (IPB4)

This bound is integrated under the ORIGINAL prior and independent
noise. It assumes no density, doubling property, or regularity of
the prior. Interpolating IPB2 and IPB4 at p=4/3 gives

    ||f(U,Z)-Q_J||_(4/3)
       <=C m^(2/3) K^(1/3) 2^(-alpha J/3).            (IPB5)

The exponents are exact: 3/4=(2/3)*1+(1/3)*(1/4).

## IPB3. Martingale square functions and packets

Let D_j=Q_(j+1)-Q_j. The discrete martingale square-function inequality,
applied to the tail martingale with terminal value f-Q_J, gives

    ||(sum_(j>=J)|D_j|^2)^(1/2)||_(4/3)
                          <=C ||f-Q_J||_(4/3).         (IPB6)

The primary source checked directly on 2026-10-28 is D. L. Burkholder,
*Sharp inequalities for martingales and stochastic integrals*,
Astérisque 157--158 (1988), printed p.87, Theorem 3.1, equations
(3.1)--(3.2):
https://www.numdam.org/item/AST_1988__157-158__75_0.pdf .
Only its ordinary discrete scalar Lp square-function upper estimate
is used. Infinite tails follow from finite truncations and Fatou.

For p<=2, Minkowski gives the mixed-norm direction

    (sum_j ||D_j||_p^2)^(1/2)
                     <=||(sum_j |D_j|^2)^(1/2)||_p.

Combining this with IPB5--IPB6 bounds the ell2 norm of the L^(4/3)
band norms from J onward by the right side of IPB5. Divide the bands
into packets of N=ceil(1/alpha) consecutive indices. Cauchy over each
packet and the geometric tail in IPB5 give

    sum_(j>=0) ||D_j||_(4/3)
       <=C alpha^(-1/2) m^(2/3) K^(1/3).              (IPB7)

Indeed the ell-th packet starts at J=ell N, so its bound is at most
C alpha^(-1/2)m^(2/3)K^(1/3)2^(-ell/3), and these terms sum.
This is a genuine l1 band budget, not merely a square-function bound.

The low observation Q_0-i is bounded in L1 by m; IPB7 concerns only
the nonconstant information increments. A physical response criterion
would also have to pay its low-observation component.

## IPB4. Application to the actual sharp-profile priors

Take U uniform on a fixed physical interval, retain U exactly, and
condition the actual law on I=i. Put Z=Z_U and f(t,z)=b_alpha(t,z).
The LSP hypotheses give m<=C alpha (the positive tag mass is bounded
below), K<=exp(C alpha), and 4alpha<beta<sigma. Consequently

    sum_j ||D_(i,j)||_(4/3)<=C alpha^(1/6) ->0.         (IPB8)

The same holds at each deterministic time for which the conditional
deficit estimate is available. This estimate uses neither phase density
nor Haar averaging, nor additive physical coefficients. It also requires
no unjustified Euclidean Littlewood--Paley theorem on the actual prior.

This is an information estimate on each tagged actual prior. It does
not claim that Q_j is a deterministic spatial convolution of the field:
it is the posterior ratio for that prior. Its dependence on the tagged
occupation is essential.

## IPB5. The precise physical-response bridge still required

To turn IPB8 into a coefficient-replacement or mixed-current estimate,
one would need an additional actual-law/PDE statement of the following
kind, with constants independent of alpha:

    Actual response <= C sum_(i,j)||D_(i,j)||_(4/3)
                           + C sum_i m_i + o(1),       (IPB9)

where the response is a SPECIFIED original-law compensator, such as
E int |(L_reference-L_actual)u(t,Z_t)|dt, or the precise macroscopic
mixed reveal current needed by the research reduction. The low-
observation term and any discrepancy between u and its clipping must
be paid explicitly. To establish such an estimate, one must relate
physical receiving increments and the true coefficient to these
posterior bands, including the evolution of the actual prior.

IPB9 is NOT a consequence of BDG: D_j are auxiliary observation
martingale differences, while a physical generator difference is a
predictable compensator. Nor does the auxiliary convolution commute
with a variable actual generator. The posterior coefficient-reveal
commutator is exactly one of the terms such a proof would need to pay.

There is an existing obstruction to a version using only the listed
near-binary/source/energy/modulus budgets. The actual all-order LRO/ARO
replacement examples have these one-color budgets and the hypotheses
of IPB8, but their isotropic replacement response can be arbitrarily
large. Thus IPB9 cannot hold for that whole broad class. Those examples
do NOT retain the exact pre-clipping profile martingale or the two
sharp anchors, and their classical source supremum can be large. An
estimate restricted to the genuinely solution-selected two-anchor
family is not refuted by them.

The resulting frontier is concrete: the intrinsic sub-L2 information
budget itself is now available for arbitrary actual priors; the missing
theorem is its physical response/commutator estimate using the extra
exact profile dynamics. No such estimate is asserted here, and no
change of the actual law has been performed.
