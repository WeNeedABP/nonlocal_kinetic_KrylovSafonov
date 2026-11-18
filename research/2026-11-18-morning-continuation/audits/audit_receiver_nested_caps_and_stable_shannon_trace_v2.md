# Fixed-cap and horizon-average review of NST29 v2

**Reviewed source.** NST29 v2, Git blob a0fbac212c45452d907074e56c23cd70ff49eb03. Independent version comparison by /root/audit_receivers, 18 November 2026. [Nested caps and the Shannon receiving measure](../notes/receiver_nested_caps_and_stable_shannon_trace.md)

**Verdict.** No gap found in (1)–(9) or the specified fractional-horizon average. The full and alive law distinctions, actual receiving secants, band-jump sign and two time faces retain the reconstruction in the v1 review.

I compared v2 with v1, blob ed17458b4ecbd1cb987e7233ec1ffbb4cbbf2bc4. Formula (2) now explicitly divides the initial unnormalized hinge deficit by the fixed \(r_0\), as required by the raw-label comparison.

For the new horizon statement, fix a true receipt \(A\), its phase \(Z_\tau\) and its stopping time independently of the deterministic parameter \(T\) being integrated. With \(u=T-\tau\in(0,1]\), the gradient envelope holds uniformly on the prescribed populations. Conditional on the receiving path,

\[
E_{N_u}\log(1+|Z_\tau+N_u|)
\leq \log(1+|Z_\tau|)+C
\]

by \(1+|z+n|\leq(1+|z|)(1+|n|)\) and the uniform positive noise moment. At fixed \(\tau\), Lebesgue integration of \(u^{-\gamma}\) costs at most \(1/(1-\gamma)\), and that of \(u^{-\gamma}|\log u|\) costs at most \(1/(1-\gamma)^2\), for \(0\leq\gamma<1\). Tonelli and conditional Jensen on \(A\) then give \(C_\gamma m[1+\log(1/m)]\), since the actual receiving phase has a uniformly bounded positive moment. This proof includes an atom in the distribution of \(\tau\). It specifies the variable against which the unbounded weight is integrated.

The matched v1 audit has blob 036fceb321dfd6fe9583613cb1a30f297f9a0841. The remaining entropy-rectangle comparison and the target are open. [Full reconstruction and secants](audit_receiver_nested_caps_and_stable_shannon_trace.md)
