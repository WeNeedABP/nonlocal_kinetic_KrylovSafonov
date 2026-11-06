# Whole review of the adaptive collision-side density budget

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSION: `adaptive_pair_collision_20261025.md`, Git blob `0106fcd51200a2e077af0f498736058dbf531d97`, APC1--3 in full.

VERDICT: NO_GAP_FOUND for the stated auxiliary certificate and conditional implication. The signed physical transport estimate is not proved.

PROVENANCE: The reviewer proposed the adaptive-radius exponent balance, read the entire resulting source, and independently reconstructed its killed-law, collision, and transport calculations. This is a whole review with overlapping derivation provenance.

## Reconstruction

The first-large-jump killing convention in APC1 is essential and is used consistently. Before killing, the retained even bounded jumps form a martingale with bounded quadratic-variation rate. Omitting the killing jump gives a square-integrable completion; the surviving second moment is bounded by that completion's second moment. In particular no first moment of a full stable overshoot is needed below order one.

For two independent surviving copies, the linear velocity-gap test has zero retained-jump generator. Its kinetic derivative is the nonnegative spatially mollified squared gap. The killing term has absolute value at most a bounded killing rate times the velocity gap, which is integrable by the second-moment bound. Endpoints are similarly controlled. Localization can be removed using the bounded-jump martingale moment bound. The exact convolution identity identifies half this pair quantity with int m squared times the posterior variance. The int m times variance term follows immediately from the global second moment. These facts verify the complete pressure budget for every stable order in the source's global reference-law scope.

Velocity collisions preserve m, so the adaptive radius is fixed during their derivative. The plateau-bump generator is strictly negative on a sufficiently narrow pair core by a retained annulus, and is bounded above elsewhere. The far fraction is at most a structural constant times S/r squared. With r=r_*(1+m)^(-theta) and theta(sigma+2)<=1, its total weighted source is bounded by C(m+m squared)S. This proves APC2.1 and its superlinear density power without assuming a core or a small far fraction.

For killing, differentiating B/m gives a nonpositive numerator-loss term and at most Q_* m J from the denominator. The adaptive-radius term is theta m squared Qbar r J_r/(1+m); boundedness of the smooth profile -z psi'(z) bounds it by C Q_* m. This proves the claimed bounded killing cost even if the original rate depends arbitrarily on the source velocity.

The integrated sign in APC2.3 is correct: E(T)-E(0) equals transport plus collision plus killing. Using the collision upper bound and 0<=E<=1 puts the unknown signed transport integral on the right of the density bound.

To check APC3 directly, differentiate E=int B/m under m_t=-(mb)_x, retaining B_r r_t. Splitting v=b+(v-b) and integrating the b B_x term cancels every b m_x and explicit spatial radius derivative. The remaining b_x coefficient is 2B/m-B_r r_m, which is exactly m[2J+theta m r J_r/(1+m)]. Replacing psi by 1-zeta then cancels the pure mass flux and gives APC3.2. No sign for this remainder follows from the pressure budget.

The convexity caveat is also valid: for a decreasing coherence bump, shrinking r along the ray m pi makes E(m pi)/m decrease whenever the posterior has suitable spread. A convex functional vanishing at zero must have a nondecreasing ratio along every positive ray. Thus the fixed-radius Gaussian Fisher identity cannot simply be reused.

## Limits

No correction was requested. The source treats the global law killed at a first large velocity jump, with bounded initial velocity. It does not include arbitrary physical-boundary killing, pay the signed adaptive transport, or derive projected Lq regularity. Its conditional implication is a concrete remaining interface, not a solution of the target.

## Additional whole review of APC4

The enlarged candidate `adaptive_pair_collision_20261025.md`, Git blob `0d5a7118bb3503df949ff6701e0022558b1fbf94`, adds APC4 without changing APC1--3. The reviewer also read APC4 completely. NO_GAP_FOUND for this explicitly conditional completion.

At theta=1/(sigma+2), APC2 plus the stated uniform signed-transport premise AT gives the displayed Lq bound with q=1+sigma/(sigma+2). Reflexive weak compactness of the spatially convolved occupation densities identifies their distributional limit with the actual projected occupation measure. Holder's inequality has exponent 1-1/q=sigma/(2+2sigma), as written. Extra comparison-domain stopping only decreases this positive occupation and does not introduce a reference-field boundary derivative.

Decomposition at successive jumps larger than one is valid for the already-constructed finite-perturbation evolutions: a segment that survives in the fixed comparison box restarts at bounded velocity. The uniform time-offset and starting-point quantifiers in AT allow conditioning at that restart. The expected number of segments is at most one plus the bounded large-jump rate times the horizon. Exiting jumps create no new in-domain segment. This supplies precisely a conditional PO premise for the already-audited CB7 bridge in d=1; it does not add a rough martingale-problem existence assertion.

AT is not proved here or in the candidate. Its pointwise-in-time strengthening is contradicted by the separate transport-spike probe, and that contradiction does not address the signed time integral actually required by AT.

The subsequently frozen version `9472764abb5b3d429b72503a782d74683d20b777` weakens the sufficient premise to AT_theta for any one structural theta in (0,1/(sigma+2)], which may depend on the ellipticity ratio. The reviewer checked this change: q=1+theta sigma and the occupation power theta sigma/(1+theta sigma) follow by the identical argument. The maximal-theta exponent is only an illustration, not a necessary requirement for the target. NO_GAP_FOUND for this weakened conditional formulation; AT_theta remains unproved.
