# Independent audit of conditional FCE with a resampled observation

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `lower_activity_resampled_clock_entropy_interface.md`,
Git blob `7ce97f41c6f293027e2f4f2507b995fe8b01ef0f`.
Verdict: **NO_GAP_FOUND in RCE1--4**, including the strict factor on
the bounded future-response information and the no-closure conclusion.

The independent auxiliary clock and observation seeds can be placed
in the initial sigma-field. They change no physical characteristic
and make the current observation Y measurable from the augmented
incoming history. Actual future C remains Poisson and independent
of that history. Tilting by alpha(H_s) changes only the incoming
history distribution, so it preserves these conditional facts.

The running payoff Q is bounded by K_l and is invariant under fresh
B/REST relabeling. The preserved conditional A compensator gives the
same conditional mean as the actual future birth sum. This is the
correct use of a bounded payoff: the raw future sum itself would not
have the asserted small-l pathwise bound.

Under the old tilted probability, the observed ratio is exactly
a(Y)+E_M[Q/alpha|Y,C], with a independent of C. The old marginal
is the SAME at every C. Taylor expansion at the clock mean and
psi''<=1/(1+a) give RCE4, including the factor 1/8 from the maximal
variance of a [0,K_l]-valued variable.

FCE applies conditionally on each augmented complete history to
T=1+A/alpha+Q/alpha. Since the mixing law of those histories given
Y is the same for every C, convexity of finite-measure entropy lets
one coarsen to Y. Its clock entropy is exactly the perspective label
gap: the added constant and the linear terms in psi cancel. A second
Taylor variance bound for x log x above 1+A/alpha gives RCE7 with
theta M K_l^2/8. No endpoint-conditioned Poisson theorem or current-
state Markov assumption is inserted.

When Q=0, the gap is zero for arbitrary bounded incoming ratio a.
For general Q, integrating psi'(a+u)=log(1+a+u) gives RCE8. Thus the
strict factor acts on the future response only; it cannot be applied
to the C-independent spatial entropy of the current recent cohort.
This establishes the precise benefit and limitation of resampling.
