# Independent audit of PAV27 projected time-average regularity

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/root_one_projection_time_average_besov_density.md`,
PAV27 v1, blob `8d61813e51b9604f6cf0a98c1229359ad5436f00`.
Result: **NO_GAP_FOUND** at the written actual-law, fixed-time-weight,
one-projection scope.

## 1. Full-row slab input and stopped test

I recovered and read the COMPLETE inherited `velocity_slab.md`, blob
`3f65b913c359299715b94c7002dc9d2f8d9a5619`, and verified its local
materialization against that hash. VS1--3 use the full positive stable
tail, an increment-even projected row, and the true stopped endpoint.
Their bounded-initial-velocity statement extends to PAV's stated
uniform initial q0 moment directly from VS3.2, with p0<q0<sigma:
the same Lyapunov bound gives endpoint uniform integrability for the
p0 barrier and bounds its expectation. No large-mark deletion or
natural ground-changed row is covered by this input.

For `f_delta=chi((e.v-c)/delta)/(e.v-c)`, all derivative bounds in
PAV5 follow by scaling near the cutout and ordinary decay outside.
Pairing the FULL original row and splitting at delta gives
`delta^(-3)delta^(2-sigma)+delta^(-1)delta^(-sigma)`, exactly
`C delta^(-1-sigma)`. No stable first moment is invoked.

The stopped product test is legitimate even without an initial spatial
moment: its transport factor is `(e.V-c) f_delta=chi_delta`, which is
bounded. Its velocity jump square is bounded by the small-mark C1
estimate and the finite large-mark rate. The original bit is initial
and immutable, so multiplying the martingale by that bit preserves
the zero expectation. All initial, terminal and eta' terms in PAV7
remain, including the actual stopped overshoot.

## 2. BV decomposition and total-variation estimate

The right side of PAV7 is a finite signed measure acting on the
scalar test phi, with total variation bounded by
`C_eta delta^(-1-sigma)`. The distributional derivative of the
finite positive off-resonant measure is therefore a finite measure.
In one dimension this implies a BV density; mollification followed
by local BV compactness gives the stated identification without
assuming a density in advance.

The remaining measure is positive, and VS bounds its mass by
`C_eta delta^beta`. Translation of the BV density costs at most
`|h| C_eta delta^(-1-sigma)`. The two residual terms are absorbed
in the displayed constant. Optimizing delta yields precisely

    eta_*=beta/(1+sigma+beta).

Thus PAV12 is a total-variation statement for the whole projected
measure, not an estimate requiring a sum over Fourier modes.
Mollification converges in total variation by this estimate;
the absolutely continuous measures form a closed subspace for that
norm, proving the density conclusion and the Besov seminorm.

## 3. Lp and compactness

The Gaussian identity
`rho*G_r-rho*G_(sqrt(2)r)=(rho-rho*G_r)*G_r` is exact.
Its L1 and L-infinity bounds are `C r^eta_*` and
`C r^(eta_*-1)`. Interpolation gives the exponent
`eta_*-1+1/p`, so the dyadic series converges precisely in the
strict range stated in the note. The series also converges in
L1 to rho, identifying the Lp limit. The source bound follows by
Holder's inequality. No endpoint embedding is claimed.

The tight-family compactness assertion follows from a common
translation modulus, common finite mass, and tightness: a single
mollification scale and a compact spatial cutoff reduce to a
uniformly bounded equicontinuous family. Tightness is correctly
listed as an additional premise and not obtained from the
moment-free initial-position assertion.

## Scope

The constant depends on the derivative of the FIXED time weight.
No estimate uniform over an arbitrary time-dependent decoder is
proved. The theorem concerns one scalar time-erased projection,
not a joint spatial density or a time-retaining spacetime density.
The note's distinction from per-frequency time-averaged Fourier
information, and from stronger autonomous proper classes, is
accurate. All original law, source, stopping and color conventions
have been preserved.
