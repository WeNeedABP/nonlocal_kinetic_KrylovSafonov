# Independent audit of arbitrary prescribed source-future phase fidelity

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the stated actual phase-field scope**, for DAF v2.

Exact source:
../notes/actual_source_births_arbitrary_prescribed_future_phase_fidelity.md,
blob c0c8cf744fad95ae6c8f85e2670bf3afeec41f0c.
The first version 0f04dab5c3ee4dbc3c9efcab7b5dcdea196acb22 is retained at
../versions/actual_source_births_arbitrary_prescribed_future_phase_fidelity_v1.md.

I read the complete source and reconstructed the conditional argument.
Version 2 makes the one requested technical clarification: its optional
maximum estimate stops at half the displayed threshold, so it does not
assume that a cadlag path attains its supremum. The deterministic-age,
source-work, and changed-law estimates are otherwise unchanged.

## 1. A genuine postsource conditional estimate

The incoming selected intensity is the original product channel
g(v)r(y)dy. The future observable is conditioned on the actual receiving
state and retained record BEFORE applying its marked compensator.
This is essential: an unconditioned future trajectory cannot simply be
placed inside the incoming generator.

The receiving loss in DAF1 is exactly the CWF/CFL paid source loss.
The reset causing the original exit is included and has its actual
receiving field value. The continuation after that event has a frozen
field; it is not restarted at an artificial boundary value.

The conditional maximal beta moment in DAF4 is the usual stable upper
row bound with beta<min(1,sigma), including kinetic integration. The
initial position and velocity enter through
B=1+|x|^beta+|y|^beta. The spare beta exponent absorbs the logarithmic
factor in the original sharp range envelope. The resulting interior
overshoot expectation is C alpha B. At a true exit, the classical
global bound C(1+R_j)^alpha is multiplied by the conditional exit
probability C R_j^(-beta)B. Hence the displayed
R_j^(alpha-beta)B error is legitimate. If the receiving state already
lies outside the box, B is at least a constant times R_j^beta, so this
same estimate covers its immediate exit.

No field derivative estimate is being used to control these errors.

## 2. Fold, clipping, and optional square

Conditional CPB folded comparison gives
E(K_theta-K_s)<=H_s+E(-H_theta)_++small forcing.
For either immutable bit, H_s<=|clip(W_s)-I|. The unfavorable terminal
term is the true future overshoot just estimated. This proves DAF7,
uniformly for a bounded available postbirth stopping time theta.

For each convex clipping function W^- and (W-1)^+, its Tanaka identity
gives its positive compensator bounded by the terminal overshoot plus
the absolute raw drift. The initial clipping value is subtracted;
dropping it has the favorable sign. The paired clipping identity is
|delta^2 f| bounded by |delta^2 W| plus the two convex remainders.
The positive lower bound on the actual even row converts their
compensators into the clipped absolute-curvature integral. This verifies
the conditional raw/clipped work estimate without assigning derivatives
to a clipping corner.

Since G=|F-I| is affine in F for a fixed binary I, its conditional
expectation is bounded by its initial value plus the drift variation.
For the squared distance from I, the bounded-square identity gives
E sum |Delta F|^2 <= E G_theta +2 E TV(B^F), after dropping the
nonnegative initial square. The actual jump causing exit remains in
this square sum. No first absolute moment of all small jumps is used.

The clock localizations can be removed by the conditional overshoot
bound and Fatou for the nonnegative accumulated quantities. The source
proof does not assert a uniform classical derivative bound.

## 3. Arbitrary prescribed ages and the optional refinement

If e is deterministic Borel with e(s)>=s, e(S) is a stopping time:
on {S<=t}, the value S and therefore the event {e(S)<=t} are known at t.
No monotonicity of e is needed. Conditional estimates for bounded future
stopping times therefore apply to this entire class of readouts.

The source Campbell integral of B is bounded by the bounded original
source intensity, the original incoming beta moment, and the receiver
beta moment. Combining this with the paid initial receiving loss gives
DAF2 and DAF12 uniformly over e. The inequality
|F_e-F_S|<=|F_e-I|+|F_S-I| then gives DAF3.

For the optional maximum claim, use the first time G>r/2, capped at T.
On {sup G>=r}, right continuity gives a stopping value at least r/2,
possibly already at S. This proves the stated C/r estimate after a
fixed change of constant. It is not necessary that the original
threshold r be attained. This is the correction incorporated in v2.

## 4. Changing law retains the same source marks

The product-start ground-state density is bounded on the whole fixed
path horizon. Thus nonnegative source-future functionals transfer
linearly as functions of the same marked path. Raw curvature and old
drift variation are first transferred as path functionals; old and new
compensators are not identified.

The transferred optional square sum can then be compensated under the
new actual law, which pays its full actual jump bracket. The remaining
ground-state field drift is the full Gamma_q(g,f)/g term. Every source
earlier than a time r contributes at most once, so the source-future
drift sum is bounded by N_r times that term. NMS supplies the stated
alpha Phi_sigma(alpha) payment, including all large receiving marks.

The continuation count after the old exit is handled separately.
Cauchy--Schwarz, the bounded path density, and the old count second
moment give E^g[N_T 1_exit]<=C P_old(exit)^(1/2). This is sufficient
at fixed alpha when the classical/exit errors are removed. A linear
exit-probability rate is not claimed.

Under the transformed constant-rate product channel, the postreset
law is B_s and the future is its actual Q^g_(s,e(s)) continuation.
The displayed Campbell identity for DAF15 therefore has the correct
receiver, tag, full future, and source intensity. Every later source
remains in that future.

## 5. Scope and order of limits

The estimates are uniform over the deterministic readout map, including
maps depending on alpha or the classical index. They retain the fixed
physical horizon and its strict future buffer. Alpha and that horizon
are fixed before the classical/exit errors are removed; alpha is sent
to zero only afterward.

The conclusion concerns the ACTUAL phase field at an actual source
descendant. It does not replace that field by its eta-averaged spatial
value at an independently selected velocity. It also does not replace
the future by a free flight or move a copied posterior to another prior.

The strongest new conclusion is the uniform prescribed-age and optional
phase-field source-future estimate. The source has correctly retained
the separate spatial receiver and heterogeneous-current obligations.
No target resolution or actual/reference overlap follows from this audit.

Exact supporting interfaces used:
CPB9c264371414cff9e6206dfe9c9abb6c36147c00d;
CWF41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
DCF8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002;
CBRF6f50d7b5b3974bedba713b407994f87787f7adf0;
GSR3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
NMSdd50b8948b8b2512961c1e24f83f2c74c042882b.

Written through the functioning GitHub connector after the local executor
outage. No local numerical execution is claimed.
