# Audit: spatial square functions inside the history integral

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen target: `../notes/fourier_spatial_square_function_maximal_leakage_obstruction.md`,
SML26 v1, Git blob **b29027b85fb881c0f17d0c574742c27613b7eeb0**.

Verdict: **NO_GAP_FOUND in the exact one-clock calibration SML4--8
and its proper-class realization.** The obstruction concerns the
specified L1-in-history/ell^p-in-frequency seminorm. It is not a
counterexample to physical smoothing or to another coupled norm.

For the identical two input profiles the vector fractional seminorm
is exactly 2^(1/p) times the scalar seminorm. The first full clock
densities are independent of observation time, so retaining clock/mark
data produces precisely the ratio in SML4. Projection to the waiting
event with threshold A_N gives probabilities e^(-1) and e^(-(3/2)^sigma).
The integral of their density maximum is 1 plus half their L1 distance,
which is at least 1+delta_sigma. For finite p>1, Minkowski on this event
and its complement proves SML7. The two resulting vectors are not
positively collinear, so strict convexity makes its lower bound greater
than one. The normalized two-point power means increase with p and are
dominated by p_1+p_2, proving the limiting maximal-leakage statement.

The nonzero outgoing phase has a genuine FMP1 row with the stated
strict ellipticity reserve. Its retained event factor is rho; the fair
sign merely creates two identical half-weight data copies. After each
fixed sign both frequency indices undergo the same translation, which
preserves the stated translation-invariant spatial norm. Consequently
the loss persists at fixed strict ratios sufficiently close to one,
independently of the fractional order.

On a<h, the true finite-horizon indicator is identically one throughout
the input interval [h,2h]. Restricting the nonnegative history integral
to those data supplies a lower bound and removes only exponentially
small waiting probability as N increases. The physical mark annuli
exhaust two fixed probability laws, so restricting the perturbation to
a sufficiently large finite-intensity annulus removes arbitrarily small
mass. All other physical marks still carry the full baseline. Thus the
strict calibration occurs in the finite-band class as well as in the
full-activity class. It does not depend on suppressing physical tails.

