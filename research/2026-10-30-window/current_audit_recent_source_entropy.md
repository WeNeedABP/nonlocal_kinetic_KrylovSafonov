# Independent audit of recent-source base entropy concentration

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND**.

Frozen source: `scalar_recent_source_entropy_concentration.md`,
Git blob `27cfa85826d82e1dcf1447a959f7dddaac580156` (RSE).
I read its complete proof and independently reconstructed the matrix
concentration and entropy conclusions. This audit uses the exact RCD
cohort domination and PSH hyperplane scope stated in the source.

## ASR1. Weak birth limit and exact domination

Each selected birth has an actual right-continuous continuation from
its specified receiving phase. The matrix Xi(v) is bounded and
continuous, with operator norm
(1+|v|^2)exp(-|v|^2)<=1. For every compact continuous base matrix
test, bounded convergence over birth inputs and ages gives exactly
M_(C_delta) converging weakly to A_gamma lambda_0. The Gaussian
integral is

    A_gamma=3^(-d/2)diag(1,(1/3)I_d).

No Borel normal is inserted into that weak convergence. The positive
cohort identity separately supplies delta C_delta<=beta, so the base
density r_delta exists, has mass L, and is bounded by 1/delta relative
to tau. This factor is retained throughout.

## ASR2. Null direction and fixed small sets

The bounded Borel vector u is a normalized affine-hyperplane normal
on S and zero elsewhere. Its moment annihilation under beta transfers
to C_delta by PHASE domination, not by a source-edge trace assertion.
Thus M_(C_delta)u=0 and 0<=M_(C_delta)<=r_delta I relative to tau.

The constant D=integral u^T A_gamma u d lambda_0 is strictly positive
when lambda_0(S)>0. Continuous compact vector fields are dense in
L2(tau+lambda_0); radial projection onto the unit ball preserves the
bound and convergence. Choosing q close enough gives both
integral q^T A_gamma q d lambda_0>=D/2 and an arbitrarily small tau
measure for B={|q-u|>zeta}.

The exact annihilation identity gives

    integral q^T M_(C_delta)q
      =integral (q-u)^T M_(C_delta)(q-u)
      <=zeta^2 L+4 integral_B r_delta d tau.

The continuous test q tensor q is legitimate in the weak birth limit.
Choosing zeta^2 L<=D/4 proves the full liminf lower bound D/16 on B.
The set B is fixed before taking delta to zero. No normal-current
restriction, differentiation of S, or quantitative continuity modulus
for u appears in this argument.

## ASR3. Full entropy divergence, with its exact upper bound

The normalized likelihood ratio is (M/L)r_delta, bounded by
M/(L delta). Thus each relative entropy is finite and at most
log[M/(L delta)]. This is not a uniform bound as delta tends to zero.

For the arbitrarily small fixed set B above, its P_delta mass is
eventually at least D/(32L). The two-cell log-sum inequality gives

    Ent(P_delta|Q)>=P_delta(B)log(1/Q(B))-log 2.

For any desired lower bound one first chooses B with sufficiently
small Q mass and then takes every sufficiently small delta. This
establishes the full limit to infinity, not merely an unbounded
subsequence. A Q-null B could not carry P_delta mass by the exact
absolute continuity, so the denominator causes no ambiguity.

Uniform integrability of the normalized recent BASE densities would
therefore exclude a positive source on the stated hyperplane component.
The proof supplies no numerical divergence rate: its continuous
approximation of the Borel normal has no rate. In particular,
o(log(1/delta)) is still compatible with the conclusion.

## ASR4. Scope retained

PSH supplies a hyperplane on the singular projected component only;
two disjoint colors do not make the entire population singular.
The weak birth limit cannot itself be tested with u, and the domination
1/delta is not replaced by a bounded age compression. NGB's observed
entropy or moment estimates cannot be reversed through data processing
to bound the unobserved entropy here. The identified uniform-integrability
obligation remains unproved for the sharp family.
