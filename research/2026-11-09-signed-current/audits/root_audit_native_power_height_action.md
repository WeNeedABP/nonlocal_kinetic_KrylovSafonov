# Root reconstruction of the concave-power height action

Date: 2026-11-09 UTC. Reviewer: `/root`.
Source: `../notes/native_concave_power_ground_state_action.md`.
Exact reviewed blob: `c0038d1bb7167b002456d57a2fe4cf26dc415958`.
Verdict: **CHECKED auxiliary theorem in its stated scope**.

Provenance: root reconstructed the original concave-power calculation and
the transformed characteristics, and supplied the Hölder argument now in
Section 4.1. That refinement is a coauthored calculation, not an independent
review of root's own contribution. The following is written mathematical
scrutiny, not formal verification.

For 0<p<1, the exact jump loss of G^p is G_-^p times
`1+p(r-1)-r^p`. Its continuous bracket loss has coefficient
`p(1-p)/2`. Dividing by G_-^p yields NPG4, including the existing
`p dK/G_-` clock. All three terms are continuous nonnegative predictable
measures. The product with their exponential cancels the whole clock;
the remaining drift is at most pb times the power height. Positivity,
localization and conditional Fatou justify the supermartingale without
presuming exponential uniform integrability. The lower bound alpha^p
and Jensen's initial bound give NPG6. Annular limits retain the actual
receiving ratio and full tails.

At p=1/2 the jump loss is exactly half the squared difference of square
roots, so NPG7 is a literal Hellinger action for qG'/G. The algebra
`(r^(p/2)-1)^2=2c_(p/2)(r)-c_p(r)` verifies NPG9 and the coefficient
in NPG10. It controls this ratio transform, not an additive reference
row or arbitrary coefficient contrast.

The sub-Markov kernel identity follows from the excessivity of G for
the common family and cancellation of intermediate height factors.
Missing mass is retained as killing. The jump density ratio is G'/G;
the compensating small-jump drift must change by the displayed integral.
Its localized absolute integrability follows from the actual Hellinger
action and the stable second-moment bound, after controlling the height
ratio on compact phase neighborhoods. Increment evenness and structural
two-sided bounds are not preserved automatically.

The alive-mass lower bound uses the pointwise endpoint G_T>=alpha and
Jensen applied to G_0. For a fixed power p<1, X=e^(-bt)G/G_0 is a
nonnegative supermartingale starting at one. Hölder with exponents
1/p and 1/(1-p) gives NPG14 exactly, retaining the unnormalized alive
density X_S^p. OPS then supplies the bounded error for NPG15. The
conditional initial-tag calculation gives pi_i^(1+p), and the same
Hölder calculation gives the moment exponent gamma(1-p). These formulas
do not identify the survival-conditioned future kernels with the
original ones. The source correctly retains the distinction between
alive purity, death records and common-time spatial communication.

No claim of uniform spatial overlap or a complete copied-current bound
has been verified or made. The unrestricted target remains open.
