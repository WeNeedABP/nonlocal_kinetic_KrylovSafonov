# Independent audit of the stopped posterior factorial reset budget

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the scoped auxiliary result**.

Frozen candidate: `stopped_posterior_factorial_reset_budget_20261026b.md`
(PFG), author `/root/assignment_coupling`, Git blob
`0df61deeeb472fd1733ff92ac9627c68037e24f7`.
The complete candidate and both complete genealogy sources were read:
FVG `factorial_virtual_genealogy_color_budget_20261026b.md`, Git
`e7ac55a09674d58da7937fde3d382fe1270369c1`; and FPE
`factorial_poisson_tail_envelope_20261026b.md`, Git
`65bb52e0de57f17d8d8c08f57a08011934144ae1`.
SPE is the separately audited final Git
`42e8cdb0b4034dbeb510aa53923073a3a79aae5b`.

Ownership overlap: the reviewer authored the BPE/FRP backward binary
predictor notes cited by PFG and independently constructed an absorbed
backward energy proof using weighted-time Lebesgue points (ABR).
The reviewer did not author PFG's direct predictable-representative
argument, ordered-tag genealogy, or exact Poisson envelope. The audit
below independently checks those steps rather than treating the cited
source status as a proof.

## PFG1--2: the measurable backward predictor and its jump values

The stopped observation is a genuine Markov state whose record does
not include I. Its bounded terminal posterior phi is fixed throughout
all descendants, with a bounded Borel extension to every state. The
common potential h_r=S_(r,T)phi therefore makes
F_r=I+(1-2I)h_r(W_r) a [0,1]-valued martingale under every fresh
continuation, including after an absorbing exit. On the original law
E F_0=2(EI-R(T))<=2delta, with no exit-probability contribution.

The exact representative issue in PFG2 is resolved correctly:

1. The cadlag conditional-expectation martingale M and the jointly Borel
   Markov potential agree at each deterministic time. Fubini gives
   agreement for dr times probability a.e.
2. State and martingale cadlag paths differ from their left limits only
   at countably many times. Thus M_- and h_r(W_-) agree in the same
   product measure. Both are predictable; composition with the
   deterministic Borel time variable causes no predictability problem.
3. On a finite physical increment annulus, the actual live jump rate is
   bounded by the stable upper kernel integral. Compensation of the
   nonnegative predictable squared discrepancy therefore shows that
   the prevalue equality holds at every such jump, almost surely.
4. The explicit marked SCI strong Markov construction gives the
   conditional-expectation postvalue M_S=h_S(W_S) at each enumerated
   annulus jump stopping time. This is valid with the full original
   exit record at an exiting jump. Countable annular exhaustion yields
   the stated interior jump formula.

This proof genuinely avoids a continuity assertion at the exit-record
seam. It applies from singular child birth states as well. The possible
nonjump exit variation is not discarded from the total martingale
variance; it is simply unnecessary for the interior energy lower bound.

## PFG3: factorial genealogy retains its exact original-law meaning

The finite qH reset channel is a subchannel of the original full kernel
for all live source velocities. Its removal may leave a non-even
residual and a compensation adjustment, which FVG explicitly retains;
no new symmetric residual process is silently substituted. H is
supported inside the live ball, so the chosen channel stays alive.

Expanding the birth recursion over its ordered simplex and applying
the original marked compensator gives the exact ordered-tag formula.
The product of the bounded martingale F with binom(N,n) yields the
endpoint identity; stopping at a bounded tag count and then using
Poisson polynomial moments justifies its unbounded-count passage.
Here the source is exactly zero, so no eT term remains.

The FPE threshold envelope correctly permits arbitrary correlation
between terminal F and the original count. Its truncation argument
uses stochastic Poisson domination and the increasing factorial weight;
the shifted Poisson identities give the displayed R_(mu,n). Thus
c_n<=b_n R_(mu,n)(2D), including monotonic replacement by an upper
bound 2delta, is valid. The zero-deficit case follows directly.

The physical kernel, common final clock, hereditary absorbing rule,
original label and terminal phi are the same for all generations.
Birth mass is not replaced by final surviving mass. No descendant is
selected using a future favorable event. These are essential premises
and they are retained in the candidate.

## PFG4--5: energy and overlap constants

Conditioned on each child birth, bounded martingale variance gives
E sum|Delta h|^2<=E F_T^2-F_birth^2<=F_birth. Applying the verified
interior jump representation and compensation proves the original
interior Gamma budget with coefficient one. Integration over the
finite born measure gives c_n. This is a new martingale calculation
on each child's own law, not a likelihood transfer of an unbounded
energy variable. The alive first-error occupation bound T c_n follows
by positivity and the martingale first moment.

For the final virtual live observation H_0, the inequality
|I-h(u)|^2<=2|I-h(v)|^2+2|h(u)-h(v)|^2 yields exactly
2(T+q_0^(-1))c_n. After replacing velocity by the common H_0 law, the
posterior depends only on retained (r,y). Its unnormalized Bayes
variance is a b/(a+b), at least half the minimum of the two projected
label densities a,b. Therefore the common-part bound is precisely
4(T+q_0^(-1))c_n, as stated.

The live receiving restriction matters: an exit record would preserve
the old source velocity and would not be the same observation at a
common (r,y,u). The candidate correctly excludes that case. Actual
physical time remains in the common observation; integrating it out
without paying an additional loss is not justified and is not done.

The uniform insertion-survival bound in FVG's stated interior-box
geometry follows by summing segment maximal-failure probabilities;
the lengths sum to T independently of the number of resets. Thus the
claimed normalized vanishing overlap upper bound at the allowed
near-critical generation counts is valid only under that explicitly
stated geometry, as the candidate says.

## Final scope

PFG combines the no-exit-floor stopped posterior with the previously
established factorial genealogy. It proves small actual prediction
errors and paid original interior energy for many original-continuation
populations, and a quantitative upper bound on their common projected
occupation. It does not prove any positive lower overlap, justify
erasing physical time, or settle the target Holder theorem. No repair
was needed during this audit.
