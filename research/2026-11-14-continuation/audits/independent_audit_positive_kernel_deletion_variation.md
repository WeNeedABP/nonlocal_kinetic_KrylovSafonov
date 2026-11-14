# Independent audit of positive kernel-deletion variation

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the fixed-snapshot, fixed-label convention.**

Audited source: `../notes/positive_kernel_deletion_controls_weighted_bit_risk_variation.md`,
KDL version 1, exact blob
`ddad2a3575cd977115c49c21f4d28d84acb76e8d`.

For a decreasing positive likelihood, the optimized unweighted
Brier envelope differentiates to the negative deletion loss;
the posterior derivative cancels because its original conditional
residual has mean zero. For the coefficient-weighted risk, direct
differentiation retains exactly the test
q(I-u)^2-2Cov(I,q|F)(I-u). Since u(1-u)<=|I-u| for both bit
values, its absolute value is at most
[Lambda+2(Lambda-lambda)](I-u)^2. Integrating the resulting
derivative inequality proves the total-variation estimate with
the stated constant and the SAME bit-risk decrease.

The measure-valued extension is also legitimate: interpolate one
finite positive deletion linearly, apply the differentiable
estimate, and then sum over any finite parameter partition.
The risk decreases telescope, yielding the bounded-variation
bound. Zero endpoint masses may be reached by positive
approximation and the continuous finite-mass Brier functional.

For actual IRA with tau,z and the snapshot fixed, the lower-age
derivative is precisely the negative full stable density in KDL8.
The terminal k and original g remain inside the likelihood and
make its observation mass finite on every positive parameter
interval. Thus this direct deletion argument needs no auxiliary
output-generator commutation. Increasing the lower age to infinity
decreases the likelihood to zero; domination by its initial finite
mass justifies the asserted zero-risk limit.

The source correctly keeps varying normalization derivatives,
the infinite marked-label aggregation, and the actual a=A tau
physical trace separate. No derivative of a measurable row is
introduced. No correction is required, and no native-current
telescope or terminal-reaction closure follows from this scoped
variation theorem alone.
