# Parent reconstruction of backward purity and finite-rate interfaces

Date: 2026-10-27. Reviewer: /root.
Verdict: NO_GAP_FOUND in the statements and limitations listed below.
This is a mathematical reconstruction of written auxiliary arguments,
not formal verification or a resolution of the exact target.

Frozen complete files read:

- `backward_sharp_anchor_logarithmic_range_20261027a.md` (BSL),
  3f1f2428f5e709f745e7996ace347a9cb6aa76b2;
- `time_integrated_physical_winner_purity_20261027a.md` (TIP),
  09b4c35d0b320e72ac5c5303da10ff6f8a81747b;
- `short_ballistic_two_reset_polynomial_overlap_20261027a.md` (SBR),
  5672a80f4172d8033d11d72914e686061793a2bf;
- `polynomial_reset_stopped_value_corollary_20261027a.md` (PSV),
  ea74b31f2f7b298df5ec6ecd5c36addd864ebede;
- `source_weighted_velocity_coarsening_20261027a.md` (SCW),
  b858adeb7ca2e7648fe5603cf2c2d8d77bb21967;
- `finite_rate_kinetic_duhamel_modulus_20261027a.md` (FDM),
  b06744e5986987ff357ace4336dd3eba2ce296b6.

Provenance: root suggested studying actual-law overlap and signed coarsening
and discussed the exact rate condition with the authors. The detailed
two-reset construction, backward anchor refinement, and TIP scalar
viscosity/selection proof were written by the direct-hitting worker.
The notes are reviewed with that shared context, not as blind independent
discoveries. Separate worker audits of SBR and other earlier inputs remain
available.

## Backward anchors, tail clipping, and actual physical fibres

BSL retains the constant one in the sharp same-time gap. At simultaneous
weighted high/low extrema the coercive penalty P satisfies
`P <= C + C(1+P)^(alpha_0/q) log(2+P)`, with alpha_0/q<1.
This confines EVERY winning phase point uniformly on a fixed backward
strip. The normalized extrema are within O(alpha) of zero and one.
Comparing receivers with these bounded anchors gives power-alpha excess
above [0,1], hence logarithmic range debit when alpha log R is small.
The altered velocities are beyond 3R, so at bases |v|<=R the tail scale
is R; its power-excess integral is C alpha R^(alpha-sigma), with no
missing factor R^alpha or factor (2-sigma) in the physical convention.
The profile-dependent backward time shift supplies the future approximation
margin entirely below the old maximizing time. It supplies no uniform rate.

For TIP, finite-annulus deficits are continuous on the closed compact
winner graph. Minimizing over that graph is lower semicontinuous in time.
The increasing minimum limit equals the minimum of the full nonnegative
integral: a subsequence of annular minimizers controls every fixed annulus
at one limiting winner. This is the needed common-fibre fact.

An upper scalar test for h gives an actual upper test for U at every high
winner. The characteristic penalty has zero transport derivative. Its
uniform stable generator bound and the NEGATIVE actual exterior deficit
retain `h'+lambda i_m<=C alpha`; the low winner has the opposite sign.
Continuous minorants of the nonnegative lower semicontinuous i_m justify
the scalar integrated inequality before monotone convergence in m.
The envelope derivatives are measures: h-C alpha t is nonincreasing,
and ell+C alpha t is nondecreasing. No absolute-continuity assumption was
used for the viscosity envelopes.

The dyadic selection argument is valid because the constrained value on
each closed cube is lower semicontinuous, including value infinity for
an empty constraint. Equality of its finite value with i(t) is Borel.
Nested cubes choose an actual full-deficit minimizer almost everywhere.
The compact winner gradients of the penalty are O(alpha); compensating
them costs an integrable quadratic small-jump remainder and q-growth tail,
q<sigma. Thus time-integrated compensated fibre purity is O(alpha).
The fixed absolute annulus eliminates those compensations. Markov's
inequality and the sharp same-time modulus yield a positive spatial
separation on each fixed large fraction of the time interval.

The selectors themselves are only Borel. Neither BV of their positions,
an open tube around their graphs, nor a legal random-time velocity reset
at a graph crossing has been established. TIP correctly does not infer
any of them from BV of the two scalar envelope levels.

## Short ballistic resets and stopped-value contraction

SBR carves a finite constant increment density from the common additive
baseline, then two destination-reset channels from that finite density.
Their remaining proposal density is nonnegative even though its separate
pieces need not be even. The sum remains the original even marginal kernel.
At wide-mark radius R and short flight delta, the reset rates are
R^(-sigma) and R^(-d-sigma). The successful event therefore costs
`delta^2 R^(-d-2sigma) exp(-C(N+1)delta)`.

Choosing delta proportional to (1+N)^(-1) and R proportional to delta^(-1)
gives exponent d+2sigma+2. The wide marks coupled conditional on the later
reset clock each retain EXACTLY their prescribed uniform-ball marginal
law for every prehistory and clock value. Common additive noise cancels
in the position difference during the flight. Success reveals no noise
after the meeting. The pre-meeting spatial travel is bounded, but the
velocity excursion grows like 1+N, as stated.

PSV may keep the actual common terminal OR exit payoff after meeting;
future survival is unnecessary for that value contraction. Each stopped
source is paid unconditionally by H, so the deficit is p_N-2H.
The resulting sufficient condition `(e_n+H_n)(1+N_n)^kappa->0` is exact
for this argument. BSL supplies the logarithmic range debit, but the
approximation must solve the enlarged equation region self-consistently
with its own proposal rate. Neither TVA nor a diagonal choice pays that
rate condition. Subexponential rate growth by itself does not suffice.

## Signed coarsening and quantitative finite-rate continuity

SCW's residual has the sign `TF=L_coarse F+h+R`. Backward Dynkin therefore
pays R^- at a low start and R^+ at a high start. The expectations must be
under the ACTUAL coarsened law. Contact second-difference control pays
those signs at a contact point, but not throughout an occupation measure.
The oscillatory analytic test in SCW4 has the claimed small contact
budget and C^alpha norm while its off-contact averaged small-jump energy
diverges. Root's separate ACB example supplies a stronger actual-PDE
one-population obstruction, with its two-fibre limitation explicit.

FDM's stable kinetic density proof conditions Brownian motion on the
stable subordinator. Two separated clock intervals give a positive
Gaussian covariance with all needed negative moments. Integrating its
L1 gradients and restoring kinetic scaling gives the stated x and v
semigroup moduli. The nonautonomous Duhamel formula keeps the bounded
measurable perturbation B_s acting on the evolved function; no coefficient
derivative is taken. Its exact operator norm bound is 2N. Integrating
the kernel gradient near zero yields spatial exponent sigma/(1+sigma),
the displayed velocity powers/logarithm, and constants growing with N.
For a removed finite testing channel, its signed bounded generator may
be included in B, while contraction belongs to the full actual Markov
evolution. The bounds do not become uniform as the adaptive cutoff shrinks.

All six files keep the missing uniform overlap, rate, or source-budget
premises separate from their proved auxiliary conclusions.
