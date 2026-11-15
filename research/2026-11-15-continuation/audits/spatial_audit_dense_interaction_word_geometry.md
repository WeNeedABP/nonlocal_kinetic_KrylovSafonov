# Independent audit: fixed-word dense interaction geometry

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Status: **CHECKED / NO_GAP_FOUND at the two separate stated scopes.**

Exact source: `../notes/alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
DWG v1, blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
The reviewer did not participate in this derivation. DBI's exact
first-interaction orientation was previously reviewed independently.

## Checks

1. A backward interaction at physical time t-tau adds e*n_j to the
   spatial frequency and e*(zeta_j-(t-tau)n_j) to the velocity
   frequency. Induction gives exactly
   `eta_j(b)=b(n+S_j)+Z_j-t S_j`. At b=t this becomes t*n+Z_K.
   The mark prefactor is evaluated BEFORE this frequency shift,
   as required for the actual-law adjoint. DWG3 has the correct
   `(-1)^K`, cosine factors `2^(-K)`, and Taylor-coefficient convention.

2. For fixed ages and l=h/(K+1), either one of the first K fixed
   gaps contains a fixed length-l interval, or tau_K<K*l and the
   final gap contains `[tau_K,tau_K+l]` for every admissible t.
   The selected interval is independent of both t and n. The
   finite-dimensional affine norm inequality used after rescaling
   is valid for every positive sigma, including sigma<1; it does
   not rely on convexity of the sigma power.

3. If |S_j|>=N/2, integration along its line gives the factor
   `C*l^(-1/sigma)/N`, while retaining the exponential localization
   at n+S_j. If |S_j|<N/2, that shifted frequency is at least N/2;
   half its exponential absorbs N and produces the stated
   `C*h*l^(-(1+sigma)/sigma)/N` bound. The translated integer-lattice
   sum is independent of the prefix shift. Substituting l gives
   exactly DWG7's polynomial power `(d+1)(1+sigma)/sigma` in K+1.
   The K=0 case is included by the single free interval.

4. For DWG8, the recursion can be applied with arbitrary shifted
   output velocity frequency. Summing both cosine signs cancels
   the one-half prefactor; disjoint bands give `sum A_j<=|eta|^sigma`.
   The first-jump integral is the derivative of its stable damping
   exponential and is at most 1/c. Induction therefore gives
   `c^(-K)` with no hidden mode-count factor. For finite families
   this is an ordinary convergent finite-rate perturbation expansion;
   no auxiliary frequency-chain selection is needed.

## Scope

DWG7 controls unweighted damping for one fixed word and its ages.
DWG8 controls the entire pointwise prefactor-weighted sum. Their
weights depend on the same output n,t, so these estimates cannot be
multiplied to obtain an occupation theorem. The source explicitly
retains that gap. In fact LGC's descending carriers exhibit a real
logarithmic weighted second-order loss. The fixed-word geometry and
row-mass bound remain valid and useful, but are not an all-order
spatial regularity result or a solution of the target.
