# Independent audit of BMA28: bounded-hinge majority amplification

Date: 2026-11-18 UTC. Reviewer: /root/material_time.
Status: **NO_GAP_FOUND in the stated product-law auxiliary scope.**

Reviewed source: ../notes/product_bounded_hinge_majority_native_amplification.md,
BMA28 version 2, blob f7212a3e3057e89d7ae34a8fdab0a908ca942835.
The exact version 1 is preserved by its author, blob
e09304d4ede08c44222653a8ca04d2a71f22b0b4.

Version 2 clarifies the needed actual-row premise: BSH's bounded hinge
conclusions hold on the declared OHR row, or on a separately proved
compatible row such as SFR. They are not imported for an arbitrary
original comparison row or for the old CPB folded row. This was the
only clarification requested during this review.

## 1. The common-bit product law

Conditional on one immutable original bit I, the complete copies are
independent, including their conditional initial phases and future
noises. This is different from drawing independent bits in each block.
The deterministic row in each block does not depend on I, so the
augmented generator is the sum of the original block generators.

Conditional independence of full paths gives zero cross quadratic
covariations. The original stable jump clocks have no common fixed
jump times, so distinct blocks do not jump simultaneously almost
surely. Their continuous finite-variation parts also have zero
quadratic covariation.

The individual feature stops are retained. The phase may continue
under the same declared global row while its exited coordinate
feature stays zero. This preserves the ordinary kinetic phase
evolution if it is used in the Gaussian observation. The construction
does not stop or kill the entire product population at its first
coordinate exit.

## 2. Exact multiaffine drift and support

The derivative of the majority polynomial with respect to coordinate j
is the probability that exactly m of the other 2m coordinates are
successes. Hence it lies in [0,1] and is independent of coordinate j.
A one-block finite jump therefore has exactly the increment
(partial_j M_k) Delta A_i^j. There is no neglected quadratic remainder.

The product formula, zero cross covariations, and nonnegative bounded
submartingale compensators prove BMA5, including every true coordinate
exit. Increasing continuous Tanaka terms also have nonnegative
coefficients.

M_k(z)>0 exactly when at least m+1 coordinates are positive. To check
the forward implication even when some entries equal one, choose the
polynomial term whose success set includes all positive entries;
its complement consists only of zero entries and contributes positive
factors. The reverse implication is immediate.

Since A_0^j A_1^j=0 in each block, two strict-majority support sets
cannot both exist. Thus G_0 G_1=0. Each G_i lies in [0,1], so their
sum is at most one. The stated disjoint-category Bernoulli coupling
gives the same conclusion.

## 3. Amplified initial deficit and native bracket

Multiaffinity and conditional independence give exactly

    E[G_i(0)|I=i]=M_k(E[A_i(0)|I=i],...,E[A_i(0)|I=i]).

No random endpoint deficit is required: deterministic one-copy values
are also covered by the multilinear Bernoulli identity. The union bound
over subsets of m+1 failed Bernoulli coordinates gives BMA7 with the
displayed binomial coefficient.

For J_k=1-G_0^2-G_1^2, the full square product rule gives

    bJ_k=-2G_0 bG_0-2G_1 bG_1-Gamma(G_0)-Gamma(G_1)
         <=-Gamma(G_0)-Gamma(G_1).

Nonnegativity of J_k and the correct initial coordinate prove BMA10.
The true coordinate receiver remains in the same formula. Its jump
can change G_i even though the other coordinates continue; this is
precisely what BMA4 and the bracket record.

Conditional submartingality after testing by the initial bit event
gives future deficit at the same amplified order. No old-law future
fidelity or independent reweighting of the two colors is used.

## 4. Fine and coarse faces

At a fixed good product observation, suppose there were one product
state with G_0>0 and another with G_1>0. Their two strict-majority index
sets intersect because 2(m+1)>2m+1. In an intersecting block both
features are positive at their respective states, so the corresponding
raw values satisfy W_low<delta and W_high>1-delta. This violates the
assumed same-block label diameter below 1-2delta.

An exited feature cannot create a positive support index. Therefore
individual stop flags cause no exception to this argument. One of the
two G_i vanishes on the entire good product set, and its squared value
is at most one on the complement. The integrated fine risk is bounded
by the union of the k Gaussian bad-noise events, at most k t_noise.

At time zero, squaring is 2-Lipschitz on [0,1], so the normalized
squared-feature error is at most twice the amplified deficit. Each
fixed-k product conditional prior is compact, and a fixed positive
Gaussian floor gives positive overlap of its two nonzero colored
densities. The corresponding lower constant may depend on k; the
source explicitly retains that dependence.

## 5. Clock and source scope

The product generator has k block-axis stable measures. It is not an
isotropic kd-dimensional stable generator. Summing PKC's actual
Gaussian leverage bounds over those blocks multiplies its clock by k.
The source correctly retains this and the product coarse constant.

The initial defect and full native bracket are genuinely amplified.
They do not automatically pay a polynomial-in-L output-padding
derivative: for any fixed k, a power of log L can still lose to a
power of L. Letting k grow is not free, because the clock and coarse
overlap also change. The note states this limitation rather than
claiming a completed current.

## Result

No gap was found in BMA28 version 2. The exact zero supports from BSH
are essential to the unchanged fine support gap, while the actual
common-bit product law is essential to the amplified initial error.
The original Holder target and the weighted current closure remain
unproved.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
