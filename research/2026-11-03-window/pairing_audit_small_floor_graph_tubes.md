# Independent audit: small-floor Burgers graph tubes

Date: 2026-11-03. Reviewer: /root/intrinsic_pairing.

CANDIDATE_VERSIONS:
communication_small_floor_burgers_graph_tubes.md,
0bd2280dd819daf034483a513641f8f91fe6c024,
together with the required Holder-exponent scope companion
communication_small_floor_graph_holder_scope.md,
8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4.

REVIEW_MODE_AND_PROVENANCE:
Read the full extension and checked every new characteristic/completion
step against BGS and PTC. BGS is the reviewer's derivation; this is an
independent audit of the other agent's finite-tail extension.
The companion restricts the displayed Holder exponent formula to
\(1/(1+\sigma)<\gamma\le1\); global exponents above one imply constant
graphs and use the Lipschitz theorem instead.

VERDICT: NO_GAP_FOUND in the combined statement.

The exact original-path Burgers transformation gives
\(dZ=A\,dV\), with \(\|A\|,\|A^{-1}\|\le e^{1/2}\).
Thus its row has the stated transformed upper bound and retains a
uniform lower stable floor for \(|z|\le e^{-1/2}R_*\).
The original physical position and velocity have not changed.

Adding an independent compound Poisson tail to THIS \(Z\), after
straightening, gives the full stable lower bound. Its density
\(\lambda_*|z|^{-d-\sigma}1_{\{|z|>R_0\}}\) has exactly the rate
\(q=\lambda_*|\mathbb S^{d-1}|R_0^{-\sigma}/\sigma\).
Evenness pays the canonical truncation drift; a first absolute
moment of this finite tail is not required.

In the enlarged filtration the original transformed row remains
predictable with its same characteristics, because the added
process is independent of the entire original path. Hence the
auxiliary sum has row \(K^Z+j_{\rm tail}\) and scalar projection PTC
applies. The no-added-tail event is independent of \(Z_T\), so
\[
 e^{-q\delta}P(|e\cdot Z_T|\le a)
 =P(|e\cdot Z^\dagger_T|\le a,\ N_{\rm tail}=0)
 \le C(a/\delta^{1/\sigma})^\beta.
\]
The chosen \(\delta\) makes \(e^{q\delta}\le e\).
This is a multiplicative completion argument; no additive tail
probability is left to obstruct the zero-radius graph conclusion.

The same equality holds after an actual initial history, with the
new tail sampled independently after that history. Terminal
randomness of \(A_T\) is paid only by its deterministic norm bound.
Mollification retains the Lipschitz constants and changes only the
terminal tube radius. The extra fixed \(q\) term changes the time
floor, not the Holder threshold or the critical little-Holder
calculation.

The conservative-law qualification is necessary and is retained.
Domination of an alive event by its original conservative event is
valid, but this does not construct a conservative extension of an
arbitrary killed equation or discard a death face.

MOST_FRAGILE_STEP_RECONSTRUCTED:
Completing the transformed \(Z\), rather than modifying physical
\(V\) and recomputing \(X\), preserves the EXACT terminal graph event
to which BGS is applied. Independence then supplies its precise
no-added-tail factor.

ISSUES:
No material gap found in the combined corrected scope. Constants
are allowed to depend on the fixed lower-floor radius through
\(q\); no uniform vanishing-floor theorem is asserted.
