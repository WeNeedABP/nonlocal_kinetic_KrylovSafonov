# Audit of the Gaussian negative-power mixed mean

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/potential_gaussian_negative_power_mean_and_source_weight.md`,
exact **c46c4a470a84fe00deda88d3d81a9c27f2b8c405** (HGM37).
Verdict: **NO_GAP_FOUND in H1--H4, the sharp exponent relation,
and the explicitly scoped same-prior source interface**.

The complete note was read. I independently opened the primary
paper by Barthe and Wolff, *Positivity improvement and Gaussian kernels*,
C. R. Math. 352 (2014), 1017--1021, and checked the Examples
statement on printed page 1018:
<https://www.numdam.org/item/CRMATH_2014__352_12_1017_0.pdf>.
The paper states Gaussian reverse hypercontractivity with the exact
coefficient (1-a)/(1-b), including negative exponents. The application
here uses bounded positive functions, so its integrability assumptions
are satisfied. Exponent zero is reached by continuity.

I proposed the H6/H9--H11 source identities in parallel and later
recorded them in NRV37. Their formulas were rechecked, but this
audit does not claim independent authorship or independent discovery
of those shared contributions. Its principal independent check is
the primary theorem and the Gaussian mixed-mean application.

## 1. Exponents, norm powers, and inequality direction

For r>0, the standardized Gaussian pair X=(Y+W)/sqrt(s+r),
Z=W/sqrt(r) has correlation rho=sqrt(r/(s+r)). With q<0,
b=1/q and a=q_r/q satisfy b<a<1. Direct substitution gives

    (1-a)/(1-b)=r/(s+r)=rho^2.

The conditional Gaussian operator in the primary theorem is
therefore EXACTLY the expectation over the original Y, given W.
Its output b-norm is the q-th power of the left side of H2,
and the input a-norm is the q-th power of its right side.
Taking the power 1/q reverses the inequality. This proves H2
with the stated upper-bound direction, without a new Gaussian
posterior or a second observation kernel.

For r=0, q_r=q and H2 is an identity, so the endpoint does not
need an application of hypercontractivity with input exponent one.
When q_r=0, the finite positive bounds allow ordinary norm
continuity to the geometric mean.

## 2. Sharpness and the power-decision specialization

For v(x)=exp(a.x), direct Gaussian integration gives BOTH sides
of H2 equal to exp[a.z+(q s+r)|a|^2/2]. Truncating a.x above
and below gives admissible bounded functions; Gaussian exponential
moments dominate the limits. A strictly smaller right exponent
would strictly lower its power mean for this nonconstant test,
so the exponent relation is sharp in the stated sense.

For q=1-k, the displayed exponent is q_r=1-k s/(s+r).
The condition r<=s(k/alpha-1) is precisely q_r<=1-alpha.
Monotonicity of power means then gives H3. Its endpoint equality
and additional variance scale of order s/p at fixed c>1 are
correct. A fixed-ratio stable variance band there has mass of
order p^(sigma/2)s^(-sigma/2), but this alone is not a current
comparison.

## 3. Exact source use and retained restrictions

Unpaired minimization in H4 occurs at
u'=u(B/B_w)^(1/(k-1)). Substitution gives exactly the displayed
factor p(k-1)u^kB and its negative receiving mean. Thus an
UPPER bound from H3 gives the required LOWER bound for that
negative term. The true cap and paired source only improve this
relaxed minimum, but their useful reserve may be lost if they
are discarded in a later argument.

The amplified source factor is u^kB^(k/(k-1)), not the old
entropy density. H8 follows from Jensen; its actual Fubini
integration produces the stated R_i^Delta, not an independently
chosen law. H10 and H11 retain their additive and low-feature
scope. H6 uses the actual Euler-tilted Gaussian, and H2 has not
silently changed GFI into an inequality under that tilt.

The note does not claim that the remaining base/source terms or
the changed-decision copy are paid. It also keeps the possible
loss of the central reflection resource explicit. No correction
requested in the stated scope.
