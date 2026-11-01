# Independent challenger audit of the scalar heat gain

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `stable_diagnostic_one_dimensional_heat_gain.md`, Git blob
`49469018f184a147fbb85798ef24ab32e4470cb9`.
Outcome: **NO GAP FOUND in ODG1--ODG8 within the explicitly stated
finite-energy domains.** This verifies an auxiliary common-observation
inequality, not the kinetic target or the actual two-time application.

## 1. Estimator and Schur normalization

For a fixed q the posterior mean minimizes squared prediction error
among all measurable functions of the heat observation. The proposed
competitor G_(c q)r is such a function, even when the prior is singular.
Subtracting its source trace and translating yields exactly ODG4.

The kernel of the resulting quadratic form is positive and symmetric.
Direct rescaling of its three Gaussian factors and its q clock gives
degree -2d-2alpha. Acting on |z|^alpha therefore gives degree -d-alpha,
the same as w_alpha(y)|y|^alpha. Rotation invariance makes the quotient
a constant. At a fixed nonzero y the small-q exponential cutoff and
large-q power q^(-1-d/2-alpha/2) make this an ordinary finite integral.

The cutoff normalization is sound. Under its Gaussian representation,
y=sqrt(q)Y and z=sqrt(q)Z' with shared standard component Z_0. The two
homogeneous factors contribute q^alpha, leaving dq/q. For every Y!=0,

    integral_0^infinity [exp(-epsilon q|Y|²)-exp(-q|Y|²)]dq/q
       =log(1/epsilon).

The integrand is nonnegative, so Tonelli is applicable without invoking
any divergent homogeneous integral. This produces precisely the stated
coefficient E[(G_c |.|^alpha)(Z_0)²]/E|Z_0|^(2alpha); there is no missing
variance, factor of two, or normalization of the stable q measure.
The displayed weighted 2ab inequality is the ordinary positive-kernel
Schur argument and extends by absolute domination to finite-J fields.

## 2. Strictness at small c, including alpha<=1/2

Covariance-c convolution satisfies partial_c F=F''/2, so differentiating
its square indeed gives b'(c)=integral gamma F F''. Gaussian integration
by parts gives -E_c+integral gamma x F F', with the quoted signs.

For alpha>1/2, one may bound

    |F'_c(x)|<=C_alpha(|x|+sqrt(c))^(alpha-1)

by convolving alpha sign(x)|x|^(alpha-1), splitting the Gaussian
integral into the region near -x/sqrt(c) and its complement. The
negative exponent makes its square dominated near zero by
C|x|^(2alpha-2), which is integrable exactly in this range; Gaussian
decay controls infinity. This justifies the weighted L² convergence
needed in ODG8. The Gaussian moment recurrence then gives the negative
limit alpha(alpha-1)E|Z|^(2alpha-2).

For alpha<=1/2, F'_c converges pointwise away from zero to the same
singular derivative. Fatou therefore gives liminf E_c=infinity.
The moment integral of x²F_c² is uniformly bounded for 0<c<=1, so
Cauchy--Schwarz bounds the other term by C sqrt(E_c). Hence b'(c)
is strictly negative for all sufficiently small positive c. Continuity
b(c)->b(0) follows from the elementary polynomial bound on F_c, and
strict monotonicity on that interval gives b(c)<b(0). No derivative at
c=0 is presumed finite in the singular cases.

## 3. Energy domain, logarithmic representation, and cutoff debt

Finite original quadratic J permits Fubini, pointwise finite-J use of
the Schur inequality for m-almost every source, and finite algebra in
L<=lambda(L+B). The source correctly does not deduce a strict inequality
from infinity<=lambda infinity in the L=J=infinity case.

For fixed a>0 and original 0<=r<=C, the transformed ratio
(r-1)/(r+a) is bounded and has derivative (1+a)/(r+a)². Its denominator
measure is at most (C+a)m. Thus the displayed bound on its total
quadratic J is valid. Applying the scalar result before the positive
a integration avoids all problematic subtraction of infinite entropy
productions. The logarithmic representation supplies the common
constant; no new invariant prior is introduced.

At a finite upper q cutoff, algebra gives exactly
B_(0,Q)>=delta L_(0,Q)-J_(Q,infinity). The coefficient of the discarded
direct-energy tail is one, as stated. The bound for bounded raw color
retains its square amplitude and the mass. Nothing in the scalar proof
makes this debt uniform for recent-component ratios growing like 1/h.

## 4. Rank-one fibers and the dimensional countertest

Disintegration over the transverse coordinate is applicable to a finite
positive prior without an ambient density. A rank-one heat observation
preserves that coordinate exactly. On each conditional probability
fiber the ratio is the same specified raw field, and both numerator
and denominator undergo the same scalar observation. Finite total J
gives finite fiber J almost everywhere, so Fubini applies the scalar
constant uniformly. Rescaling a nonunit direction multiplies all full
clock energies by the same |e|^(2alpha) and preserves their ratio.

For d>=2 the distributional Laplacian of |y|^alpha is the positive,
locally integrable density in ODG7. Its asserted subharmonic sign and
the consequent failure of this specific smoothing estimator are valid.
The beta>alpha test pays the q=0 singularity with finite J, retains the
bounded large-q tail, and its stated smoothing has a common finite-J
dominating bound. This challenges the estimator only; it does not
challenge the Bayesian theorem for arbitrary higher-dimensional priors.

## 5. Interface to the directional physical clock

The scalar theorem concerns a common Gaussian variance, whereas DGC's
full endpoint variance Q_z(theta,q) depends on the incoming state.
It must not be identified directly with G_q on an incoming measure pair.
There is a uniform genuine common-Gaussian branch: put

    a=lambda^(1/alpha), b=Lambda^(1/alpha),
    eta=(lambda/Lambda)sqrt(a/b).

Then Q_z is in [a q,b q] and

    p_(z,theta,q)(r)>=eta gamma_(a q)(r).

Indeed gamma_Q/gamma_(a q)>=sqrt(a/b) for every r, since Q>=a q.
The residual is a normalized even nonnegative law after removing that
branch (unless eta=1, when the kernel is exactly the branch). This
recovers a common Gaussian observation on an explicitly retained
direction/clock/branch label. It does not identify a terminal incoming
pair before and after an earlier physical atom, nor pay a cutoff debt.
Those additional actual-law comparisons remain unproved.
