# Independent audit of the transverse-source blur diagnostic

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_transverse_source_blur_tradeoff.md`,
Git blob `e4eb660bc1ced70adfc118274d4bfe9750b60865`.
Verdict: **NO_GAP_FOUND in TBT1--4 with the explicit absence of a
stable lower floor retained**. This is not a target counterexample.

The neighborhood estimate is exactly the decomposition of N_h(E_r)
into E and E_r minus E, followed by DBP escape and the pointwise
recent cap. The complementary lower bound at a large multiple of h
also follows as stated: retain exponential ages at most Ah and the
uniform bounded-velocity good event, giving a fixed recent mass in
E_(C0h); remove the O(h) exact-carrier mass and apply the cap. No
quantitative boundary modulus has been inferred from compactness.

The diagnostic's whole law remains the original even compound-Poisson
process after the first accepted birth. The conditional postbirth
increments are an independent copy of that same process, so TBT3 is
the actual discounted population formula. The first-jump source has
weight 1/2 and the old no-jump component has weight one. Later jumps
still update the counting flag, preserving h n_h<=mu. Continuous
accepted marks with their nonzero age coefficient make each positive-
age spatial marginal atomless at zero, even after averaging all future
jumps. Thus exact carrier escape is zero, and the ordinary fixed-R
uniform-integrability contradiction gives exact-position entropy
divergence for this same source.

For blur hR, the old no-jump atom gives the uniform lower bound
e^(-lambda T)K_h. Every actual future increment is bounded by its
Poisson count times the compact mark bound, and its position integral
has the additional factor age. The whitened translation is therefore
bounded by C_R(1+a/h)(1+M_a). Student moderation bounds its KL by
the displayed sum of logarithms; Jensen gives
E log(1+M_a)<=E M_a=lambda a. These are finite for the full future
compound-Poisson process, not only a no-future-jump event.

Normalize the actual age/mark/path mixture, apply KL convexity, then
multiply by its recent mass. Replacing the old output by its no-jump
lower bound produces exactly the finite mass-logarithm and age
integral in TBT3. The exponential age weight after a=hu pays both
log(1+u) and lambda h u uniformly. Finally
psi(r)-r log r=log(1+r)+r log(1+1/r)-r<=1,
so the regularized entropy has the same uniform upper bound after
adding the old mass. This verifies TBT5 for either specified Student
background.

The diagnostic establishes failure of a deduction from compact
Lusin geometry, upper increment control, cap and exact-set escape
alone. Its explicit finite activity prevents using it to refute a
same-law separation theorem that genuinely uses stable lower activity.
The distinction from AJO's shrinking-R source test is correctly kept.
