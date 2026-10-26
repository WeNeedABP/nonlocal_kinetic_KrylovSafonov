# Independent audit of the transverse original strip estimate

Reviewer: `/root/reset_translation`. Date: 2026-10-26.
Complete source reviewed: `transverse_strip_occupation_upper_20261026.md`,
frozen `3a66307e5cc5bd112211ff340f588a51b1ae3d6c`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** The reviewer
authored the earlier LCO input but did not write this transverse upper
estimate. Every TSU1--4 step was reconstructed, including the changed
joint-jump compensation and retained stopping endpoints.

The joint increment measure need not be even. Its two marginal
characteristics, with the coordinate truncations used in TSU1, have
zero drifts because the full marginal kernels are even. On the set
max(|w0|,|w1|)<=1, Taylor's remainder for H(V0-V1) is bounded by a
constant times |w0|^2+|w1|^2. On its complement the bounded H difference
and each subtracted small-coordinate increment are bounded, while the
joint rate is bounded by the sum of the two large marginal rates.
This proves the uniform drift bound without assigning separate zero
drifts to nonsymmetric channels. The same small/large split bounds the
quadratic jump rate and justifies the stopped martingale expectation.

For Y'=-W, H=psi/W, Q_l'=chi(Y/l), the product drift is exactly
-chi(Y/l)psi(W)+Q_l(Y)L_joint H. Q_l is bounded by C l. Both endpoints
are therefore O(l), including the retained common or exit jump, and
the integrated generator term is O(T l). Initial and terminal times
g wedge tau and T wedge tau correctly give the indicator r<tau on
the fixed elapsed interval. The proof works also for a negative
transverse gate. It makes no ungated assertion near W=0.

On LCO's existing crossing event, W remains in [13/32,19/32], the
position difference traverses the original strip, and the first common
jump has not occurred. Thus the new nonnegative weight retains the
original c l lower mass. Its upper mass follows from the product
identity. Because its weight lies in [0,1], both original marked
receiving-fiber deficit estimates survive unchanged. The weighted
record is correctly described as a submeasure, not necessarily a hard
event probability.

The support condition |Y|<=2l multiplies the O(l) weighted occupation
bound by another O(l), giving the stated O(l^2) tube volume. The full
receiving generator above a fixed increment cutoff has sup-norm bound
C epsilon^(-sigma). If a compensated representation is used, its
annular linear term vanishes by receiving increment evenness. Hence
the normalized large-increment tube cost is C l epsilon^(-sigma).

Arbitrary small receiving increments, unbounded multipliers, and
jumps entering an added gate from outside remain explicitly unpaid.
No missing same-time solution comparison is inferred from this lemma.
No repair requested.
