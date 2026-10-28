# Independent audit of logarithmic transport and Dini label blur

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `rank_log_transport_dini_label_blur.md`, blob
`77bbb229a15e1a8fba87e97ccff2d449c7209c28`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent separate-agent full read
and analytic reconstruction of LDB1--LDB4. The complete SCL note was read to
check the exact input and application scope. No optimizer existence theorem,
numerical experiment, or formal proof assistant was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The abstract implication from a uniform
bound for every same-time subcoupling to Dini-integrable noisy binary Bayes
risk and posterior variance; measurable finite hierarchical matching; fixed
shifted grids; weighted-law and domination consequences. SCL's derivation
from the sharp-failure family is an imported hypothesis, not a fresh audit
of all its upstream construction. No Shannon-entropy Dini bound, CDF-rank
trace, communication theorem, or unrestricted Holder conclusion is obtained.

**VERDICT: NO_GAP_FOUND** within this scope.

## Exact quantifiers and measurable kernels

The finite measures are `dt mu_i(t,dx)` on the same bounded physical-time
interval. Their kernels have finite total mass for almost every time; they
may be set to zero on the null set where this fails without changing any
statement. Every coupling constructed below is disintegrated against that
same `dt`. Physical times are never mixed.

The assumption must bound every nonnegative subcoupling with marginals
dominated by the two given measures. A bound for the independent coupling,
or for one chosen coupling, would not control the hierarchical matching.
The SCL2.1 input has exactly the required universal quantifier.

The partitions `theta+2^(-n)(k+[0,1)^d)` are nested for each fixed
`theta`: every coarse cube is a union of its `2^d` children. Keeping the
same physical translate at all levels is essential and is exactly what
the source does. The fixed half-open convention gives a unique cell to
every point, including points on boundaries.

## Most fragile step: one coupling saturates all finite levels

Fix `N` and `theta`. In every finest-level cube with tag restrictions
`alpha,beta` of masses `a,b`, put the product coupling

    min(a,b) (alpha/a) tensor (beta/b)

when both masses are positive, and zero otherwise. Its marginals are
dominated by those restrictions. Subtract them. At least one of the two
remaining masses is zero, so that cube contains residual mass of at
most one tag.

Now perform the same operation on the residual restrictions in each
parent. A new pair cannot have both endpoints in one child: that child
has only one residual tag. At the end, the parent itself has residual
mass of at most one tag. Induct upward to level zero.

For any cell `Q` at any visited level, all matching done inside it before
moving to its parent consumes precisely its smaller original tag mass.
After that stage, only one tag remains in `Q`; every later pair with
both endpoints in `Q` therefore has zero mass. Consequently the total
coupling satisfies simultaneously

    gamma_(N,theta),t(Q times Q)=min(mu_0(t,Q),mu_1(t,Q))

at every level `0,...,N`. Every marginal unit is subtracted when spent,
so the sum of all pairs is a subcoupling. There are finitely many levels
and countably many cells. Restriction, integration, division on the set
of positive masses, and countable nonnegative sums preserve kernel
measurability. This also holds jointly in `theta,t` because membership
in a translated half-open cube is Borel in those variables.

## Logarithmic cost pays the entire scale sum

The common-cell indicators for a pair form a prefix, possibly empty.
If their last level is `m`, then `|x-y|<=sqrt(d) 2^(-m)` and their
number is `m+1`. Thus

    sum_(n=0)^N 1_(same level-n cell)
      <= 1+log_2(sqrt(d))+log_+(1/|x-y|)/log(2).

This is valid when `|x-y|>=1`, when no cell is shared, and on the
diagonal in the extended sense. Finite assumed logarithmic cost rules
out diagonal mass for the constructed subcoupling. Integrating against
this single coupling proves LDB2.4 with coupling mass at most `M`
(indeed at most `M/2`). The nonnegative scale sums increase with `N`,
so their uniform bound passes directly to the infinite sum. No
subsequence or limiting coupling is needed.

## Random-grid classification and the Dini integral

At a fixed level, label each original cell by the majority of its two
masses, with a deterministic tie rule. This classifier is measurable
jointly in shift, physical time, and observation. If the original point
and noisy observation lie in the same cell, its error is paid by that
cell's original minority mass. The remaining error is paid by the total
boundary-crossing event. Bayes optimality gives LDB3.1 even for unequal
total tag masses.

For `r=2^(-n)`, a uniform shift in `[0,1)^d` is uniform modulo `r`
in each coordinate. A boundary separates two coordinate values with
probability `min(1,|x_j-y_j|/r)`. The union bound and independent
noise yield the error term `M E|G|_1 h 2^n`.

For `4^(-(n+1))<h<=4^(-n)`, the source uses the same level `n`.
These intervals partition `(0,1]`; each has logarithmic length `log(4)`.
The integrated crossing term is `(3/4)2^(-n) M E|G|_1`.
Summing gives exactly `(3/2) M E|G|_1`, while the impurity terms are
paid by the summable scale budget. This proves LDB1.3. No regularity,
density, moment, or compact support of the original spatial measures
has entered.

## Variance, bounded correlations, and the weight restriction

Writing `p=f_1/(f_0+f_1)`, one has pointwise

    (1/2) min(p,1-p)<=p(1-p)<=min(p,1-p).

Multiplying by total density and integrating proves the variance Dini
bound. For a jointly measurable bounded variable `A`, conditional
Cauchy--Schwarz gives `|Cov(I,A)|^2<=Var(I) Var(A)<=K^2 p(1-p)`.
This remains valid for a jointly measurable family depending on the
smoothing scale; it does not require the same `A` at every scale.

In SCL, the input occupations contain `W(V)=(1+|V|)^(-d-sigma)`.
This factor survives every argument. If new tagged occupations are
dominated by `A` times those measures, dividing each new subcoupling
by `A` proves the new budget `A C_L`. Unweighted measures restricted
to `|V|<=B` satisfy this domination. Whole-path restrictions also give
legitimate dominated occupation measures for this abstract statement;
their lack of adaptedness is harmless here, but this does not give
them an actual killed forward equation.

There is no uniform domination for the unweighted full-velocity law
without further input. Nor does variance control Shannon entropy,
whose small-posterior factor has an extra unbounded logarithm.
The source states both limitations. No material gap or required repair
was found.
