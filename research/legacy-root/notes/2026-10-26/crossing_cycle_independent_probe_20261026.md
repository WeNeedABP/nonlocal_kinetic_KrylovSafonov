# Crossing-cycle probe: complete reconstruction of signed entropy freezing

Date: 2026-10-26. Reviewer and freezing-argument proposer:
`/root/fresh_target_attack/crossing_cycle`.

Candidate reviewed completely: `pair_entropy_crossing_probe_20261026.md`,
Git blob `6319f99ce6dc295f32bbd574513d864d98516be5`.

**VERDICT: NO_GAP_FOUND in PET1--5's stated actual-law scope.**
This is a separate sampler's complete reconstruction, not an independent
discovery: I assigned the local entropy probe, identified the signed
freezing correction to its initial draft, and suggested the smooth-strip
extension. The author then independently reconstructed and incorporated
both. The source's first draft incorrectly said that freezing the signed
collision weight was unjustified. That assertion is superseded by PET4.

The full target remains unresolved. No full-class upper comparison and
no admissible counterexample was obtained in this probe.

## CC1. Exact stochastic tube identity

The inputs are the complete LCO statement and audit, OCS, and TCF with its
complete audit. In the original joint filtration, put

    z_i(r)=f(t_star-r,X_i(r),V_i(r)),
    g(r)=z_0(r)+1-z_1(r)>=0.

The original low/high comparisons give, for every bounded stopping time
rho before the retained common-domain stop,

    E g(rho)<=2 delta,
    E([M_0]+[M_1])_T<=C_E delta,
    dz_i=dM_i+b_i dr, |b_i|<=eta, eta T<=delta.

For a fixed receiver u and smooth F(c,z_0,z_1), differentiate the oriented
primitive B=integral_(X0)^(X1) F(f(t_star-r,x,u),z)dx. The moving-boundary
terms are -V1 F(f_1^u,z)+V0 F(f_0^u,z). The PDE contributes

    -integral F_c(f,z)(L_K f+h)dx
        +u[F(f_1^u,z)-F(f_0^u,z)].

These sum to PET2.1 with the stated signs. At a source-velocity jump the
positions and fixed-receiver interior field are continuous. The only
jump remainder is therefore the two-variable Taylor remainder in z.
Its absolute value is at most

    C |X1-X0| ||D_z^2 F|| (|Delta z0|^2+|Delta z1|^2).

This also covers simultaneous original common events, without declaring
their cross variation zero. On a tube of width l, its expected total
variation is O(l delta). The bounded predictable linear z-integrands
have zero expected martingale integral; their drift costs O(l eta T).
No derivative of K or unproved collision trace is used.

## CC2. Why the signed coefficient really can be frozen

Write

    G(c,z)=F(c,z)-F(c,0,1).

Then |G(c,z)|<=C_F g, uniformly in the interior color c. Apply the exact
tube identity to G, rather than estimating |G_c L_K f| pointwise.
With bounded alive and receiving velocities, the endpoint boundary
action has expectation O(delta T); its primitive endpoints cost
O(l delta). Source drift, endpoint-color drift and the Taylor remainder
cost O(l delta). Consequently

    |E integral w H integral_(X0)^(X1)
        [F_c(f,z)-F_c(f,0,1)] L_K f dx du dr|<=C_F C delta.   (CC2.1)

This is a signed expected-flux estimate. There is no corresponding bound
on the integral of the absolute value in this proof.

For a continuous adapted clock weight with pathwise total variation at
most W1, put A=TV(w). The inverse levels rho_a of A are stopping times.
The Stieltjes change of variables and nonnegativity give

    E integral g dA
      =integral_0^W1 E[g(rho_a)1_{rho_a<=T}]da
      <=integral_0^W1 E g(rho_a wedge T)da
      <=2 W1 delta.

The stopped extension of g is used here. This verifies PET4's adaptive
clock argument; replacing the optional bound by a deterministic-time
bound alone would not justify this step.

## CC3. Actual smooth LCO strips retain the estimate

For Y=X1-X0, use a fixed smooth chi equal to one on [-1,1] and zero
outside [-2,2]. Differentiate chi(Y/l) B_G. All source-jump and primitive
terms are supported where the tube length is at most 2l. The extra
finite-variation term satisfies

    |chi'(Y/l) Y' B_G/l|<=C |Y'| g<=C R g.

Its expected time integral is O(delta), uniformly in l. This proves the
smooth-strip version without maintained proximity, a bound on the number
of crossings, or conditioning an optional identity on a future event.

The LCO first-common-event compensator is unchanged. Replacing its hard
success indicator by chi gives mass at least c l because chi is one in
the original strip, while each nonnegative receiving deficit is still
at most delta because chi<=1. Thus CC2.1 applies at the same useful
original-law scale. The argument does not approximate a hard signed-flux
indicator with arbitrarily thin transition layers at no cost.

## CC4. Quantitative scope of the reduction

For the fixed source/clock geometry the constants above can be written

    C delta ||F||_(C2([0,1]^3)),

using any fixed extension to a neighborhood. This follows term by term
from CC1--3. Therefore the reduction also applies to scale-dependent
smooth entropies F_delta whenever their derivative growth remains
affordable. On an LCO smooth strip of mass m_l>=c l, its normalized error
is at most

    C (delta/l) ||F_delta||_C2.                     (CC4.1)

At l=delta^a, 0<a<1, a sufficient condition for this error to vanish is

    ||F_delta||_C2=o(delta^(a-1)).

For any such family, dynamic dependence on the two nearconstant original
colors introduces no new leading signed flux beyond the frozen scalar
entropy eta_delta(c)=F_delta(c,0,1).

The ideal low/high signal obeys the exact fundamental-theorem identity

    eta_delta(1)-eta_delta(0)=integral_0^1 eta_delta'(c)dc.

If this signal is a nonzero D_delta and one also normalizes by its size,
the scale-invariant error criterion is

    (delta/l) ||F_delta||_C2/|D_delta| -> 0.

Multiplying an otherwise fixed entropy by a large scalar therefore does
not evade the reduction.

Thus pointwise cancellation of the retained collision coefficient for
every possible interior color also removes this signal. Finite signed
sums, reversed orientation, and complementary entropies on the same tube,
clock and receiver are all contained in this statement.

This is a constraint on an explicitly specified local class, not a proof
that every two-direction crossing cycle is impossible. Singular entropy
families exceeding the derivative budget, different receiver currents,
and nonalgebraic dynamical estimates of the remaining scalar collision
flux are not excluded. In particular no unsigned energy trace, forward
uniform integrability, or complete target conclusion follows.

CC4's C2 derivative budget and mass normalization were separately
reconstructed by `/root/fresh_target_attack/crossing_cycle/pair_entropy_check`,
who reported NO_GAP_FOUND: no third derivative or product of derivative
norms is used. That worker is the author of PET and shares this discovery
history; this is a separate calculation, not an independent-discovery
attestation. The checked estimate concerns only the dynamic-minus-frozen
signed flux, not either flux separately.
