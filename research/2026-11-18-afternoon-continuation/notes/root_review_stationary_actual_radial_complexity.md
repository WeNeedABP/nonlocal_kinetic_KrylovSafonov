# ROOT-SAR30-A1 — Audit of intrinsic radial complexity on an actual stationary law

18 November 2026. Reviewer: `/root`. **NO GAP FOUND in the stated actual-law auxiliary theorem.**

Source: SAR30, `scalar_stationary_actual_radial_complexity.md`, exact
blob `8cc1992a150418414842b15addabd6b91b76966a`, read in full. The
previous identifier SAC30 was changed to avoid a repository collision;
its first source `b07416d036693aec6b4da04162a9ca854b9dcb4c` is retained.

## 1. Actual interval mass and uniform high-frequency innovations

For the nonnegative cutoff supported in B, the full generator is
bounded below by -C r^(-sigma) on B and is nonnegative outside B.
Keeping just receivers in its middle half gives c r R^(-1-sigma)
on Q outside B. Stationarity therefore proves the relative interval
mass bound without assuming a density. All omitted tails have a
favorable sign outside B; the bound inside B includes all marks.

The band columns have opposite saturated signs on fixed-fraction
subarcs in every new period. Their Lipschitz bound C c_j n_j is
uniform in the final number of columns: higher modes contribute a
geometric series with ratio at most K/L_0. This is necessary for the
recursive projection argument and is correctly retained.

If the previous j-by-j Gram determinant is at least eta_0^(j-1)
and its trace is at most j, the product of its j-1 larger eigenvalues
is at most (j/(j-1))^(j-1)<=e. The stated lower bound on its smallest
eigenvalue follows. A best projection of a unit-bounded column has
L2 norm at most one, so its coefficient vector and Lipschitz norm
have exactly the bounds used in (S8). The next frequency can be
chosen independently of the final invariant measure and final N.
On each new period the projected function is close to a constant;
the two sign subarcs then force a uniform residual. The induction
and all original geometric summability conditions are compatible.

## 2. The budget lower bound permits arbitrary actual histories

The normalized Gram--Schmidt residuals form an orthonormal family.
Pairing their partial isometry with the column operator gives the
linear-in-N trace-norm lower bound. Removing the shared angular
column costs only a rank-one operator of trace norm at most a sqrt N.
Removing constants in the probability space kills the deterministic
radial baseline.

The averaged Hilbert profile map has Hilbert--Schmidt norm at most
B sqrt N, while the actual-feature map has Hilbert--Schmidt norm at
most R by Parseval and E||a_t||²<=R². Their product costs BR sqrt N.
The averaged error costs sqrt(N E_t/log 2). This argument is on the
FULL actual history probability space, so it does not assume the
features are functions only of present phase.

Crucially, the argument is made separately at almost every physical
time, whose velocity marginal modulo the period is the SAME invariant
measure. It therefore permits arbitrary time-dependent deterministic
profiles and baselines. Replacing this by a Gram estimate only in
time-averaged occupation would not justify that scope: an uncontrolled
direct integral in time would destroy the claimed nuclear bound.
The source uses stationarity correctly and does not make that exchange.

## 3. Full future, actual law, and norm comparison

The finite-interlacing construction and exact Euclidean/periodic test
passage are the previously audited FTM construction, now applied to
each finite smooth periodic row. The summed cosine field, decreasing
constant background and ORIGINAL constant row give the displayed
nonpositive source identically on the entire strip. Its full selected
clock is nonnegative, and source, absolute curvature and clock remain
O(alpha² n_*^(sigma-2)) uniformly in N. These are actual-time
identities, not one-time material jets.

On the selected bands, the actual GMR mark factor is at least
M |w|^sigma because its logarithm is at least one and kappa>=0.
Thus its norm dominates the ordinary logarithmic-square error budget.
The GMI and deterministic GHR comparisons follow by the same capped
factor inequality. Arbitrary angular changes and deterministic mean
subtraction have already been removed by the two projections.

The conclusion is a genuine obstruction to a STRUCTURAL joint
Hilbert/remainder budget from these one-height small-source/work
assumptions, even on an evolved law. It is not an occupation failure,
a source-free two-anchor construction, or a counterexample to the
unrestricted Holder target. The source correctly leaves those
distinctions explicit.
