# Root reconstruction of the approximate focal-reset obstruction

Date: 2026-10-28. Reviewer: /root, separate from author /root/counterprobe.
CANDIDATE_VERSION: counter_approximate_focus_debt.md, Git blob
b0981e20c00842fd1f3b58c7cf67a2cce09d4426.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete written reconstruction in this run;
no formal proof assistant or external expert certification.
VERDICT: NO_GAP_FOUND in the stated auxiliary theorem.

## Scope and reconstruction

The theorem concerns an existing full stable-comparable kinetic law and a
predictable cadlag BV focal matrix C, with a uniform initial beta moment.
It proves that a small expected activity A=E integral ||C||^sigma cannot
coexist with vanishing total variation in probability of the explicit
focal drift/reset term F. It does not exclude general singular occupations
or solve the unrestricted Holder target.

1. Product formula: the predictable jumps of C lie on countably many
   predictable graphs. A dt-density jump compensator of V gives no jumps
   on those graphs, so Delta C Delta V=0. Continuous BV gives no other
   quadratic term. Thus Y=X+CV has exactly dY=C_- dV+dF, including resets.
   The transformed symmetric truncation correction is zero by oddness.
   Local boundedness of C pays absolute integrability of that correction.

2. Transformed small/large jump bounds: the potentially delicate matrix
   case requires no inverse. The inequality
   |Cw|^2 1_(|Cw|<=u)<=min(||C||^2|w|^2,u^2) is valid also on the kernel
   of C. Polar integration yields C||C||^sigma u^(2-sigma), and the tail
   inclusion gives C||C||^sigma u^(-sigma). Splitting at u/2 and Doob's
   inequality therefore bound P(sup|integral C_-dV|>u) by C A u^(-sigma).

3. The CV occupation estimate does not assume C and V independent. Split
   path-time into ||C||<=eta and |V|<=R, then use the two marginal Markov
   bounds. The stable beta moment is valid at every order with beta<sigma
   and beta<1. It requires no initial-position moment and no first stable
   velocity moment. The bounded metric triangle inequality gives FDB4.3.

4. Fragile step, actual spatial spread: at time s choose the jump sign
   from sign(e.V_s), retain one fixed even two-ball original channel of
   size delta^(1/sigma), and suppress only the larger residual. The changed
   measure has bounded likelihood exp(C epsilon^(-sigma)). The selected
   Poisson event has probability q_E independent of epsilon. The small
   residual is controlled UNCONDITIONALLY under that changed law, then a
   union bound is used. Thus no unjustified independence after conditioning
   on a future selected skeleton occurs. The good small-noise probability
   can be made at least 1-q_E/2 by choosing epsilon after the event. An
   early selected jump contributes at least (3/4)(1-eta)delta^(1+1/sigma),
   its possible small-noise transport error is eta delta^(1+1/sigma), and
   the ballistic term has the selected sign. This gives FDB5.1 uniformly
   in the past and without a Markov assumption.

5. Integrating over [0,T/4] times [3T/4,T] pays a positive p/16 in the
   normalized two-time spread. Choose kappa, R, eta in that order so their
   three free errors sum to less than 3p/128. Since p/16=8p/128, at least
   5p/128 remains for q_F(kappa r)+C_* A. Taking A small leaves at least
   p/32 for the probability. The expectation bound follows by Markov's
   inequality when the expectation exists; the probability conclusion is
   meaningful even when it is infinite.

The exact-target warning and the common structural constants are retained.
The result blocks omission of reset/drift terms in the specified dense-focus
architecture. A new construction retaining those terms remains logically open.

