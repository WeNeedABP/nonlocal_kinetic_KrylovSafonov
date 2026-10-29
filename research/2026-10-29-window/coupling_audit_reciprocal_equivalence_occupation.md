# Independent audit: reciprocal equivalence and occupation

Date: 2026-10-29. Auditor: `/root/coupling`.
Result: **NO_GAP_FOUND in the stated scope**, with the strict-crossing
interpretation of the coarea conclusion recorded below.

Audited source: `trace_reciprocal_equivalence_occupation.md` (REO),
Git blob `e14dfb936ab8fd0987671d4e1adad8a5cf880479`.
The complete source was read and its transformations reconstructed.
BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
`9787c61555d466c8384379df896b0bb8ee569412`, and its independent audit
`root_bounded_copy_spectrum_audit.md`,
`ccc89d14cc8716f0b19aa7a1868821e4ca79b5ec`, were read in full.
The exact ASH and RCG inputs are respectively
`4c695d135f9940f65d825d140fac0874a66daa90` and
`eb05e2790378d92ae58269a5194d84d2825a52e3`; their complete formulas and
the previously audited actual-law interfaces were checked again.

## 1. The mark comparison and both entropy directions

For reciprocal state r in a fixed positive compact interval, the exact
row is

    q(z)=|1+z/r|^(sigma-1) a(rz/(r+z)).

At small marks the mark displacement is O(z^2). On every active smooth
shell its scale is comparable to 1/|z|, so its profile difference is
O(|z|). Only uniformly many shells occur at a mark. Crucially the
possibly arbitrarily oscillatory state phase is unchanged in this
comparison. Thus |q-a|<=C|z| uniformly, and both the quadratic rate and
the small-mark first-moment difference are bounded by a constant times
the integral of u^(1-sigma) at zero.

Off zero, the reciprocal pole has density comparable to
|z+r|^(sigma-1), whereas the receiving tail is Cauchy. The forward and
reverse entropy integrals are finite: at the pole their only new
terms are u^(sigma-1)|log u| and |log u|, and at infinity they are
u^(-2)log u and u^(-1-sigma)log u. All are integrable in the claimed
range 0<sigma<2. The source correctly avoids asserting a global
quadratic likelihood cost at the pole.

## 2. True likelihood, positivity, and the drift

For gamma=a/q before exit and gamma=1 afterward, clamping gamma toward
one gives a true L2 stochastic exponential at each finite clamp level.
Its squared rate is uniformly bounded in the state for that level.
Convex entropy decreases under this clamp, so the localized
Z log Z identity gives a bound independent of the clamp. The negative
part of Z log Z is bounded and the fixed-clamp L2 bound pays this
localization.

On sufficiently small marks all clamps N>=2 already agree. The
remaining actual jump count is finite. Their positive products
converge, and their compensators are dominated by the sum of the old
and desired finite rates. Hence the likelihoods converge almost
surely at each finite horizon; entropy uniform integrability gives
L1 convergence and a true martingale limit. The same reasoning
conditional on the initial past preserves that past law.

The small-mark log has a square-integrable compensated part and an
absolutely convergent O(z^2) correction. There are only finitely many
remaining finite log factors. The limit is therefore strictly
positive, not merely nonnegative. This supplies genuine equivalence
of the finite-horizon path laws.

The truncated drift of the exact reciprocal row is the absolutely
convergent integral of z(q-a). The compensator change contributes
z(a-q), cancelling it. Retaining the exit jump in the old regime is
consistent with this calculation. The unchanged identity Y'=R then
gives the actual even target law. The entropy identity in the reverse
direction uses absolute large-log integrability, already proved, and
does not require the unavailable global L2 likelihood estimate.

## 3. BCS occupation and its transfer

The target is exactly BCS with digit cost D=1, lattice factor kappa=N0,
and Fourier variation at most epsilon<a0 at each mark. Its arbitrary
measurable velocity frequencies are permitted by that theorem.
Choosing one fixed B large enough for both BCS and the endpoint
construction is compatible. BCS gives the stated real clock-position
L2 occupation bound, uniform over initial phase probabilities.

For any deterministic planar null set, the target occupation integral
vanishes almost surely. Equivalence transfers that same pathwise zero
to the original reciprocal law. It transfers absolute continuity,
not an unweighted L2 norm. The bounded strictly positive weight
min(Z_S,1) gives the separate weighted L2 assertion by domination.
Conditioning this weight on an unchanged stopped prefix preserves
strict positivity and domination for prefix functionals.

The quantitative small-set modulus follows by adding an independent
uniform observation time and applying binary relative entropy in
the Q-versus-P direction. It tends to zero but is not a power bound.
Conditioning on stopping-time birth parameters and then mixing pays
the asserted conditional/mixture extensions.

Before the original cone exit, dt=R ds with R bounded above and below.
The planar coordinate swap preserves null sets. It therefore transfers
AC occupation to the original physical prefix, and boundedness of R
also pays the claimed positively weighted L2 occupation on buffers.
Increasing finite clock horizons covers finite positive-velocity
prefixes. The appended target continuation is not mistaken for an
original physical continuation.

## 4. Coarea scope and the exceptional levels

The exact coarea identity is the one displayed in REO7.1, with the
strict crossing event

    X_birth < x < X_exit.

Each positive-velocity prefix is bi-Lipschitz in the position clock;
the inverse Jacobian 1/V lies between fixed positive constants.
AC planar occupation and disintegration imply that for Lebesgue-a.e.
level x the hit-time measure restricted to this strict crossing event
is AC in physical time. Removing that bounded positive Jacobian
preserves the measure class. Endpoint choices affect a null set of
levels after integration.

This conclusion concerns subsequent crossings, as specified in the
source. It does not assign a zero-age hitting time to levels already
below the birth position. The exceptional set can depend on the
stopped law or birth cohort; the prescribed focal level may belong
to it. Thus a singular first-hit component at that level is fully
consistent with the occupation conclusion. Nothing here proves
independent-pair crossing AC or a classical counterexample.

The unrestricted Holder target remains unresolved.
