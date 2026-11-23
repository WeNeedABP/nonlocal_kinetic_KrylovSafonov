# Audit of zero-birth spatial separation and a common initial velocity

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.
Candidate: BSS35, `notes/communication_zero_birth_spatial_separation_and_common_velocity.md`,
exact `3ee3becaacb1938d68e77f06942fd3aa40afc01a`.
Verdict: **NO_GAP_FOUND in the stated native birth-only scope**.

I reread the complete exact ZBT32 source
`2d3abdf135c44a4660e00e345c87c8d1b40096fd` and every part of BSS35.
The inherited nonnegative quantities are the scaled native slacks R_i,
so ZBT's first receiving integral is O(alpha); division by alpha is
performed only when forming the unscaled initial height. This convention
is used consistently throughout the candidate.

For bounded anchor velocities, the domination in BS5 is correct for any
bounded compactly supported probability density: the ratio to the stable
receiving density is bounded by
`||psi||_infinity(R0+L)^(d+sigma)`. The stable singularity at u=v_i is
helpful and affects no integral. A Gaussian has the same domination with
a finite uniform constant because its exponential tail dominates the
polynomial factor, as claimed only for the exact native field. The
nonnegative first-height integrands in ZBT permit direct multiplication
by this domination and change of variables, proving BS6--7. A common
random U is therefore a legitimate paid INITIAL law; it is not an
unpriced jump on an existing trajectory.

At a common receiver velocity, the same-time sharp metric is exactly
`|x1-x0|^(1/(1+sigma))`. The two opposite slacks sum to
`1+W(x0,u)-W(x1,u)+B0+B1`, and the barrier lower bounds yield BS8
with no discarded receiver. Integrating this pointwise lower bound and
using BS6 gives `1-D^(alpha/(1+sigma))<=C_* alpha`. Since D<=1,
choosing `C_* alpha<=1/2` first excludes D=0 and gives
`log D >= -2(1+sigma)C_*` by the exact logarithm inequality. The proof
does not assume a prior bound on alpha times log D. The C_*=0 case is
handled separately and correctly.

The resulting positive spatial separation is uniform in alpha and the
later classical stage. Thus it supplies precisely the distinct-position
premise in the one-dimensional NHC spatial-reversal argument. It does not
improve that result to a phase meeting.

For a fixed compact receiving support, the complete classical ZBU fields
converge locally uniformly at fixed alpha, including their cutoff
correction. Their expected initial heights therefore converge to BS7,
and all support points lie in the growing source box at a sufficiently
late stage. The Gaussian passage is appropriately withheld without a
separate uniform tail argument. The deterministic common-velocity
consequence is the elementary average-value implication with an arbitrary
positive epsilon; it does not select a receiver with a stronger unsupported
pointwise estimate.

The scope limitation is essential and is stated correctly. The zero-birth
Poisson tangent cannot be repeated at an arbitrary positive-height spatial
meeting merely by dividing an expectation estimate by a short duration.
No later-time receiving trace, occupation density, or full-target
communication follows from this corollary. No repair was requested.
