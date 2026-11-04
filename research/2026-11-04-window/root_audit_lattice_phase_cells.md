# Audit and decoder corollary for the adapted lattice population

Date: 2026-11-04. Reviewer: /root.
Candidate: `regularization_lattice_phase_cells_compactness.md`, Git blob
`6d18f4d0c1d79107bbfc9ede9736ca382368facb`.
Verdict: **NO_GAP_FOUND in the stated coordinate-lattice class.**

## Exact source partition and counting density

The selected source index is one less than the earliest last-coordinate
jump. Every coordinate has jumped after that source, and no later source
has this property. On the adapted population each last-coordinate index
is at least two, so the selected source is an actual birth, not time zero.
If a birth occurs in the first half of a backward interval and every
coordinate occurs in its second half, that birth is admissible. The
two failure events in LPC9 therefore correctly cover a large selected
lag. Both probabilities have exponential bounds from their literal
predictable subchannel intensities. This repairs the long-source-gap
case that a missing-coordinate estimate alone would miss.

For each fixed signed mark sequence choose one jump from each coordinate.
The determinant in those d jump times has magnitude epsilon^d. The
other n-d ordered times have volume at most ell^(n-d)/(n-d)! after
dropping additional ordering constraints. Dividing by the velocity
cell weight epsilon^d gives epsilon^(-2d); multiplying the intensity
factor epsilon^(-2n) and the time volume gives exactly
epsilon^(-4d) z^(n-d), where z=ell/epsilon^2. Summing sequences only
adds a fixed-base exponential in n. This uses domination of Janossy
laws, not independence of the accepted marks or of future feedback.

The source Gaussian has spatial width (n+1)epsilon(ell+h0) and velocity
width (n+1)epsilon. Its volume is a constant times
(n+1)^(2d)epsilon^(4d)(z+C0)^d and it is bounded below on the required
endpoint rectangle. The source-birth mark is absorbed by n+1 in BOTH
the velocity and transported spatial offsets. Campbell's identity uses
the actual source law and only the structural rate upper bound.

At velocity width at least c epsilon, a Gaussian sampled at a lattice
point is bounded by a constant times a Gaussian with doubled covariance
at every point of that cell. Integrating cells converts its discrete
Lp norm into a continuous Gaussian norm. The enlarged covariance
dominates the SAME-TIME sheared BMK covariance; no observation-age
shift of the actual source position is introduced. Minkowski in the
lag variable cancels epsilon^(-2) from births against epsilon^2 from
the band width. The factorial series is finite even for the first band.

Interpolation of the actual exponential layer masses with their
exponentially growing Lp bounds gives a fixed q>1 and a summable Lq
series. The layers themselves are retrospective, but their sum is
exactly the adapted flag population. Only the sum is used below.

## Forward balance and compactness

The flag switches on once, at tau_*. Its birth measure has total mass
at most one. After that time the ordinary even-jump Taylor-chord
identity yields a matrix measure with uniformly bounded trace mass.
The expected duration before the flag is O(epsilon^2), by the first
jump and coordinate survival bounds. No terminal-density claim enters.

The velocity-cell filling preserves the spatial marginal and exactly
preserves the counting-measure Lq norm. Its transport discrepancy is
the explicit current B=(v-v_l)rho. Hence its Lq norm tends to zero;
smallness is in the same function space required by the averaging
argument, not merely in a weighted action. The sign in LPC13 follows
by adding (v-v_l).grad_x rho to the lattice forward equation.

After localization, the chord and birth terms fit TSCM's compact-data
reduction for finite measures; the extra horizontal current is already
strongly convergent Lr data inside a full spatial derivative. The
Perthame--Souganidis theorem thus gives compact velocity averages.
Moment tails, time-strip bounds, and the O(epsilon^2) initial population
remove the cutoffs. This proves total-variation compactness of the
literal spatial occupation measures.

## Checked extension of FDR to the coordinate lattice class

For any fixed compact set of initial phases, there are epsilon0>0 and
c*>0, depending only on that compact set and LPC's class constants,
such that for two arbitrary admissible coordinate-lattice controls,
possibly with different full-history feedback, and any Borel decoder
b(t,x) in [0,1],

    int b dmu_0 + int (1-b) dmu_1 >= c*,
    0<epsilon<=epsilon0.

Here mu_i is the actual time-position occupation on (0,1), with no
spatial observation. To verify the corollary, use FDR
`root_finite_clock_decoder_risk_floor.md`, blob
`43d1ef3b451a483ef3a7915cea313e79a28f662e`, independently audited in
`core_audit_finite_clock_decoder_risk_floor.md`, blob
`6e4b17261c38218e324c75db96dd61fc843e7e36`.

FDR's martingale-limit proof requires bounded vanishing jumps, even
rows, compact initial phases, and uniform positive upper and lower
covariance rates. LPC1 has precisely these properties. Retaining the
integrated covariance identifies each limit as an actual progressive
uniformly elliptic velocity diffusion with X'=V. FDR's conditional
tube, Krylov, and density-point argument then makes its spatial
occupation density positive almost everywhere. LPC supplies the
strong total-variation convergence previously supplied by TSCM.
The identical decoder-risk contradiction proves the displayed bound.

The lower constant is ineffective. This corollary covers a fixed
coordinate lattice with no additional noise. It does not cover arbitrary
moving atoms or the original stable kernel's infinite small-jump core.
