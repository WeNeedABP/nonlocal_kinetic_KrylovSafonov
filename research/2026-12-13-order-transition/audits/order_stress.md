# Independent adversarial review of Theorem 1

**Verdict — NO_GAP_FOUND**

I checked the complete argument, including the probabilistic construction, the simultaneous estimates, feedback through the realized path, and transfer to a single classical equation. The proof gives a negative answer to the proposed estimate in general and on both sides of the suggested transition at \(s=1/2\), including equality. Its quantifiers matter. On any compact interval inside \((0,3/4)\) one dimension threshold and one ellipticity ratio threshold suffice. This does not classify every fixed parameter tuple, prove failure in low dimensions or at small contrast, or resolve \(s\ge 3/4\).

## Scope and provenance

Only these inputs under research/2026-12-13-order-transition/ were used. I computed the following digests on their bytes. Line numbers below refer to the TeX.

| Input | SHA-256 | Git blob |
| --- | --- | --- |
| audit_packet.md | a3dd7eb6e0d63a7559b5c796b74cd41c9c8955494ebc7355c58b7855bae57865 | f602218213eaf3d193bd281f021a441b1c5f7cf0 |
| proof/order_transition.tex | dc03fef117e32a70395d8347bf9f44a1e73300bf26606996f3baec5062ca537a | a3afcf095f5ed50cffab681a8c693940057d93e9 |

Both manuscript digests agree with the packet. I used the target as reproduced at packet lines 13–64 and the order question at lines 3–8. The separate launch_message.txt blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50 is a packet attribution. I did not inspect the original file or independently authenticate its extraction. This is a mathematical review of the supplied text, with no external references, certificates or numerical tests.

## Parameter choices and order of limits (77–148, 304–319, 347–384, 698–706)

Write \(P=1/(2s)\), \(H=\min(P,2P-1)\). The margin \(H-P/2\) is \(3P/2-1\) up to \(P=1\) and \(P/2\) thereafter. Its compact minimum is positive. Fix \(10g\) below that minimum, \(g<1/100\), then \(0<\nu<g/1000\). For \(a=P/2+g\) the gap \(H-a>9g\), so \(2^{-M}P_+<9g-110\nu\) suffices. All \(q_m\) for \(m\ge1\) are positive and increasing. The recurrence has slack in every branch.

* At \(m=0\), \(q_1+40\nu=H/2-60\nu\le P-1/2\).
* At \(m\ge1\) and \(q_m\le1\), \(q_{m+1}+40\nu=H/2+q_m/2-10\nu\le P-1/2+q_m/2\).
* At \(q_m>1\), \(q_{m+1}+40\nu<H\le P\). In all branches it is at most \(2P-1\).

Choose \(\eta<1/100\) with \(\eta(24a+4P)<2g\) uniformly. This is exactly the spatial entropy inequality. Choose integer \(d=d_0>40/(\nu\eta)\), then \(L>100(P_++1)\). Impose all lower bounds on \(B\) together, including \(\eta B/8>M+2\) stated later at line 315. These involve only earlier choices. Choose \(F>10(P_++1)(B+M+10)\). Write \(A_0=1000d(B+M+10)\) for the exponent in \(\lambda=b^{-A_0}\). With \(J_0=B+M+1\), choose \(K>20J_0/\eta\), \(C_0/2>K+M+2\) and \(C_1>(e-1)C_0+K+M+2\). No such choice depends on \(b,n\). Increase integer \(b\) once to satisfy the uniform estimates and the large-background tail bound, then set \(\Lambda=\lambda+C(b)\) with a common order-uniform majorant. Only then take \(n\to\infty\). The constants allowed to depend on \(b\) never have to be absorbed into an earlier small power of \(b\).

At \(s=1/2\) one has \(P=H=1\), so \(q_M>1/2+g+10\nu\) remains feasible. At \(s=3/4\) the initial strict margin disappears. This identifies a limitation of this proof only.

## Drivers, density and timing (150–328)

The compensated background variance below radius \(r\) is \(\lambda|\mathbb S^{d-1}|r^{2-\sigma}/(2-\sigma)\) per unit time. The maximal inequality controls the annular limit. Conditional on design, pulse times are independent of the background and there are finitely many rings. With \(T-s\ge(\varepsilon-\zeta)\tau_j\) in the first pulse, rounding by at most \(1/2\) plus the bump gives \(|w|\le 2b^\nu r_j<1\). Fresh sign and symmetric noise yield conditional symmetry even at a tie. Rate per active axis is \(C_0 b^{j+L}\log b\). Multiplying by \(O(\rho_j^{-d})\) gives \(C(b)r_j^{-d-\sigma}\), since \(r_j^{-\sigma}=b^j\). Summation over \(r_j\ge |w|/(2b^\nu)\) is geometric. Total rate is at most \(C(b)b^n\), and the second moment sum uses \(\sum_j(b^j+2)b^{-2Pj}<\infty\). These bounds hold for each design.

For fixed observation time the latest start for an eligible pair is nonnegative. A retained pair has both latest pulses complete by \(u+(\varepsilon+\zeta)\tau_j<t-2\tau_{j+1}\) since \(2\varepsilon-\zeta>2/b\). Phase, no-plus, and trailing-run failures together have probability \(O(b^{-\nu})\) per independent pair. The base-\(b\) moment at \(\nu/2\) gives exponent \(-\nu\eta d n/2+o_b(1)n<-3n\). The sourcewise maximum short pulse length has tail at most \(4C_0(\log b)b^{-h}\) by averaging the clock intensity over phase. Intervals from the same source are nested, so summing maxima suffices. The moment at \(1/2\) gives exponent \(-\eta dn/2+o_b(1)n<-3n\).

A background bin \(i\) has rate \(O(\lambda b^{i+1})\). For length \(h\), \(e=i+h-M-1\) and age at most \(2\tau_e\) yield mean \(O(\lambda b^{M+2-h})\). The short-length moment at \(3d\) costs vanishing log moment per level because \(A_0>M+2+3dB\), leaving exponent below \(-3n\). For long lengths the conditional pulse mean is \(O((\log b)b^{L-h})\). Given phases the time/length classes are disjoint Poisson sets. The moment at \(1-\eta/4\) leaves the geometric sum with exponent \(\max(L,M+2)-\eta h/4<-\eta h/8\) for \(h>B\). Since \((1-\eta/4)(1+\eta)>1+2\eta/3\), the joint failure probability is at most \(b^{-(1+\eta/2)n}\) for large \(b,n\).

An overlap above \(2/\eta\) costs at most \(\eta(1+\eta)n/2<\eta n\) levels. Deleting each last affected level forces \(j<e\) on every retained affected level, hence age \(\le2\tau_{j+1}\). All such long marks occur after both latest resets. Their actual effects can be subtracted even if they changed later finer marks. Those finer marks must still be bounded along the path that actually occurred.

## Simultaneous controls and dependence (330–471)

Each window has \(O(b^M)\) blocks and relevant pulses. The above clock choices pay for this union. The requirement of a plus applies to full pulses. The run calculation conditions on phases and count-bounded ring times before inspecting signs. For \(U=2^R\), summation of \(\Pr(U\ge2^h)\le(C_1\log b+1)2^{-h}\) gives \(\mathbb E\min(U,b^q)=O((\log b)^2)\). The four independent factors therefore give mean \(O(b^{-q}(\log b)^8)\) per truncated summand. Splitting by parity makes the adjacent-period pairs disjoint. Per parity the total mean is \(O(b^{1-q}(\log b)^8)\), negligible compared to \(b^{1-\min(q,1)+\nu}\) in both branches. The exponential bound at one gives \(\exp(-c b^\nu)\) even after constant threshold splitting. Grouping by residue modulo \(J_0\) gives independent driver sets. The probability of more than \(\eta n\) bad levels is at most \(J_0 2^n(2b^{-K})^{\eta n/J_0}\le b^{-4n}\).

For fixed \(h,p\), distinct \(j\) select distinct levels \(i=j+h+p\). The raw bound fails only above \(b^{p+\nu}/4\) rings versus mean \(O(b^p\log b)\). Its count tails multiply conditionally on phases. Realized marks need no independence across levels. Condition on design, full background and ring times, retaining the chronological filtration of fresh signs and noises. The selected signed increment is conditionally symmetric since its center up to sign uses the pre-state. Thus \(\mathbb E[\exp(ux-u^2x^2/2)\mid\text{past}]\le1\). The stopped coefficient is predictable, including the first crossing ring, and at most one selected sum uses each ring. Each crossing contributes exponent at least
\[
(b^{\nu p}/\sqrt{dv})\,b^{\nu p}\sqrt{v/d}-b^{2\nu p}v/(2dv)=b^{2\nu p}/(2d)
\]
on its square-bound event. The bound is applied to the intersection with this event, without conditioning on realized squares or future successes. Thresholds are deterministic. If failures at \(k\) indices mix raw and prefix failures, one kind accounts for at least \(\lceil k/2\rceil\), giving lines 434–439 with a smaller \(c\). The union factors include all blocks, thresholds and signed coordinates. Taking \(k=\lceil\eta n2^{-p}/(M+1)\rceil\) leaves decay at least \(\exp[-c' n(b^{2\nu}/2)^p]\) before the \(2^{n+1}(Cb^M)^k\) factors. The sum over \(h,p\) is below \(b^{-4n}\) for large \(b\), and the sum of the allowed \(k-1\) is at most \(\eta n\).

For the small background the two ratios after division by \(b^{2\nu p}\) are bounded below respectively by
\[
c b^{A_0-M-2q_M-4\nu+(2P-1-4\nu)p},\qquad b^{(P-3\nu)p-q_M-2\nu}.
\]
The first constant exponent is positive by the choice of \(B,A_0\), and the slope is positive. The second exponent is at least \(95\nu\) at \(p=1\) and increases. The stated maximal bound follows from the centered Poisson exponential with coefficient at most \(1/r_i\) and signed coordinates. At fixed \(p\) the bins for distinct \(j\) are independent. The preceding subset sum with denominator \(M+1\) removed applies. Also \(\sum_{p\ge1}b^{-\nu p}<1\). The three budgets use only \(3\eta n\) losses and \(3b^{-4n}\) failure probability, within the stated \(4\eta n,b^{-2n}\).

## Iteration using the actual path (473–576)

Every subinterval of length \(\le4\tau_l\) fits a grid block. Two prefixes give raw relative size \(O(b^{-P+1/2+5\nu/2})<1\). The tail from \(p\ge2\) costs \(O(b^{-2P+1+7\nu/2})\). For \(i=l+1\) the sharp square threshold and the simultaneous prefix implication give \(2b^{-P+1/2-\min(q_m,1)/2+6\nu}\). The recurrence has \(40\nu\) to absorb both losses and constants. The induction at \(i\) is available because \(l\le j+M-m-1\). Levels beyond \(n\) contribute no pulses.

To verify the sharp threshold, the block enlarged by two \(i\)-periods on each side has length \(\le9\tau_l\). Each coarser level from \(j-B\) through \(l\) has only boundedly many periods there per axis. Each offending mark can spoil at most two periods on the tested axis. Lower levels in \(W_j\) give long marks affecting \(j\), as do background marks above \(r_{j+M+1}\) since their bins are at most \(j+M\) and short ones were excluded. The overlap bound and window endpoints therefore give \(O(\log b)\) exceptional periods and \(O(b^{2\nu}\log^2 b)\) in normalized squares.

On any two consecutive full nonexceptional periods used in the estimate, external increments on every subinterval are \(O(b^{-q_m}r_i)\). Indeed the finer pulses use induction, the small background uses twice its prefix bound, and all same-level noises cost \(O(b^{-F}\log b)r_i\). The other axes' main components vanish in this coordinate. For the forecast the identity \(d(X_h+(T-s)V_h)=(T-s)dV_h\) and integration by parts cost only \(O(\tau_i)\) times a partial-increment bound. The second pulse's main forecast cost is \(O(\zeta\log b)\). This is why controlling displacement by total variation is unnecessary.

A positive main correction lands on an integer, while every negative one at most doubles torus error. Disturbances at the rings and between them give a pre-ring bound \(CU(D_{\rm in}+b^{-q_m}\log b)\) and remove \(D_{\rm in}\) after the last plus. The preceding two pulses thus leave errors \(O((U_1+U_2)b^{-q_m}\log b)\). The forecast change adds exactly \(V_h/r_i-D'\) modulo one. The first current pulse then has rounding size at most \(C U_1U_2U_3 b^{-q_m}\log b\). Converting to velocity costs \(O(b^\nu)\) and summing rings costs another logarithm. The second pulse costs at most this bound multiplied by \(C U_4\) after conversion and summation. Capping by the absolute jump bound and using \(\min(1,x)^2\le\min(1,x)\) gives line 569. After the sign sum, axes and exceptional terms the square cost is bounded by
\[
C\left(b^{1-\min(q_m,1)+3\nu}(\log b)^5+b^{1-2F}\log b+b^{2\nu}(\log b)^2\right)
\le b^{1-\min(q_m,1)+10\nu}.
\]
This closes the induction pathwise. The threshold implication was secured before this step, so feedback from realized finer jumps to subsequent coarser corrections creates no circular conditioning.

## Decoding, entropy and selection (578–694)

A retained pair can see only off-axis short coarser marks during its latest period. Their indices are at least \(j-B\), so their noises and same-level noises cost \(O(b^{-F+PB}\log b)r_j\). The remaining perturbations other than long marks are bounded on all subintervals by \(O(b^{-q_M})r_j\). After the final plus in each pulse at most \(b^\nu\) amplification remains. The forecast cost of the second pulse occurs after the first pulse. Thus the errors after subtracting the later long marks with their actual ages are \(O((b^{\nu-q_M}+\zeta)\log b)<\theta/4\). No hypothetical trajectory with marks removed is used.

There are \(N\le(1+\eta)n/B\) long marks and both types have \(e>i\). Each of the two mesh radius-to-error ratios is at most \(2000 b^{\nu+a+P(e-i)}\), giving the claimed joint exponent \((d+1)(P(e-i)+a+5)\). The geometric series gives \(\sum_j H_j\le N/(1-b^{-P})\le2N\), hence at most \(3N\le\eta n\) levels lost including endpoints. With \(H_j\le1\), accumulated normalized velocity error is at most \(\theta/1000\), forecast error at most \(5\theta/1000\). The test uses recorded index intervals, so rounding a time cannot change which levels it corrects.

Ordering initial indices and using compositions for lengths leaves only \(2^{O(n)}\) combinatorial possibilities even with ties. The mesh exponent relative to \(dPn\) is at most
\[
(1+1/d)(1+\eta)(1+(a+5)/(BP))
<(1+\eta/40)(1+\eta)(1+\eta/10)<1+3\eta/2.
\]
The remaining \(\eta/2\) margin absorbs the combinatorial cost for large \(b\). The omitted, discarded and erased pairs total at most \((10\eta n+1)d\), leaving the required ceiling for large \(n\).

Before design selection the true path uses only its own offsets. Conditional on its drivers, true offsets and shared phases, each false pair is independently Haar-uniform under the integer torus shear \((A,D')\mapsto(A+kD',D')\). For each fixed list and subset, the target is then fixed and the success probability at most \((2\theta)^{2k_*}\). Union over all possible lists handles even a list selected from the false offsets. Including subsets, the base-\(b\) exponent is at most
\[
[(1+2\eta)P-2a(1-12\eta)]dn+3dn\log_b 2
<(-2\eta P+3\log_b2)dn\le-2n.
\]
Combining failure events gives the asserted \(b^{-(1+\eta/4)n}\) bound at deterministic times, including time one. Measurable finite-clock interlacing and a finite Borel test permit Tonelli. The sum of expected risks is \(O((1+C(b)b^n)b^{-(1+\eta/4)n})=o(1)\). One deterministic design per stage follows without a union over observation times.

## Single equation, classical regularity and original question (696–900)

* Early stopping costs \(9C(b)t_0^2/\delta_n^2=9C(b)b^{-\eta n}\) once. Before the hit the nearer position label is correct. The law in the occupation measure stays the original one. Left/right states and strict/inclusive stopping differ on time-null sets. On a wrong label the integrated row difference is at most \(2M_n\), already paid for in the risk.
* Cutting off below \(r_n^2\) costs \(O(C(b)r_n^{-d-\sigma}r_n^{2d})=o(1)\) since \(d>\sigma\). The annular product measure is finite. Regularity, continuous approximation, clipping and positive mollification inside the annulus give bounded smooth approximants even for singular occupation measures. Reflection averaging preserves the bounds and does not enlarge the error since the mark measure is even. The same argument for the sum of terminal laws gives one smooth payoff.
* In free-flight coordinates a jump has direction \((-sw,w)\). The small compensated martingale uses \(O(|w|)\) test increments, and the drift uses \(O(|w|^2)\). Removing only the tiniest background marks while keeping the actual finite jumps yields convergence by the martingale isometry and dominated convergence. This avoids any continuity requirement on the original rounding decisions. A bounded stop is permitted. Large jumps require only finite expected count and bounded payoff changes.
* The translated full background contracts bounded uniformly continuous spatial derivatives through each order. Stochastic continuity gives strong continuity. The centered second difference is bounded by \(C\min(1,|w|^2)\) in order \(m\) from order \(m+2\). This gives the generator continuity and, by independent increments and translation commutation, \(\partial_sP_{s,t}=-A_sP_{s,t}\). The smooth annular row is an order-\(m\) bounded perturbation at fixed stage, with compact velocity support controlling the change \(y+sv\). The Volterra series converges by the factorial bound in every spatial norm. Differentiating with two spare derivatives gives \(\partial_sG=-(A_s+B_s)G\) and a classical backward solution. Finite-rate thinning plus the jump formula gives \(0\le U\le1\).
* Applying this single test along the stopped auxiliary paths costs the occupation error and at most \(\lambda|\mathbb S^{d-1}|/\sigma<1/8\) for omitted large marks. Early hits and terminal approximation cost \(o(1)\). Thus \(|U(0,x_c,0)-c|\le c_\lambda+o(1)\). Reflection of space and reversal of time give the required transport sign, with a one-sided derivative at the top. Evenness and the centered difference justify the principal value. The gap at time one exceeds \(1/2\) with room, hence continuity gives a common interior time for both points at each sufficiently large stage.
* Projection integrates the passive stable density to \(c_{d,\sigma}|\pi w|^{-d_0-\sigma}\). The centered difference is absolutely integrable, so Fubini applies and division by \(c_{d,\sigma}\) preserves the ratio. The exceptional subspace \(\pi w=0\) receives the lower multiplier. Scaling space and velocity together by \(\alpha\) changes the multiplier by \(\alpha^{-\sigma}\) and preserves transport. With the manuscript's \(\alpha\), the bounds are \(\lambda,R_0\lambda\le\Lambda\), and the distance is \(\delta_n/\alpha\to0\).

The restriction retains the full velocity exterior, \(h=0\), a bounded classical solution and pointwise increment-even ellipticity. The two interior values force divergence for each positive Hölder exponent and rule out a uniform modulus in the claimed range. I found no unresolved mathematical objection within the supplied proof.
