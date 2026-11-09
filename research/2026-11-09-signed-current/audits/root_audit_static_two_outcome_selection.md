# Root audit of static two-outcome selective learning

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: SCE,
`notes/static_two_outcome_selection_preserves_copy_scores.md`,
blob `30d4bf1ccdd13ad233d9881c22319e839360a485`.

Verdict: **CHECKED for its finite-mark-cutoff static experiment and
its displayed copy-derivative interface.** No infinite adaptive
process or native current potential is thereby certified.

## Adaptive likelihood and the preserved posterior

For a specified finite history, each selector value is a function
of that history and the already fixed readout. Its proposal survival
factor is therefore common to the two tags and independent of the
latent phase. Recording both outcomes gives the event factors
`p q` and `p(M-q)`. This proves SCE4--5, including adaptive choices.
The common factor cancels from the posterior. Each remaining colored
density is a convolution of the same positive copy with a positive
reweighted latent measure, so its relative first and second scores
retain the same bounds.

The ratio formula supplies a specified extension also where the
common history/readout weight is zero. This is sufficient for the
static paired-current calculation at neighboring readouts; it is
not a claim about an ordinary receiving trace of a physical process.
The source correctly asserts scores for the posterior, not for the
joint density containing the selector weight.

## Current selection and the risk floor

At either sign of a paired mark, completing the square gives
`2c Delta u-(a+c_0)(Delta u)^2<=c^2/a`. Averaging the two signs
proves `T_+<=G_+<=G`, including the zero-rate convention. Thus
`p=T_+/G` is an even selector in `[0,1]` and its exact learning
gain is `T_+`.

For each of the two flags the squared sum of square roots is at
least its corresponding posterior mean rate. Consequently the
total Hellinger intensity is at most `pG/U^2`. The bound
`|c|<=M_0 U`, the relative second score, and the trivial bounded-rate
estimate give `chi<=C min(|w|^2/r^2,1)` uniformly over every
positive-probability history. Its full stable integral is `Cr^-sigma`,
independent of the finite cutoff.

For clarity, the complementary inequality needed for the risk
floor follows from
`a>=U(sqrt(eta_0)+sqrt(eta_1))^2` and the corresponding inequality
for `M-a`. They imply `pG<=U chi`. Conditional quadratic-risk
loss is therefore at most `Cr^-sigma` times the current risk.
Integrating this differential inequality proves SCE14. Observing
both flags makes the total no-proposal rate tag-independent at a
fixed history, so no omitted no-event information term remains.

The finite-rate quadratic projection identity gives SCE15 exactly
on the current history distribution. The initial positive current
cannot replace that conditional current at a later learning time.

## One-shot copy derivative

The unrevealed outcome has conditional probability
`1-theta int p dnu/L`, common to both tags at a fixed readout.
The revealed accepted and rejected densities are
`theta p N/(ML)` and `theta p B/(ML)`. Homogeneity of the quadratic
perspective therefore gives SCE17 exactly, without a small-time
approximation. Differentiation gives every term in SCE18.

For common heat, `partial_tau Phi(P)=Delta Phi(P)+2P|grad u|^2`.
Applying this identity to P, N and B proves SCE19 with its written
signs. Integration by parts gives SCE20 only for a sufficiently
regular fixed policy. The source retains the original pairing for
measurable selectors and does not invent their derivatives.

The proof repairs static posterior-score persistence and supplies
a coarse risk floor. It does not equate learning time with copy
age. Selector work, moving cutoff/learning length, and the change
from a static coefficient label to the actual physical trajectory
remain separate obligations. Uniform finite-cutoff estimates alone
also do not establish consistency of the cutoff-dependent adaptive
filters as the cutoff is removed.
