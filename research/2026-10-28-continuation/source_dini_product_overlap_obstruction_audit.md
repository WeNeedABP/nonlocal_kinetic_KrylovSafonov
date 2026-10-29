# Independent audit of the Dini/product-trace obstruction

Date: 2026-10-28. Auditor: `/root/source_geometry/anomaly_audit`.

**Verdict: NO_GAP_FOUND** for DPO1--DPO5 of
`source_dini_product_overlap_obstruction.md`, at reviewed Git blob
`d055ef1b83802dcd8a00f1223886f12fcf00266c`.

The exact scoped conclusion is an analytic obstruction to a vanishing
mollified cross-density product estimate. The construction is not a
nonconstant-rank example, does not have the stable source, and is not
a counterexample to an unrestricted L1 geometric argument or the
original Holder target. Its stationary realization has zero velocities
and constant ranks. No full-support claim is made.

## 1. Geometry and density exponents

For each n, the centers are q_n and q_n+r_n/4, where

    q_n=2^(-n),       m_n=4^(-n),
    r_n=16^(-n)=m_n^2,       ell_n=r_n/100.

The two same-index intervals have edge-to-edge separation

    r_n/4-ell_n=(1/4-1/100)r_n=6r_n/25.

Intervals of different indices are much farther apart. For k>n,
every k-th interval lies to the left of
`q_n/2+(1/4+1/200)r_n/16`, whereas every n-th interval lies to the
right of `q_n-r_n/200`. Since `q_n/r_n=8^n>=8`, their separation
exceeds r_n/5. For k<n one applies the same comparison with the smaller
index k; the resulting bound exceeds r_k/5>=r_n/5. This also proves
pairwise disjointness. The only accumulation point is zero, at distance
at least `q_n-r_n/200>r_n/5` from either n-th interval.

Consequently every x in either n-th interval has distance at least
`d_n=r_n/5` from the opposite closed support. The two closed supports
can share their zero-mass accumulation point zero, but their measures
are mutually singular and have no atoms there or elsewhere.

Each interval has its stated mass m_n, so each color has total mass
`sum_n 4^(-n)=1/3`. For p>=1, disjointness gives

    integral rho_i^p
      =sum_n (m_n/ell_n)^p ell_n
      =100^(p-1) sum_n m_n^p r_n^(1-p)
      =100^(p-1) sum_n 4^[n(p-2)].

This is finite exactly for p<2. Since the two colors' density supports
are disjoint, the same conclusion holds for rho_0+rho_1. All measures
are supported in a fixed compact interval, for example [0,1]. Thus
the integrability and mutual-singularity assertions are verified.

## 2. All subcouplings have the logarithmic budget

Let gamma be any nonnegative finite measure whose first and second
marginals are dominated by mu_0 and mu_1. Except on a gamma-null set,
its first coordinate belongs to a unique I_n^0 and its second coordinate
belongs to the opposite support. The geometric bound therefore gives

    log_+(1/|x-y|)<=log(5/r_n)

on that portion of the coupling. Its gamma mass is at most m_n, by
first-marginal domination. Hence

    integral log_+(1/|x-y|) dgamma
      <=sum_n m_n log(5/r_n)
      =(log 5)/3+(4 log 16)/9 < infinity.

This uses neither independence nor an optimal choice of coupling, and
does apply to all subcouplings. The possible common support point
zero has zero marginal mass, so it introduces no hidden diagonal
contribution. Restrictions of either marginal only reduce the class
of allowable couplings.

## 3. Classification error and its Dini integral

For definiteness, normalize the joint tagged law by

    P(I=i,X in dx)=(3/2)rho_i(x)dx.

This gives tag probabilities one-half and total probability one.
The nearest-closed-support classifier is Borel: its decision is a
comparison of the two continuous distance functions, with any Borel
tie convention.

If X lies in I_n^i and an observation displacement has magnitude
strictly less than d_n/2, its distance to the correct support is less
than d_n/2, and its distance to the other support is greater than
d_n/2. Classification is therefore correct. This proves the claimed
upper bounds on the optimal risk D(r), since the optimal risk is no
larger than the risk of this particular classifier. Under the displayed
normalization the two-color sum can, for example, use constant C=3:

    D(r)<=3 sum_n m_n 1_{r>=d_n/2}

for noise supported in [-1,1], and

    D(r)<=3 sum_n m_n P(|Z|>=d_n/(2r))

for independent standard Gaussian noise. For the bounded-noise bound,
only the displacement bound is needed.

For the bounded-noise model, Tonelli gives

    integral_0^1 D(r) dr/r
      <=3 sum_n m_n log(2/d_n)<infinity.

For Gaussian noise, the exact change of variables u=d_n/(2r) gives

    integral_0^1 P(|Z|>=d_n/(2r)) dr/r
      =integral_(d_n/2)^infinity P(|Z|>=u) du/u
      <=log(2/d_n)+integral_1^infinity P(|Z|>=u) du/u.

The last integral is finite by the Gaussian tail; alternatively its
finiteness follows from the finite first moment and 1/u<=1 for u>=1.
Summation is again paid by `sum m_n(1+log(1/d_n))<infinity`.

Finally, if p is a binary posterior probability, then

    (1/2)min(p,1-p)<=p(1-p)<=min(p,1-p).

Taking expectations verifies the asserted equivalence of the Bayes
error and posterior-variance Dini conclusions, up to absolute constants.
Only upper bounds are claimed; no unjustified exact risk asymptotic
is used.

## 4. The cross-density product really fails to vanish

For x in I_n^0 and y in I_n^1,

    |x-y|<=r_n/4+ell_n=0.26 r_n.

If phi is nonnegative and continuous and strictly positive on
[-1/2,1/2], then

    c_phi=min_(|z|<=1/2)phi(z)>0.

Tonelli and the single same-index rectangle consequently give

    integral rho_0(x)(phi_(r_n)*rho_1)(x) dx
      >=(c_phi/r_n)
          [integral_(I_n^0)rho_0][integral_(I_n^1)rho_1]
      =c_phi m_n^2/r_n=c_phi.

This lower bound uses only the stated local positivity of the
mollifier; extra pairs contribute nonnegatively. Constant probability
normalization changes only the fixed positive constant. Meanwhile the
ordinary pointwise product rho_0 rho_1 is zero. Thus no L1 convergence
of the displayed mollified product to that zero product is possible.

For standard bounded mollifiers each finite-scale expression is finite,
because the two densities are in L1. Finiteness is not needed for the
lower bound itself. The obstruction is compatible with both densities
being in every Lp strictly below two, since the missing endpoint
duality is precisely where the constructed series ceases to converge.

## 5. What the obstruction does and does not certify

The same fixed example has a uniform all-subcoupling logarithmic
bound, a Dini-integrable classification error, and every subcritical
Lp norm finite, while its cross-density product stays bounded below
on a sequence of scales. Those properties alone therefore cannot
force that product to vanish. Any proposed quantitative vanishing
bound using them with finite constants must fail on this example.

In the stationary realization the actual rank derivative is zero.
The failure concerns a positive product estimate used to pay a
commutator; it does not show failure of the actual rank trace after
all cancellations or geometry are taken into account. No statement
about unrestricted L1 rank nonconstancy follows from the construction.
The note's stable-source and full-support limitations are correctly
retained.
