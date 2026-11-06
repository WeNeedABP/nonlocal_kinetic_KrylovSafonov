# Independent auxiliary audit of actual reset-record translation

Date: 2026-10-26. Reviewer: `/root/clock_variance/receiving_energy`.

```text
CANDIDATE_VERSION:
  reset_translation_20261026.md
  Repaired frozen Git blob 17ec3726e5622bab2cfa71368a769a3017fda9ff
  Earlier inspected blob cd0c8ea1729bcae37dfa6107579384c7de535d28
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate agent mathematical review requested by /root. Complete earlier
  RXT1--RXT4 source read, then the three explicit scope repairs checked in
  the repaired bytes. Complete SRE source and the RTB statement inspected.
  This is an auxiliary review, not a fresh-context whole-target audit or
  formal verification. Reviewer also audited the separate scalar geometry
  source and authored an unrelated receiving-energy diagnostic.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked RXT1 concentration criterion; RXT2 actual constant-stable ungated
  record obstruction; RXT3 equivariant-kernel contraction under its repaired
  future-path/enlarged-state hypothesis; RXT4 complete constant-stable
  positive-age translation estimate.
  Not asserted: an opposite-near-extremal solution family realizing RXT2;
  a positive-age translation bound for arbitrary x-dependent kernels or
  fixed spatial killing; a target counterexample or Holder theorem.
VERDICT: NO_GAP_FOUND
ISSUES:
  Three presentation/scope ambiguities were repaired before this verdict:
  r_l is positive; eta is bounded; post-age-a rules are determined by the
  future path and the indicated state, or required history is included.
  No remaining material gap found within the explicit scope.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  RXT2 uses the exact first-tag Cox record under the full stable law;
  positive early record mass occupies an O(l) spatial interval.
  RXT4 conditions on a stable subordinator, bounds the Gaussian Schur
  complement using separated clock quarters, and integrates a negative
  subordinator moment to obtain the joint (x,v) translation estimate.
SOURCE_AND_HYPOTHESIS_CHECKS:
  single_reset_entropy_transfer_20261025c.md
    f2782d2082174433c74d4e4fdb1929b94e0d34d4
  reset_record_translation_bridge_20261025c.md
    ab145b3bc17d5cecdd81b5636734ffdacaf443bc
  Exact target read in checkpoint.md; RXT results do not resolve it.
```

## RXT1: shrinking concentration and full variation

For a spatial marginal of mass at most one, convolution with rho_e has
density at most ||rho||_infinity/e. Its mass on an interval of length 2r_l
is at most 2r_l||rho||_infinity/e, regardless of the center. Projection
contracts total variation, and positive convolution is an average of
translations. Setting e=sqrt(r_l)>0 therefore forces a sequence of
translations with shifts tending to zero and variation at least c/3.
The full-variation convention changes no step of this lower bound.

## RXT2: the record law is an actual full-noise law

On the event of stable velocity increments staying within r=b/4 up to
c_0l, the relative velocity has magnitude at least 2b-2r, the spatial
difference stays in [-l/2,l/2], and each position stays in an O(l) interval.
The bounded density eta has a fixed lower bound there. Consequently the
integrated hazard is at least the fixed number A_* in the source. Stable
sample paths are right-continuous at zero, so the probability of the
small-increment event tends to one; no rare conditioning or suppression
of residual jumps has been introduced.

The first-tag Cox construction is valid with the original path extended
counterfactually after the prospective tag. Conditional on that path,
the event of an early tag has probability 1-exp(-A_l). Before the tag
the controlled path is identical to the original path, and resetting
velocity does not move position. This proves the claimed lower bound
on the successful record's spatial marginal, so RXT1 applies. The boxes
can be fixed strictly around the displayed velocity range and receiving
support; for small l the time and position margins are strict.

This construction refutes the uniform translation premise over all
ungated admissible starts. It does not contradict a claim restricted
to records from a particular near-extremal PDE solution sequence, and
the source correctly says so.

## RXT3: the propagated quantity and its scope

Under the repaired state/future-path hypothesis, the future successful
observation defines a genuine sub-Markov kernel R from age-a state to
record. Translating the initial pair state and the whole future path
preserves the assumed transition laws, relative-position hazard, and
allowed stopping rule. It shifts only the record position. Hence
(T_h nu_a)R=tau_h(nu_a R). Contractivity of the full variation norm
under a sub-Markov kernel gives RXT3.1, without any constant involving
the peak reset hazard or derivatives of its survival factor.

The existence of an L1 density implies translation continuity of one
fixed age-a law; uniformity over a family requires uniform translation
control, as stated. Fixed spatial killing and general x-dependent
kernels do not obey the needed equivariance and are explicitly excluded.

## RXT4: joint phase smoothing by Gaussian mixtures

With beta=sigma/2, a stable subordinator with Laplace transform
exp(-ctq^beta), independent of Brownian motion of variance 2t, produces
the required symmetric stable velocity exponent c|eta|^sigma. Conditional
on its path, the integrated velocity and terminal velocity are jointly
Gaussian with covariance 2 integral ((a-r),1) tensor ((a-r),1) dS_r.
The integration-by-parts representation is valid first for finitely many
subordinator jumps and then by conditional Brownian L2 convergence;
the finite total S_a almost surely supplies that convergence.

The first and last clock quarters have coefficient ranges [3a/4,a] and
[0,a/4]. For every b, at least one entire range is at distance a/4 or
more from b. The Schur complement is therefore at least
(a^2/8) min(S_(a/4), S_a-S_(3a/4)). Both quantities are positive almost
surely. The identity for the Gaussian derivative norm is exactly
sqrt(2/pi) times the inverse square root of this Schur complement.

For p>0, the Gamma-integral representation of x^(-p), Tonelli, and the
subordinator Laplace transform give

    E S_t^(-p)=Gamma(p/beta)/(beta Gamma(p)) (ct)^(-p/beta).

Taking p=1/2 yields the factor a^(-1/sigma); the Schur-complement bound
supplies the additional a^(-1). Averaging Gaussian densities and their
integrable x derivatives is justified by the resulting finite L1 bound.
Thus the final estimate is on the full joint (x,v) law, not merely its
x marginal. Product telescoping then gives the factor two for the pair.
Combined with RXT3 it supplies precisely the constant-kernel gated
benchmark stated, with no local spatial-killing conclusion added.
