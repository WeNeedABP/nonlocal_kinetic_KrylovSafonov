# Audit of the fixed coarse-observation bound for KJN

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/krylov_jump_fixed_coarse_observation_bound.md`,
Git blob `d04166987096e25f7355897635a806a557d066f1`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: root reconstruction of the separate
worker's complete written proof. The root suggested the weighted Gaussian
integration-by-parts mechanism before the worker developed the exact
partial-shell statement; this is a documented collaborative reconstruction,
not a claim of an uninformed independent audit or formal verification.

VERDICT: **NO_GAP_FOUND for this entire finite-N family with one fixed
positive coarse radius.** No general coarse-observation theorem is approved.

## Exact shell amplitudes

Integrating the KJN row over a partially included annulus changes the
moments to M_A(a), M_B(a), while the two translation operators themselves
remain unchanged. This gives KJC4–5, including the factor
`(rho/R)^(2-sigma)` and exact vanishing for `R<=rho/2`.
Expanding the cosine before applying each finite translation operator
gives KJC6–9. All derivatives fall on the fixed cutoff, so the amplitude
derivative bounds are uniform in rho and in the partial-shell parameter.
The factor 1/8 is consistent with the covariance factor 1/2 and the two
cosine decompositions. No approximate remainder accumulates across shells.

## Coarse resonance and weighted norm

For b_h=(-h,1), factoring the output phase reduces coarse convolution to
an oscillatory scalar Gaussian integral with frequency b_h dot xi.
After M integrations by parts its terms contain bounded directional
derivatives of the compact amplitude and Gaussian derivatives. Translation
in the polynomial weighted L2 norm costs only a fixed polynomial in the
scalar Gaussian variable. Minkowski therefore gives KJC10 uniformly in
0<h<=h_*<=1. Fine Gaussian convolution is bounded on the same weighted
space by its uniformly bounded polynomial moments.

For the four exact phase frequencies the coarse frequency is
`(eta-zeta u)/rho`, where u=h/rho^sigma. The two resonant signs really
survive at u=1; no false pointwise erasure is used. The two integrations
by parts suffice to integrate the resonant window against du/u, starting
at the fixed positive lower endpoint `2^-sigma`. Its cost is O(rho).
The nonresonant and u>=2 tails have cost O(rho^2). The covariance power
of u has the favorable sign and is bounded near the resonance. Summing
the norms before integrating is legitimate for every finite N and gives
the geometric bound independent of N.

## Potential and baseline

The combined observation noise has bounded second moment uniformly over
the allowed parameters. Restricting it to a sufficiently large fixed ball
preserves the polynomial lower bound of the original smooth density.
This pays the negative power in the potential's weight.

The genuine covariance quotient remains between its fixed elliptic
bounds. Hence the perturbative numerator is pointwise dominated by a
fixed multiple of the observed density. Expanding the potential and
applying Cauchy–Schwarz gives KJC18; its quadratic norm term can be
bounded linearly because the weighted norm is already uniformly bounded.
The shell integration therefore controls both amplitude endpoints.

The common density has uniformly bounded Lp phase gradients by its
explicit probability mixture and determinant-one shear. The extra fine
Gaussian has expected displacement O(h^(1/sigma)). The Lp translation
estimate followed by the difference-of-powers inequality proves the
integrable baseline bound. The coarse shear is held fixed during each
amplitude comparison, so no derivative of the moving shear is omitted.
Convexity gives nonnegativity of the full amplitude loss.

## Conclusion and limitations

The entire logarithmic-age loss is bounded by
`C(h_*^(1/sigma)+sum rho_j)`, hence by `C' rho_1`, uniformly in N and
physical time. The constants depend on the fixed coarse radius and the
specified smooth common density. They need not remain bounded as the
coarse radius vanishes or the density becomes singular. This precisely
separates the valid KJN fine-observation obstruction from an extension
that its current construction cannot support. It supplies neither native
decoder fidelity after coarse observation nor general law overlap.
