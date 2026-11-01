# Independent audit of the directional-loss countertest

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `root_directional_loss_countertest.md`, Git blob
`bef0667990406453aa8d8425a6030de6109b3140`.
Outcome: **NO GAP FOUND.**

The latent right-hand half has mass 1/2, so adding its observation to
m gives mass 3/2 and ratio in [1,2]. The initial observed pair factors
into its spatial pair and the same rational velocity density; pure
velocity heat preserves that factorization and its entropy exactly.

With x=a y and q=a²t/l², the tilted Gaussian becomes the stated
(-sqrt(t)Z,(a/l)sqrt(t)Z). Its velocity perturbation tends to zero in
L1 by translation continuity of p_R, with a uniform bound of two;
correlation with the spatial displacement is harmless because the
spatial Gaussian density has integral one. The homogeneous perspective
is Lipschitz in the two L1 norms on m<=n<=2m, as both its partial
derivatives are bounded on that cone. This proves the asserted entropy
limit without any density assumption on the latent atoms.

The limiting spatial posterior is nonconstant at every finite c>0.
Strict Jensen under one further nondegenerate Gaussian gives a strictly
positive loss. Restricting the q integral to the rescaled interval
t in [1,2], contained below every fixed Q for small a, then gives the
positive liminf and its exact (l/a)^(2alpha) order. The proof drops only
nonnegative losses and hence needs no estimate of the omitted q tails.

The scope limitation is necessary: this pair initially omits the full
future Gram. The separate `direct_future_gram_directional_sharpness.md`
retains that Gram and obtains a related inverse-lag lower bound, while
still leaving the specific same-law old/recent evolution unproved.
