# Independent audit of scalar-cutoff path coupling and its information gate

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
Source: `cutoff_scalar_gaussian_coupling_information_gate.md` (CGC),
git-blob hash `fe3e82a7093c4f980454328660985c64c3699ccb`.
Verdict: NO_GAP_FOUND in the actual coupling, Gaussian-information bound,
and explicitly conditional closure criterion. The missing cutoff-uniform
classifier is not supplied by this audit.

## ASG1. Actual large-jump independence and drift

Under CGC1.1 the restriction of the ACTUAL jump measure to |w|>delta
has deterministic finite compensator. Its exponential martingale for
bounded deterministic mark/time functions is integrable on a fixed
horizon, since its absolute value is bounded by a deterministic finite
exponential. Conditioning at the start of an interval gives the Poisson
characteristic functional and independent future increments in the
retained filtration. This proves independence from the initial tag and
phase. It does not assert independence from the original future small
martingale, and the source correctly avoids that assertion.

The decomposition into the finite raw large-jump sum and compensated
small-jump martingale is exact: only the annulus delta<|w|<=1 would change
the truncation drift, and its absolutely convergent integral is zero by
evenness. No full large-mark first moment is needed. The small-martingale
second moment is bounded by the integral of |w|^2 over |w|<=delta, namely
the displayed constant times T delta^(2-sigma).

Adding an independent scalar small-jump martingale completes the retained
Poisson large jumps to a literal scalar stable Levy process, independent
of the initial tagged phase. Doob's inequality applied only to the two
small martingales proves the velocity error. The transport identity
gives the T^2 factor for its squared position error. Infinite moments
of the shared initial state or shared large jumps cancel from these
differences; none is used implicitly.

## ASG2. Tagged observation and positive scalar risk

Conditional on the coupled paths, the same bit and the same sampled time,
the two observation laws differ only by translation of a Gaussian with
scale h. Its total variation distance is bounded by
C min(1,|Delta X|/h). Mixing conditional laws and applying Cauchy--Schwarz
therefore proves CGC2.1 with the time coordinate and tag retained.
Every binary-classification loss lies in [0,1], so infimizing over the
same Borel classifiers preserves the total-variation Lipschitz bound.

For the scalar reference, the position noise is the stochastic integral
of (t-s)dL_s. Its exponent is exactly
c c_(d,sigma)t^(1+sigma)|xi|^sigma/(1+sigma). The isotropic stable density
is strictly positive everywhere for t>0, by positive Gaussian
subordination. Each tagged marginal, whatever its initial probability,
is a positive mixture of translates of that density. Thus the integral
of the minimum of the two tagged densities is strictly positive on a
positive buffered time interval. With compact initial phases and fixed
positive tag masses, a compact spatial ball and the minimum of the stable
density on a compact time/shift set give the stated uniform lower bound.

Adding independent Gaussian noise cannot decrease the optimal
classification error. The source's risk here is the 0-1 Bayes error.
OLU uses conditional-variance risk; for two subdensities these satisfy

    p0 p1/(p0+p1) <= min(p0,p1) <= 2 p0 p1/(p0+p1).

Therefore the inherited OLU/DLS rate applies to CGC's convention after
absorbing only a factor two into its constants.

## ASG3. Exact cutoff gate and common-tag countertest

The criterion delta^(1-sigma/2)/h_delta->0 and risk->0 contradicts the
positive scalar risk by the preceding joint-law comparison. No density
of the non-scalar law is used. The existing exponential-in-delta^(-sigma)
classifier bound cannot establish this criterion: making the coupling
error vanish forces s=log(1/h) eventually below
(1-sigma/2)log(1/delta), whereas that is too small for the displayed
exponential prefactor. This is a failure of the AVAILABLE bound, not a
lower bound on the true information risk.

For each fixed cutoff, equivalence of the finite-rate changed path law
to the same original tagged limit preserves one exact Borel chi on
dt times path space and preserves the initial tagged probability.
This does not imply closure of chi under cutoff weak limits. The static
circle construction verifies that caveat: rational and irrational-shifted
rational supports are disjoint and dense; the positive q_i component
makes every approximant equivalent to its fixed carrier measure; the
grid part has O(1/N) transportation error to Haar; and wrapped Gaussian
smoothing with Nh_N->infinity kills its nonzero Fourier modes at multiples
of N. Its Bayes risk therefore tends to one half despite the common exact
tag before smoothing. It is correctly labeled non-kinetic.

The genuinely remaining obligation is information robustness at an
observation scale larger than the paid path-coupling error, or direct
communication at one fixed cutoff. CGC establishes the probability-law
comparison side with no state-Markov, phase-density or first-moment
assumption.
