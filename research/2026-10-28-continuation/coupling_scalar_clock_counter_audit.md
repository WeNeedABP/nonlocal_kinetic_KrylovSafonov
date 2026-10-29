# Independent audit of the positive and uniform scalar clock estimates

Date: 2026-10-28. Auditor: `/root/counter_new`.
Sources read in full:

- `coupling_autonomous_positive_velocity_clock.md` (PVC), blob
  `dc9eb88acb4c9dba1cd16ea43dfc93d147018c20`;
- `coupling_uniform_monotone_clock_fourier.md` (NMC), blob
  `db9175d0ba259229fdaa425545e58a6cedceeec8`.

Verdict: **NO_GAP_FOUND** for their precise auxiliary statements.
NDF was separately independently reconstructed by this auditor. The
sources correctly leave killed-law convergence, tag transfer and
retained-support overlap to a separate interface argument.

The uniform boundary loss is valid for the stopped actual process: the
stable upper estimate applies with zero intensity after killing, whereas
the finite outward receiver channel uses the lower bound only before
exit. If killing probability is below 1/4, the alive narrow-tube
probability is at least 1/2 at every intermediate time. First-selected-
jump compensation then pays the displayed positive lower killing mass.
Every selected receiver is outside the interval. Hence no independence
of a channel-removed process or driftlessness of such a process is used.

On the interior, the PVC center excursion has normalized phase
difference pi plus an O(r) remainder. The NMC replacement
`alpha_v=1/f'(v)` gives the same difference by Taylor's theorem; its
excursion is uniformly bounded by `r/d0`. Bounds for `f'` control actual
tube phase errors and the killed common-reset continuation. The boundary
layer width can be fixed after the tube constants, and the small spatial
scale after that. The phase center itself may be arbitrarily large:
only its common unit complex factor enters the cancellation.

NDF's common terminal-velocity measure and Radon--Nikodym trimming are
valid for the killed family. The factor one half when retaining the two
tube portions pays any overlap, so their sum is a submeasure of the
original path law. Killing only lowers the unretained mass. Approximate
opposition of the two phase centers therefore gives the stated uniform
strict complex total-variation contraction. Killed Markov composition
iterates it at scale `r=|xi|^(-1/(1+sigma))`. Fourier inversion then
gives every scalar-clock derivative; no velocity density is asserted.

For the large-drift family, direct differentiation verifies

    f_c'(v)=-c^2/(c+v)^2,
    f_c''(v)=2c^2/(c+v)^3.

On `|v|<R0` and `|c|>=2R0` these satisfy the NMC constants, and the
time-change factor `c/(c+v)` is positive for both signs of c and lies
between 2/3 and 2. The transformed Markov velocity kernel depends on
the clock coordinate z and velocity, not on the accumulated additive
clock. For the physical process this uses exactly the affine dependence
`k(X+ct,V,w)`. An arbitrary physical-time argument would destroy this
common continuation.

The deterministic comparison in NMC4 is valid: freeze position at the
exit, giving an R0-Lipschitz path; its extended clock is strictly
increasing. The inverse equation bounds its difference from fixed
physical time by O(1/|c|), uniformly on the bounded initial compact and
fixed finite time interval. The event comparison and weak convergence
then follow under the stated joint stopped-limit and non-atom
hypotheses. NMC4 does not silently claim these hypotheses for an
arbitrary sequence, and it explicitly separates their later proof.

These checks establish the auxiliary Fourier estimates in all their
stated ranges. They alone are neither an autonomous-coefficient Holder
theorem nor a proof for the unrestricted target.
