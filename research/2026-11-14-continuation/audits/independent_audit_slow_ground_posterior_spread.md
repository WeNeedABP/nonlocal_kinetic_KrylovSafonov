# Independent audit of the slow-ground posterior spread extension

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Result: **PASS at the stated auxiliary scope**.

Exact source reviewed:
`notes/slow_velocity_ground_preserves_posterior_spread.md`,
SGP v1, blob `0ebcababf92b1775e1260ba722097fb8e8b67898`.
The mathematical proposal was communicated by this auditor; the saved
proof and its free-horizon and moment scopes were independently written
by /root/independent_route. This audit reconstructs that saved proof,
rather than asserting independence of the original idea.

## Load-bearing checks

1. The product tail is valid. Peetre's inequality gives
   `g_m(v+rho r)/g_m(v)<=C<r>^m` for `rho<=1`. The large physical
   incoming integral therefore has exponent `p=sigma-m>delta`.
   For a nonzero scalar observation coefficient b, changing variables
   to `u=b r` yields `|b|^p |u|^(-d-p)1_(|u|>|b|)`.
   On `|u|<=1`, bounded-shift kernel ratios and the exact radial
   integral give a uniform bound. On `|u|>1`, convolution with this
   integrable tail is bounded by the Student kernel of exponent
   `d+delta`: near half the target displacement use the kernel tail,
   and outside that region use `p>delta` and the integral of the
   Student kernel. The bound is uniform as b tends to zero, where
   the original integral is immediate.

2. The small-mark paired derivative is bounded by the product kernel
   times `C|r|^2`. Both smooth factors have bounded first two relative
   derivatives and bounded translation ratios. The same argument
   applies to `chi(M)K_z`, with an absolute product-kernel right side;
   it does not require a positive lower bound for chi. The small
   radial integral is finite for every strict `sigma<2`.

3. The fixed physical normalization is correct. With
   `rho=h^(1/sigma)`, a physical mark `w=rho r` has rate factor
   `h^(-1)`, while its spatial observation coefficient is bounded by
   `(1+C_*)/c_0`. This holds also for a zero observation horizon and
   when the instantaneous ballistic coefficient vanishes. Original
   increment evenness removes the annular change-of-truncation drift.
   Thus the whole relative generator has total clock `O(a/h)=O(u)`.
   The stronger unweighted position clock is deliberately not claimed.

4. Conditional Dynkin and Gronwall give both denominator bounds in
   SGP9. The cutoff starts at zero and its generator is bounded by
   the uncut product kernel, giving SGP10 for one common bad event.
   Fixed-output random incoming centers cause no measurability or
   density assumption: first condition on the incoming history,
   apply the uniform numerical-parameter bound, then mix that history.

5. The weighted good-slab estimate has the correct exponent. For
   `0<theta<1-m/sigma`, Holder exponent `1/(1-theta)` uses only the
   actual increment moment of order `m/(1-theta)<sigma`. The stable
   upper maximal estimate supplies this moment uniformly for ages at
   most one, independently of the incoming velocity. Conditional PTC
   then gives `epsilon^(beta theta)u^(-beta theta/sigma)`.
   Optimization against the common `O(u)` bad event gives exactly
   `zeta=beta theta sigma/(beta theta+sigma)` and respects the PTC
   radius restriction. Output-dependent slab centers are harmless
   because this estimate is simultaneous in all centers and directions.

6. Pair-energy and truncated-dispersion conclusions follow pointwise,
   before insertion of any output weight. Their power-weighted forms
   therefore have no hidden carrier or small-power loss. A bounded
   positive terminal tilt changes the posterior by a bounded factor;
   an arbitrary small future-selected subpopulation is correctly
   excluded.

7. The second-moment scope is separate and correct. If
   `1<sigma<2` and `1<m<sigma`, then `g_m(v)|v|` is bounded and
   `g_m(v)|v|^2<=C<v>^(2-m)`, with `0<2-m<sigma`.
   The stated initial moment and the actual stable increment moment
   make the covariance finite at each positive blur. They are not
   needed for the posterior concentration theorem itself.

## Limit retained by the audit

The covariance scale is still `h^(2/sigma)`. SGP is a terminal
weighting of the same original-even actual law and does not transfer
the native NGB near-bit or full-curvature budgets. In particular the
native exponent `d+sigma` fails `m<sigma`. No unblurred projected
density, signed-prefix estimate, or solution of the target follows
from this audit.
