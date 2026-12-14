## CANDIDATE_VERSION

I checked research/2026-12-13-characterization/proof/overlap.tex, all 705 lines, against the original target reproduced in research/2026-12-13-characterization/audit_packet.md. I computed Git blob bff14ffdcaf62b8cfa62d87f78c7cace50dd566c and SHA-256 eb48bfbf1ebc78a008befe467ed94eaffb3d4ab9dd1fb7626cf21820014ee6b9 from the local source. Both match the packet.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

I am the overlap_full AI subagent in the same Codex session as the requesting agent. I reasoned through the local source directly, without consulting other reviews or their conclusions. This is a separate reading within the same model environment. I did not obtain an independent external referee, use another service, or perform formal proof verification.

## SCOPE_CHECKED_AND_NOT_CHECKED

I checked the full mathematical argument for Theorem 1, including both comparisons for the modulus, the exponent and endpoint statements, the common-rule variation identities, both overlap tests, the quantitative implications and the assertions for bad tuples. I checked the source of the openness implication used in the final remark. I used the interior classical convention in lines 79–83. This review does not cover solutions for which one assumes only pointwise existence of principal values without the local controls in that convention. I did not check PDF typesetting, independently authenticate the launch message beyond the supplied transcription, or audit the unrelated endpoint sectors and counterexamples in earlier work.

## VERDICT

NO_GAP_FOUND

## ISSUES

I found no mathematical gap under the stated convention. Two details worth making explicit in an expanded exposition are as follows.

- Lines 193–212 and 291–293. After undoing the shear, boundedness of the ordinary time derivative is unnecessary. Apply the jump formula in the sheared coordinates, or stop on increasing phase balls first. In the second argument the integrand after combining the time and flight terms is uniformly bounded by the transport and phase derivative bounds. The stopped terminal values are bounded even on overshoots, and each càdlàg velocity path and its position integral are bounded on a finite horizon. Dominated convergence removes the stops. This also justifies the formula for the squares in lines 469–478.
- Lines 207–212. If using the weaker local controls stated in line 83, the transport commutator with a space-time mollifier of radius \(\delta\) is at most \(\delta\|\nabla_x u\|_\infty\) on the relevant neighborhood. The extra paired terms introduced by a smooth phase cutoff are \(O(|w|^2)\) because the first velocity derivatives are locally bounded. These facts supply the two local approximation details without any uniform bound across solutions.

## MOST_FRAGILE_STEP_RECONSTRUCTED

The key issue for the sharp upper bound is that an estimate on each trajectory's probability of leaving the localized domain could lose an order-one amount. The signed-measure argument in lines 348–411 avoids this loss.

Write \(p=1+\sigma\). Choose fixed \(r\) so that \(r^\sigma<1/4\), \(8r<1/2\) and \(8r^p+r^\sigma/2<1/2\). The rescaled strip then lies inside the original classical region, since each later core time is strictly below one. The second launch has time, position and velocity bounded in norm by \(Kb\), with \(K=\max(r^{-\sigma},3r^{-p}/2,r^{-1})\). The transformed transport derivative is \(-r^\sigma\mathcal T f\) and the transformed generator is \(r^\sigma L_k f\). Clipping exterior values changes the integral only on a null set of senders by Fubini. The replacement of receivers beyond \(H\) costs at most \(CBH^{-\sigma}\). The compact extension gives continuous extremal endpoints by splitting off a uniformly small inner paired tail. The distance inequality therefore holds throughout the closed sender region. Trimming just the excess and projecting onto the trimmed interval produces a single Borel even rule valid there for both starts. The sign-dependent endpoints are measurable and interpolation also works in the degenerate case by choosing either endpoint.

With \(H=1\) the extension satisfies \(|u|\le1\) and \(|(\mathcal T+L)u|\le C\) on the indicated sender box. From \(G=B_2^2\), on a step of length \(\Delta\le1/4\), velocity displacement at most one keeps both coordinates inside \(B_4\). Thus stopping and removing the stop costs \(O(\Delta)\), including the actual exit value. This proves the one-step bound, with the trivial bound for longer steps.

For the partition starting at \(a\), use the paper's signed measures and let \(Q_i=\int q\,d|\xi_i|\). Because \(q=1\) on \(G^c\) and vanishes at the two launch states,
\[
 Q_0+e_0=\int q\,d|\eta_a|\le Ca.
\]
One can take \(q=1-\chi(x)\chi(v)\) with \(\chi=1\) on \(B_1\) and supported in \(B_2\). This ensures bounded transport derivative even at large velocities. Markov contraction gives
\[
 \|\eta_{t_i}-\xi_i\|_{\rm var}\le E_i,\qquad
 Q_{i+1}+e_{i+1}\le Q_i+C\Delta_i(D(t_i)+E_i).
\]
Consequently \(E_n\le C'(a+\sum_{i<n}\Delta_i D(t_i))\) by the discrete product bound. Telescoping the signed pairings charges \(e_0\) once, each \(e_{i+1}\) once, \(C\Delta_i\|\xi_i\|_{\rm var}\) per step, and at the end at most \(D(1)+E_n\). The initial unmatched interval costs \(Ca\). The common rule implies that \(D\) is decreasing in the weak sense. Thus its left sums converge and \(D(1)\le(1-a)^{-1}\int_a^1 D(t)\,dt\). For \(Kb<1/8\) this proves \(\omega(b)\le C M(Kb)\). Applying it at \(b/K\) and subdividing the original segment removes the dilation for the whole range \(0<b<1/8\).

For the lower bound, the smooth backward potential with zero terminal value and \(|q|\le1\) has norm at most one, and its reflected source has norm at most one. Smooth compact tests recover occupation variation by regularity. A common small shift of both reflected times handles the top of the core without changing the pair distance. Thus \(M(b)\le2\omega(\sqrt3 b)\le4\omega(b)\). In particular there is no hidden loss of exponent at either comparison.

## SOURCE_AND_HYPOTHESIS_CHECKS

- The finite proposal construction allows arbitrary Borel sender dependence. Above radius \(r\) the rate is at most \(Cr^{-\sigma}\). At smaller radii evenness kills the predictable drift on each finite symmetric annulus, and the martingale has conditional second moment at most \(Ch r^{2-\sigma}\). The maximal bound and the time integral of velocity give the stated tails and moments, also after stopping. For the prescribed large-mark events in lines 432–447 one conditions on primitive large drivers. The independent small drivers retain their compensators, and the state-dependent acceptance of small marks remains predictable and even.
- Approximation uses the pre-state occupations of the original processes, so the first-disagreement bound does not require any continuity of transition probabilities. Random binary refinement only needs freshness in each marginal run. The probability of a repeated time slice is bounded by a constant times \(\rho^2(T+1)\Delta\). Evaluating the signed difference against a fixed nearly maximizing test before choosing a deterministic field gives the correct direction for all three extrema. The case \(\Lambda=\lambda\) needs no proposals.
- The sheared background translates by \((-tw,w)\). Its paired generator costs two spatial derivatives on the bounded horizon. Translation continuity, small-jump square integrability and the finite excess give the asserted evolution identity and the convergent iterated integral in every derivative order. Time reversal with reflection in position has the target sign. The resulting tests satisfy the target equation even at the top by one-sided time differentiation.
- Starting at separation \(b\) with equal zero velocities, the displacement estimate costs at most \(Ct^{1+\sigma}b^{-\sigma}\) per run, giving \(M(b)\ge c b^{\sigma/p}\). Together with \(M\le2\) and the two-sided comparison this gives the liminf formula, ceiling and exact endpoint test, with the inequality reversal for negative \(\log b\).
- Goodness supplies a common neighborhood uniformly for terminal times in \([3/2,2]\), as the rescalings there are bounded away from zero. The two prescribed large impulses from \(e_1\) cancel velocity and give displacement \(-e_1\). Independent entry yields phase overlap at least \(m^2/2\) and joint time-position overlap at least \(m^2/4\). For the converse comparison between tests, the square identity has energy coefficient one. The inverse lower density bound divided by the averaging volume is \((2H)^{d+\sigma}/(\lambda|B_H|)=C H^\sigma\). The discarded velocity tail costs \(C H^{-\sigma}\). Balancing gives \(A^2\le CP\), also on a fixed nonempty observation window with its length absorbed into the constant.
- In the blowup, \(r_j\le L_j^{-1}\) and \(D_j^{-1}L_j^{-\sigma}\le(1+o(1))L_j^{\gamma-\sigma}/S_j\to0\). This controls both the remote receivers and the stopped overshoots. The moment \(2\gamma_0<\sigma\) suffices for the excess estimate under every coupling, since the horizon is fixed and the distance is bounded by a constant times one plus the sum of the marginal phase norms. The factor \(1+o(1)\) from near maximization is harmless for each fixed \(\gamma\).
- The flag uses a predictable pre-state and independent marking. Compensation cancels the singular density exactly, with finite total rate bounded by \(\lambda|B_1|\). The joint probability of bounded pre-state and no prior flag is at least \(1/2\) on the chosen short interval by a union bound. Coupling this fixed submass of stopped laws and using the marginal optional identities gives the deterministic equal-time, equal-velocity pair. The matching constants use only horizon three. The larger horizon can therefore be chosen in advance. The pullback scaling needs only the upper bound \(D\le2H\) on the new separation and preserves the stable intensity. The resulting bound \(P_{b,T}\le C_{b,T}\gamma\) has constants independent of \(\gamma\) after taking the sequence limit. It gives the claimed positive exponent for \(P>0\), and at bad tuples it gives zero infimal overlap for every fixed separation and horizon. Taking \(a=0\) and using variation contraction backwards from the terminal bound proves \(M(b)=2\).
- I verified the local companion source research/2026-12-13-thresholds/proof/thresholds.tex has Git blob 50b7746bb5cd83f07008a261c2822928fb35a93c. Its Theorem 1, normalization and transfer statement use the same interior problem and supply relative openness at lower bound one. Inclusion of annular rules as \(R\) increases gives monotonicity directly, and relative closedness of the bad set then includes any finite infimum. No companion assertion enters the main two-point theorem.
