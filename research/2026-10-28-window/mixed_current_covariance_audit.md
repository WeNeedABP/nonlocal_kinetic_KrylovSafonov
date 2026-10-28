# Reconstruction of the mixed-current covariance obstruction

CANDIDATE_VERSION: `mixed_current_covariance_obstruction.md`, Git blob
`60e2101cf768cba55aeea9f6ce9b2b5ce5020006`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate parent reconstruction by
`/root/mixed_current` of a proof written by the actual child agent
`/root/mixed_current/covariance_bound`; 28 October 2026. This is additional
LLM scrutiny, not formal verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: MC1–MC3, including the full-even-kernel
interpretation, fixed-parameter positive-current example, actual process
construction, short-time source bound, and exact nonimplication for the
fixed-time target. No all-order regularity theorem was reviewed or claimed.

VERDICT: NO_GAP_FOUND in the stated auxiliary claims.

## Fragile steps reconstructed

1. Conditional expectation of the utility increment gives
`2 Cov(F,k|O) dm-E(k|O)dm^2` exactly. For the full infinite stable measure
the first term is interpreted through even symmetric cutoffs; odd first
differences cancel. The centered second-difference bound pays the small
marks, so no absolute integrability of each unsymmetrized term is claimed.

2. At the central label-zero atom, the two matching far-velocity anchors
make the posterior after jumps by either +M or -M tend to zero. Before
the jump, the posterior tends pointwise to a strictly positive two-atom
posterior. All quantities are bounded by one, so dominated convergence
gives positive utility gain for BOTH signs. One finite M then works;
the even smooth mark bump and sufficiently large finite contrast are
chosen only afterward. The ellipticity pair is fixed for the resulting
example and independent of alpha and of the subsequent small T.

3. F depends only on x, so every velocity jump has exactly zero color
increment, not merely a small one. Its global kinetic alpha-Hölder
constant is one because `min(1,|x-y|)<=|x-y|^(alpha/(1+sigma))`.
The four initial spatial points lie on flat plateaus. The example has
zero instantaneous source and zero jump energy, while its macroscopic
passive current is positive.

4. The actual process has an additive stable part and a bounded finite
adaptive jump channel. Proposal/acceptance recursion therefore supplies
the stated conservative law. Its stable upper bound and evenness give
`P(sup_(t<=T)|V_t|>R)<=C T R^(-sigma)` for R above twice the fixed
initial velocity bound. Integrating that tail is legitimate only for
sigma>1, which the candidate states. Entering the support of F' requires
displacement at least one, hence supremum velocity at least 1/T. This
gives `G_T<=T C T (1/T)^(1-sigma)=C T^(1+sigma)`.

5. At a fixed positive copied horizon, weak continuity of the actual
prior yields locally uniform convolution/posterior convergence. Uniform
relative first and second derivatives bound the centered utility jump
by `C min(|w|^2,1)`. Tight hidden priors and probability copy tails pay
the unbounded phase domain. Thus the strictly positive t=0 current
persists on one fixed h interval and a positive physical-time interval.

## Source and hypothesis checks

The inherited ISS source note was read in full. Its load-bearing additive
kernel statement was checked directly in Hou–Zhang,
*Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v2
(4 December 2024), assumption (1.4), Theorem 1.1, formulas (1.13)–(1.14),
and Remark 1.3:
https://arxiv.org/html/2410.18614v2 . The constant isotropic multiplier
satisfies its assumptions; scaling and reflection yield the copy used
here. The theorem supplies positivity, decay, and the needed relative
derivatives. No state-dependent heat-kernel estimate is imported.

The source `g=vF'(x)` is integrable under this actual law but not bounded
on all velocities. The candidate expressly uses the NCA/NBM integrated
source interface, not a claimed global bounded-source target example.
The physical interval shrinks with alpha if one sets
`alpha=T^(1+sigma)`. Consequently the result refutes only T-uniform pure
source payments with power above `1/(1+sigma)`; it does not refute a
fixed-positive-time o(1) current theorem. This scope distinction is
essential and is preserved throughout the candidate.

ISSUES: None requiring repair within the stated scope. The full target
and the fixed-time macroscopic mixed-current obligation remain open.
