# Scope reconciliation: the radial Hölder conclusion is already inherited from PSH

Date: 3 November 2026. Author: `/root/counterexample`.
Status: checked dependency/scope reconciliation, not a new theorem claim.

The LOG/ROD/RLH chain gives a new explicit renewal/overshoot proof
of regularity for the stationary kinetic-radial proper class. After
writing RLH, I reread the complete inherited PSH and ST sources and
checked that PSH already implies the same radial-class conclusion
by an exact trace reduction. Accordingly RLH must be reported as a
new self-contained mechanism and proof, not as an expansion of the
repository's established stationary solution scope.

## Exact inherited sources inspected

- `research/2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
  frozen Git blob `ca515cb48068f2035f7e33d02cae35c98bcd2384` (PSH).
- `stationary_holder.md`, frozen Git blob
  `6284deb73f74ef832b40ac7e9d3773ce692776c7` (ST).

Both complete files were retrieved from the fixed recovery commit
`b09fc4bba03e55b593d9a2cdaaa3de73d434980b`, read in full, and
materialized locally with exactly those Git blob hashes. Their
byte-exact imports do not alter the repository's existing source.
The inherited audited status and external parabolic input remain
as recorded by the repository; this note does not re-audit every
dependency of PSH.

PSH1 states structural Hölder continuity for any bounded classical
extremal solution on one stationary position coordinate q and every
velocity dimension d, satisfying

    M^-F-H<=v_1 partial_q F<=M^+F+H.

Its increment class is exactly the full d-dimensional even stable
class used by the original target, with no row factorization.

## The actual trace reduction

Let f_r be in ROD1's class: stationary, bounded and smooth, and

    f_r(x,v)=b_r(rho_r(x,v))

whenever rho_r(x,v)<=R_0. Define the full velocity trace

    F_r(q,v)=f_r(q e_1,v).

This is bounded on a full strip in q and all receiving velocities.
The complete velocity generator of this trace at a given q is
exactly the original velocity generator of f_r at x=q e_1: no
exterior values have been replaced.

On a fixed sufficiently small kinetic box in (q,v), with r also
bounded by a fixed fraction of R_0, the radial identity holds.
There all transverse derivatives partial_(x_i) f_r for i>=2 vanish
at x=q e_1. Indeed the x dependence of rho_r is through |x|^2,
and its transverse derivative is proportional to x_i. Thus

    v.grad_x f_r(q e_1,v)=v_1 partial_q F_r(q,v).       (RSP1)

The original extremal inequalities give the PSH pair for F_r on
that fixed kinetic box with enlarged source H_*=H+C Lambda M,
where C depends only on the fixed box and structural parameters.
Here is the essential-source passage without assuming continuity
of the true far exterior. First restrict velocity marks to a fixed
|w|<=delta_0 so all receiving points near the source box remain
inside the original classical region. Discarding the true tail
costs at most C Lambda M delta_0^(-sigma). The inner paired
extremals and the original material derivative are continuous
by local classical regularity and local Hessian domination, so
their a.e. inequalities extend to every interior source BEFORE
restriction to x=q e_1. On that axis the retained receiving values
are exactly F_r's. Restore F_r's complete bounded tail, paying
another C Lambda M delta_0^(-sigma). This proves the required
pointwise PSH pair with H_* while retaining all actual exterior
values. No pointwise bound for an arbitrary representative of h
is asserted on the lower-dimensional trace itself.

A fixed kinetic rescaling brings the box to PSH1's domain, preserving
the structural stable bounds and multiplying the source by a fixed
factor. Its complete receiving trace remains bounded by the same
global M. PSH consequently gives a uniform Hölder modulus for F_r
on a fixed smaller box, independent of the radial shape and of r.

Finally, inside the radial core,

    f_r(x,v)=F_r(|x|,v).

Since `||x|-|x'||<=|x-x'|`, the PSH estimate on the two trace points
(|x|,v) and (|x'|,v') transfers directly to the full d-dimensional
position points. This proves the stationary radial proper-class
conclusion already from the inherited theorem. The fact that the
original profile need not be globally radial causes no issue:
PSH uses the true bounded velocity exterior of F_r, and the radial
identity is required only on the local comparison box.

## What remains new in the current notes

LOG proves an explicit uniform coupling theorem for finite-rate
one-sided Borel overshoot chains, including arbitrary common
nonhomogeneous layer sequences. ROD extracts a causal logarithmic
equation from exact zero-velocity radial tests and proves exponential
log-layer forgetting without a shape hypothesis. RLH supplies a
small-scale weak-scaling renewal proof using polynomial overshoot
moments and obtains local logarithmic Hölder continuity. These are
different mechanisms from PSH's fixed-set scalar coarea crossing
and its nonzero-velocity ordinary parabolic theorem.

The new proof is self-contained apart from its explicitly linked
elementary local notes, uses only finite-cutoff Borel chains, and
keeps explicit layer constants. It may be reusable in a genuinely
new class or in a future main-target argument. It does not add a
stationary radial class that the repository had previously failed
to control. The main unrestricted time-dependent/nonradial kinetic
target remains unresolved.
