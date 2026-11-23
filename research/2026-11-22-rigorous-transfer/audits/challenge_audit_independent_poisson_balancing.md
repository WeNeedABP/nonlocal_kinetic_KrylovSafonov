# Audit of independent Poisson balancing and phase-return traces

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Reviewed source: `../notes/communication_independent_poisson_balanced_full_native_law.md`,
exact Git blob **8de427d5326bea10958946dce12d203798c73ef0** (IPB35).
The complete predecessor **ceb5293be81d2b5170bbdd1caa4a105484b80663** was
read and reconstructed; the only subsequent delta was inspected. It
clarifies that K_h/H pays the HEIGHT-threshold exit, while source-box,
spatial and velocity exits use their separate maximal estimates.

Verdict: **NO_GAP_FOUND in the stated finite-law theorem and observation
interface.** This does not establish communication or the unrestricted
target.

## Provenance and independence

I derived the matched-duration BPC antecedent and suggested the
predictable full-virtual-cycle bookkeeping to the author. The independent
exponential-duration variant, its exact operational observation interface
and the written proof reviewed here are the communication agent's work.
This audit independently reconstructs the random-duration and true-exit
claims; it should not be counted as independent discovery of the entire
underlying widened-Pucci reserve. BPC has a separate contact-agent audit.

## 1. The actual law and its two observation clocks

The residual row is chosen at the physical birth, before either fresh
duration or any new physical noise. Its following residual piece is
constant and freezes calendar/X. Each cycle consists of at most two
explicit Levy pieces, and every guard is a true whole-law termination
with the old own complete receiving height.

The physical durations form a fresh exponential calendar stream despite
the operational pauses. The number of actual physical births is bounded
by one plus its count before T. A born-cycle indicator is measurable
before BOTH fresh lengths, including the unused virtual residual length
if physical termination happens first. Therefore

    E sum_(born j) delta_j=h E N_c<=T+h,
    E U<=T+(T+h)=2T+h.

This direct integrability argument precedes and does not assume a height
estimate. It excludes a circular clock bound or an undeclared count cap.

The alternating operational lengths are themselves fresh Exp(h). The
combined operational observation process consequently has compensator
du/h. At those independent observation times the phase has no simultaneous
Levy jump almost surely, so the predictable left-state phase observable
equals the actual current phase observable. Tonelli gives I23 for an
arbitrary deterministic nonnegative Borel test, and taking the subset of
residual observations gives I24. The initial physical birth is correctly
charged separately. The stated phase/height/calendar guards do not create
an uncharged observation-coincident exit.

## 2. Full virtual cycles and the only unfinished cycle

At a born cycle, K_j and R_j are past-measurable bounded fixed-stage
values. Independence of its two fresh mean-h lengths gives

    E[Delta_j K_j+delta_j R_j | birth past]=h(K_j+R_j).

The sum in I12 includes EVERY born cycle, including the last one. It is
not restricted to the future-dependent event that a cycle completes.
This is the decisive stopped-pairing point.

The total virtual length L_j has Gamma(2,h) tail
`exp(-r/h)(1+r/h)`. Applying a union bound at predictable births gives
I10 even though the final selected cycle may be biased by its own length
or noise. Integrating that tail gives the stated
`C h log(2+T/h)` bound. All completed cycles have both prescribed pieces;
there is only one incomplete cycle. Its missing CONSTANT birth-generator
contribution is bounded by B_* times this maximum. The actual receiving
height at its terminal jump stays in Dynkin's identity. No virtual source
field is evaluated after termination.

The within-cycle modulus estimate I9 is also correct. For an operational
age s, the pre-exit calendar/spatial displacement is bounded by
`(1+V0)s`, and the two constant full rows give the stable maximal bound
`C s r^(-sigma)`. Integrating the Gamma survival probability gives
`3h^2` for the bad-displacement term and
`h(2+a/h)exp(-a/h)` for the long-age term. Multiplication by the expected
birth count yields exactly the displayed orders. Fixed-stage r,a are
chosen first, then h. No alpha/h assumption is hidden here.

For completeness, the equality version of stopped Dynkin in I13 is
justified at this fixed stage: small compensated jumps of F have an
integrable quadratic bracket on bounded live sources, while the large
jump increments have an integrable absolute compensator by sub-sigma
receiving growth and the already proved finite expected clock. The
drift is stage-bounded on the legal source compact. These facts justify
the true terminal expectation, without a squared-height tail moment.

## 3. Simultaneous signed-source reserves and full native resources

The strict lower AND upper residual widenings give
`S+eta(P+N)<=C+e`. Averaging this with `S+S_-=S_+<=C+e` gives I5,
including its factors 1/2. Combining that pointwise birth inequality
with I12/I13 proves I14. The fresh-length identity for nonnegative J_j
and the modulus error give the factor 4/eta in I15.

At a birth, `YF=S-R_j-c(P-N)` and `|R_j|<=M(P+N)` give I16. The same
fresh-length and nonnegative missing-tail comparisons pay the actual
integral of |YF| on BOTH kinds of piece. This pays the original material
derivative even at a frozen auxiliary source; it does not falsely claim
that this derivative was the frozen law's drift.

The bound `(K_j)_++(R_j)_+<=|S_j|+2|R_j|` is valid. Positive-part
Lipschitz continuity and the same modulus therefore give I19. Its
purpose is exact: in the exponential chain, only the positive height
drift must be debited to upper-bound the nonnegative convex receiving
remainder. Bounded G, the complete terminal receiver and
`1-E G_initial<=aH0` give I20. Full lower-row comparison then prices
the ORIGINAL row's Bregman and squared jump integrands. Pairing and the
material estimate give I21 with every small and large mark retained.
The concave power deficit I22 uses phi>=1 and phi'<=p correctly and
does not require finite squared unbounded-height jumps.

## 4. Interfaces and limitations retained

PFC's physical interval premise is literal: constant reference motion
ends only at a fresh physical Poisson observation or a true whole-law
termination. Auxiliaries freeze t,X and do not inspect a future physical
clock. The common two-height policy retains the old own height at a
selector-changing exit; stored mode/row information is ordinary control
memory, not an immutable initial tag.

The source explicitly preserves the stage-dependent mesh choice and
the unresolved relation between graph width and h^(1/sigma). Neither
the exact phase-return Campbell identity nor the full original resource
ledger supplies that relation. No adjoint density, limiting Feller law,
arbitrary receiving trace at a spatial crossing, or positive overlap is
being inferred. Apart from the narrow height-exit wording clarification,
no repair was requested.
