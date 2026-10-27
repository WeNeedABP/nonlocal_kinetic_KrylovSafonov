# Audit of coordinate-monotone and all-dimension focus calibration

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen inputs read in full:

- CMB: `coordinate_monotone_focus_bank_calibration_20261026b.md`, 38802b6a406bd6b097425a110957c0f052c53657.
- VFB: `vector_focus_bank_receiver_calibration_20261026b.md`, 3af90659bfd6e7d40ade327b0ffca417f5c1363a.
- Shared MFB: `monotone_focus_bank_receiver_observability_20261026b.md`, 5ac1fb14b6afa5107c817053d72dddbc3692c39d, separately audited in e93121dcab296a9c29e658b56f9aafc7be8587b4.

Verdict: NO_GAP_FOUND in both stated extensions.

CMB's quantile grid is correct: -cos(pi i/m) has successive arcsine probabilities 1/m. Telescoping upper-minus-lower corner values in one coordinate and then summing that coordinate's m grid intervals gives at most one, even while the other coordinates take the chosen lower or upper endpoints. Summing all other cell indices and dividing by m^N gives 1/m per coordinate, hence N/m in total. Monotonicity gives the pointwise corner bounds even on assigned half-open boundaries.

Each fixed cell preimage has Haar-null boundary. Continuous minorants and majorants can be built by taking zero and one respectively near that boundary, with transitions inside arbitrarily thin strips. Thus half-open cells present no obstruction to pointwise brackets with arbitrarily small Haar gap. Finite uniform Fourier approximation with the stated shifts preserves those brackets. Multiplying by the nonnegative corner values and summing gives a single finite coefficientwise envelope, uniformly over all links. No monotonicity or regularity in time is needed, and finite corner evaluations preserve measurability.

CMB's paired-product likelihood ratio is coordinatewise increasing: the derivative of log[(1+eta z)/(1-eta z)] is 2eta/(1-eta^2 z^2)>0. Its logistic composition and arbitrary common prior odds therefore belong to the stated link class. This is a global function example, not a proof of its identification with an actual posterior. The source carefully maintains that distinction.

The robustness term is correctly normalized. Replacing F's receiver mean by G's mean costs at most twice integral H|F-G| in squared label loss. Summing populations gives 2A_H; division by two in the final energy inequality leaves precisely A_H.

VFB's receiving mode is the affine Fourier line B_m-r Lambda_m. Schwartz decay bounds every line integral uniformly: in coordinates perpendicular and parallel to a unit direction, |b+se|>=|s| and the uniform bound C(1+|s|)^(-2) is integrable. The change of variable contributes exactly 1/|Lambda_m|, while Lambda_m=0 remains an explicit nondecaying mode. The triangle inequality for the largest active frequency vector proves the stated finite-order norm-lacunarity condition in every dimension. Fixed arbitrary directions introduce no derivative or directional-localization loss.

Stable lower comparability on fixed bounded source and receiver velocity sets supplies the all-dimension Gamma coercivity with power d+sigma. The previously checked MFB Jensen and survival argument then applies literally. Neither proof assumes a high-dimensional phase density or TV convergence, and neither replaces receiving-state identity by current-law approximate classification. The finite bracket degree, coefficient envelope and required separation can depend on N and accuracy; that dependence remains explicit.

Provenance: the reviewer suggested the coordinatewise-monotone and Fourier-line extensions before their writeup. This audit reconstructs the author's precise finite brackets, constants and scope after reading the frozen notes; it is not a blind independent discovery of those proposed extensions.
