# Independent audit of the slow nonkinetic noisy-tag construction

Date: 2026-10-29. Reviewer: `/root/coupling`.

**Verdict: NO_GAP_FOUND within the stated nonkinetic scope.** This is
an internal mathematical audit, not a formal verification. It supplies
no kinetic spatial tag, common classical field, or counterexample to
the exact Holder target.

## ANQ1. Frozen sources and scope

Candidate read in full:

- `root_nonkinetic_slow_tag_resolution.md`, Git blob
  `4539208fe60384a7483358e367861722c9667547`.

Inherited input read in full for this audit, from its finite-shell
construction through the first-reset argument:

- Section titled **A nonkinetic warning about arbitrary martingale
  laws** in `../2026-10-28/manuscripts/all_order_kinetic_compactness.tex`,
  Git blob `de4537743958d9bcd5c4b2971a7469c1bfc03243`.

The audit concerns NQR1--6, conditional on no unmentioned strengthening
of their conclusions. In particular the two finite approximating
branches have different coefficients; the common Borel coefficient
exists only after the occupation-carrier gluing in the limit.

## ANQ2. Finite-shell minorization and risk continuity

The reference density in NQR2 is translation invariant and at least
lambda times the stable density. The remaining finite density is
nonnegative and bounded by the proposal density with total rate R_N.
One can construct this proposal clock independently of the reference
Levy process. On its no-proposal event, of probability exp(-R_N t),
the endpoint remains Haar when the initial state is Haar. Translation
by pi retains this exact reference and proposal upper bound.

Consequently both endpoint laws dominate exp(-R_N t)H. Gaussian
convolution preserves that domination. With joint tagged densities
p_i (including their one-half branch weights), the Bayes variance is
the integral of p_0 p_1/(p_0+p_1). This integrand is increasing in both
arguments and equals c/2 at (c,c), giving precisely
exp(-2R_N)/4 over the unit-length interval [1,2]. No uniform endpoint
regularity estimate is used.

For one added high shell, centered second differences give the uniform
smooth-test generator error C||phi''|| n^(sigma-2). The circle
embedding gives uniform drift and jump second-moment bounds, hence
tightness and stochastic continuity at fixed times of every limit.
Finite-shell well-posedness follows from the constant small-jump
process and a bounded continuous finite jump perturbation. Thus the
new H-start laws converge to the old H-start law. For a fixed strictly
positive blur, the wrapped Gaussian kernel is bounded and continuous;
the blurred tagged densities converge pointwise at regular times and
in L1 on the finite observation space. The map (x,y) -> xy/(x+y),
extended by zero at (0,0), is 1-Lipschitz in the sum norm. This proves
exactly the positive-blur risk continuity needed by the construction.

## ANQ3. Diagonal choice and the odd-frequency carriers

The inherited two-scale Fourier argument works along every sequence
of integers tending to infinity, hence also along odd integers. At
each step there are only finitely many old moment constraints and
finitely many old positive-blur risk constraints. Their individual
convergences therefore permit all of them, together with the required
frequency separation. No convergence rate is required.

The prescribed errors after stage N sum to
c_N sum_(k>=1) 2^(-k-2) = c_N/4. Therefore every H-start path limit
has risk at r_N at least 3c_N/4. Choosing r_N after c_N is known is
legitimate for any positive omega tending to zero, without a
monotonicity assumption. The same diagonal choice can defeat every
fixed logarithmic power: for fixed theta>0 and N>1/theta,
[1+log(1/r_N)]^(-theta) is bounded by the imposed power with exponent
1/N.

Oddness is essential and sufficient for the fixed translation used
here: each psi_j(v)=-cos(n_j v) changes sign under v -> v+pi.
The inherited second-moment bounds and dyadic Borel--Cantelli produce
disjoint Borel carriers with limiting averages m and -m. Both are
Haar-null, because the same averages tend to zero Haar-almost surely.
Thus no late choice of translation can invalidate the previously
imposed coarse-risk constraints.

## ANQ4. The constrained H-start limit is the post-reset limit

At each finite stage the first reset has fixed exponential law and
Haar post-reset velocity. The finite-stage strong Markov property and
flag-independent velocity generator imply that the entire shifted
future has exactly the H-start law whose risks were constrained in
NQR4. This identifies the relevant finite laws before taking limits.

Joint tightness of the stationary path, reset time, and shifted future
follows from their separate tightness. Work on local Skorokhod path
spaces and extract diagonally over finite horizons; the reset time is
finite almost surely. Under a joint Skorokhod representation, if a is
a continuity time of the shifted limit and S+a is a continuity time of
the stationary limit, then

    W_N(a) = V_N(S_N+a) -> V(S+a),

and also W_N(a) -> W(a). Both exceptions are countable for each
sample path. Hence W(a)=V(S+a) for almost every positive age. The
stationary limit has marginal mu and consequently zero occupation
outside its carrier on every bounded interval. This pathwise zero
occupation transfers to the shifted future, even though S is random.

The shifted limit starts at Haar: evaluation at time zero is
continuous on Skorokhod path space. Its martingale identities pass
directly from the H-start finite laws by uniform convergence of their
smooth-test generators to continuous limits. No assertion that the
limiting reset time is a stopping time is needed for this argument.
Its blurred risks are the same subsequential limits constrained in
ANQ3. Translation supplies the second branch with the corresponding
carrier and exactly the translated constrained law.

## ANQ5. Gluing, vanishing risk, and limitations

The glued coefficient agrees with the appropriate limiting generator
for almost every occupation time of each branch. Replacing the
coefficient therefore leaves every bounded smooth-test generator
integral and martingale identity unchanged. Its bounds and increment
evenness persist pointwise. Initial Haar mass outside the singular
carriers causes no problem, because a single initial time has zero
occupation measure.

Exact-state readability gives vanishing noisy risk: approximate the
tag in L2 of the joint finite time-state observation law by a bounded
continuous function. Uniform continuity then controls its change
under a Gaussian perturbation tending to zero, and the posterior
variance is bounded by that predictor's squared error. This is
compatible with the arbitrarily slow lower subsequences.

The construction disproves a universal quantitative noisy-tag modulus
for arbitrary actual laws of one nonkinetic Borel generator. It does
not prove such slow behavior for every singular-shell construction.
It provides no spatial transport, sharp-family field or vanishing
original jump energy. Applying its conclusion directly to OLU, NBM,
or the exact kinetic Holder problem would exceed the audited scope.
