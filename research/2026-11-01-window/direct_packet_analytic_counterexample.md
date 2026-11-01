# Positivity and bounded Fourier analyticity do not sum the regular Taylor terms

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`, developing the
Fourier telescoping construction proposed by `/root/direct_route`.
Status: concrete abstract counterexample, independently reconstructed.
It does NOT realize the powers of the actual kinetic Duhamel operator.

## PAC1. The counterexample statement

For any prescribed R>1 and any fixed finite Sobolev index beta>=0, there
is a map z -> f_z in C_b(R^2) with all of the following properties:

1. It is holomorphic and uniformly bounded by two on the complex disk
   |z|<R.
2. For EVERY real z, f_z is the characteristic function of a probability
   measure mu_z.
3. At z=0 the probability has a strictly positive smooth Schwartz density.
4. Every Taylor coefficient at zero is the Fourier transform of a smooth
   Schwartz signed density. Its H^beta norm grows at most exponentially
   with the Taylor order (and hence satisfies a factorial upper bound).
5. At the interior real parameter z=1, the probability mu_1 is singular.

Moreover R can be chosen so large that, for any prescribed 0<q<1, all
nonconstant Taylor coefficients a_r obey ||a_r||_(C_b)<=q^r. Thus their
Taylor series has the same geometric uniform-Fourier tail bound as a
contractive Neumann series. A one-dimensional version is also available
using one verified compact singular polynomial-Fourier-decay measure.

This disproves an abstract closure argument using only positivity on the
real parameter axis, bounded complex analyticity in the uniform Fourier
norm, and regularity of every Taylor coefficient. The ACTUAL common-operator
power structure is not present and remains a separate possible source of
closure; see PAC7 for an explicit incompatibility.

## PAC2. A concrete singular measure with power Fourier decay

For a fully elementary example in R^2, let nu be uniform probability on
the unit circle. It is supported on a planar Lebesgue-null set, so it is
singular. Rotation invariance gives

    nuhat(xi)=(1/(2pi)) integral_0^(2pi)
                                  exp(i |xi| cos theta)dtheta.

This satisfies |nuhat(xi)|<=C(1+|xi|)^(-1/2). For completeness, at
r=|xi|>=1 remove intervals of width delta=r^(-1/2) around the two stationary
points of cos theta. Their contribution is O(delta). On each remaining
arc integrate by parts using the derivative -r sin theta. The endpoint
terms are O(1/(r delta)); the integral of
|cos theta|/(r sin(theta)^2) is also O(1/(r delta)), after splitting at
the quarter-circle points. The total is O(r^(-1/2)).

The construction below works for any compactly supported singular
probability nu on R^d satisfying

    |nuhat(xi)|<=C(1+|xi|)^(-gamma),
    0<gamma<min(2,d/2),                               (PAC1)

where a stronger exponent may always be weakened slightly to meet the
strict inequalities. Thus the circle supplies everything needed without
an external theorem.

## PAC3. Smooth approximations converge geometrically in uniform Fourier norm

Let g_epsilon=nu*Gaussian_(epsilon^2 I_d). Its Fourier transform is
nuhat(xi)exp(-epsilon^2|xi|^2/2). From PAC1 and
1-exp(-u)<=min(u,1), splitting at |xi|=1/epsilon gives

    ||g_epsilon_hat-nuhat||_infinity<=C0 epsilon^gamma. (PAC2)

Every g_epsilon is a strictly positive smooth Schwartz probability density,
because nu has compact support. Fix constants A>1 and delta>0, and choose

    epsilon_n=c delta^(1/gamma) A^(-n/gamma),
    g_n=g_(epsilon_n),       n>=0,

where c is small enough that PAC2 yields

    ||g_n_hat-nuhat||_infinity<=delta A^(-n).           (PAC3)

Define the C_b-valued power series

    F(w)=g_0_hat+sum_(n>=1) w^n(g_n_hat-g_(n-1)_hat).  (PAC4)

The n-th difference has uniform norm at most delta(A+1)A^(-n), so this
series is holomorphic for |w|<A. For |w|<=B<A,

    ||F(w)||_infinity
       <=1+delta(A+1) B/(A-B).                         (PAC5)

For 0<=w<1, the exact telescoping/Abel identity is

    F(w)=(1-w)sum_(n>=0) w^n g_n_hat.                 (PAC6)

It is therefore the characteristic function of a convex mixture of smooth
probability densities. At w=1, PAC4 converges uniformly and telescopes to
nuhat. This is the only singular value needed in the construction.

## PAC4. Fold the real parameter while retaining a large complex disk

Set

    g(z)=sin^2(pi z/2),       f_z=F(g(z)).              (PAC7)

For every real z, 0<=g(z)<=1. Hence PAC6, together with F(1)=nuhat,
makes f_z a probability characteristic for every real z. Also g(0)=0,
so f_0=g_0_hat, while g(1)=1 and mu_1=nu is singular. In fact the
singular probabilities occur at every odd integer, and even integers
give g_0 again.

Given the desired disk radius R>1, use

    B=exp(pi R),       A=2B,       0<delta<=1/(A+1).

The elementary estimate |sin w|<=exp(|Im w|) gives |g(z)|<=B on
|z|<=R. Therefore PAC5 gives

    sup_(|z|<R) ||f_z||_infinity<=2.                   (PAC8)

The map is holomorphic into C_b on that disk by composition of its
norm-convergent series. It actually takes values in C_0 because every
Fourier function used in PAC4 vanishes at infinity and the series converges
uniformly on compact subdisks.

If f_z=sum_(r>=0) a_r z^r, the Banach-valued Cauchy estimate gives

    ||a_r||_infinity<=2R^(-r).

Choosing R>=2/q makes this at most q^r for every r>=1. Consequently
the Taylor remainder at z=1 has bound q^(N+1)/(1-q), exactly the familiar
geometric uniform-Fourier form, despite the singular probability at that
parameter.

## PAC5. Every Taylor coefficient is smooth, with exponential Sobolev bounds

Since g(z) vanishes to order two at zero, the coefficient of z^r in
F(g(z)) receives contributions only from n<=r/2 in PAC4. Every a_r is
therefore a FINITE linear combination of the Fourier transforms of the
Schwartz densities g_n-g_(n-1), together with g_0 at order zero. In
particular each Taylor coefficient is an absolutely continuous finite
signed measure with a smooth Schwartz density, not just an L2 distribution.

The quantitative Sobolev statement follows from a separate direct estimate.
For any beta>=0, polar integration of PAC1 with the Gaussian cutoff gives

    ||g_epsilon||_(H^beta)
         <=C_beta epsilon^(-(d+2beta-2gamma)/2).

Thus, with

    a_beta=(d+2beta-2gamma)/(2gamma)>0,

we have ||g_n||_(H^beta)<=C_beta A^(a_beta n). The series PAC4 therefore
converges in H^beta whenever |w|<A^(-a_beta). Because g(0)=0, it follows
that f_z is H^beta-valued holomorphic on some disk |z|<rho_beta>0.
Cauchy's estimate there gives

    ||inverse_Fourier(a_r)||_(H^beta)
                      <=C_beta rho_beta^(-r).          (PAC9)

The radius rho_beta need not reach the singular real parameter one.
Equation PAC9 is stronger than the factorial coefficient-norm bounds
available from the packet estimates. It holds for every fixed finite beta,
with constants allowed to depend on beta. It does not assert an H^beta
analytic continuation to the whole C_b-holomorphy disk.

There is no contradiction: convergence of the Taylor series in the weaker
uniform Fourier norm does not preserve absolute continuity, even under
positivity of the resulting real probabilities.

## PAC6. One-dimensional realization and the checked primary input

For a counterexample on R rather than R^2, the only external input needed
is a compact singular probability with some positive power Fourier decay.
This is supplied by Pablo Shmerkin and Ville Suomala, *A class of random
Cantor measures, with applications*, arXiv:1603.08156v1:

https://arxiv.org/pdf/1603.08156

Theorem 4.2, page 20, gives the power Fourier bound for the random measures
defined in Section 2. Lemma 2.1 gives a nonzero compact limit and its support
dimension. For instance, one-dimensional dyadic fractal percolation with
retention probability 3/4 has positive probability of a nonzero limit
supported on a set of dimension 1+log_2(3/4)<1. Fix a nonzero realization
satisfying Theorem 4.2 and normalize its finite mass. This is singular and
has the required positive decay exponent. The relevant theorem statements
and their stated hypotheses were inspected directly, not inferred from a
paper title or abstract. The remainder of PAC3--PAC5 is the explicit
construction above and uses no external regularity theorem.

## PAC7. Exact limitation: no realization by one Duhamel power operator

This counterexample intentionally models the proposed ABSTRACT analytic
closure principle, not the full operator algebra. Its first Taylor
coefficient is a_1=0, while

    a_2=(pi^2/4)(g_1_hat-g_0_hat)!=0.

The nonzero difference follows, for example, from the different Gaussian
Fourier multipliers at small nonzero frequencies where nuhat is nonzero.
Hence these coefficients cannot equal (-T)^r a_0 for one linear operator
T on this observed Fourier space: a_1=0 would force all subsequent powers
to vanish. No actual kinetic coefficient or law is constructed here.

The conclusion is therefore precise. Positivity, uniform complex Fourier
analyticity, geometric Fourier tails, smooth Taylor coefficients, and even
exponential coefficient Sobolev bounds do not by themselves prove absolute
continuity at a real interior parameter. A successful packet summation
argument must additionally use the actual Duhamel power structure, stronger
operator estimates, or another property absent from this example.
