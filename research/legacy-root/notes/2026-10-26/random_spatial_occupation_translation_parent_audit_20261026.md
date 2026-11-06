# Parent reconstruction of random spatial occupation translation

Reviewer: `/root`. Date: 2026-10-26.
Sources read completely: RTO `random_spatial_occupation_translation_20261026.md`,
frozen `443131e4a8be125956d5538e43d7340b05f17863`, and WOC
`finite_variation_occupation_clock_comparison_20261026.md`, frozen
`66457ce963eabdf3dc7edf3a3b1ccd8a8001a0f7`. The VS/FDC actual-law
velocity-slab input was read in the preceding source checks. This audit
does not assert existence or uniqueness of a raw measurable martingale
problem.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** This is an
independent algebraic and probabilistic reconstruction, not formal
verification. Neither source establishes joint time-space regularity or
the target Holder estimate.

## RTO reconstruction

1. With H(v)=chi_epsilon(v)/v, symmetric second differences give
   |LH|<=C epsilon^(-1-sigma), while squared first differences give
   Gamma(H)<=C epsilon^(-2-sigma). These follow by splitting |w| at
   epsilon and hold throughout 0<sigma<2. Zero symmetric-truncation
   drift and no continuous martingale part are necessary and explicit.
2. The stopped martingale M for H(V) has the displayed bracket. Its
   strip current N_s(z)=integral 1_(z-Delta<X<=z)dM has integrated
   maximal L2 norm at most 4 Delta E<M>_T. Since X remains in a fixed
   bounded interval, Cauchy--Schwarz yields the L1 maximal bound
   C sqrt((1+R_x)Delta T) epsilon^(-1-sigma/2). This is the substantive
   gain over a bound by the total variation of the martingale, which
   would be invalid when sigma>=1.
3. The integrand is predictable because X is continuous. Standard L2
   construction in the spatial parameter and stochastic Fubini give
   the exact strip-density formula for A_Delta phi. A countable smooth
   determining class, the L1 density and rational upper times suffice
   for simultaneous total-variation and time suprema.
4. Applying the product rule to A_Delta phi(X)H(V) gives exactly the
   translation of the chi_epsilon-weighted occupation. Its endpoint,
   drift and martingale costs are respectively C Delta/epsilon,
   C T Delta epsilon^(-1-sigma), and the strip-current cost. The slow
   occupation remainder costs C epsilon^kappa. Balancing the latter
   with the square-root term gives theta=kappa/(2kappa+2+sigma).
   The remaining drift exponent is (2kappa+1)/(2kappa+2+sigma)>theta.
5. Mollification in total variation and a summable deterministic
   subsequence give a density simultaneously for all upper times.
   The maximal-set estimate follows from C delta^theta+C T m/delta.
   It permits a random time-INDEPENDENT spatial set. It cannot be
   applied to an arbitrary moving selector in (t,x).
6. Unbounded additive paths are localized in velocity at R, so the
   spatial support factor is sqrt(R), and the discarded expected mass
   is O(R^(-sigma)). The exponents in RTO6 balance all four displayed
   terms; at sigma=1 the logarithm is retained.

## WOC and the clock extension

For sigma<1, H(V) has finite expected variation bounded by
C S epsilon^(-1-sigma), despite the stable process having no finite
first absolute moment at large jumps. Bounded H pays those jumps.
The distributional derivative of the weighted occupation is a finite
measure, hence the occupation has a BV density. The exact stable
velocity density bounds the omitted occupation by C epsilon^sigma,
uniformly in the initial mean; integration to infinity is legitimate
only because sigma<1. Optimization gives sigma/(1+2sigma).

For measurable positive bounded a, phi'=a^sigma and dt/ds=a^-sigma
cancel in the kinetic coordinate, and the stable velocity compensator
changes by exactly a^sigma. The exceptional chain-rule null set has
zero additive integrated-path occupation. Both clock inverses are
Lipschitz, and the difference of integrals over a random operational
interval is bounded by TWO signed primitive suprema plus the endpoint
clock errors. No replacement of a random interval by a deterministic
one, and no absolute-value interchange inside time integration, occurs.

The final revised RTO7 says every finite INTERVAL, as required. Its
comparison is total variation AFTER physical time integration. The
earlier wording "I subset [0,T]" was repaired before this frozen audit;
it must not be read as arbitrary Borel time selection.

## Remaining mathematical boundary

RTO is a full scalar actual-law statement about random spatial
occupations. Comparing different initial positions additionally uses
the scalar common-reference clock construction. The physical-time
solution label in LCO/OCS is time dependent; differentiating it or a
moving selector introduces an unpaid current. These results do not
remove that current, the FCE coefficient/color Hessian term, or any
cutoff/local-exit obligation in the main target.
