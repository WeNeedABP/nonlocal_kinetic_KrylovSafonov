# A bounded-color countertest to arbitrary-prior directional comparison

Date: 2026-11-01. Author: `/root`.
Status: written auxiliary proof; separate reconstruction requested.
This disproves a static comparison, not the target regularity estimate.
In particular, the actual future-clock covariance constraint is omitted
deliberately and is the possible missing source of a valid comparison.

## DLC1. Statement

Fix a lag l>0, an upper clock cutoff Q>0, 0<alpha<1, a spatial
variance parameter c>0, and the normalized rational velocity density
p_R on R. In phase dimension two let L_l=(-l,1) and L_0=(0,1).
There are common-observation pairs U_a=(m_a,n_a), a decreasing to zero,
of bounded finite masses and ratios 1<=n_a/m_a<=2, such that

    integral_0^Q [H(U_a)-H(G_q^(L_0) U_a)] dq/q^(1+alpha)=0,

whereas

    liminf_(a->0) (a/l)^(2alpha)
      integral_0^Q [H(U_a)-H(G_q^(L_l) U_a)] dq/q^(1+alpha)>0. (DLC1)

Here G has covariance q L L^T, and H is either the quadratic perspective
integral n^2/m or the logarithmic perspective integral n log(n/m).
The observation is precisely a positive spatial Gaussian of variance
c a^2 times the fixed rational current-velocity density p_R. Thus
bounded masses, a bounded ratio bounded away from zero, the current
rational observation, and a fixed finite upper q cutoff do not give
a spatial-blur-uniform directional comparison with any fixed mass debt.

## DLC2. Explicit pair

Take the latent old measure

    mu_a = (delta_(-a)+delta_a)/2 in x, times delta_0 in v.

Let nu_a be its right-hand half, and convolve both with
K_a(x,v)=gamma_(c a^2)(x)p_R(v). Write m_a=K_a*mu_a and
b_a=K_a*nu_a, and define n_a=m_a+b_a. Then mass(m_a)=1,
mass(n_a)=3/2, and n_a/m_a=1+b_a/m_a is in [1,2].
The ratio depends only on x. Pure velocity heat changes the common
factor p_R and leaves that ratio unchanged, so its entropy loss is
identically zero for every q. This holds before any limiting passage.

## DLC3. Tilted heat on the relevant scale

Use x=a y and q=a^2 t/l^2. After this change of spatial coordinates,
the two latent spatial points are -1 and 1. The added tilted Gaussian
is (-sqrt(t) Z, (a/l)sqrt(t) Z), where Z is standard normal. For each
fixed t>0 the rescaled heated pair converges in total variation, as
a tends to zero, to the product pair obtained by spatial Gaussian
observation of variance c+t and velocity density p_R.

For clarity this convergence does not invoke a density or moment of
the latent prior. Couple the tilted Gaussian using the same Z and
translate only p_R in velocity. The L1 error is bounded by

    E ||p_R(.-(a/l)sqrt(t)Z)-p_R||_1,

which tends to zero by translation continuity of an L1 density and
dominated convergence (the norm is at most two). The corresponding
spatial convolutions are exactly gamma_(c+t).

On the cone m<=n<=2m, the derivatives of the homogeneous perspective
(m,n)->m phi(n/m) are bounded for phi(r)=r^2 or r log r. Integrating
the line segment between two pairs in that cone proves Lipschitz
continuity of H in their two L1 norms. Consequently, if H_c denotes
the entropy of the unit-separated two-point pair observed at variance c,

    H(U_a)-H(G_(a^2 t/l^2)^(L_l)U_a)
                               -> H_c-H_(c+t).          (DLC2)

The right side is strictly positive. Indeed the initial posterior color
is a nonconstant function of y. A further nondegenerate Gaussian has
an everywhere positive conditional kernel, so strict Jensen applies
to either strictly convex phi on [1,2]. Finite masses and the ratio
cap justify all entropy integrals and the strict inequality.

For sufficiently small a, the q interval [a^2/l^2,2a^2/l^2] lies
inside (0,Q). Restrict to that interval, rescale q, and use Fatou's
lemma for the nonnegative losses. This gives

    liminf (a/l)^(2alpha) integral_0^Q L_q^(L_l)(U_a)dq/q^(1+alpha)
      >= integral_1^2 [H_c-H_(c+t)]dt/t^(1+alpha)>0,

which proves DLC1. The positive temperature factor theta, if used,
is absorbed by q=a^2 t/(theta l^2) and does not change the conclusion.

## DLC4. Scope and next obligation

This countertest strengthens the product-prior diagnostic in TTH6:
the offending loss is quantitatively unbounded even with ratio [1,2]
and with the actual fixed rational observation. It excludes an
arbitrary-pair comparison of tilted loss by vertical loss plus a fixed
mass constant. It does not exclude a bound averaged over the actual
future stable clock, because that clock adds a constrained nondegenerate
spatial covariance before the new terminal atom is considered.

It also does not supply a kinetic solution or a counterexample to the
original estimate. A successful temporal argument must use that actual
clock distribution, the evolution of the actual prior, or a signed
cancellation with the source/current terms. Static ODG gain within
one direction alone supplies none of those three facts.
