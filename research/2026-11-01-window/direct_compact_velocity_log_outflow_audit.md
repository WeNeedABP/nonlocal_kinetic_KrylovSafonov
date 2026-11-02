# Independent audit of compact velocity log weights and outflow

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_compact_velocity_log_outflow.md`, frozen blob
`488308c3bc67e283e0ad4e88792527f3cccb6b6c`.
Verdict: PASS for the bump, weighted contact, and outflow contradiction.
The source correctly retains the backward-meeting/inflow obstruction.

## CLA1. Uniform bump inequality

For integer p>=4, `(1-|v|^2)_+^p` is globally C2. Near its support
boundary, at distance d_v, the negative small-mark contribution is
bounded by `C Lambda d_v^(p-2) integral_0^(d_v/2) r^(1-sigma)dr`,
and the remaining negative part is bounded by
`C Lambda d_v^p integral_(d_v/2)^infinity r^(-1-sigma)dr`.
Both are O(d_v^(p-sigma)) and tend to zero. A fixed receiving ball
inside B_(1/2) gives a uniformly positive contribution c lambda,
because its increments stay away from zero. On the remaining
compact source set the bump has a positive minimum and its full
generator is uniformly bounded. Outside its support the generator
is nonnegative. This proves CLO1 and its exact scale factor a^(-sigma).

## CLA2. The residual retains the support-edge cancellation

The weighted log maximum is exactly a separate velocity minimum of
`U_i/phi_i`. Hence `R_i=U_i-m_i phi_i>=0` on the whole receiving
fiber, equals zero at the source, and has zero velocity gradient there.
Thus

    L U_i=m_i L phi_i+integral R_i(v_i+w)K_i(dw).

After division by U_i=m_i phi_i, the exact log equation yields CLO4
with the stated negative residual and source sign. No separate
estimate of `L phi_i/phi_i` by its positive and negative parts is
needed near the support boundary. This avoids the boundary-distance
loss correctly.

For target use, the supports must lie within the admitted classical
source-velocity region. Receiving velocities may lie outside it,
because the target prescribes bounded values on the complete fiber.
The time maximum must be interior or on its terminal face, not on
its initial face.

## CLA3. Same-position receiving mass and outflow sign

From the weighted height and P>=0, each `m_i<=delta exp(D)`, hence
`U_i(v_i)<=delta exp(D)`. On a fixed receiving ball outside both
supports, R_i=U_i. At a common position,
`U_0(v')+U_1(v')=2+2delta`. The lower row floor on this same ball
therefore gives a residual sum at least `c exp(-D)/delta`.
The source cost is at most 2H/delta. These constants and the
smallness requirement on H are exactly those in CLO6--7.

For the ordered domain `r=x0-x1>=0`, write the inward derivative of
the maximized expression as `partial_r W=-q<=0`. Its spatial
transport contribution is `-(v0-v1)q`. It is favorable when
`v0-v1<=0`, precisely the outward condition. Disjoint ordered bump
supports enforce that condition before the PDE is used, so this
version has no circular velocity-relocation argument.

Backward paths meeting for the first time at an earlier spatial
point instead cross from the meeting face into the ordered domain
in forward time. Their forward velocity is inward. Relabeling both
coordinates changes the names of the half-space and velocity but
not this causal sign. The source's remaining-boundary warning is
therefore mathematically necessary.

## CLA4. Weighted-infimum inequality

A lower test of m=inf_v U/phi lifts at a minimizing velocity v_*
to a lower test of U divided by phi(v_*). The nonnegative residual
gives `m_t+v_*.grad_x m>=-C a^(-sigma)m` in the homogeneous case.
Replacing v_* by the maximum over the fixed support preserves this
inequality. This proves the final stated viscosity supersolution
property. It supplies controlled backward infimum propagation,
not a comparison of arbitrary source sets or a full Harnack bound.
