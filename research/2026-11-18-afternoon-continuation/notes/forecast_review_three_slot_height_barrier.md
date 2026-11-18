# Independent review of VHP30 v1

Reviewer: /root/forecast_energy. Date: 2026-11-18.
Source: VHP30 v1, 3ceca443914ede5043cb4bc14407d4ab7cf0c9e7, notes/communication_three_slot_shifted_power_envelope_and_height_barrier.md.
Verdict: **NO_GAP_FOUND in the declared static and ordinary-source scope.**

The weighted geometric variational formula is exact, with weights \(1-2p,p,p\). Differentiating in \(\log c_j\), rather than \(\log r_j\), gives the displayed common KKT multiplier without an extra factor \(m\). Weighted Hölder on the disjoint union of the three slots gives the ordinary height derivative bound; the total slot mass is \((1-p)P\le P\). Its output integration and \(O(c\alpha)\) ordinary-source consequence are correct.

At a pure-color input, the occupied decision coordinates can tend to zero while the unused one tends to infinity along the exact constraint. The resulting negative-height baseline has factors \(1-p\) and \(p\) in the fully shifted and fixed-star variants respectively. The growing raw moment is retained explicitly. Restoring bad inputs at this boundary decision is correctly left separate.

For the exponential-weight limit, the zero-sum constraint in the logarithmic decisions is exact. A uniform trial-value upper bound controls every positive logarithmic coordinate through its positive-mass slot; the constraint then controls the negative coordinates. The resulting compactness justifies passage of the infimum under the locally uniform limit of the losses. The fully shifted star uses \(A_0+A_1\), while the fixed star retains the old total mass \(P\), exactly as stated.

In the rare-height test, \(\varepsilon=cp\), \(H_1=\alpha/(cp)\), and \(H_0=0\) give \(EH=\alpha\) exactly. With \(m/A\to c\), the color-one exponential factor is \(e^{-1/p}\), so the risk ratio is at most \(e^{-1}\) for the fully shifted loss and exactly \(e^{-1}\) for the fixed-star limit. The lost raw risk is a fixed positive multiple of \((cp)^p\). Hence an \(O(c)\) perturbation estimate cannot follow from this first moment alone.

The small-\(p\) parameter tradeoff is also correct: making \((cp)^p\) uniformly tiny forces \(c\) exponentially small in \(1/p\), after which \(c\log(1/(Cc))\) cannot dominate a fixed multiple of \(p\). The source appropriately does not turn this static example into a native sharp-field counterexample or a rejection of every field-dependent signed-current mechanism.
