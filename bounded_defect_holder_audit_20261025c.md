# Review of the bounded transpose-defect extension

Date: 2026-10-25. Reviewer: `/root`, separately from author
`/root/radial_physical_entropy`, with shared project context. LLM review,
not formal verification or external expert certification.

Source read in full: `bounded_defect_holder_20261025c.md`, Git blob
`4a243f47153a319f42a91043f5d0e45e13ca45e0`.
Dependencies checked: BSC sector/cutoff source, repaired BAH proof chain,
root's independently derived `barrier_parameter_repair_20261025c.md`, and
the complete BAH review `balanced_all_order_holder_audit_20261025c.md`.
The primary propagation/scaling formulas were also inspected directly in
Imbert--Silvestre, arXiv:1608.07571v3, Sections 7, 9 and 11.

Verdict: **NO_GAP_FOUND for the stated bounded-defect proper subclass.**
The theorem has an additional global extension assumption and its constants
depend on M. It does not prove the unrestricted target.

## Form identity and sector estimate

The convention is `integral Lphi=integral b phi`. Integrating the jump
product identity therefore gives exactly

    E(f,g)+E(g,f)=integral Gamma_K(f,g)-integral b fg.

In particular a positive b reduces energy, and the lower error is
`-(M/2)||f||_2^2`, as stated. No pointwise transpose principal value is
needed. For smooth compact functions the identities are absolutely
integrable after centered increments; the distributional defect applies
directly to their product.

The outgoing Littlewood--Paley estimate uses only increment evenness and
the stable upper bound. Exchanging input and test in a high/low pair
produces the BSC summable mixed-increment kernel and one additional
`M||f_j||_2||g_k||_2` term. In the inhomogeneous decomposition j,k>=0,
its sum is bounded by C_s M times the two H^s norms, since the weights
2^(-sj) are square summable. The low-frequency block is essential here;
the same argument would not justify an unrestricted homogeneous estimate.
The source correctly uses the inhomogeneous conclusion.

## Truncation, energy, and comparison

The direct cutoff inequality for G=(u+phi-1)_+ is pointwise and unchanged
by the transpose defect. Energy testing introduces only the displayed
zeroth-order term. Gronwall controls it on each bounded time interval.
The sector bound supplies the H^(-s) norm of LG, so the same positive
fractional Kolmogorov comparison and source Proposition 2.2 yield the
needed p>2 gain. The superlinear first De Giorgi recurrence is unaffected,
except for constants that are allowed to depend on M.

For comparison, the positive-part energy inequality has zero initial norm
and at most M times that norm on its right side. Gronwall still proves
the maximum principle. The outgoing barrier inequality uses no b and
is exactly the separately repaired BAH barrier, with A=(5+1/sigma)/t0.
Thus no unproved transpose first-moment estimate enters this extension.

## Scaling and domain

Testing after the affine kinetic velocity change gives
`b_r=r^sigma b` at the transformed spacetime point. The manuscript correctly
distinguishes contraction closure from arbitrary-scale invariance. The
unit-cylinder weak Harnack proof only invokes preliminary physical radii
bounded by its fixed geometry: the stacked time horizon is bounded and
the corresponding radius is comparable to
`(t-t0+r^sigma)^(1/sigma)`. The extra barrier support factor is fixed by
the chosen geometric parameters. Consequently all preliminary enlargements
replace M by at most a fixed geometric multiple; later oscillation scales
only decrease it. This is sufficient and does not assert the source's
all-scale corollary with an unchanged M.

The original local classical domain is handled on fixed compact kinetic
cylinders exactly as in the repaired BAH/BSH proofs. Source terms scale
by r^sigma, bounded exterior values pay the velocity tails, and interior
continuity identifies the essential representative. The final Euclidean
exponent can be decreased as in BAH7. Neither boundary derivative bounds
nor pointwise balance of the full transpose operator are silently added.

## Remaining full-target gap

For arbitrary permitted kernels, the distribution L^*1 need not be a bounded
function. The argument does not control its form contribution using only
lambda and Lambda. Removing the additional M dependence would require a
new estimate, and no such estimate is claimed in this source or review.
