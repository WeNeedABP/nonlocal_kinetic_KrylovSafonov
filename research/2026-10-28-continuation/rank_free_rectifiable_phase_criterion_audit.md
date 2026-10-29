# Independent audit of the finite-length free-phase criterion

Date: 2026-10-28. Auditor: `/root/audit_new`.
Verdict: **NO_GAP_FOUND**, conditional on the cited Besicovitch
projection theorem, for the stated free-transport problem.

Audited source: `rank_free_rectifiable_phase_criterion.md`, Git blob
`e4f841fa7676b1904da8255a735e857cded40473`.
The auditor read the entire source and reconstructed its reductions.
This is not a formal verification.

The primary authored source was opened directly:
Terence Tao, *A quantitative version of the Besicovitch projection
theorem via multiscale analysis*, arXiv:0706.2646v2,
https://arxiv.org/pdf/0706.2646 . Definition 1.5 and Theorem 1.6 on
printed page 2 give zero almost-every-direction projection length for
finite-length purely unrectifiable sets. Its spherical H1 convention
has the same null and finite-measure classes as ordinary H1, so this
normalization does not change the application. The audit imports this
published theorem, not a newly proved substitute.

* One AC spatial projection makes the reference measure vanish on
  every H1-null phase set. On each finite-length carrier piece this
  gives an H1 density. Maximizing countable Lipschitz-graph coverage
  produces a purely unrectifiable remainder. Besicovitch's theorem
  and almost-every-time AC spatial projections force that remainder's
  reference mass to vanish. The time-to-direction parametrization is
  smooth with nonzero derivative on the bounded interval J.
* Rotated Lipschitz graph parameters are bi-Lipschitz, and their
  derivatives are nonzero almost everywhere. The reference density
  pulls back to an L1 parameter density, so derivative-exceptional
  sets have no reference mass.
* The quotient-rule formula for the crossing-time derivative is
  correct. Its zero set consists of observed centres on the tangent
  phase line. When the associated crossing time is in J, that line
  is one level set of the observed spatial projection at exactly
  that deterministic time. The all-time nonatomic premise therefore
  gives it zero observed mass. Fubini removes critical parameters
  for almost every observed centre.
* On bounded parameter pieces with velocity denominator bounded
  away from zero, the crossing-time map is Lipschitz. The 1D area
  formula shows that its pushforward of the parameter density is
  AC wherever its derivative is nonzero. Countable exhaustion pays
  all finite crossings. Equal velocities never reverse order, and
  the reference diagonal atom is absent.
* The resulting AC crossing measure pays the actual pointwise
  cross-CDF trace, including its representative at every time.
  Segregation then makes its derivative zero by the bounded-speed
  cone inequality, exactly as in the separately audited FRE proof.
  Rational velocity splits remove cancellation of opposite crossing
  directions. Countable component sums retain finite total variation
  bounded by the total reference mass.

The need for observed atomlessness at EVERY time is real: the tangent
line may correspond to a time exceptional for the spatial L1 density.
The carrier condition and free-line geometry are also additional.
The argument does not apply to arbitrary curved actual stable paths
or settle the original spatial-label or Holder problem.
