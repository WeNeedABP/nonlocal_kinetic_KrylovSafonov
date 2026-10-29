# Independent audit of the original-law focal packet Gram estimate

Date: 2026-10-29. Reviewer: /root/binary_current.
Candidate: trace_actual_focal_packet_gram_budget.md (PGB),
d03ddbfbb973168b3098cf975434200fb04d8062.

**Verdict: NO_GAP_FOUND in PGB1--5 at their stated scope.** The complete
candidate and its complete PTC dependency were read and the calculations
below reconstructed. PTC's earlier focal-jump event is inherited at its
saved scope; this audit does not independently reprove that upstream event.
The nonlinear decoder/colour-energy gap in PGB6 remains open.

Source: ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca (PTC1--6). Original stable
moment bounds are those of MRP3/OCM6, already checked in the SCH
realization audit. No Fourier representation of the original coefficient
is imported.

## 1. Periodization pays its infinite family of translates

PTC5 includes the velocity projection a=0,b=e, with operational clock t.
Thus the scalar small-ball exponent and constant are uniform in the
unit direction e and t in a fixed positive-time buffer. Reducing the
exponent below one weakens the estimate on 0<r<=1 and is legitimate.

On |V|<=R only O(1+R) translates of a circular interval are relevant.
The discarded velocity mass is at most M0 R^(-beta0). Balancing
R r^beta and R^(-beta0) gives exactly

    R=r^(-beta/(1+beta0)),
    theta=beta beta0/(1+beta0).

The extra r^beta term is no larger than C r^theta on this range.
This proves PGB1.3 with its stated moment dependence and avoids an
unjustified infinite sum of the real-line small-ball bound.

## 2. The actual Gram bound does not use phase independence

The common factor exp(i A_t) cancels from every Gram entry even when
A_t is correlated with V or the entire history. The Gram entries are
therefore exactly the Fourier coefficients of the periodized velocity
law, without any conditioning or change of prior.

For V_K=2F_(2K)-F_K, direct substitution of the Fejer coefficients gives
Fourier coefficient one on |j|<=K, including the endpoint. Its absolute
kernel is bounded by C K(1+K dist_circle)^(-2), and its L1 norm is bounded.
Convolution reproduction followed by Cauchy--Schwarz yields the displayed
pointwise domination of |P|^2 by |P|^2*|V_K|.

Integrate the latter kernel against the Frostman circle law and split
into dyadic annuli of radii 2^l/K. The resulting sum is

    C K^(1-theta) sum_l 2^(l(theta-2)),

with a harmless bounded-circle tail. It converges because theta<1.
Haar Parseval then gives PGB2.2. The synthesis-operator norm and its
Hilbert adjoint have the same norm, proving PGB2.3 also for arbitrary
complex random weights correlated with the phases. A conjugation of
the weight, if needed for the chosen inner-product convention, changes
neither norm nor conclusion.

## 3. Every mark is integrated under the unchanged original law

At a fixed w, the bounded original row J b_t(w) is an admissible random
weight in PGB2.3. This proves PGB3.1 without Fourier-TV or regularity
assumptions. Multiplication of the coefficient vector by the diagonal
collision factors has operator norm at most
C min(M^2|w|^2,1). Minkowski followed by the radial stable integral
gives exactly C M^sigma and hence PGB3.2. The full-row version with
Lambda is the same calculation. No increment energy of the sharp
colour has been used or inferred.

## 4. The staggered focal endpoints retain the transport cancellation

In PGB4 the spatial frequency is n e and the velocity frequency is
n(T_j-s)e, whose derivative is -n e. These two transport terms cancel
pathwise before expectation. Localizing the cadlag velocity justifies
the test even when E|V| is infinite; the remaining collision drift is
uniformly bounded by C Lambda L^sigma and the test is bounded.
This proves the absolutely continuous characteristic identity with
the stated minus sign.

Throughout [s0,T_(K-1)] all packet velocity frequencies, including
components later discarded by the staggered mask, have magnitude at
most 2L. Applying the full packet bound and then deleting inactive
components cannot increase its l2 norm. The initial packet costs
C K^((1-theta)/2), and the integration interval has length at most
2L^(-sigma). This cancels the L^sigma generator factor exactly.
Squaring proves PGB4.2, with no hidden independence from the tag J.
Initial measurability of J is needed here and is explicitly assumed;
PGB2's more general static weight statement is not used as a new
martingale compensator claim.

Offset averaging over [0,1/n] converts the sum into an integral on
a window of length K/n. Its bound is C K^(1-theta)/n, exactly the
power in PGB5.1 because K is comparable to L and n=L^(1+sigma).
The indicated slightly larger buffered interval pays the initial
times s0 for all offsets.

The result excludes fixed-strength writing of every member of the
displayed arithmetic packet and repeated focus grid. It does not
bound the number of unrelated spatial packets or a nonlinear decoder
with vanishing individual Fourier correlations. That restriction is
material and is correctly retained in PGB6.
