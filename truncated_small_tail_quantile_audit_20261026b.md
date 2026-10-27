# Independent audit of the truncated small-tail quantile bound

Date: 2026-10-26. Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND.**
Frozen source: `truncated_small_tail_quantile_bound_20261026b.md`,
Git blob `4be36c4e832920a6c8699013b26d9a3417465736`.

Integrating the stable coefficient bounds between x and epsilon and
then inverting the decreasing tails gives TSQ1 with the indicated
orientation. The tail inverses push dq exactly to the positive original
small-tail measures. Their same-sign paired construction and its central
negative therefore preserve both even marginals and cancel coordinate
compensation. No separate common floor is spent on this coupling.

The derivative of f(u) is exactly
sigma q (sigma q+epsilon^(-sigma)u^sigma)^(-1-1/sigma), hence is at
most (sigma q)^(-1/sigma). The mean-value estimate, together with
both inverses lying in [0,epsilon], proves TSQ3. Splitting at
q_*=D^sigma/(sigma epsilon^sigma), the two contributions to the squared
envelope integral are respectively

    D^sigma epsilon^(2-sigma)/sigma,
    D^sigma epsilon^(2-sigma)/(2-sigma).

Their sum is precisely TSQ4. The D=0 case has identical marginal
tails and synchronous zero difference, so no singular limiting
interpretation is required. For a nonnegative uniform bound H2 on
|g''|, the centered cost is at most H2 times the squared difference.
The retained independent-tail alternative makes TSQ5 valid even where
the new elementary coefficient is larger than the older one.

Substitution q=epsilon^(-sigma)t into the exact endpoint-quantile
difference gives epsilon^(2-sigma) C_sigma(a,A). Its integral is
finite by TSQ3 and provides a valid sharper comparison coefficient.
No quadrature certification is claimed for that constant.

For a finite physical cutoff eta, the truncated inverse equals the
full one at every fixed rank once eta is smaller than that rank's
positive mark. Its extension by zero beyond its finite tail mass
preserves the truncated marginal exactly, with null coordinate marks
where needed. Both coordinate marks are bounded by the same square-
integrable rank envelope min(epsilon,(A/(sigma q))^(1/sigma)). Thus
the centered costs have a common integrable quadratic bound and
converge by dominated convergence. A shared SCI additive baseline
below eta contributes zero difference and changes no limiting claim.

The result is an exact small-tail cost estimate at the given receiving
slice. It supplies no annulus sign, angular estimate, or global barrier.
No source repair was required.
