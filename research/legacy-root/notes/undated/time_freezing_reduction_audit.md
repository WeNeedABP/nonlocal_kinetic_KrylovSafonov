# Whole review of the fixed-cutoff time-freezing reduction

Review date: 2026-10-24. Complete final source reviewed:
`time_freezing_reduction.md`, frozen Git blob
`ab8a4f110f7ba2dcc190547be73a2bc157da5ce5`.

**Verdict: NO_GAP_FOUND for the unconditional fixed-cutoff facts
TFR1--TFR3 and the explicitly conditional implication in TFR4.** UTA
itself remains unproved. This review does not assert the unrestricted
Holder estimate or a uniform-in-cutoff approximation rate.

## TFR1: baseline law and occupation absolute continuity

The geometric a0 is Borel, positive and bounded between lambda/2 and
lambda. The positive additive clock of the stable velocity path is
continuous and invertible, with deterministic upper/lower speed bounds.
It therefore constructs the stated Markov baseline and bounded-test
Dynkin formula from every initial state.

On each nonzero signed velocity band, a0=c_J|v|. The increasing spatial
clock has constant ratio 1/c_J to operational time, the new transverse
drift is -1/|v|, and the new velocity generator is exactly c_J L_sigma.
The transverse drift is monotone bi-Lipschitz on that band (with either
sign of its derivative) and has the stated affine continuation. APO1
therefore supplies joint endpoint absolute continuity in band-clock
coordinates. The reviewer previously reconstructed complete APO1 and
its clock interface. No physical endpoint density is needed here.

The baseline satisfies the actual stable bounds required by TVB, whose
bounded-test statement is not restricted to a particular additive
construction. Thus countably many band boundaries and v=0 have zero
occupation. Countable core excursions, Tonelli, the bounded band-clock
weight and the area-preserving coordinate change give joint spacetime
occupation AC. Arbitrarily small nonzero bands are handled separately;
no uniform band constant is asserted in this qualitative argument.

## TFR2: arbitrary full-coefficient finite perturbations

The acceptance probability (k-a0)/Lambda is in [0,1]. Its proposals
have finite physical-time rate for every fixed delta. The baseline
already supplies a0 at every jump size, so the accepted residual gives
exactly k above delta and leaves a0 below it. Symmetry removes finite-
annulus compensation drifts. Restarting the baseline after accepted or
rejected proposals gives the stated Borel strong Markov construction;
the latter restarts do not change its marginal law.

Conditioning on the entire independent proposal configuration leaves
each new baseline segment with its original law from its actual past
state. TFR1 applies from every such state and absolute start time to
each fixed spacetime-null set. Restriction to the next proposal time
or an earlier comparison stop can only decrease its zero occupation.
Summing the finitely many segments proves the required joint AC.
The proof correctly uses occupation AC rather than inventing endpoint
density at an arbitrary physical time.

For autonomous pieces the physical and operational finite-proposal
representations describe the same finite-rate Markov perturbation of
this fixed baseline: between accepted residual jumps the baseline has
its usual law with the residual survival factor, and the residual jump
kernel is the same. Equivalently finite-rate uniformization gives the
same transition kernel. No uniqueness for an unconstructed infinite-
activity rough perturbation is required by that identification.

## TFR3: stopped-path total variation at each fixed cutoff

Dyadic time averages preserve Borel measurability, evenness and both
bounds. Lebesgue differentiation in time followed by Fubini proves
joint almost-everywhere convergence of k_n. Until the first differing
acceptance the two coupled states and their entire baseline paths
coincide. A common uniform mark gives mismatch rate exactly r_n.

The final source correctly includes a mismatch that itself triggers
the original exit. The predictable stopping indicator is 1_(s<=tau),
so the compensator includes that proposal although its Lebesgue-time
integral is unchanged. Dropping the pre-mismatch indicator bounds the
probability by the expectation along the original actual law in
TFR3.3. If no such mismatch occurs, both stopped paths agree, including
their exit values and stop times.

At fixed delta, the increment reference measure outside the cutoff
has finite mass. TFR2's occupation density and Fubini make r_n tend to
zero at occupation-almost every base. Its uniform finite bound then
permits dominated convergence. The coupling inequality gives stopped-
path TV convergence and consequently TV convergence of their bounded
occupation functionals. The constants may depend badly on delta;
there is no asserted exchange of n and delta limits or uniformity of
this convergence over initial states.

## TFR4: exact conditional normalization argument

UTA demands a SINGLE occupation modulus uniform in the unbounded
number of autonomous pieces, their lengths and values, the cutoff,
offset and starting state. Fixing k and delta, applying that premise
to every k_n, and then using the bounded occupation functional's TV
limit transfers the SAME modulus to k_delta. This step needs no
uniform approximation rate in k, delta or the starting state. It is
performed separately for each of them.

For the conditional PDE conclusion, the original full-class coefficient
and classical supersolution are normalized FIRST in each comparison
cylinder. A fresh geometric baseline in those normalized variables is
permitted because UTA quantifies over all original coefficients with
the same structural bounds. The baseline is not falsely claimed
Galilean invariant. The bounded-test support, confinement and hitting
arguments apply to this one chosen actual law inside that comparison.
Essential norms are handled by exterior clipping and TFR2's null-set
avoidance. The local Hessian controls the cutoff error, which tends to
zero for each fixed test and cylinder.

After taking that delta limit, CB3 stack positivity is an inequality
for the ORIGINAL supersolution in every cylinder, with uniform
constants. The final source also explicitly establishes the original
supersolution's deterministic open-box connection inequality by the
same support/Dynkin/limit argument. CB4's finite doubling compositions
therefore use already established deterministic inequalities. CB5's
covering is likewise deterministic and requires no common stochastic
law or common cutoff for its infinitely many candidate cylinders.
This order of quantifiers closes the normalization interface without
an exchange of a derivative-dependent limit and an infinite covering.

The resulting OS, conditional on UTA, is for arbitrary original full
coefficients. NB2's source-tail clipping and intrinsic scaling retain
that full class, so its reviewed argument supplies the stated d=1
target estimate in the explicit classical domain. No one-phase
condition has leaked into this CONDITIONAL conclusion.

## Review history, provenance and limits

The original candidate was frozen at
`9efaeb74533ad3c5af7d27705625d8790c19935e`. Both root and this reviewer
identified the exit-triggering mismatch wording issue; the revised
`1b2418cad48fcdf50edde26127dded5e9769a328` explicitly included it.
The reviewer then requested the explicit deterministic open-box
connection step before CB4; the final frozen source contains that
clarification. These changes strengthen precision without changing
the claimed rate or adding an unproved analytic estimate.

Root authored the proof. The reviewer discussed the baseline occupation
and finite-proposal convergence mechanism before reading the written
candidate, and then reconstructed all four sections. The reviewer also
reread the CB2--CB5 and NB2 comparison interfaces during the preceding
complete affine-phase Holder review. This is a shared-context separate
review, not a blind audit or formal proof certificate.

The number-dependent finite-switching results do not prove UTA.
Terminal spatial uniform integrability is not substituted for it.
No full-target result, no uniform-in-delta TV approximation, and no
uncontrolled two-limit interchange are claimed. The remaining analytic
premise UTA is explicit and unresolved.
