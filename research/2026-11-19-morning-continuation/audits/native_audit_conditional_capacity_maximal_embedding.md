# Independent audit of conditional capacity and maximal embedding

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: CCP32,
`../notes/receiving_conditional_convex_capacity_and_maximal_embedding.md`,
final Git blob `75a96ee2c5b4177a8e13d84e6085c67cc70ae114`.

ACTUAL REVIEW: read the complete source, independently reconstructed
the stopped conditional source estimate, factorial/exponential
induction, same-law ETC comparison, level-stop embedding and terminal
predictor identity. Read its final clarification distinguishing the
predictable compensator from realized receiver jumps. The reviewer
wrote ZDH32 and independently audited ETC32 at their cited versions.

VERDICT: **NO_GAP_FOUND** in the fixed-stage actual-filtration results
and uniform unconditional limiting bounds. No limiting-filtration
conditional estimate or current-posterior maximal bound is inferred.

## 1. Conditional remaining capacity retains the current slack

The integrating-factor process Y=exp(c(t wedge tau))S is bounded
and its drift dominates the stated weighted capacity. Localization,
nonnegative drift and the deterministic bound give integrability of
that drift; the remaining local martingale is then a true martingale
on the bounded strip. Optional stopping gives CCP3. On rho<tau,
the future exponential weight is at least exp(c rho), so dividing
CCP3 by it yields exactly
C_alpha exp(c(T-rho))-S_rho. On rho>=tau the remaining capacity
is zero. Thus both the sharper current-slack bound and the constant
K bound hold in the actual full filtration.

The stopping jump is in S's jump formula. A is an ordinary-time
integral and continuous, so there is no hidden atom of capacity at
that jump. This is not an assertion about a weak limit's filtration.

## 2. Factorial moments and exponential tails

For continuous increasing A the displayed reverse Stieltjes identity
for its n-th power is exact. Here A is even absolutely continuous
in time, so conditioning its future factor at F_s follows directly
by predictable-density Fubini. The induction bounds that factor by
(n-1)!K^(n-1), leaving the conditional expectation of the remaining
integral, namely m_rho. This proves n!K^(n-1)m_rho with no missing
factor. Summing the exponential series gives CCP7; choosing
zeta=1/(2K) and applying Markov to exp(zeta X)-1 gives CCP9 exactly.

ETC compares the nonnegative integrands pathwise on the SAME law
and SAME source stop. It therefore compares every increment of A
and supplies the claimed polynomial-in-testing-parameter conditional
constant. Fixed-stage source errors and the fixed-parameter native
order remain explicit.

These exponential tails concern the cumulative PREDICTABLE capacity.
They do not bound the actual random sum of receiving heights or jump
costs, which can have rare large jumps despite a small compensator.
The final source clarification correctly prevents that false inference.

## 3. Level stopping and the actual terminal predictor

For each level l, all times with Z_t>l lie after its first crossing.
Continuity of A means no mass is lost at that stop. The conditional
remaining-work bound gives at most K times the crossing probability;
layer cake yields E int Z dA<=K E sup Z. The cadlag/adapted and
bounded hypotheses ensure that these are legitimate stopping times
and finite integrals, with truncation handling the stated extension.

For Z_t=E[L_T|F_t], 0<=L_T<=1, the ordinary stopped nonnegative
martingale inequality gives P(sup Z>l)<=min(1,delta/l). Integration
on [0,1] yields delta[1+log(1/delta)], including the zero case by
continuity. Conditioning inside the actual dt capacity integral also
gives E int Z dA=E[L_T A_T]. Both are for this terminal conditional
predictor, not a generic current-state noisy posterior.

## 4. Exact remaining interface

The current Brier backprojection is not identified with such a
terminal predictor, and deterministic-time fine control does not
bound its maximum at source-selected stopping times. The source
correctly leaves that maximal/conditional-predictor premise open.
The bounds do not control dA/dt pointwise or erase age weights.
