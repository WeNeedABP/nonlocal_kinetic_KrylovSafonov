# Independent audit of adapted Gaussian completion and reset

Date: 20 November 2026. Auditor: `/root/native_challenge`.

```
CANDIDATE_VERSION:
  notes/mollification_adapted_gaussian_completion_and_reset.md
  Git blob 16bc7316976bbf57bbcc910d694dd47bf6f39101
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent reconstruction from the complete source. Not formal
  verification. The original causal clock/Stein lift remains an inherited
  explicitly declared input.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked A1--A9, the Gaussian lower-bound constant, source product rule,
  fixed-clock qualification, and exact reset covariance algebra. Did not
  construct a native reset family, prove its fine face or pay its reset.
VERDICT:
  NO_GAP_FOUND in the stated auxiliary scope.
ISSUES:
  None requiring correction. In particular A6 keeps the actual conditional
  height mean on each clock fibre; an unconditional mean cannot replace it.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  The random bracket covariance cancellation, without claiming that the
  original martingale is Gaussian conditional on its bracket.
SOURCE_AND_HYPOTHESIS_CHECKS:
  Complete candidate read. Actual KW/germ source 9bfb591... previously
  read in full. MHD27 c2e0d07... also fetched and read in full during this
  audit workstream; its older identities are not treated as new here.
```

## 1. Exact completion identity

For a continuous martingale M with deterministic starting value and
bracket B bounded by C0, Ito gives

    d exp(i xi.(M-M0)+(1/2)xi^T B xi)
      =i exp(i xi.(M-M0)+(1/2)xi^T B xi) xi.dM.

The exponential is bounded in modulus by the deterministic number
`exp(xi^T C0 xi/2)`. Its stopped expectations therefore pass to the
unstopped expectation by dominated convergence. Multiplication by the
Gaussian characteristic function of C0 proves that
`M+(C0-B)^(1/2)G` has law N(M0,C0), with G independent of the complete
latent path. Fourier uniqueness and the positive covariance floor give
the pointwise density identity A2.

The direct kernel calculation has the same normalization: centre Ito
contributes `(1/2)dB:D2 gamma`, while the ACTUAL covariance differential
`dSigma=-dB` contributes its negative. This leaves A3. Nothing in this
argument asserts a Gaussian conditional law for M given B.

## 2. Actual clock and stopping scope

On the genuine completed kinetic graph, the forecast `(X+(t1-t)V,V)`
has no physical transport drift. On a variance element deta at time u,
its bracket is `D_u A D_u^T deta`. The original upper matrix bound
therefore gives `B<=Lambda_* Gamma` with the exogenous full clock
Gamma defined in A4. This is a pathwise positive-matrix bound.

Applying the martingale identity conditionally on the complete exogenous
clock requires exactly the original causal same-law attachment stated
in the source. Conditioning a generic martingale on its future actual
bracket would not justify it. The candidate preserves this distinction.

Stopping after the complete true crossing mark leaves a stopped
martingale with the same bracket bound. Continuing the stopped forecast
constantly is equivalent to ballistic continuation of its physical phase.
No fictitious zero receiver is inserted. Any feature-removal operation
still needs the entropy's actual removal bound; A2 alone supplies none.

## 3. The inverse-height lower bound and its constant

For K=gamma_Sigma(y-M), Hölder with exponents p+1 and (p+1)/p yields

    E K^(1/(p+1))
      <=[E(U^(-p)K)]^(1/(p+1))(EU)^(p/(p+1)).

Since K<=Kmax, also
`E K^(1/(p+1))>=Kmax^(-p/(p+1)) E K`. Combining the two inequalities
with A2 gives exactly `m^(-p)gamma_C0^(p+1)/Kmax^p`.

Rewriting that power as a Gaussian of covariance C0/(p+1) gives

    (det(c Gamma)/det(C0))^(p/2)(p+1)^(-n/2)
       =(c/(Lambda+c))^(np/2)(p+1)^(-n/2),

which checks A7, including the dimension factor. The inequality is
global in y and permits correlation of U, M and the bracket.
Its conditional mean m(clock) is essential. An unconditional source
bound only bounds the mass of clocks with a large conditional mean
after an explicit deletion/Markov argument; it is not a pointwise bound.

## 4. What cancellation and reset leave

The product cross variation of F(U) and the kernel martingale A3 is
`-F'(U) grad gamma.d<U,M>`. Together with convex Ito birth this is A8.
The old original matrix action disappears, so its positive entropy
Fisher is unavailable too. For the modified one-mark observer with
common added heat hQ, the standard matched current/source completion
cost is at most

    [Q p(k+1)Lambda_*/(2(p+1))] times the entropy Fisher.

Thus the stated structural scale of h is the correct uniform sufficient
payment. The new covariance retained at the endpoint remains real.

Finally, deleting one initial interval element from the SAME path while
holding its terminal forecast map fixed removes `(Lambda_*+c)D D^T deta`
from the reference covariance and `D A D^T deta` from its actual bracket.
Their difference is precisely A9. This is the reset COVARIANCE identity,
not a complete derivative of an evolving physical posterior functional.
The resulting complementary matrix is positive but still carries the
original measurable state/history dependence.

Keeping the accumulated covariance and resetting it are therefore
different constructions with the exact costs stated. The source makes
no free-reset, native fine-face, original-density or target claim.
