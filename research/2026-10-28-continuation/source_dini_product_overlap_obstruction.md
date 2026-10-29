# Dini label uncertainty does not pay the cross-CDF product trace

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: elementary analytic obstruction; no assertion of an admissible kinetic
stable counterexample. It tests exactly the product estimate used in RCD/RLD.

## DPO1. Statement

There are finite mutually singular measures mu_0=rho_0 dx and mu_1=rho_1 dx
on a fixed compact interval such that:

1. rho_0+rho_1 belongs to every L^p, 1<=p<2; both measures are nonatomic.
2. Every subcoupling gamma with marginals bounded by mu_0 and mu_1 obeys

       integral log_+(1/|x-y|) dgamma(x,y) <= C.        (DPO1.1)

3. If an initial tag I is observed through X+rZ, with bounded uniform noise
   or independent standard Gaussian Z, its optimal classification error D(r)
   satisfies

       integral_0^1 D(r) dr/r < infinity.              (DPO1.2)

4. For any nonnegative continuous mollifier phi positive on [-1/2,1/2],
   phi_r(z)=r^(-1)phi(z/r), there is a sequence r_n decreasing to zero with

       integral rho_0(x) (phi_(r_n)*rho_1)(x) dx >= c>0. (DPO1.3)

Thus even the conjunction of strong logarithmic subcoupling separation,
Dini label uncertainty, and every subcritical L^p density estimate does NOT
imply the vanishing product trace needed by the direct cross-CDF argument.
The example is stationary in time if desired. It then has zero velocities,
zero crossings, and constant ranks. It does not disprove label exclusion
for persistent stable noise, nor the possibility of a different L1 rank
argument. Full support is not imposed in this analytic countertest.

## DPO2. Construction and density integrability

For n>=1 set

    q_n=2^(-n),  m_n=4^(-n),  r_n=16^(-n)=m_n^2,
    ell_n=r_n/100.

Let I_n^0 be the interval of length ell_n centered at q_n, and let I_n^1
have the same length and center q_n+r_n/4. Define

    rho_i(x)=sum_(n>=1) (m_n/ell_n) 1_(I_n^i)(x).

All the intervals are pairwise disjoint. The distance between the two
intervals with index n is (1/4-1/100)r_n=6r_n/25. Distances to intervals
with different indices are larger than r_n/5. Consequently every point
in I_n^i has distance at least d_n=r_n/5 from the entire opposite support
(the only additional support point from accumulation is zero, which is
also farther away).

The total mass of each color is sum m_n=1/3. Disjointness gives

    integral rho_i^p dx
       =100^(p-1) sum_n m_n^p r_n^(1-p)
       =100^(p-1) sum_n 4^[n(p-2)].                   (DPO2.1)

This is finite precisely for p<2 among p>=1; at p=2 every summand is the
same positive number. Constant normalization turns mu_0+mu_1 into a
probability measure, without affecting any conclusion.

## DPO3. Uniform logarithmic subcoupling bound

For x in I_n^0 and any y in the opposite support,

    log_+(1/|x-y|) <= log(5/r_n).

Hence every subcoupling gamma in DPO1 satisfies

    integral log_+(1/|x-y|) dgamma
       <= sum_n m_n log(5/r_n) < infinity.           (DPO3.1)

The estimate is uniform over ALL subcouplings, not merely the independent
product coupling. It also holds after restricting either marginal.

## DPO4. Dini classification risk

Use the classifier that assigns an observation to a nearest of the two
closed spatial supports; choose either tag in a tie. A Borel version is
obtained by comparing the two continuous distance functions. If X belongs
to I_n^i and the noise displacement has magnitude less than d_n/2, this
classifier returns i. For uniform noise supported in [-1,1], therefore,

    D(r) <= C sum_n m_n 1_{r>=d_n/2}.

For standard Gaussian noise,

    D(r) <= C sum_n m_n P(|Z|>=d_n/(2r)).             (DPO4.1)

Here C is only the fixed total-mass normalization. Tonelli and the change
of variables u=d_n/(2r) give

    integral_0^1 P(|Z|>=d_n/(2r)) dr/r
       =integral_(d_n/2)^infinity P(|Z|>=u) du/u
       <= log(2/d_n)+C_G.                            (DPO4.2)

The Gaussian tail makes C_G finite. Both noise models thus satisfy
DPO1.2 because sum_n m_n(1+log(1/d_n))<infinity.

For a binary posterior p, the posterior variance p(1-p) lies between
one half of min(p,1-p) and min(p,1-p). The same Dini conclusion therefore
holds for the posterior-variance convention for label uncertainty.

## DPO5. Nonvanishing product trace

For x in I_n^0 and y in I_n^1 we have |x-y|/r_n<=0.26<1/2. Write
c_phi=min_(|z|<=1/2)phi(z)>0. Then

    integral rho_0(x)(phi_(r_n)*rho_1)(x) dx
       >= (c_phi/r_n) mu_0(I_n^0)mu_1(I_n^1)
       =c_phi m_n^2/r_n=c_phi.                      (DPO5.1)

Pointwise rho_0 rho_1=0. Nevertheless the mollified cross product does
not converge to its pointwise value in L1. This is exactly the otherwise
unpaid term after localizing both populations' velocities in RCD3/RLD3.
No bound in terms of D(r) tending to zero can control that product using
only the L1 mass or all subcritical Lp norms without an additional
concentration modulus strong enough to exclude this example.

## DPO6. Consequence for the current research interface

This countertest leaves two useful routes open:

- exploit actual persistent stable source identities to prevent the paired
  density concentrations in DPO2, or control their rank contribution;
- avoid the product trace using ordered-flow geometry or another pathwise
  chain rule. The separate L1 ordered-flow criterion is such a positive
  result under an explicit geometric premise.

It does not justify multiplying occupation equations by a singular-support
indicator, conditioning a compensator on a future density event, or treating
ordinary L1 mass density as a dual-integrability patch.
