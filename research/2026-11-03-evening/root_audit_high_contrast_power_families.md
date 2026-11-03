# Independent audit of the complete high-contrast power construction

Date: 3 November 2026. Reviewer: `/root`, separate from the author.

CANDIDATE_VERSION: `counter_high_contrast_power_families.md`, Git blob `3e4b4d19de60e1e94bb7470525b22fc3b2997386`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete read and independent reconstruction of HCP1--7. Written mathematical audit, not formal verification.

VERDICT: NO_GAP_FOUND in the stated fixed-power, sufficiently high-contrast scope. This is not a refutation of the exact target.

## Full curvature and transport

The regularized radius is smooth for every r>0 and 1-Lipschitz in v. Its first and second velocity derivatives give the small-mark bound C rho^(p-2)|w|^2; the full large-mark integral is finite uniformly for p<=sigma/2. Thus both the complete curvature mass and transport have upper bound C rho^(p-sigma), with all exterior values included.

On each selected receiving annulus, L>=R_p/2 and the exact radii satisfy (L-1)rho<=rho_+,rho_-<=(L+3)rho. Their phase errors are at most sqrt(p)/2. The radial amplitude gain is at least 1+4p, while the sine loss is at most p/8. Both receiving values therefore exceed the entire departure range by 3p rho^p in the selected sign. The full centered difference, including both departures, has the asserted signed lower bound 6p rho^p. The stable measure of the annulus has order sqrt(p) p^(sigma/2) rho^(-sigma), which yields the exact lower power p^((sigma+3)/2) rho^(p-sigma). The fixed core is chosen after p so that all these receivers remain where both cutoffs equal one.

## Row realization and source

With P,N defined using one half of the positive/negative centered differences, the displayed row realizes exactly the convex combination of the two nonlocal Pucci extrema. Its coefficient at zero curvature is immaterial and remains elliptic. The sufficient contrast guarantees that transport lies between these extrema at every core point, so h=0 there. Outside the fixed core, rho_r is bounded below uniformly in r. For a small-mark ball of radius a fixed multiple of that lower bound, all intervening radii retain a positive lower bound; the remaining stable mass is finite and the profile is uniformly bounded. This justifies the uniform exterior forcing estimate, including the core boundary and cutoff transitions. Each constructed f_r is a genuine smooth classical solution with a Borel increment-even row and the prescribed complete exterior profile.

## Exponent and quantifier check

At the two explicit interior points, the radii are exactly r_n and 2^(1/(2(1+sigma)))r_n. The chosen sine-peak sequence and p_0 give a difference at least c r_n^p at Euclidean distance r_n^(1+sigma). Division by the fixed-in-r data bound preserves divergence for every alpha>p/(1+sigma).

For each p, d,sigma,lambda,Lambda, the core, cutoffs and data bound are fixed before r tends to zero. However the sufficient Lambda grows as p decreases. The resulting upper restriction on a possible structural exponent is valid; taking p to zero at varying contrast does not defeat every positive exponent for one fixed tuple. No original-law realization, density estimate, coefficient regularity, source-receiver symmetry, or automatic reference-action premise is used.

MOST_FRAGILE_STEP_RECONSTRUCTED: the full two-receiver annular curvature estimate at arbitrary core (x,v), rather than only at the center or for a leading radial term.

SCOPE_CHECKED_AND_NOT_CHECKED: checked every d>=1 and sigma in (0,2), all sufficiently small fixed p, the explicit sufficient high contrast, full kernel/source construction, all velocity receivers, and the exact Euclidean exponent failure. Not checked or claimed are optimal contrast, a fixed-contrast zero exponent, or a positive-exponent theorem for arbitrary rows.
