# Independent review of Theorem 1

**NO_GAP_FOUND** for the quantified theorem in the supplied manuscript. The counterexamples refute the estimate as a general consequence of the hypotheses in the packet. They apply on both sides of and at \(s=1/2\), with the same choices of base dimension and contrast on each compact interval under consideration. The theorem does not classify all fixed parameter tuples.

## Material and scope

I read only the two files below, in the shared working directory. I computed the SHA-256 of the raw bytes and the SHA-1 of each Git blob, including its length header. The manuscript agrees with both identifiers printed in the packet.

| File | SHA-256 | Git blob |
| --- | --- | --- |
| `research/2026-12-13-order-transition/audit_packet.md` | `a3dd7eb6e0d63a7559b5c796b74cd41c9c8955494ebc7355c58b7855bae57865` | `f602218213eaf3d193bd281f021a441b1c5f7cf0` |
| `research/2026-12-13-order-transition/proof/order_transition.tex` | `dc03fef117e32a70395d8347bf9f44a1e73300bf26606996f3baec5062ca537a` | `a3afcf095f5ed50cffab681a8c693940057d93e9` |

I used the problem as reproduced between the packet's markers. The packet attributes it to `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. I did not access that separate file or verify its full contents. I had no other proof sources, reviews, external searches or computational certificates. I checked the mathematical argument in TeX, including the transfer to one equation. I did not check priority, the historical remark about an earlier construction, or typesetting.

My assumptions are the problem's sender-wise increment symmetry, pointwise bounds away from the diagonal, a pointwise classical equation with the one-sided derivative at the top face, and the ordinary probabilistic facts used in the text. In particular, the clocks are independent given their phases, signs and noises are fresh at each ring, and a full pulse means the entire nominal pulse interval lies in the specified window. The estimates concern each fixed observation time before Tonelli is applied.

## Reconstruction and attempts to break the proof

### 1. Uniform parameters and the auxiliary paths (lines 117–234)

The minimum of \(H-P/2\) over the specified compact set is positive. The choices of \(g,\nu,M,\eta\) can therefore all be uniform. For \(m\ge1\) and \(q_m\le1\), the left side of the recurrence is \((q_m+H)/2-10\nu\). When \(q_m>1\) it is bounded by \(P\). For \(m=0\) it equals \(H/2-60\nu\). This verifies the first inequality and \(H\le2P-1\) gives the second. I included the extra lower bound on \(B\) from line 315 before choosing \(F,\lambda\). The clock constants can follow these choices and precede \(b\).

The first pulse has velocity conversion factor at most \(2b^\nu r_j\), since \(T-s\ge(\epsilon-\zeta)\tau_j\). The rounding distance is at most one half. The symmetric sign and even smooth noise give a centered, symmetric conditional mark at every state, including ties. A level contributes at most \(C(b)b^j r_j^{-d}\) to the density. For fixed nonzero increment, the supported levels form a subset of an initial segment whose geometric sum is bounded by \(C(b)|w|^{-d-\sigma}\), using \(P\sigma=1\). The total rate is bounded by \(C(b)b^n\). Squared increments sum in expectation by the convergence of \(\sum_j b^{(1-2P)j}\), uniformly in the design and stage. This gives the stated maximal bound together with the compensated background. All of these estimates are uniform in the order after fixing \(b\).

### 2. Deletions and simultaneous controls (lines 236–471)

Averaging over phases gives the short-pulse length tail \(4C_0\log(b)b^{-h}\) for a given source. The maximum suffices because all its affected sets start at the same level. The short-background length convention overcounts near the left boundary, which only increases the charge. The bin rate times its eligible window gives \(C\lambda b^{M+2-h}\), so the exponent \(3d\) is affordable up to length \(B\). For long marks conditional on phases, disjoint lengths separate Poisson increments. The loss in the pulse exponent is at most \(L\). The choice of \(B\) absorbs both this and the background loss. The exponent \((1-\eta/4)(1+\eta)\) exceeds \(1+2\eta/3\). The younger pairs and the short losses have the stronger tails from the manuscript because \(\nu\eta d>40\). No independence across the four loss categories is needed. After deleting the last affected level, a long mark affecting a surviving pair has age at most \(2\tau_{j+1}\). This is strictly later than its completed pulses.

For the sign sums I conditioned on phases and counts/times only. For a pulse, summing the run tail through the cutoff gives \(\mathbb E\min(U,b^q)=O((\log b)^2)\) uniformly over the finite set of exponents. Truncation of the four-factor product is bounded by the product of the truncations. Adjacent summands overlap but either parity uses disjoint pulses. The mean per parity is at most \(C b^{1-q}(\log b)^8\), negligible compared with \(b^{1-\min(q,1)+\nu}\). The exponential bound therefore survives the union over blocks. The residue classes of window levels use disjoint sets of drivers.

The actual finer marks are dependent. For fixed offsets \(l-j,i-l\), distinct window levels give distinct source levels. After conditioning on the design, all times and the background, the next selected signed coordinate is still conditionally symmetric. At each ring only one stopped exponential uses a nonzero parameter. For a crossing with total squared norm at most \(v\), the exponent contributed is at least \(b^{2\nu p}/(2d)\). This proves the simultaneous implication for preselected thresholds without conditioning on the square bounds. The raw count uses only clocks. For a mixed collection of failures at \(k\) levels, at least \(\lceil k/2\rceil\) are of one kind, which only changes the constant in the negative exponent of the subset bound. The ceiling in the allocation of the loss budget causes no extra loss because the good event has strictly fewer failures than the ceiling. The union over all \(p\) converges since \(b^{2\nu}/2\) can be arbitrarily large.

For the small background, \(x_p/r_i=b^{Pp-q_M-(2+p)\nu}\), at least \(b^{2\nu p}\). The other ratio is bounded below by a constant times \(\lambda^{-1} b^{-2q_M-4\nu-M+p(2P-1-2\nu)}\). The fixed exponent in \(\lambda\) dominates the fixed losses, and the slope exceeds \(2\nu\). The bins are independent across window levels for each fixed \(p\). Their thresholds sum to less than the desired bound. Thus I find no requirement for independence of the realized corrections or for a uniform-in-time good event.

### 3. Finer-scale induction and exceptional periods (lines 473–576)

I checked the induction with a single fixed good window \(W_j\). Two prefixes in one block give the base bound. At step \(m+1\), the raw cost at offsets \(p\ge2\) is bounded by \(C b^{-(2P-1)+7\nu/2}\). The required step at \(i=l+1\) uses the induction hypothesis at \(i\) in the **same** window, since \(i\le j+M-m\). Hence no good event attached to a different window is assumed.

For one axis, a period meeting the block or its predecessor can fail containment at either endpoint of \(W_j\) only a bounded number of times. Otherwise both lie in the block enlarged by two \(i\)-periods on each side and intersected with the window. In this enlargement every level from \(\max(1,j-B)\) through \(l\) contributes a bounded number of periods per axis, hence \(O(\log b)\) rings in total. A pulse from below \(j-B\) is long at \(j\). A background mark above the cutoff lies in a bin no higher than \(j+M\), so it affects \(j\) and must also be long. The overlap bound controls both together. Each offending mark spoils at most a constant number of current/predecessor pairs per axis. Thus the exceptional contribution **inside the block** is at most \(C b^{2\nu}(\log b)^2 r_i^2\). No control is needed on rings of a boundary period outside the window.

For two nonexceptional consecutive periods the external increments in the tested coordinate are bounded on every subinterval by \(C b^{-q_m}r_i\). The finer pulses obey the induction hypothesis, the small background obeys its prefix bound, and only noises from the other axes of level \(i\) project onto this axis. There are \(O(\log b)\) such noises over two periods including the own-axis noise. Free flight cancels the continuous drift in \(X_h+(T-s)V_h\). Integration by parts bounds the weighted external increments by \(C\tau_i b^{-q_m}r_i\), including for the compensated martingale. The second pulse costs only \(C\zeta\log b\) in normalized forecast distance because it is near \(T\).

The crucial identity at the common boundary of consecutive periods is
\[
  Y_{k+1}-Y_k=\frac{\tau_i V_h}{\ell_i}-D'=\frac{V_h}{r_i}-D'.
\]
A plus resets its own variable exactly modulo an integer before the noise. Each minus doubles the preceding distance at worst. The previous first pulse can move velocity by a large amount, but the previous second pulse has its own plus. The forecast survives that second pulse within the preceding \(O(\zeta\log b)\) cost. Thus at the new start the distance is at most \(C(\log b)b^{-q_m}(U_1+U_2)\). The first pulse of the new period adds the factor \(U_3\), then converting to velocity and summing costs another \(C b^\nu\log b\). The second pulse adds \(U_4\). Using \(U_1+U_2\le2U_1U_2\) and the unconditional jump bound, the squared sum in lattice units is at most
\[
 C b^{2\nu}(\log b)^5\min(1,b^{-q_m}Z_k)+C b^{-2F}\log b.
\]
The sign bound applies to a superset of the good periods and all summands are nonnegative. Summation gives the sharper threshold, even when \(q_m\ge1\) and the exceptional part sets the floor. The resulting first-offset fluctuation is at most \(2b^{-P+1/2-\min(q_m,1)/2+6\nu}\). The two bounds close with room in the recurrence. I found no circular use of the sharper threshold.

### 4. Label recovery (lines 578–694)

A surviving pair sees short coarser pulses only on other axes. Their noise costs \(C(\log b)b^{-F+PB}r_j\). The previous induction bounds all finer increments in the realized path. All long marks affecting this pair occur after its last resets, so their actual linear contributions are exactly \(w_h\) and \((T-s)w_h\). Dependence of later finer increments on those marks does not change the realized prefix bound. The last negative runs multiply disturbances by at most \(b^\nu\), giving the stated margin below \(\theta/4\).

For the rounded list the accumulation of errors is at most \(5\theta H_j/1000\) in the spatial test and less in velocity. The geometric sum over levels is at most \(2N\). Endpoint and rounding losses together fit the \(\eta n\) budget. The mesh exponent per mark follows from the radius-to-error ratios, with \(e-i\le m\). The product \((1+1/d)(1+\eta)(1+(a+5)/(BP))\) is below \(1+3\eta/2\) under the parameter choices. Index multisets, compositions, and type choices cost only \(2^{O(n)}\). The total loss before testing is at most \((10\eta n+1)d\). Conditional on the true path and phases, the other label still has independent uniform pairs under the torus shear \((A,D')\mapsto(A+kD',D')\). The gap \(2a(1-12\eta)-(1+2\eta)P>2\eta P\) pays for all subsets and the remaining probability exponent. The error bound beats \(b^{-n}\), so Tonelli and selection of a single design work after multiplication by the maximal rate.

### 5. One equation, separation and rescaling (lines 696–900)

The early exit probability is \(O(C(b)t_0^2/\delta_n^2)=o(1)\). Until that exit the nearer-start rule is correct, so this cost enters only once. Afterwards the integrated decoder error pays for the difference of the two rows in the stopped occupation measures. The removed near-zero rate is \(O(C(b)r_n^{d-\sigma})\), tending to zero in the base dimension. On the annulus the measure is finite and even in the mark, which permits smooth compact approximation, clipping and symmetrization. The same approximation of a single payoff under the sum of both terminal laws gives the required terminal expectations.

In the coordinates \(y=x-sv\) the jump is \((-sw,w)\). The full background gives translations with independent increments, strongly continuous on the spaces of bounded uniformly continuous spatial derivatives. Centered differences dominate the small-mark generator by a constant times \(|w|^2\), while the large-mark intensity is finite. The annular term is bounded at each derivative order for each stage. The iterated integral converges by the factorial bound, and two extra derivatives justify the lower-time derivative and the backward equation. The transformed jump formula needs no velocity moment for the large jumps. In the cutoff argument one retains the actual extra jumps, so continuity of the measurable auxiliary rounding map along approximating paths is unnecessary.

The smooth process gives a payoff between zero and one. Using the same test on the stopped auxiliary paths costs at most the occupation error and \(c_\lambda<1/8\) per label. The terminal values separate by \(1-2c_\lambda-o(1)\). Time reversal with spatial reflection gives the correct sign of transport, and continuity supplies times in the open interval with gap at least one half. Projection uses an absolutely integrable centered second difference. The passive integral divides both multiplier bounds by the same \(c_{d,\sigma}\), and simultaneous dilation of position and velocity multiplies them by \(\alpha^{-\sigma}\). The new separation tends to zero for each prescribed tuple. Only the base dimension and contrast need to be common across the compact interval.

## Minor points of exposition

At lines 347–354 it would help to say explicitly that the full-pulse lower count excludes all clipped pulses. At lines 513–515 one can specify that only marks in the block are charged for boundary periods. At lines 434–439 the mixed-failure argument can be stated in one sentence using the half-count reduction above. None of these points changes an estimate needed for the conclusion.

I found no implication for orders \(s\ge3/4\), for the sharp dimension or contrast thresholds, or for the existence of regularity in the excluded parameter regimes.
