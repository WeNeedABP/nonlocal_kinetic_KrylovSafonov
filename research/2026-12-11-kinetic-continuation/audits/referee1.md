# Independent referee report 1

**Verdict — NO_GAP_FOUND.** The three sources together refute the universal estimate by exhibiting one fixed admissible parameter tuple. This verdict concerns the argument as a whole. The conditional transfer alone would not suffice. It does not resolve the estimate separately for each other parameter tuple.

## Provenance and scope

I am the delegated AI reviewer `/root/referee1` in the same Codex session. The review is internal and AI-generated. I read only the packet and its three local mathematical sources for this review. I used the target printed inside the packet. I did not separately check the launch file, other notes, reports, or external literature. I recomputed the Git blob hashes from those four files in `research/2026-12-11-kinetic-continuation/`.

| Document | Version | Git blob |
|---|---|---|
| audit_packet.md | 1 | `35f4950f12156cd1d6c11abc75c6dfed02314edb` |
| notes/axis_packet_coding.md | APC1 | `cd6efd1ac0b4c1e8e121175a218548c3f340e942` |
| notes/classical_counterexample_transfer.md | CLB39 v1 | `ffb24892867f9b277eb879d4b9c44ed1259a8a8d` |
| notes/decoder_application.md | APC-CLB v1 | `b929a01030d0552618711a6d1e868507682a2e54` |

I checked the construction, all probability and counting estimates, dependencies, the comparison with a common smooth generator, the classical solution, and the exact hypotheses and quantifiers in the printed problem. This is a mathematical reading and reconstruction, without formal proof verification.

## Most fragile step — all jumps at all scales

Fix the observation time first. For a surviving pair \((j,h)\), write \(u,T\) for its latest start and forecast time. Then \([u,t]\subset W_j\). There is exactly one two-pulse cycle of this pair to consider since the preceding cycle ends before \(u\). Non-omission under (a) gives
\[
 u+(\epsilon+\zeta)\tau_j < t-2\tau_{j+1}.
\]
If a long mark has this level in its affected interval, its endpoint \(e\) cannot equal \(j\) since that level was erased. Thus \(s\ge t-2\tau_e\ge t-2\tau_{j+1}\), strictly after both pulses. This proves both that the mark occurs inside \([u,t]\) and that subtracting its actual impulse and actual forecast increment is legitimate. No hypothetical path with the mark removed is used.

Here is my full classification during that interval.

* Every baseline mark larger than \(r_{j+1}\) has bin \(i\le j\) and affects \(j\). A short one would have erased the level. A long one is corrected. All smaller marks, including the equality case at \(r_{j+1}\), are in \(F_j\).
* For a pulse with \(i<j\), the affected interval contains \(j\). A short one is impossible on axis \(h\) and on other axes has projection bounded by \(\rho_i\), with \(j-i\le B\). A long one is corrected in full, including its noise, even on a different axis.
* At \(i=j\), even a proposal classified as long for finer levels is **not** a correction at level \(j\). On axis \(h\) it belongs to the actual reset mechanism. On other axes only its noise projects onto \(h\). All same-level noise is in \(F_j\).
* At \(i>j\) the entire mark, regardless of its classification elsewhere, costs at most \(2b^4r_i\) in \(F_j\).

This leaves no uncompensated large disturbance to a surviving pair. Counting a noise upper bound in \(F_j\) when the whole mark is already corrected only enlarges an upper bound.

I checked the simultaneous small-error estimate directly. In \(S_*=\sum_j b^{9000}F_j/r_j\) the **total** possible weight of a pulse across all levels is bounded by
\[
 2 b^{9004}\sum_{k\ge1} b^{-Pk}
 +b^{9000-P(B+4)}\sum_{k=0}^B b^{Pk}=O(b^{-996}).
\]
For a baseline mark sum up to the largest eligible level, where its normalized weight is at most \(b^{9000-P}\). The remaining weights form a decreasing geometric series. Given the phases, the windows meet at most \(2+2b^{i-j}\) periods per axis, so the expected fine and noise contributions per level are respectively \(O((\log b)b^{-995})\) and \(O((\log b)b^{-31000})\). The small baseline contribution is bounded by a constant times
\[
 \lambda b^{9000}\tau_j r_{j+1}^{1-\sigma}/r_j
 =\lambda b^{9001-P}.
\]
All these weights depend only on clock labels, time and, for the baseline, the independent mark. Thus conditional Poisson exponentiation applies to the sum across levels, despite the repeated use of each jump. With \(b^{200a}-1\le400(\log b)a\) for every possible total weight \(a\), the log moment is \(O(n(\log b)^2b^{-995})\). More than \(n/d\) failed levels costs at most \(b^{-200n/d+o_b(1)n}\), sufficient for the stated \(b^{-2n}\). The infinite small-mark integral follows by increasing finite truncations.

In the forecast variable, \(d[X_h+(T-s)V_h]=(T-s)dV_h\), valid also for the summable infinite jumps. A plus sign sends the corresponding normalized phase to an integer up to noise, and a minus sign at most doubles the distance up to noise. For each phase one can start with its last plus. The second main pulse affects the first phase by at most \(200(\log b)\zeta\) in total. All the remaining small variation contributes at most \(4 b^{200\log 2-9000}\) in either normalized phase. Each bound is smaller than \(\theta/10\) for large fixed \(b\). Subsequent state-dependent marks can depend arbitrarily on corrected jumps as long as the classification above holds. This establishes (7) with the claimed tolerance.

## Construction and probability estimates

Given the design, the baseline jump variation has expectation \(\lambda |S^{d-1}|/(1-\sigma)\) over the time interval. The additional clocks are finite and independent of state, and the marks can be sampled from the pre-state with fresh random inputs. This supplies the specified predictable compensator. Independent diffuse times exclude simultaneous proposals or baseline jumps at proposal times almost surely. Equal sign probabilities and even noise give evenness at each sender. The compact pulse supports avoid the singular forecast time. The periodic partition is smooth and locally finite. Its translated bump mixture has density bounded by \(C\rho_j^{-d}\) regardless of the pre-state.

Each level contributes density at most \(C(b)r_j^{-d-\sigma}\) and rate at most \(C(b)b^j\). At nonzero \(w\) the largest contributing index has \(r_j\ge |w|/(2b^4)\), and the preceding geometric sum is bounded by a fixed multiple of the last term. This proves the multiplier bound independently of \(n\). Without any mark restriction the same sum ends at \(n\), giving the density bound used at zero. The total expected extra variation is bounded by \(C(\log b)b^4\sum_{j\ge1}(b^j+2)r_j<\infty\) uniformly over designs and \(n\).

I obtained the following failure bounds at each fixed allowed observation time. Terms denoted by \(o_b(1)\) can be made small uniformly in \(n\).

| Event | Reconstruction |
|---|---|
| (a) Too recent | The age modulo each period is uniform, independently over pairs. The log moment at base \(b^{0.8}\) is at most \(3dn b^{-0.2}\). The threshold gives exponent \(-1.6n+o_b(1)n\) in base \(b\). |
| (b) Missing plus or too many proposals | Conditional on phases, pulses remaining after (a) are complete. Thinning gives no-plus probability \(b^{-20}\), and the count moment at 5 gives tail \(b^{160-200\log5}\). The independent pair tests at base \(b^2\) give exponent \(-2n+o_b(1)n\). |
| (c) Short pulse erasures | The affected intervals for one emitting pair are nested. The maximum short length has tail at \(a\) at most \(160(\log b)b^{-a}\) by the phase-averaged clock intensity. These maxima are independent across emitting pairs since the maxima use only clock times and labels. Their \(b^{0.8}\) moment per pair is \(1+O((\log b)b^{-0.2})\), giving exponent \(-1.6n+o_b(1)n\). |
| (d) Short baseline erasures | Bin \(i\) has rate at most \(C\lambda b^{i+1}\). Length \(a\) forces age at most \(2\tau_{i+a-1}\), so the mean is at most \(C\lambda b^{2-a}\), also valid with dummy index zero. Exponentiating \(2d\sum m\) in base \(b\) costs at most \(C(n+1)B b^{2-385B}\) in the log moment, yielding exponent \(-2n+o_b(1)(n+1)\). |
| (e) Long length | Given phases the proposal rate is at most \(C(\log b)b^{i+2P}\). Length \(a\) forces age at most \(2\tau_{i+a}\) for pulses. Combining the baseline bound gives a log moment at \(b^{0.99}\) of at most \(C(n+1)(\log b)\sum_{a>B}b^{2P-0.01a}\). The threshold gives exponent \(-1.089n+o_b(1)(n+1)\). |

There is slack for the union bound \(b^{-1.05n}\), including the small-error failures. These estimates require no independence between the five events. Uniform averaging over start phases includes partial pulses at the time boundaries.

## Decoder size, independence, and order of limits

For \(N\) long marks one has \(N\le1.1n/B\). Summing \(r_e/r_j\) over \(j\le e\) for each mark gives at most 2. Erasing endpoints and levels with \(H_j>1\) therefore loses at most \(3dN\le n\) pairs. Rounding each vector and age as specified costs at most \(\theta H_j/1000\) in normalized velocity and \(5\theta H_j/1000\) in normalized forecast. For fixed \(i,e\), these mesh spacings need no extra refinement as the number of simultaneous corrections grows.

The mesh in \(d+1\) dimensions has the stated bound by the radius-to-accuracy ratios. Summed over marks the exponent is at most \(65(1.1P+8008\,1.1/B)n<72Pn\). Sorted initial indices with repetitions have at most \(\binom{n+N}{N}\) choices. Positive length compositions with bounded total and binary type lists give only another \(2^{O(n)}\), including the sum over \(N\). The descriptor count is below \(b^{73Pn}\) for large fixed \(b\). Axis labels are unnecessary since each correction uses the full vector.

At least \(64n-64(0.002n+1)-8n>50n\) pairs survive for large \(n\). For a fixed descriptor and fixed subset of \(50n\) such tests, condition on phases, true offsets and all actual trajectory inputs. The other offsets are still independent uniforms, two per pair. The probability of passing all tests for the wrong color is at most \((2\theta)^{100n}\). The union over descriptors and subsets costs at most \(b^{730000n}2^{64n}\), with \(800000n\) from the tolerance exponent. This union covers choices made after observation of the wrong offsets. The finite tests are jointly Borel using floor functions for starts and fixed meshes. These facts give the stated averaged decoder bound for each time.

Choose one large integer \(b\) satisfying all the bounds and \(c_\lambda<1/8\), then choose a finite common \(C(b)\) dominating the required constants. The early hit probability is bounded uniformly by \(3C(b)t_n/\delta_n=3C(b)b^{-0.001n}\) since initial velocity is zero. Tonelli and the separate terminal estimate bound the sum over both laws of the weighted late error and terminal error in expectation by \(2(1+C(b)b^n)b^{-1.02n}=o(1)\). One common design per \(n\) suffices. No sample path or fixed design must decode correctly at every time.

## Transfer and hypotheses of the original estimate

* The extra mark support is below 1 for large \(b\). Ignoring only the region \(|w|<r_n^2\) in the comparison costs at most \(C(b)r_n^{-d-\sigma}r_n^{2d}=o(1)\) in rate. Keeping the auxiliary laws intact avoids a change in the decoder estimates.
* The early hit time is a stopping time by continuity of position. Before it, the closer-start test is exact up to \(t_n\). The stopped jump formula may use the predictable indicator \(1_{t\le T_i}\), agreeing with \(1_{t<T_i}\) for time integration. Left and right states agree almost everywhere in time. On the finite annulus the Radon–Nikodym projection preserves the rate bound by integrating against arbitrary base sets. Symmetry permits even versions. The common row differs on a wrong label by at most \(2M_n\) in integrated mark norm, so the stopped error is \(o(1)\). In this application the excess is already a deterministic function of time and pre-state given the design.
* The stopped occupation measures need no Lebesgue densities. Finite Borel regularity, compact cutoffs, continuous approximation followed by clipping and mollification, then even symmetrization give the smooth row on the annulus. Its bounding interval is preserved. One can remove boundary layers first since the mark spheres have zero mass. The analogous terminal approximation uses the sum of the original terminal laws.
* In the coordinates \((x-sv,v)\) the background has independent additive increments in direction \((-sw,w)\). Its convolution propagator is contractive and strongly continuous on bounded uniformly continuous spatial derivatives up to any fixed order. The generator maps order \(m+1\) to order \(m\) by the integrable small-mark first moment and finite large-mark mass. The short-interval jump formula and independent increments give the backward derivative with the negative generator sign. On fixed inputs continuity in time follows by dominated convergence. The transformed extra operator is bounded at each order for fixed \(n\) by compact smooth support away from zero, with the velocity bounded on its coefficient support. The Volterra series converges in every such norm by the simplex factorial bound. One higher order permits continuous differentiation in time, yielding the backward equation and a pointwise classical solution after the inverse transform.
* Finite thinning realizes the extra row on the full background. Applying the transformed jump formula gives the terminal representation and \(0\le U\le1\). Only bounded increments are needed for large marks. The stopped comparison for the original laws now costs at most \(c_\lambda+o(1)\), since the missing background beyond 1 has total rate \(c_\lambda\) and increments of \(U\) have magnitude at most one. The early hit probability is paid once. On the no-hit event the terminal error is bounded in expectation by the unconditional approximation and decoder errors. This yields \(|U(0,Z_0^i)-i|\le c_\lambda+o(1)\) after combining the bounds.
* Reflecting time and space gives \(f_t+v\cdot\nabla_x f=-U_s-v\cdot\nabla_x U=L_s U\). The multiplier is even in the displacement, between \(\lambda\) and \(\lambda+C(b)\) everywhere, and measurable. Absolute convergence at zero follows from \(2s=1/10000<1\) and local differentiability. The full exterior values are used. Restricting to the stated domain preserves boundedness, with source zero and the top derivative understood from the left.
* At \(t=1\), \((x,v)=(0,0)\) and \((-\delta_ne_1,0)\) have a value gap at least \(1-2c_\lambda-o(1)\). For each large \(n\) continuity supplies one common time strictly inside \((1/2,1)\) with gap at least \(1/2\). Both points lie in the requested balls. The resulting seminorm lower bound \(\delta_n^{-\alpha}/2\) diverges for every fixed positive exponent at that same tuple.

## Issues

I found no material defect or missing hypothesis in these versions. Two distinctions are essential to this conclusion. The annular restriction is used only in the projection and comparison, and the decoder error is averaged separately at each time before selecting a design using the weighted time integral and terminal error. Neither modifying the law without controlling the weighted error nor demanding uniform pathwise decoding is part of the supplied argument.
