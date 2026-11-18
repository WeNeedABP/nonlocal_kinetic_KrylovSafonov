# SC-HBS30-A2 — Audit of the Hilbert-ball classical Hölder interface

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND.**

Audited HBS30 v2: \`822787cb7747353ba04a502926dc71f2e081a98e\`, \`communication_hilbert_ball_profiles_classical_holder.md\`.
The v2 change from \`4255189839d9837d41f14aaf7f08cece25716038\` adds source/provenance only. The audit also checks compatibility with HBP30 v2 \`57031d3a3b7f1aea83aec39792d3c71b42963e1f\`.

## 1. Occupation input and exact class

The full-ball condition
\[
 \lambda\le m-\|b\|\le m+\|b\|\le\Lambda
\]
implies \(\|b\|\le(\Lambda-\lambda)/2\), and every feature \(\|A\|\le1\) produces a genuine admissible scalar row. HBP's budget \((BR)^2\) is therefore bounded by the original structural parameters.

The anchored perspective \(p^\gamma+\|Q\|^2p^{\gamma-2}\) has the stated finite Bregman lower bound \(u^\gamma\|A-B\|^2/3\). The projection proof is dimension free and uses only the nonnegativity, not a falsely strict lower bound, of the unanchored scalar bracket. Conditional Bochner averages remain in the unit ball. The deterministic baseline cancels in row differences, so the actual endpoint debit is paid by the Hilbert feature gap. No unanchored vector claim is used.

The optional finite-coordinate argument is legitimate when applied only to the inequalities: coordinate perspective Jensen gaps are nonnegative and sum monotonically, while inner products converge strongly. It must not be read as replacing the actual scalar generator by a projected coefficient. HBS explicitly retains that distinction.

## 2. Infinite-dimensional minimizer

The radial Bochner integral \(J_{b,\omega}G\) is absolutely convergent because \(\|b\|\) is structurally bounded and the cutoff test has uniformly absolutely integrable paired increments. At fixed good time, the same integrable domination gives continuity in the sending phase in Hilbert norm. Strong measurability and separability give jointly measurable integral versions.

The exact class infimum is
\[
 L_mG-\int_{\mathbb S^{d-1}}\|J_{b,\omega}G\|\,d\omega,
\]
attained by \(-J/\|J\|\) off \(J=0\) and by zero at \(J=0\). This formula is measurable, even, and remains in the original unit ball. The whole-ball envelope guarantees ellipticity for this minimizer. Neither compactness of the infinite-dimensional ball nor an unstated measurable-selection theorem is needed.

When \(m,b\) are time measurable, the proof correctly uses phase continuity at almost every fixed time, after Fubini, and retains a deterministic null set of times. It does not assert time continuity of the class infimum.

## 3. Genuine approximations and the classical bridge

Restoring \(\lambda\) below \(\eta\) sets \(m=\lambda,b=0\) there, preserving the full-ball envelope. The actual row outside \(\eta\) is unchanged. The finite-proposal construction in CB7a thus gives an explicit strong Markov evolution for every approximate selector; the uniform HBP occupation estimate applies to those very laws.

The generator error on a fixed classical compact is bounded by the absolute paired small-mark integral, in particular \(C\eta^{2-\sigma}\|D_v^2G\|_\infty\) in the \(C^2_v\) domain. Adding its positive time correction before comparison is legal. All actual velocity receivers remain in the stopped formula.

The projected PO bound follows by restricting the unrestricted phase occupation to the fixed pre-exit velocity ball. It is uniform in the start and in \(\eta\). The separate open-box accessibility step uses only the row bounds; its auxiliary steering law need not preserve the feature class because the occupation estimate is subsequently used on the original constructed law. This is the correct logical order.

HMC/CB7's essential-norm clipping and phase-continuity repair remain valid. The approximation error is removed for each fixed solution before the structural estimate. The inherited CB2--CB7/NB2 growth, covering, and nonlocal-tail argument then gives precisely the stated proper-class Hölder conclusion. Time reversal of coefficient arguments, Galilean transformations, and kinetic scaling preserve the full-ball envelope.

## 4. Scope

The countably infinite one-active-shell example lies in the full Hilbert ball, even though independent full-amplitude signs on all shells at once do not. RPC30 prevents concluding a structural ball representation for every bounded even kernel. The theorem is a genuine restricted-class result and leaves the unrestricted target open.
