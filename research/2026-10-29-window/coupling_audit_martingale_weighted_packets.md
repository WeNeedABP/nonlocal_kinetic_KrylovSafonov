# Independent audit of martingale-weighted focal packets

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND in the stated MWP actual-law theorem.**

## MWA1. Exact sources read

The complete candidate MWP,
`trace_martingale_weighted_packet_energy.md`,
`243e24d2ecc429604d9060bf42de09c87aa242f2`, was read and reconstructed.
The complete CPG input,
`trace_continuous_packet_spacetime_fourier_gain.md`,
`5933342a3db130864381b9b01d020f9b7f76faea`, and its complete PTC input,
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, were read. The exact sharp
martingale interface was checked against the already fully read MRP,
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
`24bf43568433987c8b6f000bae1ca60d227d8b25`.

The result keeps the original predictable row and the original
probability. Its terminal L2 weight is handled by a martingale product,
not by asserting unchanged characteristics under a future tilt.

## MWA2. Projection onto physical jumps is sufficient

Because the physical compensator has no time atoms, the compensated
jump integral is an isometry on its predictable L2 space. Its range
in terminal L2 is closed. Orthogonal projection of M_T-M_0 therefore
gives the stated H with total squared intensity at most E|M_T|^2.
No representation of the whole original filtration is assumed.

For the product with a smooth adapted test, replacing M_s and each
drift-time M_r by M_T inside their expectations is legitimate by
conditional expectation. The remaining terminal pairing with the
compensated test integral equals the isometric pairing with H.
This gives MWP2.2 directly, including any extra continuous or
orthogonal randomness in M. For complex variables, apply projection
to real and imaginary parts; bilinear product identities follow
from the corresponding conjugate Hilbert identities because the
integral subspace is closed under conjugation.

For M=I-U(t,Z_t), continuity of the retained field makes every jump
literal: Delta M=-Delta_w U. Subtracting its compensated jump
integral leaves a continuous martingale, orthogonal to the physical
jump-integral subspace. Thus the projected energy is exactly the
original color jump energy, even when U(t,Z_t) has a continuous
martingale part.

## MWA3. Real packet bound and the target-time triangle

CPG's Schur proof is valid for every L2 random amplitude: condition
the amplitude times the common phase on e.V_s. Its norm contracts.
The kernel is bounded by min(L,2/|u-u'|), and PTC's uniform
small-ball estimate makes both Schur integrals O(L^(1-beta)).
The far region is bounded without a moment assumption. The constant
is uniform for s in the stated positive-time buffer and e a unit
direction.

Use this bound on M_s k_s(w). Its L2 norm is at most Lambda sqrt(A).
The centered even generator contributes a deterministic multiplier
bounded by C min(L^2|w|^2,1). Its full stable integral is C L^sigma.
This proves MWP3.1, while the initial packet gives MWP3.2.

The free-characteristic test cancels transport before expectation.
Equivalently its phase has differential eta(s)e.dV_s, so the
bounded exponential can be treated by the jump Ito formula directly.
Its remaining drift and squared jump intensity are integrable on
the fixed window. An unassumed first moment of V is unnecessary.

For fixed s, the retained targets T>=s occupy a frequency interval
of length at most L. Enlarging only the norm interval does not
enlarge the actual multiplier beyond |eta|<=2L. The change of
variables dT=deta/N and the indicator 1_(s<=T) are retained in every
estimate. Thus this is an estimate on the actual triangular family,
not an illicit replacement by a single fixed frequency slice.

## MWA4. Full-mark cross term and summation

For each mark, the amplitude H_s(w)k_s(w) has squared norm at most
Lambda E[|H_s(w)|^2 k_s(w)]. The packet estimate and Minkowski
therefore leave

    integral min(L|w|,1)
            [E(|H_s(w)|^2 k_s(w))]^(1/2) nu(dw).

Cauchy--Schwarz uses exactly
integral min(L|w|,1)^2 nu(dw)=C L^sigma, finite at both ends for
0<sigma<2. This verifies MWP4.1 for every admitted order and every
original row. The subsequent time Cauchy--Schwarz pays the cross
term by the local H energy because tau L^sigma=1.

Squaring the sum of initial, generator, and cross contributions gives
the displayed local factor tau L^(-beta)[A+local energy]. In the
global partition, the A contribution is multiplied by the total
window length, and the preceding buffers have uniformly bounded
overlap. The energy contribution consequently has the extra factor
tau, exactly as in MWP5.2. Short final windows and bounded frequencies
are paid as stated. No moment or coefficient feature norm enters.

## MWA5. Future weights, duality, and exact limitation

For H in terminal L2, the martingale E[H|F_t] gives the desired
weighted expectation by conditional expectation. Equality of the
two Hilbert operator norms proves the deterministic-time-weight
path-oscillation estimate, including arbitrary deterministic temporal
frequencies. This does not allow a random time-dependent weight
chosen to cancel the oscillatory phase.

For the sharp deficit I-U, its terminal L2 norm and its projected
jump energy are O(alpha), by MRP's near-binary and overshoot bounds.
The stated frequency-weighted defect estimate follows with the
factor alpha. It does not make the initial spatial color itself
small, and does not control an arbitrary collective decoder.

The power beta/(1+sigma) remains below one. The estimate is therefore
not a spatial L2-density result or a trace theorem for the transverse
crossing measure. Its stronger future-weight scope is real, but the
crossing-current and coefficient-revelation interfaces remain open.
