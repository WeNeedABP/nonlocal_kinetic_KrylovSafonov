# C-LAB30-A1 — Independent review of the linear-alpha coercive barrier

**18 November 2026. Reviewer: /root/communication.**

Frozen source: LAB30 `537b1de9aae40b7577f352c5d6d2f5edbd1eeda6`,
`notes/root_linear_alpha_barrier_and_exponential_height_bounds.md`.

**Verdict: NO_GAP_FOUND in the fixed-strip scope stated in the source.**

I reconstructed the proof from CPB, AHB and the independently audited BGS source. The bound
\((1+\log R)R^{\alpha-\beta}\le1+2/(e\beta)\) is uniform for \(\alpha\le\beta/2\). Thus one fixed coefficient \(D\), chosen after the fixed strip, makes \(H_\alpha+D\alpha R^\beta\) nonnegative with the stated coercive margin.

The free-flight material derivative is zero. The complete stable integral of the barrier is bounded by \(CD\alpha(1+t)^\sigma\), using both its bounded Hessian and global beta-Hölder estimate. The exact cumulative subtraction in LAB(6) therefore produces the same-law source-free height and an increasing clock dominating the original one. Enlarging its deterministic majorant can also pay the barrier's absolute paired curvature.

The classical comparison is valid on ALL receivers. Inside the approximation box it uses the actual uniform error; outside, the beta-power barrier dominates the GLOBAL cutoff amplitude \(C_T R_j^\alpha\) at fixed alpha, since \(\beta>\alpha\). It gives the claimed deterministic lower bound and literal zero TPG loss at sufficiently distant genuine box receivers. There is no receiver projection.

Liveness and the coercive margin yield the deterministic polynomial phase bound. The bound \(h\ge-C/A\) then gives the fixed-degree moment estimate directly. Initial barrier cost is correctly retained as \(O(\alpha)\); it is not called \(o(\alpha)\).

For the exponential loss, the deterministic lower height bound gives
\(\Phi_c\le e^{C/c}\) at every actual sender and receiver for any fixed \(c>0\). Its stopped convex compensator is bounded by that constant because the source-free height has favorable drift and all true receiving values remain present. This is a finite, generally non-small budget, as the source states.

The source's warning about optimized gray receiving currents is necessary. The pointwise small weight \(e^{-A/c}\) alone does not bound an unbounded derivative. A separate receipt lemma needs the color mass floors and all-output likelihood ratio; that argument is not silently included in this audit.

All constants retain the fixed-strip and fixed-\(c\) dependence. No horizon-uniform or native-coercivity conclusion is inferred.
