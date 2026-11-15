# Many light satellites make the Shannon source negative in every dimension and order

Date: 2026-11-15 UTC. Authors: /root/lag_flux,
/root/independent_route, and /root.
Abbreviation: **MSN**, version 1.
Status: proved auxiliary counterexample; fresh written audit requested.
The exact PDE target remains unresolved.

For EVERY integer d>=1 and EVERY reference stable order beta in (0,2),
the Shannon stable-face loss at its critical-kernel posterior has a
strictly NEGATIVE derivative in some positive source direction.
The source can also have equal positive masses of the two colors.
The priors and sources are finite and compactly supported.
This disproves universal source monotonicity of the compensated
Shannon functional throughout the target's dimension/order range.

The proof uses only the pinned full stable and critical kernel bounds.
It requires neither a numerical sign certificate, a precise stable
tail asymptotic, nor the integrability of p/K that restricted SSN to
one-dimensional orders above one. This is a static prior/source
calibration, not a native kinetic family or a PDE counterexample.

## 1. Kernel hypotheses and a finite uncolored functional

At reference age one put p=p_1^beta and K=K_1^beta. The stable
density is a probability density, and the inherited SVS/RKP
bounds give

    c(1+|x|)^(-d)<=K(x)<=C(1+|x|)^(-d),
    p(x)<=C(1+|x|)^(-d-beta),
    inf_(|x|<=1)p(x)>0.                              (MSN1)

K and p are positive and bounded. The exact constants may depend
on the fixed d,beta and normalization, but not on the construction
below. These hypotheses alone suffice for Sections 1--5.

For a nonzero finite compactly supported uncolored measure mu, set

    P_mu=K*mu,       Q_mu=p*mu,
    F(mu)=int Q_mu(x)log P_mu(x)dx.

This is a finite real number. On compact sets P_mu is bounded
above and away from zero. At infinity log P_mu grows only
logarithmically, while Q_mu has the stable integrable tail.

For two colors the Shannon face is exactly

    B^log(mu_0,mu_1)
       =-sum_i int Q_(mu_i)log[P_(mu_i)/P_(mu_0+mu_1)]
       =F(mu_0+mu_1)-F(mu_0)-F(mu_1).                (MSN2)

All three terms in this identity are finite. No infinite entropy
subtraction is involved.

## 2. The source Hessian and its legal integration

For source centers s,y write K_s(x)=K(x-s), p_s(x)=p(x-s).
The exact mixed derivative of F is

    A(s,y;mu)
      =int [(p_s K_y+p_y K_s)/P_mu
                     -K_s K_y Q_mu/P_mu^2]dx.       (MSN3)

Suppose mu contains positive atoms m_s delta_s and m_y delta_y.
Then the positive terms are bounded respectively by p_s/m_y
and p_y/m_s, and the negative term in absolute value is bounded
by Q_mu/(m_s m_y). These are full-space integrable bounds.

The same bounds are uniform for mu+t delta_y with t in a
fixed compact interval. Thus A(s,y;mu+t delta_y) is continuous
at t=0, by dominated convergence. Differentiation under the
integral in F is also legal: its first derivative has a stable
density times a logarithm and a bounded kernel ratio against Q.

Consequently, if

    A(s,y;mu)<0,                                    (MSN4)

then for every sufficiently small fixed n>0, the two-color
prior (mu_0,mu_1)=(mu,n delta_y) satisfies

    d_(delta_(s,0)) B^log(mu,n delta_y)
       =int_0^n A(s,y;mu+t delta_y)dt<0.             (MSN5)

The source is genuinely positive and is inserted in color zero.
It is not a signed perturbation or a perturbation of the physical
coefficient. Thus it remains to construct MSN4 with actual
positive finite measures.

## 3. A uniform bound for the entire positive Hessian part

Put s=0, y=L e_1, L>=4, and assume only

    mu>=delta_0+2delta_(L e_1).

Let P=P_mu. Since P>=K_0+2K_y, the first positive term obeys

    int p_0 K_y/P
      <=C L^(-d)int_(|x|<=L/2)(1+|x|)^d p(x)dx
                                  +C L^(-beta).     (MSN6)

Indeed, on the ball |x|<=L/2, K_y<=C L^(-d) and
K_0>=c(1+|x|)^(-d). On its complement K_y/P<=1/2,
so the complete stable tail is bounded by C L^(-beta).

The second term is identical after x=L e_1+u:
use P>=2K_y near y, and K_0/P<=1 on the complementary tail.
The truncated d-th stable moment therefore gives

    Pos(mu):=int (p_0 K_y+p_y K_0)/P
      <=C Phi_(d,beta)(L),                           (MSN7)

where

    Phi_(d,beta)(L)=
      L^(-beta),                 beta<d,
      L^(-d)log(2+L),             beta=d,
      L^(-d),                    beta>d.

The constant is independent of every extra positive atom of mu.
The estimate includes the entire observation space. It uses a
truncated moment, not a nonexistent full moment of order d.

## 4. A grid of small satellites forces a larger negative debit

Let m>=3 be an integer, put N=m^d, and choose the single schedule

    L=m(log m)^2,          epsilon=L^(-d).            (MSN8)

Take N equally spaced grid points z_j in the interior cube

    L([1/3,2/3] x [-1/12,1/12]^(d-1)).

For d=1 the last factor is absent. Use m points in each coordinate,
at the centers of equal cells. Their minimum separation is at
least c_d L/m and tends to infinity with m. Set

    mu_m=delta_0+2delta_(L e_1)
                        +epsilon sum_(j=1)^N delta_(z_j). (MSN9)

Its total mass is

    mu_m(1)=3+N/L^d=3+(log m)^(-2d)<=4

for sufficiently large m. Both endpoint atoms required in
Section 2 are present with fixed positive masses.

Let E_j=B(z_j,1). For large enough m these balls are disjoint,
and on each E_j both endpoint distances are comparable to L.
Hence, uniformly in j and m,

    c L^(-d)<=K_0(x),K_y(x)<=C L^(-d),    x in E_j.  (MSN10)

We next check the complete denominator there. The endpoint
contribution is at most C L^(-d). The satellite at z_j contributes
at most C epsilon=C L^(-d). For the other satellites, the grid
spacing and the critical K-tail give

    sum_(k!=j) K(x-z_k)
       <=C (m/L)^d log(2+m),             x in E_j.   (MSN11)

For a direct count, the number of grid indices with index distance
between r and r+1 is at most C_d r^(d-1); each corresponding
kernel is at most C[(L/m)r]^(-d). Summing r^(-1) up to C_d m
proves MSN11, with the unit ball shift absorbed by the large
minimum spacing.

Multiplying by epsilon, the other satellites contribute at most

    C L^(-d)[m^d log(2+m)/L^d]
       =C L^(-d) O((log m)^(1-2d)).

This bracket tends to zero for every d>=1. Thus the complete
P=P_(mu_m), with no satellites deleted, satisfies

    P(x)<=C_* L^(-d),                      x in E_j, (MSN12)

with C_* independent of m. Meanwhile positivity and the fixed
unit-ball lower bound of p give

    Q_(mu_m)(x)>=epsilon p(x-z_j)>=c_* L^(-d),
                                                x in E_j. (MSN13)

Combining MSN10--13, integrating on the N disjoint unit balls,
and retaining the rest of the negative term's sign yields

    Neg(mu_m):=int K_0 K_y Q_(mu_m)/P_(mu_m)^2
        >=c N/L^d=c(log m)^(-2d).                    (MSN14)

Every tail and every other parent remains in P and Q. Restricting
the final nonnegative integrand to the disjoint balls is a valid
lower bound, not a redefinition of the observation or posterior.

By MSN7 and MSN14,

    A(0,L e_1;mu_m)
       <=C Phi_(d,beta)(m(log m)^2)
                                     -c(log m)^(-2d). (MSN15)

The first term is a negative power of m, possibly times a logarithm.
It is therefore negligible compared with the second term for
EVERY fixed beta>0. In particular, for sufficiently large finite m,

    A(0,L e_1;mu_m)<=-(c/2)(log m)^(-2d)<0.          (MSN16)

This proves MSN4 in every dimension and every stable order in
the stated range. No limiting infinite grid is used as a prior:
choose one sufficiently large finite integer m and keep it fixed.

## 5. A finite two-color counterexample

Fix one m satisfying MSN16, its finite L and mu_m. By Section 2,
choose a sufficiently small finite n>0 and set

    mu_0=mu_m,          mu_1=n delta_(L e_1),
    beta_source=delta_(0,0).

The literal derivative in this positive source direction is
strictly negative by MSN5. Both original colors have strictly
positive mass; the opposite color is mixed with an existing
positive color-zero atom at L e_1. This overlap is part of the
construction and must not be replaced by pure separated atoms.

The total prior mass can be normalized to one without changing
the sign: the Shannon face is homogeneous of degree one and
its source derivative is homogeneous of degree zero in the
prior. All parameters are finite and fixed when the derivative
is taken.

## 6. Equal positive source masses of both colors

The one-color result can be converted into a balanced positive
source without another sign assumption. Take the fixed two-color
prior from Section 5 and a translated copy at distance R, with
the two bits reversed. Add the corresponding translated,
bit-reversed source to beta_source. The new source has one unit
of each color, and the new prior has equal total color masses.

As R tends to infinity, each source derivative converges to its
original negative value. Here is a full-tail justification.

Within either fixed cluster the two colored critical potentials
are globally comparable, because both are compact positive
priors and K obeys MSN1. The bit-reversed cluster has the reciprocal
ratio bounds. Their sums therefore keep each posterior color
fraction uniformly away from zero and one, independently of R.
This bounds the logarithm in the source derivative by a fixed
constant against its probability face p_source.

The rational source terms are

    K_source[Q/P-Q_i/P_i].

Since the source's own positive atom remains in the prior,
K_source/P and K_source/P_i are uniformly bounded by its inverse
mass. For face densities of the same cluster, pointwise
convergence and these integrable bounds apply. For densities
from the translated cluster, translate the integration variable
with that cluster: the distant source kernel tends to zero,
the local denominator is positive, and the same inverse-mass
bound dominates by the fixed translated face density.
Dominated convergence pays all original tails.

Thus the sum of the two source derivatives tends to twice the
negative derivative of Section 5. It is strictly negative for
some sufficiently large finite R. This gives a compact balanced
prior and a compact positive source with equal nonzero masses
of both bits. It remains a static calibration, not an assertion
about an actual native source chronology.

## 7. The finite compensated Shannon functional also fails monotonicity

For the exact stable family, let D_a^log be its finite centered
Shannon discrimination and let V_log=M H(c_1) be the entropy
of the prior's color fraction, multiplied by its mass. The
dimension-independent calculation in SSN Section 7 gives

    a partial_a D_a^log=B_a^log-V_log,
    C_(a,b)^log=log(b/a)V_log+D_b^log-D_a^log
                            =int_a^b B_r^log dr/r>=0. (MSN17)

Finiteness follows from the critical-kernel shift bounds and
the compact-prior posterior-ratio bounds, as in NCD/SSN.
Equivalently C is the finite integral of the nonnegative
difference of the two unscaled output entropy densities.

For the fixed finite prior/source constructed above, its face
source derivative is continuous in reference age on a compact
positive neighborhood of one. The endpoint atoms give the
same uniform kernel-ratio domination as Section 2; stable
face densities have a common integrable tail on that interval.
Its strict negative value therefore persists on [1,1+delta]
for some delta>0. Differentiating the finite age integral gives

    d_(beta_source) C_(1,1+delta)^log<0.             (MSN18)

This applies also to the balanced construction of Section 6.
Positivity of C and fixed-prior discrimination contraction
therefore do not imply monotonicity under positive sources.

## 8. Provenance, dependencies, and exact scope

The independent-route worker identified robust negative mixed
Hessians numerically and supplied the useful F/Hessian formulation.
The lag worker derived a four-atom macroscopic Cauchy calibration
and then proposed the many-light-satellite bound. The independent
worker concurrently derived and checked that same many-satellite
mechanism, with the logarithmic spacing schedule. Root generalized
the grid to dimension d and identified the uniform choice
L=m(log m)^2 used above. The complete full-tail proof and source
integration were written here by the lag worker.

Thus this is a collaborative derivation, not three independent
blind discoveries. A subsequent audit should disclose that
provenance. The earlier numerical examples motivated the search;
no computed sign is a premise of MSN1--18.

Exact inherited inputs are KCO v2,
7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e; NCD v1,
e4e6ca1c76dbb39b1dc7b9ac3211eaeaa1db77e0; RKP v1,
d2e192bdf1acc218c770f314434f07260a7b53a8; and SSN v1,
f4e679dec4d6639b1a59ac38cb424c19f0a45554.
The core new counterexample uses only MSN1 and finite positive
measures, so it does not inherit SSN's p/K integrability restriction.

The original target is still open. MSN rules out one universal
positive-source repair at every reference order; it does not
disprove a signed estimate that uses genuine original chronology,
physical negative work, or a different mathematical potential.

