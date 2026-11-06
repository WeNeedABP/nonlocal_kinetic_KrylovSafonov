# Independent exact audit of the finite Bellman bracket

Date: 2026-10-26. Reviewer: `/root/clock_variance`.

**NO_GAP_FOUND for the exact finite-stencil certificate.** The global
maximum J_* of the specified finite problem satisfies the conservative
outward-rounded decimal bracket

    .49905276131305 <= J_* <= .51035031609384.

The exact fractions and the relative bracket width
.022637996734162665... are in the certificate JSON. This is a rigorous
finite-dimensional bound, not a continuum estimate or counterexample.

## Frozen inputs and independence

- Certificate generator `kinetic_bellman_certificate_20261026.py`:
  SHA1 `d47396a07a86b3a2ab3f52339f93ed4dfdab1d81`.
- Certificate JSON: SHA1 `0834f016b64ff76bd6033f29836bcc258c043161`.
- Envelope NPZ, after the certificate added its fixed-data fields:
  SHA1 `4844081b6b4f8b2f4bfe84314a55bb11746f8123`.
- Selected-kernel witness
  `kinetic_global_fixed_m2_c16_run2_20261026_incumbent_0001.npz`:
  SHA1 `8c035f2cdc72d8031b8cfb964c33d282700092f3`.

The reviewer read the complete generator and wrote
`kinetic_bellman_independent_audit_20261026.py`, SHA1
`8015360c13dfbff0bfc0cb51139482d2dc4421e9`.
This verifier imports NO optimization model or certificate code. It
reconstructs the finite stencil from saved arrays, uses its own Fraction
arithmetic, and checks all 504 fixed entries and 126 interior rows.
Its JSON result, SHA1 `ff991ae398a39cd4a4ecaa4f512646be1fc29ecd`, reports
exact agreement with EVERY certificate numerator and denominator,
including the residual extrema, three repair slopes, objective bounds,
relative width, and input SHA256 hashes.

The reviewer previously audited the finite model and floating envelope
arrays. The author suggested the Bellman construction; the reviewer
checked its comparison algebra and independently suggested the same
linear-time residual repair before reading the exact certificate code.
Thus this is an independent implementation/arithmetic audit with that
shared discussion disclosed, not a blind discovery of the proof method.

## Precisely certified finite problem

The grid is nx=9, vm=2, nt=6, with observation time .75,
lambda=.25, Lambda=4, sigma=1. Every stored float, including each radial
weight, fixed boundary value, and witness coefficient, is interpreted as
its exact dyadic rational. In particular the prescribed g_i are the
stored binary64 evaluations of (1+tanh(4x_i))/2. The radial weights are
the stored finite quadrature weights, not the exact real evaluations of
their analytic formulas. No unproved identification of rounded data
with exact transcendental data is made.

Initial, spatial-boundary, velocity-exterior and far values are all
fixed. At every interior point the equation is backward Euler plus
upwind transport equal to sum_k w_k a_k D_k, with independently chosen
coefficients a_k in [.25,4] shared between each pair of opposite
velocity increments. All such finite policies, including arbitrary
time dependence, are included in the upper bound.

## Universal upper comparison

For every admissible policy a, let A_a=T-L_a. Its current-time blocks
are nonsingular M-matrices; backward substitution in time gives the
comparison principle with prescribed boundary data. The exact discrete
Pucci operators M^+ and M^- are the maximum and minimum over the
per-radius coefficient intervals.

The saved arrays U,L need not be exact Bellman solutions. Exact rational
evaluation instead supplies

    T U-M^+ U >= -e_U,
    T L-M^- L <=  e_L,

with e_U,e_L>=0. Because adding a scalar multiple of time changes T
by that scalar and leaves all velocity second differences and spatial
differences unchanged,

    U_bar=U+e_U t,        L_bar=L-e_L t

are respectively a supersolution and subsolution for EVERY policy.
At time zero the correction vanishes; at the other prescribed boundary
points it has the correct sign, and the uncorrected boundary data agree
exactly. Thus L_bar<=f<=U_bar for every admissible exact finite solution.
At the two objective points, both at T=.75, this yields

    J(f) <= U(high)-L(low)+(e_U+e_L)T.

The generator computes precisely this exact rational upper bound. The
floating Howard iteration's stopping rule is irrelevant to validity:
the exact residual repair would remain valid for any saved arrays with
the stated boundary agreement.

## Existence of an exact feasible lower witness

The selected witness kernel consists of exact dyadic coefficients in
[.25,4]. Its exact fixed-data M-matrix system has a unique exact solution
f_a, even though no exact dense inverse is computed. The discrete maximum
principle keeps f_a in [0,1]. Let w be the saved floating array, now
interpreted rationally, and let e_w bound every exact residual
|A_a w|. Its boundary agrees exactly. Comparison with

    w-e_w t <= f_a <= w+e_w t

gives the exact objective lower bound

    J(f_a) >= w(high)-w(low)-2 e_w T.

This proves existence of an admissible exact finite witness with the
reported lower objective; it does not mistake the floating array itself
for a perfectly feasible rational solution. The independent verifier
checked the coefficient interval and all boundary equalities needed in
this argument.

The coefficient box is compact, and the fixed-policy solution depends
continuously on it because every system is invertible. Hence the finite
maximum exists; taking a supremum would suffice for the same bracket.
No solver dual bound or numerical MILP optimality assertion enters this
certificate.

## What remains outside the result

The certified relative bracket is approximately 2.2638 percent. It does
not identify the exact maximizing policy. More importantly, it gives
no consistency estimate when spatial, velocity and time meshes vanish,
no control of an interpolated continuum equation, and no bounded
classical solution sequence violating or proving the original Holder
target. Those remain separate research obligations.
