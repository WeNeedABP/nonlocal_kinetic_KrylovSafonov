# Independent audit of the smooth-shell common endpoint carrier

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND in the stated SEC endpoint/cone interface.**

## SCA1. Exact complete sources

Candidate: `trace_smooth_shell_endpoint_cone_carrier.md`,
`368f441dc47a034c7d94047e6997b9e4fa907087`.
Its complete sources were also read:

- FGC, `trace_fixed_gap_common_endpoint_carriers.md`,
  `7b035ac8d2e782fd063bed02d6cd797f69751171`;
- FPD, `trace_floquet_digits_pure_dense_endpoints.md`,
  `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`;
- CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.

The audit checks the smooth-shell modification and its full common-
carrier interface, not merely an endpoint bias for one initial law.

## SCA2. Smooth shells, actual law, and microscopic mixing

The supports of rho(M_j w) are disjoint when Q>2; consequently their
sum is at most one. The same actual stable bounds and the exact
symbol domination sum ell_j(eta)<=c_sigma|eta|^sigma hold. The
CFU sup-norm contraction is unchanged, as are its finite-head
existence and full-tail martingale-problem passage: the omitted
smooth-test tail has the explicit small-mark second-moment bound.
The countable deterministic clock-reset times have zero dt measure.

In one microscopic cycle, a torus representative shift changes the
focal argument by an integer multiple of 2pi. The quotient therefore
remains exact after smoothing the mark cutoff. The reference row
a0-epsilon rho is translation invariant and contains a positive
stable component. Finite-rate residual proposals have a uniformly
positive no-proposal probability; the reference phase increment's
positive continuous density supplies a positive torus minorization.
The lower bound may equivalently be taken from its minimum on a
compact fundamental difference cell, so no unjustified convergence
of a periodized-density series is needed.

For the one-band mean, ell_rho(r)>0 for r!=0 because rho is positive
on an open set. In the exact Fourier expansion from Haar position
and Gaussian velocity, a word reaching spatial frequency zero from
one has odd length. Its coefficient is therefore negative, while
all symbol factors, damping, and the remaining Gaussian characteristic
are nonnegative. The last-cycle one-interaction term gives the stated
strict negative bound, uniformly over the number of elapsed cycles.
Uniform torus mixing then gives the same negative invariant mean
and a fixed finite mixing length L.

The finite-annulus perturbation is bounded on every C_b^k. Its cosine
multiplier has bounded derivatives since the cycle slope stays in
[0,1]. The additive reference semigroup's affine initial-state
dependence and the finite-horizon perturbation expansion therefore
pay the uniform C^2 bound for the backward terminal-cosine test.
Patching its continuous values at the finitely many clock resets
introduces no boundary jump term.

## SCA3. All other shells and the common carrier

In the j-th microscopic coordinates, all coarser marks lie beyond
Q and all finer ones below 2/Q. Their TOTAL pointwise perturbation
amplitude remains at most epsilon. The bounded test and its centered
C^2 difference hence give the full coarse intensity plus fine second-
moment error in SEC3.1, without a shell-count factor or a coefficient
derivative. Choosing Q after the fixed test and mixing length pays
the error by b/4. Conditional Dynkin then gives the stated bias for
every original incoming state and history.

For the sparse subsequence of clock scales, the upper stable bound
pays a finite sub-sigma velocity-supremum moment from every fixed
initial point. The prescribed n_j h_next bound makes the terminal-
position replacement errors summable in expectation. Both the errors
and their conditional expectations are consequently summable almost
surely. The bounded martingale differences, divided by their indices,
form an L2-bounded martingale series; convergence and Kronecker give
the average strong law used in SEC4. The limiting cosine average
therefore has the same fixed negative upper bound for every start.

Distinct positive integer cosines are orthogonal under Lebesgue
measure on a period. Their dyadic averages tend to zero almost
everywhere by the summable squared norms. This proves that A_H is
a single Borel null set. The frequencies and A_H do not depend on
the initial state or start time. Deleting a finite prefix handles
every start before H, and mixtures preserve the same carrier.
Global oddness of N0 is not required here: the microscopic one-band
odd-word argument uses mode one, and the final null-carrier step
requires only distinct integer frequencies.

## SCA4. Positive cone restriction and exact scope

The even stable maximal estimate follows by the stated large-mark
count and small-mark quadratic-variation split. The margin delta
then gives positive survival in the prescribed compact positive
velocity interval for a small fixed H. All shell marks may be
simultaneously made smaller by increasing N0, with no change of the
microscopic constants or bias mechanism.

Because the unrestricted endpoint lies in A_H with probability one,
its restriction to the positive survival event retains that null
support. No conditioned stable compensator is asserted. Strict
equivalence with a second finite-horizon law would preserve both
the carrier and positive survival mass, but must be proved separately.

SEC constructs neither a spatial occupation classifier nor opposite
initial tags. Its source is a singular endpoint common to EVERY
starting population. The reciprocal generator, likelihood equivalence,
and global/stopped-law passage remain separate interfaces for a
hitting-time application. The unrestricted classical target is not
claimed resolved by this valid endpoint construction.
