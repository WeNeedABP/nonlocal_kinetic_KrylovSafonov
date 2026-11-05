# Review of the fixed-center minimax covariance diagnostic

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Source read completely: `fixed_center_minimax_covariance_diagnostic_20261026b.md`,
Git blob `ef1b29386f79b88a6f0706e115952aa307e91550` (FCM).
Verdict: NO_GAP_FOUND for its exact identities and LOCAL closure obstruction.
This is inherited-context written scrutiny, not formal verification. The
reviewer identified the covariance issue independently during the child's
derivation and proposed the affine-outer-value strengthening.

The upper/lower center derivatives recover the actual optimizer velocity
with the stated signs. Adding or subtracting kappa|c|^2 gives the exact
convexity statements. The transverse-center expansion cancels all b^2
terms before the supremum over velocity pairs, so its convex dual indeed
requires only mean transverse velocity matching. It does not force each
active contact velocity to match.

I reconstructed the local quadratic profiles explicitly. Near an upper
contact v_2=s delta, putting z=v_2-s delta gives the penalized expression

    G+F_0-kappa delta^2-s A x_2+2kappa s delta b
                         -kappa b^2+2kappa b z-(L_u/2)z^2.

Its maximum is at z=2kappa b/L_u and contributes
2kappa^2 b^2/L_u. The lower quadratic well has penalized minimum
kappa L_v b^2/(L_v+2kappa). The remaining transverse minimization is
therefore exactly |−A x_2+2kappa delta b|+beta b^2 with beta as written.
For small x_2 its minimizing kink is b=A x_2/(2kappa delta), and the
resulting outer value is the displayed smooth quadratic.

At x_2=0 both active upper contacts have equal weight, the lower contact
is unique, and the mean transverse velocities and gradients match zero.
Nevertheless their covariance is −delta A. With A=2aK/delta, the two
upper physical transports and the lower one all equal zero, whereas
replacing each transport by a product of averages would produce 2aK.
The missing covariance is exactly −2aK. These signs are essential.

Subtracting the same velocity-independent transverse quadratic from all
upper branches cancels the outer quadratic without changing any contact
gradient at x_2=0. The outer value becomes affine; a positive fourth-order
localization makes a strict upper test with zero Hessian. Thus an estimate
based only on the outer test's Hessian does not repair the local gap.
Shrinking the spatial/time neighborhood keeps the profiles bounded, and
shrinking the velocity contact neighborhoods plus smooth flattening keeps
their velocity oscillation O(kappa delta^2). No uniform neighborhood is
asserted as K grows.

Finally the two convex functions Psi=U+kappa|c|^2 and
Chi=kappa|c|^2-L satisfy the same smooth mixed Hamiltonian inequality.
The smooth partial-Legendre calculation has the correct reversed sign.
At a center kink, however, it creates intermediate dual velocities that
were not individual upper contacts. The finite-contact example exposes
the corresponding transport covariance. Smooth dualization is therefore
not a valid nonsmooth closure without an additional argument.

The source carefully limits its conclusion: it does NOT construct a
classical solution on a fixed cylinder, verify the original kinetic
equation, refute all possible global envelope-system estimates, or refute
the target Holder assertion. It rules out the particular local minimax
or averaged-velocity closure, even with a smooth affine outer test.
