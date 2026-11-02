# Independent audit of the all-gap rank-interval age current

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `current_age_rank_interval_distribution.md`, frozen
5a5b1552a550c781e3724bd8132adc4262c9bd80.
Verdict: NO_GAP_FOUND in the canonical distributional-current scope.
The additional source-cone moment argument in RID8 was reconstructed
independently; no unweighted crossing-count premise is used.

## ARI1. Observation, actual FV label, and time faces

A fixed independent Gaussian shift leaves X'=V. The smooth observed
CDF satisfies F^e_t=-rho_e u_e, giving exactly
dR^e=rho_e(V-u_e)dt. Since observed rank is uniform, conditioning
gives the current integral in RID3 with the stated single factor rho_e.
At fixed age parameter the actual source-count tag has integrable
total variation. Uniform rank convergence and count moments therefore
pass every integration-by-parts term, including both temporal faces
and the actual source jumps. No BV limit for R is required.

Subtracting the same product identity with the birth rank frozen gives
RID6 with precisely the stated signs. The oriented interval derivative
is delta_birth-delta_current. For an exponential kernel the interior
A_h is B_h/h. If B_h is extended by zero, its distributional time
derivative includes the terminal boundary; the separately displayed
terminal term cancels it as dictated by the weak formula. There is
no missing source face at age zero because the oriented interval
there has zero length.

## ARI2. The positive-q cohort endpoint moment

Condition on the actual first source history and mark. A rank endpoint
difference is the partner expectation of an order-indicator change;
its absolute value is bounded by the corresponding reversal probability.
For its p-th power introduce p independent actual partners.

On the bin where the maximum future velocity increment of the first
path and these partners has size at most 2^j, reversal with partner i
requires its initial separation to be at most
C a(B_post+|V'_i|+2^j). The post-source first velocity is bounded on
the selected cohort. Decompose the partner's initial velocity into
dyadic shells. USP10's fourth-weighted linear spatial bound gives
for a shell of size 2^l an upper bound

          C 2^(-4l) L a(B_post+2^l+2^j).

Summing l gives C L a 2^j. Independence of the initial partner states
then gives the p-th power of this initial-cone bound.

The future increment event must not be treated as independent of
those states. Instead condition on ALL their initial histories/states.
The actual bounded-jump martingale increment estimate has arbitrarily
high polynomial tail decay uniformly under this conditioning. For
the j-th dyadic bin this bounds its conditional probability by
C_N 2^(-Nj). Multiplication by the initial-cone indicators, followed
by N>p and summation in j, proves the a^p bound. The source compensator
is used only after the remaining field depends on pre-source data.
Thus neither a Cauchy--Schwarz loss of the a power nor an independent
replacement of the responding future is hidden in RID8.

For the whole source, the third-weighted spatial Frostman bound gives
the same argument with a^eta and the stated incoming velocity moment.
The shell sum 2^(-3l)(A_0+2^l+2^j)^eta is finite. Choosing eta within
SCP's actual H6 moment range pays source compensation. This establishes
RID9 without a spatial second moment.

## ARI3. Abel integration, cancellation, and label primitive

Integrating these endpoint bounds against k and -k' proves the stated
norms of the interval MEASURES. It does not prove a TV bound for the
distribution J. For exponential ages, the terminal birth interval
separation gives the stated exponential terminal estimate. For log
ages, the integrals of a^eta/(a+h) and a^eta/(a+h)^2 have the stated
orders; when eta=1 the latter contributes log(1/h), giving O(1).

The primitive H_tau,a subtracts the time derivative of Phi exactly.
Its first-order quotient is therefore phi(tau,R_tau)w/q, with L1
passage paid by RID8. The selected cohort is pre-source and its mark
law remains even, so the compensated mean is zero. Stopping each
H_tau,a at age T-tau is essential: integrating k' against that stopped
extension gives the actual k(T-tau) terminal face. This verifies RID15
even though G_phi itself need not have bounded variation. Abel/Cesaro
integration then gives the all-gap fixed-test cancellation.

Finally constant-source compensation makes the birth-rank measure
uniform. Differentiating the oriented interval therefore gives exactly
partial_r b=bar a-a and zero endpoint values. The primitive is small
in L1 but its derivative can still concentrate. This explains why
neither this calculation nor GCD's test-transfer identity has yet paid
the observation-dependent entropy derivative.
