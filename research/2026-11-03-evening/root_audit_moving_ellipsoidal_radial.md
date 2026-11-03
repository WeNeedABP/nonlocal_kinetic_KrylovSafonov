# Root audit of determinant-normalized ellipsoidal radial profiles

Date: 3 November 2026. Reviewer: /root.
Source: counter_moving_ellipsoidal_radial_holder.md,
323a588680ca239c0524b5abd8a8ef65c38f3723.
Verdict: NO_GAP_FOUND in MER1--6 as a proper-class application of the
audited OSP/TSB theorem. The constants retain the stated metric bounds
and fixed core; no conclusion about arbitrary profiles is added.

For a=(det A)^(1/d), direct expansion gives
j_r(z)/a=j_(r a^(-1/(2q)))(a^(-1/q)z). Thus the transformed A has
determinant one, with exactly the displayed fixed eigenvalue bounds,
and the transformed B and r remain in their stated uniform ranges.
This is an exact change of reduced coordinate, with no omitted a' source.

The 2d actual traces have common reduced value y. At their velocity V,
the velocity derivative of f vanishes by its local evenness. Differentiating
the actual classical trace is therefore valid without differentiating B
or r. The material derivative contains the two terms in MER5. The signs
cancel the translation term, while the arithmetic average over j of the
quadratic term is (y/d)tr(A_tilde^(-1)A_tilde')=0. This trace identity
does not require simultaneous diagonalization of A and A'.

In direction theta, the scalar receiver threshold is
|w|>sqrt(s_r(z)/(theta^T B_tilde theta)). Polar integration therefore
gives MER6, including its factor 1/sigma. Its density is a time-dependent
positive scalar multiple of the radial base. Hence its decreasing-density,
weak-scaling and uniform N_t(1) properties are exactly those required by
TSB, with a_0=sigma/(2q), a_1=sigma/2. The ellipticity ratio is unchanged
because the angular scalar is included in the common base.

The true original tail is bounded BEFORE a.e. inequalities are extended
to the actual traces. Only the locally classical inner receiver integral
and material derivative are extended by continuity; then the bounded
auxiliary scalar tail is restored. Thus neither full exterior continuity
nor time continuity of B or r is smuggled into source sampling. The common
scalar extremal interval can be averaged across all traces, and projection
onto it supplies a Borel row and bounded scalar source.

The chosen core levels and fixed receiver cutoff lie inside the asserted
profile box. Uniform phase Lipschitz bounds for the normalized coordinate
transfer the scalar exponent beta to a fixed moving inner box. Temporal
regularity is obtained only on a fixed common outer phase patch through
the actual-equation STF2 bridge; a rapidly moving coordinate is not
composed with a scalar time estimate. This verifies the stated
beta/max(1,sigma) exponent and its speed-independent constants in that
scope. The stationary-coordinate stronger beta statement is consistent.

The result rules out arbitrarily fast uniformly elliptic shape motion
within this exact scalar-profile class. It does not supply a representation
or an estimate for a general solution of the saved problem.
