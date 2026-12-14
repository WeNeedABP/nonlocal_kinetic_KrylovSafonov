# Adversarial review of the adaptive partition proof

**Verdict — NO_GAP_FOUND**

13 December 2026. Fresh-context review by the geometry reviewer. I read the target transcription in the audit packet, the full endpoint source and the cited inputs directly. I did not use drafts of the partition argument, other referee reports or a verdict supplied by the author. This is an analytical check, with no numerical simulation or formal proof verification.

## Scope and provenance

I checked the dimension-only sufficient interval \(0<\Delta=2-2s\le D^{-10^7D^2}\) for \(D=2d+1\), including its closed outer endpoint, for every fixed \(0<\lambda\le\Lambda<\infty\). The conclusion uses the local classical convention specified in [O]. It gives no common Hölder exponent or constant over unbounded ratios. It makes no claim about order exactly two or necessity of the displayed interval. The separate Gramian criterion is outside this review.

I recomputed these Git blob identifiers from the local sources. Paths in this table are relative to research/. Line numbers below refer to these blobs.

| Label | Source | Git blob |
|---|---|---|
| Packet | 2026-12-13-endpoint/audit_packet.md | 78b30581b8de24866ca37be19639381cecc2304d |
| F | 2026-12-13-endpoint/proof/endpoint.tex | 31022e78537ffee9169252b6a9b801e0b66b6ebb |
| O | 2026-12-13-characterization/proof/overlap.tex | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| E | 2026-12-13-explicit/proof/directional.tex | 7cd2df06801c74e9c5bf5323f1379fde931e310d |
| T | 2026-12-13-thresholds/proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c |

The recomputed SHA-256 of F is 4645cdb93eb6b0b9983cd99028a0a73d64f9ec42b5cadfb3c68a1f2b31104f30. I used the target as transcribed in the packet. I did not verify the separate launch file against that transcription. I treated [O] Theorem 1 as an existing input, checked the applicable direction against its argument, and checked the proof downstream of (10) in [E]. The entropy estimates before (10) play no role here.

## Issues and particularly fragile points

I found no unresolved mathematical issue. One citation detail is worth correcting when the text is next edited. F 674–676 points to [T] Theorem 1 for the terminology. The explicit critical-ratio convention is in [T] 616–631, under “A critical ratio,” and equally directly in [O] 692–701. [T] Theorem 1 gives the surrounding openness and threshold conclusions.

The most consequential risks were changing the conditional law when revealing shifts, treating the flux as absolutely continuous, using a child's distance to its own faces for an ancestor-truncated cell, and losing the lower ellipticity bound after whitening. The proof addresses each of these. In particular, the argument needs two different uses of the product probability space. For matrix and descendant estimates, freeze *all* shifts and only sample the point. For face estimates, fix the point and expose shifts successively. I would preserve F 324–329, 348–355 and 375–386 together if shortening the proof.

## Checks of the new argument

### 1. The positive segment measure and endpoint errors

In F 144–182 the compensated Taylor formula has weight \(1-a\) on the segment, with integral \(1/2\). Its trace is bounded by \(\Lambda |\mathbb S^{d-1}|/(2\Delta)\). The radial integral on a retained ball of radius \(a\) is \(a^\Delta/\Delta\), and the angular second moment is \(|\mathbb S^{d-1}|I/d\). This gives precisely the stated lower matrix bound when the velocity translates stay in the cell. The kernel is evaluated at the sender throughout. No symmetry across the segment is needed. The weak identity has the correct plus sign for the forward particle law with \(\dot X=V\). The two endpoint terms cost \(2/3\) and the two large-jump measures cost at most \(2\Lambda|\mathbb S^{d-1}|/\sigma\). Deterministic clock integration ignores the jump times where the pre-state could differ from the state. Compactly supported tests avoid any moment assumption on the initial probability.

### 2. Predictability, singular descendants and variation

F 199–249. For a fixed realization of all shifts the partitions are ordinary deterministic countable Borel partitions. On a positive parent the conditional mean of \(A_{j+1}\) sums only the positive-mass children of \(\widehat S\), divided by the parent mass. Omission of zero-mass children gives the required Loewner supermartingale inequality. At the root, \(\widehat S(\mathbb R^D)\preceq(\operatorname{tr}S(\mathbb R^D)+1)I\). A point sampled by \(\mu\) lies on a positive-mass path almost surely. Setting \(A_j=\delta I\) on other cells also permits the separate fixed-point face calculation.

The update uses only the observed parent for the next tiling. In the \(U_j\) frame the old matrix is \(I\), the target is \(M\), and the update is \(M^\theta\). This proves the step and residual distance identities even for noncommuting successive targets. The weighted harmonic mean gives the deterministic lower bound \(\delta I\). The telescope pays the initial discrepancy by the increment from \(A_{-1}\) to \(A_0\) and the final term by \(D_N\ge\min(1,D_N)\). There is no missing endpoint increment.

F 251–272. The auxiliary eigenvalue \(1\) matters. Transferring weight \(t\) to or from it realizes both signs of an extremal log eigenvalue without a union bound repeated at every step. Weighted AM–GM costs at most \((2+2d)t^2\) in the logarithm by the chi-square bound on relative entropy. Thus for each normalized increment \(M\), conditional expectation of \((\det M)^{1/(2d)}e^{t d_*(I,M)}\) is bounded by \(e^{(2d+2)t^2}\), since the conditional trace is at most \(d\). Iterating telescopes only determinants, avoiding commutation assumptions. The final determinant factor is at least \((\delta/K)^{1/2}\). Uniformity follows from the deterministic upper bound on \(K\). In the exponent, \(tu=b^{-41D}\), \(t^2=b^{-42D}\), and \(2\Delta\log b\le 2b^{-100D}\log b\). Even doubling the quadratic term to absorb \(N+1\) leaves a strict margin.

F 274–305. Each increment contributes to at most \(m\) of the \(m\)-step distances. In a fixed residue class the product of all earlier exponential factors is measurable at the next initial level \(j\). The conditional inequality for \(e^{-Y_j}\) therefore iterates. A union bound gives \(a\sum Z_j\le mV+muN\), with probability cost at most \(me^{-uN}\). This controls *conditional* descendant discrepancies, which would not follow simply by replacing \(\sum Y_j\) by its expectation. The resulting count is bounded by \((1+2m/a)b^{-12D}N<\epsilon N\).

For the full descendant sum the negative trace on a positive-mass child is at most \(dp_{Q'}(\eta+\min(1,d_*(A_j,A_{j+m})))\). A zero-mass child has no negative trace. The negative traces sum to at most \(2d\eta\). All signed traces together are at most \(d(e^\eta-1)\le 2d\eta\). Adding twice the negative contribution gives \(6d\eta\) for the trace norm sum. This controls even arbitrarily singular positive flux left on null cells. Discarding those cells in the subsequent weak equation would be unjustified.

### 3. Adaptive geometry and the artificial floor

F 307–345. The tiling in a parent is determined from its ancestry, its measures and the new shift. Countably many tile indices and integration of jointly Borel indicators against fixed finite measures suffice for measurability. A cell is an intersection of the indicated affine tiles. For \(n=j-i\),
\[
 \|L_i^{-1}L_j\|^2
 =b^{-n}\|U_i^{-1/2}U_jU_i^{-1/2}\|\le (e/b)^n.
\]
No bound on the individual condition numbers enters. Using one common point in both tiles gives \(|L_i^{-1}(v_j-v_i)|\le(1+\alpha^n)\sqrt d/2\). The off-diagonal time-to-position block is multiplied by \(b^{-n}\). Converting Euclidean row bounds to the sup norm gives the stated \(4D\alpha^n\) directly for every pair of levels. Repeatedly multiplying a dimension-dependent one-step bound is unnecessary.

F 347–367. At fixed \(z\), conditional on all prior shifts, the normalized time and velocity remainders are fresh uniform coordinates. Conditional also on these, the remaining independent shift makes the position remainder uniform despite the new flight center. The law of the whole remainder vector is thus independent of the past. Sharing a shift across parents at a given level does not affect this one-path argument. The ball in the current chart is tested against *every* ancestor tile, using the preceding direct operator bound. A single near-face event can spoil many descendants. The count \(Z_i'\) charges them with the correct geometric tail and
\[
 \mathbb E e^{Z_i'}\le1+8D^2\kappa(e-1)/(1-e\alpha)\le1+20D^2\kappa.
\]
The required numerical comparison is \(80000<D^{13}\), already strict at \(D=3\). Markov's inequality for the product gives an exponential exception after integration over \(z\).

F 369–394. For each fixed partition the union of cells with less than half their mass in \(E\) has mass at most \(2\mu(E^c)\) at a given level. Averaging over shifts and summing over levels costs at most \(4D(N+1)^2b^{-\epsilon N}\). This avoids assuming that future margins are independent of a conditional point in the current cell. For every \(z'\in E\cap P_j\), every shift in velocity by length \(a_N\) or less changes each ancestral normalized velocity by at most \(b^{-N}\). Inductively the velocity bins and hence their centers remain fixed, so the normalized position does not move. This works for the actual truncated cell. The segment lower bound now gives at least
\[
 \frac{\lambda|\mathbb S^{d-1}|}{4d\Delta}
 b^{-(3/2+2\Delta)\Delta N}I
\]
for \(A_j\). On a tracking level the artificial contribution after whitening is bounded by \(C_{d,s,\lambda} e^\eta b^{-(5/2-2\Delta)\Delta N}\). It becomes smaller than \(\eta\) at a tuple-dependent \(N\), uniformly over rules and initial probabilities. The strict positivity of \(\Delta\) is used here. No contrast enters the upper bound on admissible \(\Delta\).

### 4. Testing the equation in a cell

F 396–432. For fixed shifts the cost of losing any remainder condition at \(j\ge\epsilon N\) is at most \(B(\mathbb R^D)b^{-\epsilon N}/[\eta(1-b^{-1})]\). In the affine chart, multiplying by \(h_j\) gives unit transport and the Hessian contraction with \(U_j^{-1/2} S U_j^{-1/2}\). The test pulls back by one affine map and extends by zero from its compact support inside the cell. In particular it is a valid global smooth test. The error in freezing the Hessian is bounded by the diameter times \(dD\) times its third-derivative bound, for both the matrix measure and the comparison identity measure. The trace-norm estimate pays for the rest, including null descendants. With \(\alpha^m=(e/b)^{20D}\) and \(\eta=b^{-8D}\), the error is below \(b^{-4D}\).

F 434–514. The volume of a full tile is \(h_j^D\det U_j\). One step changes the determinant by at most \(e^d\). The doubled child is within \(8D\alpha<\kappa/8\) of the sampled point and hence within the region where \(\chi=1\). In the reverse chart the time-to-position coefficient is at most \(b\sqrt{eb}\sqrt d\), giving the claimed derivative bounds. Three derivatives of the one-dimensional mollified cutoff cost at most \(32^3\) by differentiating three uniform densities in the sense of measures. The chain rule factors and the product rule fit the stated powers of \(D,b\).

The forward integrated Brownian semigroup gives \(\mathcal L\Psi=-F\) by differentiation of its time integral. For the differentiated potential near the cutoff, \(l\le1\) by the time supports. The covariance determinant is \(l^4/3\) per coordinate. The whitened starting velocity derivative has operator norm \(\sqrt{2/l}\), so the Gaussian gradient bound is valid also in high dimension. At \(l\le\kappa/32\) separation by \(\kappa/8\) forces a spatial or velocity difference after subtracting the flight of at least \(\kappa/16\). The Gaussian bound gives \(5(3072D/\kappa^2)^D\) as a sufficient uniform majorant there. The bound for \(l>\kappa/32\) is smaller. Integrating against \(F\) uses its full space-time volume. This recovers the \(b^{-D}\) factor outside the main term. The two resulting costs \(D^{270}b^{5-4D}\) and \(D^{300D}b^{-D}\) fit the claimed \(b^{-D+1/64}\), since \(D\ge3\) and \(b^{1/64}=D^{1562.5D}\).

### 5. Exceptions, scales and conditional observations

F 516–565. For \(N\) sufficiently large the unused \(m\) terminal levels and rounding cost at most another \(\epsilon N\). The total dropped fraction is at most \(4\epsilon\). The exponent loss is at most \(1/64+4D\epsilon<1/20\). At the physical scale \(r_N\), the three displacement bounds use the deterministic floor at all levels, including poorly tracked ones. In particular \(2\epsilon-2\Delta>\epsilon\), and the time-to-position term only involves normalized \(v-v_i\). The common margin ensures simultaneous membership in the correct bins. The event that the deterministic ball has excessive mass depends only on \(z\), so its probability is bounded by the joint exception probability. No choice of a single good partition for all radii or all points is required. The identity
\[
 (1+4\epsilon)(\sigma+Q_0-1/4)/\sigma
 = D+4D\epsilon+(1+4\epsilon)(d\Delta-1/4)/\sigma
\]
gives strictly less than \(D-1/20\). Monotonicity between successive radii and the fixed scale ratio turn the exceptions into \(Cr^c\) for some \(c>0\).

F 567–618. Conditional after launch, the large-jump count and the small-jump quadratic variation give \(CuA^{-\sigma}\), with evenness canceling drift at the moving cutoff. On the event used for a point of \(P_r\), the position error is at most \((1+2c_1)r^p\) and the clock stays within \([0,3]\). The normalization of \(\mu\) costs a factor of six in the slice estimate. Applying the typical bound at \(4r\) controls the good part, while the bad part is \(O(r^c)\) by the unit mass bound. Choosing \(q-1<c/Q_0\) suffices. Factoring out one copy of a box convolution and using the enlarged \(P_{2r}\) gives the claimed \(q\)-power estimate. The bound for large radii follows from the unit mass, allowing all Gaussian shells. I found no implicit assumption on densities of individual time slices.

## Source checks and conclusion

F 620–664 uses [E] 529–724, with \(\beta=(q-1)/(q\sigma)\) from [E] 455. The new \(q\)-power loss \((q-1)/4\) is smaller than \((q-1)/q\). The derivative bound follows from the commutator and paired small jumps at cost \(Cr^{-\sigma}m_{2r}\), plus the translated large-jump term in norm. No derivative of a multiplier occurs. The Fourier slice estimate gains \(r^{1-1/q}\) after interpolation. The remaining shell gain is at least \(r^{3(q-1)/(4q)}\) with the new estimate, and removing the velocity blur costs a decaying \(r^{2-pd(1-1/q)}\). Low-frequency equicontinuity with a velocity cutoff and the launch tail estimate give the tight-start \(L^1\) compactness. The restriction (A) of [E] is used to prove its earlier phase bound only.

In [E] 648–714 the marked first jump has bounded total rate \(ch^\sigma\) on the eligible states, and the survival factor is predictable. Its conditional post-velocity distribution is uniform. Conditioning on launch and then on a velocity piece leaves fresh drivers. After scaling, the restricted observation is dominated by an unrestricted observation with a fixed smooth velocity cutoff. The cost \((hr)^{-d(q-1)}\) is canceled by \(\sum p_j^q\le C(hr)^{d(q-1)}\), with bounded overlap at each scaled time. Integrating over launch times removes the observation-time scaling by translation. The approximation of a positive-measure Borel test uses finite \(q/(q-1)\), with no quantitative lower bound on \(q-1\). This proves positivity of every strong limit, enough to exclude vanishing common mass by simultaneous subsequence extraction.

[O] 66–161 defines precisely the same observed pair and retains the random clock. Its binary rules are a subclass of the rules in F. The applicable implication follows from [O] 460–497 and 499–679. The common time-position mass controls terminal overlap through the velocity energy argument, and positive terminal overlap controls a small Euclidean exponent via the equal-velocity rescaling. In particular [O] 297–336 handles the original local measurable equation by selecting an annular rule for a localized function. The original kernel need not admit an annular representation. This is consistent with the hypothesis and local classical convention in F 87–132.

The strict separation between the dimension-only order condition and the tuple-dependent start of the scale estimates is maintained through the final compactness argument. The conclusion \(R_c(d,s)=+\infty\) on the stated interval follows under the cited convention.
