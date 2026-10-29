# Independent reconstruction of the pathwise-clock rank criterion

Date: 2026-10-29. Reviewer: /root.
Candidate: coupling_pathwise_collision_clock_rank_criterion.md, PCC1--5,
Git blob 4af8c18e370aa9efa79149d34116546cb4009f0b.
Verdict: NO_GAP_FOUND within the stated conditional scope.
The exact kinetic Holder target remains unresolved.

## Provenance and dependencies

Read the complete candidate and the full inherited RCD and RLD:
../2026-10-28-continuation/rank_cross_tag_density_criterion.md,
90033a4b303c54c1bbe57402d87ad03a014d4812;
../2026-10-28-continuation/rank_local_density_exclusion.md,
b73a9df44e28a7ab6fe24439c0e070482d0aeb7b.

The reviewer independently considered a fixed terminal path weight shortly
before receiving the author's completed argument. This is reconstruction
after that shared direction, not a separate discovery. The Lusin--Souslin
theorem is used in the precise standard-Borel form already source-checked
in RLD5; its external source was not newly opened for this audit.

## PCC1: the future weight does not change the law used for actual jumps

Multiplying an absolutely continuous position-path identity by one fixed
random variable W requires no adaptedness of W. Reference weights
W 1_(I=1)1_(sup_J|V|<=B) therefore give a continuity equation with mass
density r_B<=f_1 and current |j_B|<=B r_B. Multiplying the observed path
variation by its fixed W uses the two WEIGHTED densities in L2 duality.
Their disjoint carriers still follow from the original spatial tag.

Spatial mollification makes the weighted cross-CDF variation tend to zero.
Strict positivity of W transfers the almost-sure constancy to the original
law and preserves positive tagged mass on every rational spatial interval.
Thus the weighted opposite-tag CDF is strictly increasing and locally
nonatomic at almost every time. That CDF is a DETERMINISTIC expectation,
even though the random weight depends on the future.

Its rank at t0 is consequently F_t0 measurable. RLD4's dense-time Borel
reconstruction, with its terminal-continuity restriction, produces an
F_t0-measurable cadlag velocity path agreeing with the original velocity
on the positive staying event. RLD2 excludes this under the ORIGINAL
compensator: past-known countable jump times contain no actual jumps,
whereas the stable lower bound forces infinitely many actual jumps.
There is no compensator assertion under the weighted law W P.

## PCC2: finite pathwise self-density gives one fixed L2 subplan

For g=1_U rho and A_t=int_a^t g(s,X_s)ds, the hypothesis A_b<infinity
almost surely makes W=exp(-A_b) strictly positive. On the rectangle, the
prefix-weight density r and terminal-weight density f satisfy
0<=f<=r<=rho, hence f^2<=rho r. Tonelli and the ordinary path chain rule give

    int f^2 <= E int_a^b exp(-A_t)g(t,X_t)dt
             =E[1-exp(-A_b)]<=1.

All integrals before the last equality are nonnegative. No finite mean of
A_b is assumed or inferred. Absolute continuity of the occupation on the
rectangle also pays independence from the Borel version of rho. If
rho<=C g, the same estimate has right side C.

## PCC3: the Gaussian identity proves density rather than assuming it

With nu_t^W=E[W delta_Xt], p_n=mu_t*phi_epsilon_n and
A_n=int_J p_n(t,X_t)dt, choose W=(1+sup_n A_n)^(-1) under the stated
almost-sure boundedness premise. It is one strictly positive weight for
ALL n. The exact identity is

    int_J ||nu_t^W*phi_(epsilon_n/sqrt(2))||_2^2 dt
       =E[W int_J (nu_t^W*phi_epsilon_n)(X_t)dt]
       <=E[W A_n]<=1.

The sqrt(2) is correct: the two smaller Gaussian kernels convolve to the
one in the clock. Weak L2 compactness and the fixed-measure approximate
identity identify the limiting density. Convolution is in space only;
no regularity in time is inserted.

## Remaining obligation

Neither first-product birth, O(alpha) source energy, nor the logarithmic
noisy-tag rate has been proved to imply either clock premise. Finiteness
at each fixed Gaussian scale is trivial and cannot replace uniform
pathwise boundedness; neither a finite liminf nor a positive-probability
finite-clock event is silently substituted.

The existing no-L2 examples do not refute this criterion merely by having
infinite mean clocks. Almost-sure finiteness with infinite mean is possible.
Those examples also do not establish the new premise. The next task is an
actual first-product-source clock estimate or an actual-law countertest.
