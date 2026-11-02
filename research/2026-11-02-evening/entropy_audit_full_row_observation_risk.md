# Independent audit: full-row noisy observation risk

CANDIDATE_VERSION: `covariance_full_row_observation_risk.md`, Git blob
`8ce5579356327f65352d91e95da7835688fe14a3`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by
`/root/entropy_dissipation`, 2026-11-02. The proof was reconstructed from
the frozen note and its displayed definitions; no author verdict was used.
SCOPE_CHECKED_AND_NOT_CHECKED: the whole-space actual-law noisy observation
risk theorem ORB1--5, including its unchanged initial binary label, full
stable-comparable history-dependent increment-even row, and Student
observation. No unsmoothed overlap, stopped-boundary transfer, or original
Holder conclusion is asserted or audited.
VERDICT: NO_GAP_FOUND in that explicit auxiliary scope.

## Reconstructed generator and perspective identity

The free-coordinate process W=(X-tV,V) has jump ell_t(w)=(-tw,w);
the product rule cancels the continuous kinetic transport exactly.
The initial-filtration measurability of I is material: it makes I an
unchanged predictable multiplier of the original weak jump equation.
The author added this explicit premise in the frozen version after the
audit queried the otherwise potentially ambiguous word "permanent."
No conditioning on an anticipative terminal label is permitted.

For p=law(W+G), q=E[I delta_(W+G)], b=q/p, define incoming observed
jump fluxes j_w=p a_w and j1_w=p(a_w b+c_w). Then differentiating
the perspective integral gives

    d_t integral q^2/p
      =integral p[2 c_w (b(o+ell)-b(o))
                    -a_w(b(o+ell)-b(o))^2] do nu(dw).

This follows by translating the outgoing terms before cancellation;
it does not assert a common observed generator for the two colors.
Pairing w and -w is legitimate because both conditional row averages
and covariances are even. It gives precisely ORB3.1, with the negative
sum of the two squared increments retained.

## Most fragile small-mark estimate

The Student logarithmic derivatives are bounded relative to the density
by C A_t|w| and C A_t^2|w|^2, with A_t=rv^(-1)+t rx^(-1).
Convolution with either positive colored measure preserves these bounds.
For logit L=log(p1/p0), they imply
|D b|<=C A_t|w|b(1-b),
|D^2 b|<=C A_t^2|w|^2 b(1-b).
Along a segment of scaled length at most one, the logit bound compares
b(1-b) to its value at the segment center. The centered second difference
in ORB2.3 follows by the integral Taylor formula.

Also c=b(1-b)(k1-k0), so |c|<=(Lambda-lambda)b(1-b).
The covariance contribution at small marks is therefore bounded by
C(Lambda-lambda)A_t^2|w|^2 R(t); at large marks it is bounded by
C(Lambda-lambda)R(t). Integrating the exact stable radial weight gives
C_(d,sigma,m)(Lambda-lambda)A_t^sigma R(t). The negative square term
is finite by the same small-mark relative derivative estimate and the
trivial large-mark bound. This verifies the full infinite-activity
estimate without a radial-complexity parameter.

The L1 time-chain-rule justification also checks: the centered translation
bound for the fixed Student density makes p and q absolutely continuous
as L1 curves, and the perspective derivatives -b^2 and 2b are bounded.
Compact localization followed by L1 exhaustion justifies differentiation.
Scalar Gronwall then gives exactly ORB3.3--4. The critical observation
cost rv^(-sigma) remains and is correctly not called an unsmoothed result.

## Sharp acceptance-coin coefficient

For endpoint acceptance probabilities l,u, the gain divided by b(1-b)
equals (a-l)(u-a)/(a(1-a)), with a=l+(u-l)b. Direct differentiation
places its maximum at
a*=sqrt(lu)/(sqrt(lu)+sqrt((1-l)(1-u))). Substitution gives
[sqrt(u(1-l))-sqrt(l(1-u))]^2. The endpoint and equal-probability
cases agree. Every two-output channel with acceptance probabilities in
[l,u] is a garbling of the endpoint channel via the stated affine output
randomization A+B Y, with 0<=A<=1-B. Conditional-variance contraction
therefore proves the same bound for latent coefficients. For u=1/2
the maximum is at most one half. No product over infinitely many
uncontrolled proposals is inferred.

SOURCE_AND_HYPOTHESIS_CHECKS: all load-bearing formulas were reconstructed
from conditional expectation, the actual weak jump equation, elementary
Student derivatives, the scalar perspective chain rule, and Gronwall.
The note's earlier BCI/BRE references are consistent with this direct
derivation but are not needed as unaudited theorem inputs here.
ISSUES: none remaining after the initial-label scope clarification.
LIMITATION: independent LLM scrutiny, not formal verification or a
guarantee of correctness; all target and observation-removal obligations
listed in ORB5 remain.
