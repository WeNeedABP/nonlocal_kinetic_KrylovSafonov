# Independent audit: the radial counterfamily removes the dimension restriction

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND.** The complete frozen target is
`communication_radial_power_kato_endpoint_counterfamily.md`,
`23bd930499faa6e70a13e0231162982dad93a31d` (RKE).
The angular predecessor was independently checked in
`alternative_audit_power_kato_endpoint_counterfamily.md`,
`95bb66c1df8dbd5291b60021db0c28fb7154f160`.
This receipt reconstructs the distinct radial cancellation and
the nonzero annular departure term; neither is borrowed from
the angular mean-zero calculation.

## 1. The regularized radial profile has the required signed residual

For fixed positive `r`, the function of `rho=sqrt(|v|^2+r^2)`
in RKE4 is smooth even at velocity zero. Its first two derivatives
have the stated `rho^(sigma-j) log(e/rho)` bounds. Its amplitude,
and that of the compact oscillatory bump, is uniformly bounded.

The local and intermediate mark ranges in the background generator
cost one logarithm by Taylor and amplitude bounds. For the far
range, evenness gives the exact expansion around the mark `w`.
The translated second difference and the diagonal departure term
each cost `C log(e/rho)`, by the same radial second-derivative
integral as in the angular construction.

The leading radial term now has no angular cancellation. To check
it independently, differentiate the uncut profile as a function
of the squared radius. For `|w|>4rho`, replacing
`sqrt(|w|^2+r^2)` by `|w|` changes it by at most

    C r^2 |w|^(sigma-2) log(e/|w|).

Its absolute stable integral is at most
`C r^2 rho^(-2) log(e/rho)`, which is a single logarithm.
For the remaining unregularized term, substitution
`y=log(1/s)` leaves the signed integral of `(1+y)sin y`.
The explicit primitive `-(1+y)cos y+sin y` has size `O(1+|y|)`.
The contribution from `4rho` to a fixed radius is therefore
`O(log(e/rho))`, and the fixed cutoff region contributes only
a constant. This verifies RKE8 without replacing a signed integral
by its much larger absolute integral.

The compact bump's exact transport and stable-generator scaling
is unchanged from PKE. Its far velocity tail is controlled by
`q^(-d-sigma)[log(e/rho)+log q]`, where `q=rho/r`.
Thus the whole residual has one logarithm in the core and is
uniformly bounded outside each fixed core.

## 2. The full annular response remains positive

The radial mark sign in RKE10 is Borel and increment-even in
every dimension, including dimension one. Its annulus starts at
`rho^a>=8rho`, so its translated receivers lie outside the
oscillatory velocity bump and inside the uncut background region.

Multiplying the unregularized background by that sign gives the
positive radial integral of

    log(e/s) |sin(log(1/s))| ds/s.

After the same logarithmic substitution, each complete period
has positive mean and is weighted by a linearly growing factor.
Up to endpoint losses of order `L_rho`, the integral is at least
`c_a L_rho^2`. The translation and regularization errors together
are at most `C rho^[2(1-a)] L_rho`.

The annular mean is NOT zero. The complete departure term is
`-f_r(x,v) int H_{r,v} nu`, including the oscillatory component.
Since `|f_r(x,v)|<=C rho^sigma L_rho` in the core and the annular
rate is at most `C rho^(-a sigma)`, this term has absolute size
at most `C rho^[sigma(1-a)] L_rho`. It is lower order than the
squared-log leading term, uniformly in position. Consequently
the full response `J_r(x,v)` is bounded above and below by
positive multiples of `L_rho^2` on a sufficiently small fixed
core. The bump has not been falsely declared annihilated.

## 3. Actual equation, all-dimensional Kato budget and endpoint failure

The coefficient correction divides the actual complete residual
by this complete response. Hence its contribution to the original
generator is exactly the residual. Its size is `O(1/L_rho)`, so
one fixed core enforces any prescribed positive strict contrast
`lambda<Lambda`. Outside that core the row is the additive
reference and the forcing is the uniformly bounded residual.
At the boundary the exterior branch retains exact equality.
All profiles are smooth, all exterior velocities are defined,
and every principal value is classical. Only the coefficient
and bounded forcing may be discontinuous at the core boundary,
as the target permits.

Choosing `a<min(1-theta,d/sigma)` ensures both `a sigma<d` and
`a<1`. The actual quadratic discrepancy is uniformly bounded
by `C |v|^(-a sigma)` in the core. The fixed additive stable
reference therefore gives the restart-uniform potential
`C int_0^u s^(-a) ds = B u^(1-a)`. Since `1-a>theta` and
`u<=1`, this is also `B u^theta`. The stronger intermediate
power is intentional and correctly handles dimension one at
orders above one. No position-dependent future is refitted.

At fixed interior time and `v=0`, the background cancels between
the two indicated spatial points. Their value difference is
exactly `2r^sigma log(e/r)` at distance `pi r^(1+sigma)`.
The endpoint quotient diverges, whereas the data norms,
ellipticity tuple, additive reference and Kato budget stay fixed.

For consistency with EHT, at velocity zero one of the two cosine
signs makes the full residual at least a fixed positive multiple
of `log(e/r)` regardless of the radial background contribution.
The upper squared-log response bound then gives actual action
at least `c r^(-a sigma)/log(e/r)^2`. For each fixed `r` this
action is bounded and continuous near the selected base; the
finite-annulus integrals remain continuous even though their
integrands contain a radial sign. Additive stochastic continuity
identifies the vanishing-time action average with that base
value. Thus there is no common linear reference-Kato constant.

RKE therefore establishes endpoint failure for every dimension,
every order, every prescribed sublinear positive Kato power,
and every fixed positive strict contrast. The conclusion is
compatible with KIB's every-strict-subendpoint estimate and
with the unresolved authoritative target, which asks only for
some positive exponent. No one-dimensional exception or
unrestricted counterexample is inferred.
