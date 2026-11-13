# Root audit: kinetic variation of the same natural Bellman limit

Date: 2026-11-13 UTC. Auditor: /root.
Exact source: NKT v1, `notes/natural_bellman_limit_kinetic_variation_clock.md`,
blob `67572740022fb34a27c07e033f4f4d6797876b72`.
Verdict: **NO_GAP_FOUND in the stated auxiliary semimartingale result**,
using NGB v2 and its same-law tilted-work input. This is a written audit;
no target regularity theorem or source-current sign follows.

## Inputs and filtration

The source retains one fixed-alpha, fixed-j full natural law, its genuine
first-source product start, the continuous bounded NGB limit F, and the
same finite even-channel tilt. NGB v2
`2c07b3240b5265ba83bfe59e03f373e114d57ef8` supplies local-uniform
convergence, the supermartingale property, initial/reward fidelity, and
full D_g and natural bracket work. Its independent audit is
`8ac242d53d00185ba2b939a3b97983435263110b`.
NLA v2 supplies the actual Poisson construction; its root audit is
`6b7015a0133bbf424508c04e403df55020babf74`.

The filtration is that of the initial tagged data and the actual Poisson
construction, with the usual augmentation, not an unspecified enlargement.
It has no continuous local martingale component. The equivalent natural
and finite-channel changes of law preserve this fact. This restriction
is essential to identify the martingale from its jumps alone.

## Doob--Meyer and symmetric physical cutoff

F plus accumulated nonnegative bounded reward is a bounded class-D
supermartingale. Its predictable increasing compensator A has expected
mass EF(S)-EY, hence O(d_j). Since F is a continuous function of time and
phase and the constructed physical process is quasi-left-continuous,
there are no predictable jumps. The predictable compensator is continuous.

At physical jumps, Delta M is exactly Delta F. The complete natural
bracket bound constructs the square-integrable compensated integral with
this integrand. Its difference from M is a continuous local martingale;
therefore it vanishes. Rejected proposal marks contribute zero, and the
argument neither identifies a classical transport derivative nor assumes
one.

For each symmetric physical cutoff |w|>epsilon, original evenness gives
the exact paired compensator (1/2) integral q_s D_gF. The full integrable
D_g work pays convergence of these compensators in L1 maximal norm.
The full natural square work pays the compensated small-mark tail in
L2 maximal norm. The raw cutoff sums therefore converge to
M+integral L_QF. The receiving g ratios and all large marks are retained.

Subtracting these raw sums from the actual F path gives
B_kin=-A-integral L_QF before reward. It is continuous and has finite
variation with expected total variation O(d_j). A may have a singular
continuous part: NKT does not replace B_kin by an absolutely continuous
classical transport integral.

## Exact finite-channel change and final count

Under the fixed even-channel likelihood, the local compensated jump
martingale acquires precisely integral L_b^gF. This is a finite-channel
Girsanov correction, and NGB's work on the changed law makes it integrable.
The path functional A is kept; it is not relabeled as a newly fitted
compensator.

Localization first gives E_gamma A_H<infinity. Bounded F/reward and the
integrable terminal variations then make the stopped corrected
martingale family uniformly integrable. The full-horizon expectation
identity is consequently legitimate:
E_gamma A_H=E_gamma F(S)-E_gamma Y+E_gamma integral L_b^gF.
The initial distribution is unchanged, and NGB supplies small reward
error on this same changed law. Thus this difference, and the additional
generator term, are O(d_j). No unproved terminal-time fidelity of F on a
different law is needed.

The exact likelihood equals gamma to the actual final even-channel
count times a bounded positive factor. It transfers the nonnegative
A_H+integral|L_QF| path functional linearly to its exponential count
weight. This yields the stated final-count variation estimate.

## Recent weights and scope

The seeded recent weight is at most 1+N_H/(a h). Since B_kin is continuous,
incoming and outgoing versions agree at reset times when integrated
against its variation measure. The bound is O(d_j/h), not uniform in h.
HPA's polynomial h and amplification cap make the fully weighted cost
vanish after the prescribed fixed-alpha classical passage.

This is a pathwise variation-measure input on genuine descendants. It
does not supply a phase-density representative for that measure, an
instantaneous product-source trace, a derivative in x or t of F, or a
bound on the common conditional-velocity flux. Any later current formula
must first be valid for this type of measure-valued field remainder.
