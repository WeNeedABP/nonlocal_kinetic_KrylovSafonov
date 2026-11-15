# Independent audit: fixed-support physical-time Taylor remainder

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.

**Verdict: CHECKED / NO_GAP_FOUND in STR's mathematical refinement and implementation.**
This tightens a finite-profile certificate; it does not assert a target
counterfamily or remove any temporal, velocity, or finite-library gate.

## Exact versions

I read the complete proof note
`../notes/lag_fixed_support_and_local_time_controls_sharpen_the_exact_source_remainder.md`,
blob `6bdbabc3a8f5fca489c063d90ac66b5815ae93af`, and the complete code
`../code/lag_cauchy_support_specific_remainder_certificate.py`, blob
`a17655cb91db86ee17b95d03756702ab61d47f47`.

The unchanged physical-time wrapper `f73572c65751adf52bcf097202ca2db44beba5b1`
and local engine `38fe10c51cab7cbf7d18bd3e65a5aa83157622b6` retain their
independent audits `d16d49c10502e982a446cfa9c7c99ffe1fbe5df1` and
`d1649847394fc8a45fbf513b0f0e9f4d8e236e17` respectively. Their relevant
derivative and branch-call interfaces were reopened for this review.

## Formula and enclosure

For a fixed support multiplier ell_m, each signed branch is
e(f_t+v f_x+c|D_v|f)-d ell[f]. A mixed derivative alpha=(a,b,c_v)
has the coefficient in STR3: the time derivative contributes the
(a+1)-st PHYSICAL derivative, the diagonal is
e c pi|m|/R-d ell_m, and the transport coefficient at v_0 is
e v_0 i omega_x. Differentiating v once contributes exactly
e c_v i omega_x times the lower velocity-frequency power. There is
no derivative of the support, because it stays fixed on the entire
box. The sole remaining velocity dependence is
e(v-v_0)D^alpha f_x, bounded by the velocity radius times its norm.

Restricting already differentiated, physically scaled Bernstein
controls is legitimate: it changes the polynomial's parameter chart,
not the derivative being evaluated. `restrict_controls` first takes
the left branch at the right endpoint, then the right branch at
left/right; these are exactly the controls on the desired interval.
The degree-zero and endpoint cases are included. The derivative and
next-time arrays are elevated to the same degree before coefficients
are combined. Thus cancellation is retained without substituting an
unscaled local-time derivative.

For a common Bernstein degree, convexity gives the maximum over time
controls of the summed complex Fourier moduli. The two separate
maxima for the centered part and transport remainder are upper bounds
even if attained at different controls. Complex coefficient enclosures
and their outward square-root moduli are used throughout. Taking the
minimum of this valid bound and the previously audited uniform bound
is legitimate for EACH derivative and EACH signed branch. The old
total-order Taylor weights and signed monomial intervals remain intact.

## Implementation state and complete domain

The subclass stores the current leaf's complete physical interval and
fixed mark multipliers before bounding its two branches. It resets the
branch counter on every center calculation, uses sign + then sign -
in the same order as the frozen engine, and restores the original
remainder dictionary in a `finally` block. Cached restricted controls
are keyed by derivative order, both exact physical endpoints, and
target degree. No result from another interval is substituted.

The module-local factory substitution is confined to one sequential
certificate call and restored in `finally`, including exceptional
exits. The actual wrapper files are not changed. Exact C1 validation,
complete [0,1] leaf cover, receiving-tail norm, and physical oscillation
point checks therefore remain those of the audited wrapper. The new
method can alter subsequent adaptive partitions; only SAME-box
remainder/upper-bound improvement is claimed, which is the valid scope.

## Reproduced checks

I reran the complete focused self-test successfully. Its frozen result
is `../results/lag_support_specific_remainder_self_test.json`, blob
`58005b2cb41f9ed74f883c70d8d3139b40ce6b5c`. The run checked 30 exact
restricted physical derivative values and 1,620 full mixed-derivative
interval comparisons on unequal time pieces. The same-box refined
remainder and leaf upper bound were no greater than the old ones.
The complete mixed-profile calibration met H<=15/2 with 36 leaves;
its exact source upper was 7.49161270403072802762248. Factory restoration
was also verified.

These sampled derivative comparisons check implementation consistency;
they are not the logical justification for the uniform derivative
bound. That justification is the exact coefficient/convexity argument
above. The separate four-leaf remainder probe is recorded at
`../results/lag_fixed_support_remainder_probe.json`, blob
`89e71e318b85be82ff89afe620ec2fdd937982d4`; this audit does not promote
that illustrative local improvement to a completed global certificate
for the optimized f8 profile.
