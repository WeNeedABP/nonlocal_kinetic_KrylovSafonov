# Conceptual and chronology audit of all-phase likelihood concentration

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Verdict: **No gap found in the stated native smooth-law scope**.

Exact candidate inspected:
`notes/kinetic_likelihood_all_phase_posterior_concentration.md`,
KLP v1, blob `8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da`.
Root requested a conceptual counterexample and future-conditioning
check; independent_route is separately performing the full proof audit.

## Conditional skeleton

The skeleton is frozen only under the base law Q, whose large marks
come from an independent constant Poisson process in the specified
native smooth finite-channel construction. Conditional on that entire
skeleton, its impulses are deterministic. Subtracting their velocity
sum and integrated position contribution leaves a kinetic small-row
process with predictable increment-even coefficients in the original
bounds. The small continuation can depend on the prescribed skeleton,
but no future small-noise event has been conditioned upon. Every
required estimate is uniform in that deterministic schedule.

This would not follow merely by conditioning the actual q-law P on
its state-dependent future large skeleton. KLP correctly does not do
that. It first establishes the estimates under Q and restores P with
the finite-channel likelihood afterward. The explicit native smooth
construction restriction is therefore load bearing.

## Small law and all phase projections

I reopened the full PTC source
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`. Its Section 5 proves the
actual scalar concentration estimate for every linear kinetic phase
projection, using the deterministic clock integral of `|b+r a|^sigma`.
That clock has a uniform positive lower bound on the normalized sphere.
Independent large-jump completion at radius rho then gives KLP4 for
the small law, uniformly under the prescribed deterministic impulses.

The bounded normalized small jumps give all finite exponential moments
of the terminal phase increment. Evenness cancels the linear term,
leaving the integrable `cosh(C|z|)-1` compensator. This validates both
the conditional likelihood comparison and its Cauchy--Schwarz slab
estimate, including arbitrary large deterministic skeleton impulses.

## The posterior count is genuinely normalized

I independently opened the primary source
[Hou--Zhang, arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2),
Theorem 1.1, equations (1.12)--(1.14), and Remark 1.2, on 14 November
2026. The theorem supplies the displayed kinetic stable profile for
the constant time-homogeneous row. A fixed scalar dilation changes
each of its two homogeneous distances by a fixed factor. Hence the
two fixed amplitudes used in KLP8 have pointwise comparable densities.
No rough spatially varying heat-kernel theorem is imported.

Small constant-jump convolution preserves a positive bounded-score
likelihood up to constants. Adding and then removing that convolution
on the two sides of the constant-amplitude density comparison proves
KLP9 even though the compound Poisson distributions contain singular
parts. Exponential Poisson tilting therefore controls the likelihood-
weighted count moments. This is stronger than an unweighted Poisson
moment and explicitly pays rare output selection.

The actual finite-channel likelihood has the correct sending-state
coefficient, a structural positive lower bound, and upper bound
`(Lambda/lambda)^N`. Weighted Cauchy--Schwarz with KLP10--11 thus has
a controlled denominator and yields the claimed positive power.

## IRA and remaining scope

For zero independent Gaussian floor, the exact likelihood controls
both physical X and V at the kinetic scales. The asserted W spread
then follows from `W=(f-X)/tau`, using the position projection, not
from velocity spread. At a positive floor, fixing the independent
Gaussian latent value first makes the same argument valid with a
shifted slab center; uniformity in that center permits positive
mixing afterward. This introduces no future path selection.

The true source-age buffer is essential for the position/W conclusion;
a literal product birth with fixed X would refute that conclusion at
age zero. KLP retains this buffer. Its scalar posterior power bounds
remain compatible with singular phase or projected laws. They do not
assert a density, an instantaneous field trace, or payment of the
terminal-ground current.
