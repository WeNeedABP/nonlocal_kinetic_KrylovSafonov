# Independent audit of the all-order Riccati overshoot bound

CANDIDATE_VERSION: `counterexample_probe_outflow_overshoot.md` (ROS),
Git blob `de4473f4fa59b8787ce73d94a535ccdab21c74bf`, with REX1--5/REX8.2 as separately
audited in `riccati_explosion_realization_independent_audit.md`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read the complete ROS manuscript and reconstructed all three order
ranges, the stopped occupation inequality, and its harmonic-profile use.
This is written mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: ROS1--4 and the exact scale-dependent
overshoot/modulus conclusions. No modulus for an arbitrary bounded profile
at or above order one is supplied by this audit; no general kinetic target
closure is inferred.

VERDICT: NO_GAP_FOUND within this scope.

## Centered operator reconstruction

The barrier is bounded and nonnegative after adding $\ell^{1-\sigma}$.
It is decreasing as a function of $z$, $C^1$ across $z=R$, and has the
claimed derivative on the live interval. Its height is bounded respectively
by $CR^{1-\sigma}$, $C[1+\log(1+R/\ell)]$, and $C\ell^{1-\sigma}$.
The positive cap only lowers receiving values at live points.

For $\sigma<1$, the raw positive-increment estimate is integrable at zero.
The small-mark linear bound gives
$CR^{1-\sigma}(y+\ell)^{-\sigma}$, and the tail bound gives
$CR^{1-2\sigma}$, which is no larger than a constant times the former
because $y+\ell\le2R$. This verifies the subunit generator bound.

At $\sigma=1$, after scaling by $\ell$, concavity kills every positive
centered difference for $w\le y+1$. Put $A=1+y$. On the remaining region,
positivity requires $w>w_0=eA^2-A$; note $w_0>A$ for $A\ge1$, so this
threshold is compatible with the preceding split. Integration by parts
gives exactly

$$
\int_{w_0}^{\infty}\log\frac{A+w}{eA^2}\,\frac{dw}{w^2}
=\frac1A\log(1+A/w_0)\le\frac1{w_0}\le CA^{-2}.
$$

Restoring scale gives $C\ell/(y+\ell)^2\le C/(y+\ell)$.
Thus the critical-order generator estimate has no logarithmic loss;
the logarithm in ROS1 comes from barrier height, as stated.

For $1<\sigma<2$, the scaled upper bound for a possible positive centered
difference is

$$ h_\infty-1-2h(y)
=\frac{2(1+y)^{1-\sigma}-\sigma}{\sigma-1}. $$

It is nonpositive beyond the stated finite $Y_\sigma$.
On $0\le y\le Y_\sigma$, the radius-$1/2$ receiver neighborhood avoids
the sole convex corner at $-1$; $h$ is uniformly $C^{1,1}$ there.
The small-mark centered integral is therefore bounded by a multiple of
$\int_0^{1/2}w^{1-\sigma}dw$, and the remaining bounded tail is integrable.
This proves the compact-range bound, which can be written
$C_\sigma(1+y)^{-\sigma}$ after enlarging its constant. Scaling amplitude
and mark size yields exactly
$C\ell^{1-\sigma}(y+\ell)^{-\sigma}$.

All three estimates use only evenness and the upper multiplier bound.
No receiver derivative of the kernel is used.

## Drift, stopping, and entrance errors

The Riccati drift supplies
$-(a/16)R^2(y+\ell)^{-\sigma}$ on $(R/4,R)$.
For superunit orders absorption is precisely
$\ell^{1-\sigma}\le cR^2$, equivalent to
$\ell\ge L_*R^{-2/(\sigma-1)}$ with a sufficiently large fixed $L_*$.
The other two orders need only large $R$.

Stopped Dynkin and the nonnegative barrier give its height divided by
$cR^2$ as the bound for
$E\int(R-Z_t+\ell)^{-\sigma}dt$.
For each fixed positive $\ell$, the live neighborhoods are regular; the
two exterior corners have an integrable jump-tail contribution. Stopping
below $R-\varepsilon$ and passing to the full exit is justified as in the
earlier audit: an inward jump at a continuously announced upper approach
has probability zero under a time-continuous compensator.

The intensity of an exit jump to above $R+\ell$ is at most
$(\Lambda/\sigma)(R-Z_{t-}+\ell)^{-\sigma}$, so its stopped expected count
has exactly the displayed occupation bound. The entrance overshoot and
lower-exit events each cost $CR^{-\sigma}$ using the already checked
uniform lifetime and stopped-noise estimates. These are discarded events,
so no unjustified restarting after a lower exit is needed.

## Harmonic consequence and scale limits

On the complement of the overshoot event, the stopped state lies in
$[R,R+\ell]$, giving the stated one-sided modulus term. Bounded optional
stopping therefore proves ROS4.1. For $\sigma=1$,
$\ell=e^{-R^\kappa}$ with $\kappa<2$ makes the error tend to zero.
For $\sigma>1$, $\ell=R^{-\kappa}$ works for
$\kappa<2/(\sigma-1)$, and the critical scale gives the stated fixed-$L$
error $CL^{1-\sigma}+o(1)$ with the required order of limits.
For subunit orders, sending $\ell\downarrow0$ bounds the event of a
strict overshoot and recovers the continuous-upcrossing conclusion.

The manuscript correctly leaves the critical/supercritical profile modulus
unproved. Its probabilistic overshoot estimate is unconditional for the
stated actual laws; its new profile constancy statement remains conditional
on that explicitly stated modulus.
