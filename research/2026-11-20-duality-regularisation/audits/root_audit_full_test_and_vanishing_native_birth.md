# Independent audit of full-test transfer and the sharper native birth

Date: 20 November 2026. Reviewer: `/root`.
Sources read completely:

- PFT34, `../notes/challenge_small_power_full_test_bregman_transfer.md`,
  exact **de7cde52670db354e241997e0816b3e3a7955747**.
- VSB34 version 2, `../notes/duality_slow_power_vanishing_tested_birth.md`,
  exact **462a7f83638590d849d77dd1b12a590759237a51**.

Outcome: **NO GAP FOUND in the stated same-channel inequality and
matched original-source bounds. No full physical-action bound follows.**

## Full test transfer

The already audited HBT posterior minimization gives
`B/e >=(p+1)[cosh(x/p)^(p/(p+1))-1]`; the complete cap implies
`|x|<=p log U`. The reviewer checked both regimes of the source proof.
For `|x|<=1/4`, the elementary bound
`log cosh t>=t^2/(2(1+t))` and the integral Taylor upper bound for
cosh give ratio at least `8/(3 cosh(1/4))>2` when p<=1/8.
For the complementary regime,
`cosh(x/p)^(p/(p+1))>=exp(|x|)(1-delta)` with the stated delta.
The lower cutoff 1/4 bounds the relative subtraction by
`delta/(1-exp(-1/4))`. Finally
`exp(|x|)-1>=2(cosh x-1)`. These prove PFT5, including x=0 by
continuity. Its strict limiting factor is valid whenever
`p+p^2 log U` tends to zero, including both SDH and VSB diagonals.

PFT's B is the full height-functional Bregman on one common parent
and one common kernel. Neither a changed observation centre nor a
second mark integration is contained in this inequality. The one-mark
negative-test pairing therefore uses the same matched B once.

## Full initial native sum and source budget

The reviewer checked the literal ZBU anchors in the original source:
both relevant smoothed barrier values are zero, so the own initial
height is zero and the opposite initial height is exactly 1/alpha in
the native limit. The global sum floor differs from 1/alpha by at
most 2c0. Since the cap is increasing and 1-Lipschitz, and the capped
floor remains at least c/alpha, the difference between the two
initial/terminal feature floors is at most `C p alpha^(p+1)`.

Integrating the exact stopped feature semimartingale, keeping the
complete crossing jump and both initial features, therefore gives
VSB4c. The nonnegative source deficit and actual convex jump birth
are each included only once. This sharper O(p) estimate is not a
claim that the opposite feature vanishes identically.

For a common carrier with both features in `[U^(-p),1]`, the tests
are bounded by `U^(p/2)/2`. The conditional mean/bridge decomposition
of each actual original convex remainder is exact, including its
germ and revelation secants. Concavity of population affinity bounds
the joint-height Bregman by this old-test scalar remainder. A finite
age weight of mass W therefore gives VSB8 on the original Palm law.

For `p=c log L/L`, `M=alpha^(-K)`, the leading tested source is
`O(log L L^(cK/2-1+o(1)))`; it tends to zero when cK<2, for every
fixed K>1. The exact initial-floor remainder has the additional
factor alpha. A fixed higher cap loss `U^(C_*p)` is also harmless
when `c C_* K<1`. This conclusion concerns already matched sources,
not arbitrary clock-weighted versions of them.

The reviewer also reconstructed VSB11 by adding and subtracting
the observation test at the old centre. The surviving centre-shift
term is necessary. The source estimate gives no upper bound for the
whole finite Gaussian action or the residual matrix history after
deleting that term. Fine-face errors involving alpha^p remain separate.
