# Independent audit of SAC28 v1

Date: 2026-11-18 UTC. Reviewer: `/root/receiving_exit`.
Candidate: `notes/material_bounded_hinge_strict_absolute_curvature_drift.md`,
blob `0a22dbb8a01d3f61706da22733dc219b4af7ee5f`.
Verdict: **NO_GAP_FOUND in the stated strict native-curvature scope.**

I reconstructed the barrier strengthening, both hinge cases, the
integrated estimates and the row-perturbation consequence. This is
not formal verification and does not close a weighted Gaussian source.

The kinetic cutoff has complete absolute velocity second difference
O(M_j R^-sigma), while its position transport is of the same order
on the pre-exit kinetic box. The ancient barrier has full absolute
second difference O(alpha). Hence enlarging the deterministic time
coefficient by a fixed structural constant yields

    bB<=-e_j-(lambda/4) A_B.

Its global range domination, true-receiver zero and O(alpha)+o_j
moment are unchanged, with the same fixed-alpha limiting order.

At an active lower hinge, the exact positive-part remainder gives

    delta^2 a0=-delta^2 W-delta^2 B+R0,
    |delta^2 a0|<=|delta^2 W|+|delta^2 B|+R0.

The outward W reserve and strengthened B reserve each have coefficient
lambda/4. The actual convex remainder has q/2>=lambda/4, so all
three terms are paid once. The upper hinge is identical after
reflection. At an inactive sender a=0, both actual receivers are
nonnegative, delta^2 a>=0, and the same lower coefficient follows
directly from the complete paired generator. The corner convention
retains its nonnegative Tanaka term.

The resulting increasing compensators have summed expected mass
at most delta-E[a0(0)+a1(0)]=O(alpha)+o_j because the actual later
sum never exceeds delta. This proves the full A_ai budget. The
absolute paired-generator bound is immediate. The ordinary material
derivative is bounded by the nonnegative drift density plus the
absolute generator; any singular convex remainder is retained in
the compensator rather than assigned a negative ordinary-time term.
This verifies the stated transport interpretation at the fixed
classical stage.

BSH's exact square reservoir is unchanged. Its native full brackets
are O(alpha delta), and normalization divides them by delta^2.
No third independent copy of that resource is created.

For any declared even row q' with |q'-q|<=lambda/2,

    |(L_q'-L_q)a_i|<=lambda A_ai/4.

This is exactly the strict reserve, so the algebraic submartingale
inequality survives. As the note states, existence, positivity bounds
and occupation estimates for a newly selected q' must still be
checked; no change-of-law estimate follows automatically.

The odd-profile warning is valid: the tanh example has zero paired
second difference at its center and a nonzero odd increment. The
final scalar source interpolation is also correctly conditional:
S<=A Q implies Q^(p-1)S<=A^(1-p)S^p for p<1. SAC does not establish
the needed S for the full signed current or a better-than-r^-1
domination rate.

Dependencies read: BSH28 v1
`7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`; OHR28 v2
`c2f42ef9e90a6543b4bff4cf436664d85c125702`; SFR28 v1
`b3463c7ec530b48965e3a94d01c6c2ec6dc478bc`; DFB28 v2
`9c1127952e835436345db351fdbb8f8df5760c76`.
