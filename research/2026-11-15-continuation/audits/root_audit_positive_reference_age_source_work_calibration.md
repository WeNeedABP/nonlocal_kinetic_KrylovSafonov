# Audit of the positive reference-age source/work calibration

Date: 2026-11-15 UTC. Reviewer: `/root`.

**CANDIDATE_VERSION:** PAM v1,
`../notes/spatial_positive_reference_age_mixture_has_no_source_work_gain.md`,
blob `432badb52acb2ab74ab200d185456543ab4dda74`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written review.
Root read the complete note and reconstructed its kernel powers and
the conditional-work coefficient. The spatial worker authored it.

**VERDICT:** NO_GAP_FOUND in the stated separated-source calibration.
This is not a general obstruction to mixed or signed observations.

For separated fixed x,y and physical age u comparable to h, the inverse
ballistic velocity has magnitude comparable to h^-1. The growing
auxiliary receiving ball contains its unit neighborhood. Hence
`Z_(a,h)(v_*)` is comparable to `g(v_*)` uniformly for h<=a<=1: the
near-v mass gives the lower bound, and the full stable convolution of
the Student ground gives the upper bound. There is no physical tail
cutoff in this normalization.

The four factors in the source kernel have sizes

    u^-d ~ h^-d,
    eta(v_*) ~ h^(2d+2sigma),
    p_a(v_*-z) ~ a h^(d+sigma),
    1/Z_(a,h)(v_*) ~ h^(-d-sigma).

Their product is exactly of order `a h^(d+2sigma)`. Positivity passes
this two-sided estimate through any probability mixture on [h,1].
The potentially shrinking true birth mass m_h remains explicit.

The receiving estimate costs `a A_gH`; averaging the actual future
curvature over a physical interval of length comparable to h costs
`a/h`. NMO supplies the small-time good event uniformly at the large
source velocities. Since a>=h, its velocity-kernel comparison factor
is uniform. For sufficiently small h the actual good-event velocity
neighborhood still lies in the chosen receiving ball, with a fixed
positive buffer. All field validity boxes are fixed after h and before
the native approximation index, as required.

Consequently the mixed kernel gains the factor `abar_h` and the paid
future-work coefficient gains `abar_h/h`. Division gives the stated
common source/work ratio `m_h h^(d+2sigma+1)`.

Finally the squared root difference is jointly convex in its two
nonnegative arguments. This verifies PAM11 for the SAME actual paths,
good event, and mixed field. It does not bound that difference by
native work. Thus PAM13 retains the exact unresolved spatial term,
and the candidate correctly refrains from excluding a useful signed
parameter identity or a separate improvement of that term.

Exact source interfaces checked: BSA `de6a219ccfe3f6e143b45888a8a9f766393c4534`,
BSL `bcd35c4f6fb5c09314a1252887a9dc293855616a`, and
NMO `59ed9f40f7a93c23bfb906d97918acde30c1ba57`.
