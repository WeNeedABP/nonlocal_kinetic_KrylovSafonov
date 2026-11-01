# Independent audit of actual off-diagonal Palm entropy

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_actual_offdiagonal_entropy.md`,
AOE1--8, initial positive-future-observation version.
Final inspected Git blob hash:
`544a827c5d549a88845c06e8415c058d9a826fd4`.
The source now states the almost-everywhere Palm convention and
auxiliary future-clock horizon explicitly.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of
actual Campbell/Palm conditional laws, martingale coupling, observation
transport relative entropy, and exponential-age normalization.

SCOPE_CHECKED_AND_NOT_CHECKED: The admitted causal A/non-A realization
with uniform centered second-moment/bracket bounds after upper-q
truncation. Past clocks are averaged; only the independent future
observation clock is retained. No exact-position or zero-lag bound,
complete-past-clock conditional bound, or target resolution is proved.

VERDICT: NO_GAP_FOUND with the actual Palm conventions made precise
below. The estimate holds for almost every candidate birth time,
which is sufficient for every age integral. A future clock must be
available through s+ell, or independently extended for observation.

## Actual Palm laws: what the compensator does and does not imply

A deterministic A rate does not authorize choosing a new solution or
an arbitrary continuation after an inserted event. The proof correctly
requires the actual conditional future laws of the supplied process.
Those can be justified directly from its Campbell measure:

1. Enumerate the finite-channel A stopping times tau_j. Constant
   predictable A intensity gives, for bounded predictable prefix tests,
   `E sum_j g(tau_j)F_(tau_j-)=kappa integral g(b)E F_(b-)db`.
   Thus the Palm pre-b history has the ordinary pre-b law for
   Lebesgue-almost every b. The marked compensator gives the actual
   conditional A mark law and its uniform second moment.
2. At each tau_j, use the actual regular conditional future under
   the original law. Optional conditional martingale estimates apply
   after this stopping time. Multiplying by bounded tests of the past
   and summing/disintegrating the Campbell measure transfers those
   estimates to the Palm futures, for almost every b and relevant
   conditional history. The pathwise predictable bracket bound is
   retained under this same disintegration.
3. Sample the ordinary continuation from the ordinary regular
   conditional kernel of that same prefix, independently of the
   forced mark and forced continuation after conditioning on the
   prefix and mark. This is a coupling of two specified actual laws,
   not a new martingale-problem solution chosen for convenience.

These facts need the supplied causal semimartingale realization and
its actual conditional laws in addition to the deterministic count
compensator. They follow by optional conditioning and Palm
integration; pathwise uniqueness is unnecessary. Statements at
individual null exceptional deterministic insertion times are not
needed by the exponentially weighted age mixture.

## Martingale difference moments

The two endpoint differences share the pre-b position and velocity.
After the forced mark W,

    Delta V_u=W+M_u^+-M_u^-,
    Delta X_a=aW+integral_0^a(M_u^+-M_u^-)du.

Uniform predictable bracket trace rates give
`E|M_u^plus/minus|^2<=C_2 u` conditionally on their starting
histories. Their increments have conditional mean zero, so the
cross terms with W vanish. Conditional independence is convenient,
but a two-term square bound would also suffice. Cauchy--Schwarz in
u gives the second estimate
`E|Delta X_a|^2<=C(A_2 a^2+C_2 a^3)`; the velocity estimate is
`C(A_2+C_2 a)`. Thus AOE3--4 are valid uniformly over all rows and
initial laws. No absolute moment of the shared initial velocity is
used or implicitly estimated.

Evenness and the upper-q cutoff are essential supplied inputs here:
they remove velocity drift and bound the future martingale quadratic
variation uniformly. An arbitrary adapted drift would not satisfy
this argument.

## Random-displacement observation comparison

For any fixed coupling of actual endpoints Y,Y', retain the full
coupling as a common latent variable in both comparison laws. In the
inserted law, move only the Gaussian mean by `(Delta X,0)` and move
the rational velocity noise by Delta V. Their sum has exactly the
Y' observed endpoint law. In the original law, both noises are
unshifted and their sum has the Y observed endpoint law.

Gaussian relative entropy gives
`Delta X^T(Sigma_ell^(-1))_xx Delta X/2`; the bounded rational score
gives `L_R|Delta V|`. Marginalization proves AOE5. This correctly
uses the full inverse covariance's spatial block, not the inverse
spatial covariance block. The argument needs no Gaussian component
in the actual physical process and allows a random, fully adapted
physical displacement.

Both physical endpoint laws stop at time s. The future non-A clock
on `(s,s+ell]` is independent of the complete history up to s in
the supplied causal construction. Weighting by the past A-Palm count
preserves that independence. The coupling may therefore be chosen
independently of this future label. Applying the inverse-block
moment bound after the conditional physical moment estimate proves
AOE6. A common extra spatial blur only reduces the Gaussian inverse
cost (or may be forgotten by data processing).

## Accepted mixture and entropy

The actual weighted count has mean
`a_h(s)=kappa h(1-exp(-s/h))`. Palm disintegration consequently uses
age density `exp(-a/h)/[h(1-exp(-s/h))]`. The accepted numerator is
at most the endpoint law weighted by C_h/(2h), while G>=1 bounds
the old measure below by its unweighted endpoint probability.
Thus AOE7 is exact even with history-dependent acceptance.

Convexity of KL and

    c_h(s) E_age a^2
      =(kappa/2)integral_0^s a^2exp(-a/h)da/h
      <=kappa h^2

prove AOE8, including the initial-time normalization. The additive
terms in APG5 are bounded because c_h<=kappa/2. Finally
`F_psi<=Ent(n||m)+mass(m)` and mass(m)<=2 prove AOE2.

The choice ell=h^(2/p) makes h^2 ell^(-p)=1 and satisfies ell/h
->infinity because p=2+1/alpha>2. At ell comparable to h the bound
is h^(-1/alpha), agreeing with the limitation stated in AOE5.

## Exact boundary of the conclusion

The future Gaussian covariance regularizes the observed endpoint
strongly enough to pay arbitrary actual insertion response by a
martingale coupling. Removing that observation at zero lag is not
justified; its inverse cost diverges. The result bounds a far
endpoint for the physical-weight two-time family and preserves the
coefficient-one observation-loss accounting. It neither bounds the
critical near-diagonal directional loss nor transfers the result to
an observation retaining the full past non-A clock without further
conditional moment analysis.

