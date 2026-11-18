# Root audit of COV30: actual initial coarse overlap

Date: 18 November 2026. Reviewed source: COV30 v1, blob 38ceb7b2788b0348e88bba839ddf20e18cf11c2b.
Verdict: NO_GAP_FOUND in the stated initialization theorem.

I read the complete COV note and checked the original CPB input: it allows a prescribed compact tagged law with E|U_alpha(0,Z0)-I| at most C alpha on any fixed finite strip. Therefore its positive folded-height moment has the required bound. The common law is chosen on the whole fixed future strip, before varying the observation horizon. This does not condition on future survival or replace an evolved prior by an initial one.

The kinetic shear in (x+Tv,v) is retained. The exact Gramian standardization makes a fixed compact initial signal uniformly small when the fixed horizon is sufficiently large, while the Gaussian amplitude remains the structural small DFG amplitude. On a fixed standardized output core the Gaussian likelihood ratios are uniformly close to one. For the rare-Poisson convolution, the uniform gradient bound and the positive lower density on that fixed core give the same conclusion; the first moment of the standardized seed is sufficient. The order of choices is core radius and tolerance, then fixed horizon, then alpha.

The observed conditional positive-height mean is bounded by the original unnormalized moment divided by a color mass bounded below. No uniform conditional moment is inferred outside that core. Since the shifted power is convex and decreasing in height, replacing H by H_+ and applying Jensen both give a LOWER bound. On the three weighted slots, Minkowski and the product constraint give
F_shift^(1/m) >= R_raw^(1/m) - (C/A)[(1-p)P]^(1/m).
Both posterior colors are bounded below on the core, so R_raw/P is uniformly positive for 0<p<=1/3. Bernoulli's inequality then gives the stated relative loss C m/A, uniformly in p and m.

The integral lower bound follows from the core mass and monotonicity/homogeneity of the raw risk. A fixed m/A=c can consequently be chosen small enough once, followed by an arbitrarily smaller structural p. VHP's arbitrary rare-height first-moment example does not satisfy the bounded-core posterior hypothesis and does not refute this result.

Deleting an o(1) initial mass is legitimate only when the actual law is initialized with that filtered input; a separately retained initial secant cannot be erased. COV states this distinction. The exact-anchor specialization needs the actual common-time sharp anchors, as explicitly stated; the main compact-ensemble theorem does not depend on that specialization.

No conclusion is made about evolved conditional heights, the small-mark physical comparison, the actual mixed height/noise current, or fine-face deaths. The estimate closes a coarse initialization obligation only.
