# Independent audit of original clipping moments and the uncapped Campbell response

Date: 2026-10-29. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND at the stated original-law scope.**

## CMA1. Exact sources reconstructed

Candidate CSM, `binary_clipping_source_moments.md`, Git blob
`e314a17161e9ddb1faf4e8918ceae4bacaebfef7`, was read completely.
The complete original MRP (`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
`24bf43568433987c8b6f000bae1ca60d227d8b25`), ORT
(`binary_original_receiver_count_trace.md`,
`6f4bb53e0c99b94fac3487e471218befbbbdd5ee`), CDR
(`binary_campbell_full_diagonal_response.md`,
`94b0d36f480c71506206e5d534f35a74001ec35c`), and EBD
(`coupling_exponential_bracket_diagonal_response.md`,
`de2d30dfb8d0cb24d6e3c2110d5c013fa37af877`) were reread.
The original CAR stopping-time Campbell identity was reconstructed
in the earlier source audit; no future-count tilt is substituted for it.

## CMA2. Continuous compensator inequality

For X=X0+L+A>=0 with A continuous increasing and A0=0,
integration by parts of X A^(p-1) has no bracket term. Its finite
variation contribution includes A^p/p, and its remaining Stieltjes
term is nonnegative. Stop where A reaches an integer; then L stopped
is class D because X stopped is class D and A stopped is bounded.
The bounded predictable stochastic integral has mean zero.
The same argument with A+epsilon handles 1<p<2.

At a stopping time tau<=T, the positive submartingale property gives
X_tau<=E[X_T|F_tau]. Conditional Jensen thus pays its Lp norm by
||X_T||p. Holder followed by Fatou removes the stopping and proves
||A_T||p<=p||X_T||p. No terminal independence or boundedness of X
is used. Applying this separately to M^- and (M-1)^+ is legitimate:
MRP pays their continuous compensators, including local time if the
continuous martingale part of M is nonzero.

The resulting total-variation bound is a pathwise domination by the
sum of those compensators, followed by the triangle inequality.
MRP's terminal overshoot L2 bound is exactly O(alpha), yielding
||TV(B^F)||2=O(alpha). Thus every correlated original L2 weight is
permitted by Cauchy--Schwarz. This concerns the ORIGINAL source only.

## CMA3. Fourth moments and all recorded births

MRP's deterministic overshoot envelope is
C alpha [1+log(2+|Z|)](2+|Z|)^alpha, and its original maximal phase
beta moment is fixed. For each fixed p, choose alpha0 with
p alpha0<beta. The remaining positive exponent absorbs the p-th
logarithmic factor uniformly, giving an O(alpha) Lp overshoot norm,
including the supremum over time. In particular the p=4 use in
CSM4.2 is paid directly by this envelope, rather than by an invalid
upgrade of an L2 bound.

A channel of predictable rate at most q has all fixed count moments,
by the actual counting-process exponential estimate. Therefore the
uncapped source sum is bounded by
E[N_T TV(B^F)]<=||N_T||2 ||TV(B^F)||2=O_q(alpha).
The terminal squared overshoot under the finite Campbell measure
is bounded by ||N_T||2 ||overshoot||4^2=O_q(alpha^2).
Neither step requires independence of the count and the field.

The count-weighted bounded terminal deficit has the distinct bound
O_q(alpha ell_alpha), where
ell_alpha=1+log(e/alpha)/log(e+log(e/alpha)). This is exactly ORT's
entropy calculation. The optional-stopping identity for the unclipped
martingale, with the maximal overshoot bound, pays the corresponding
recorded receiving deficit. All later physical jumps remain present.

## CMA4. The full uncapped live diagonal

The aggregate measure is formed by summing original stopping-time
records and then disintegrating their observed birth clocks. Its
postbirth martingale problem follows from optional sampling and
monotone summation. Weighting a future path by its eventual number
of births would not be that conditional law and is not used here.
The live posterior is recomputed under the aggregate conditional
prior; it is not imported from an individual record index.

EBD's readout-bracket and exponential transform bounds are prior-free.
Their integrated finite-measure form therefore holds with total mass
m<=qS0. Entropy pairing with deficit d<=C_q alpha ell_alpha gives
C d alpha^(-1/2) log(Cm/d). For small alpha, monotonicity of
x log(Cm/x), or its global bound when necessary, yields
C_q sqrt(alpha) ell_alpha log(e/alpha). The zero-mass and zero-deficit
cases are immediate. The squared-overshoot payment above contributes
only O_q(sqrt(alpha)). This proves the displayed full-cross rate,
which tends to zero, with every mark and the terminal copy corner kept.

The original clipping source costs O(alpha), while the recorded
initial/terminal replacements cost O(alpha ell_alpha); both are
absorbed in the displayed response rate. The CDR coefficient-current
identity therefore extends to all births of the fixed channel.
The first-source capped bound remains sharper and retains its priority.

## CMA5. Exact limits

An L2 weight can pay the existing original source, but changing the
jump compensator creates a different drift that is not this source.
The audit makes no change-of-law transfer. Likewise the remaining
coefficient current contains a conditional covariance with the row;
it is not a field jump increment. CSM removes a recording cap and
sharpens a source budget. It does not prove the missing current upper
bound or resolve the unrestricted classical Holder target.

