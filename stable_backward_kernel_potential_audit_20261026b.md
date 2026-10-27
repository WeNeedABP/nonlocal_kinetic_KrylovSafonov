# Independent audit of the weighted stable backward-kernel potential

Date: 2026-10-27. Reviewer: `/root/clock_hessian`.
Reviewed source: `stable_backward_kernel_singular_potential_20261026b.md`, Git blob `8f5091c0cf6fe1454668449e820cfa21495e4311`.
Verdict: **NO_GAP_FOUND in the stated additive-kernel scope.**

Provenance: I supplied the primary heat-kernel reference after searching for a stable replacement of BCP, and requested the potential estimates. The weighted backward-kernel construction is the author's new idea. I reconstructed it from that message before reading the finished note, then checked every section. This is not a claim of blind independent discovery.

1. I opened Hou--Zhang, *Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v1, https://arxiv.org/html/2410.18614v1 , and checked Theorem 1.1 and the source-shear formula. At time one and dimension one its derivative estimate implies the bound used in SBP7: the extra distance-to-segment factor is at most one and the first factor has exponent `2+sigma`. Its lower bound gives positivity. The source uses only that time-one statement; the displayed general-time powers in the HTML appear inconsistent with scaling and are correctly not imported.

2. Exact stable scaling gives `K_t(Y,W)=t^(-Q/sigma)k_1(-t^(-m/sigma)(Y+tW),-t^(-1/sigma)W)`. Source velocity differentiation is `-t^(-1/sigma)(partial_x+partial_v)`, not target velocity differentiation alone. The mixed derivative bounds therefore give SBP9. On `rho=1`, either `|W|>=1/2` or `|Y|>=2^(-m)`; for uniformly small time this proves the lower bound on the scaled source and hence the uniform `K_t<=C`.

3. For `a=(2-p)/sigma`, the four small-time powers in SBP13 are correct. The two derivative restrictions are exactly `p<sigma` and `p<1`. All large-time powers in SBP14 are correct and integrable. The same argument works on compact neighborhoods off zero, so it proves continuous derivatives even across `Y=0,W!=0`; no Gaussian off-diagonal bound or unproved angular smoothness is used.

4. Dilation gives degrees `-p` and `-p-sigma`. Strict positivity and continuity on the compact kinetic sphere give both comparison bounds, including their lower bounds. The differentiated homogeneity gives the required slice estimates globally. The spatial derivative has degree `-p-m`.

5. The potential identity uses the backward kernel in the correct order: `P_s K_t(z)=p_(s+t)(z,0)`. Tonelli applies because the integrands are positive, and integrating `a t^(a-1)` over `0<t<u` gives `u^a` exactly. Thus the constructed positive source is a legitimate replacement of the initially proposed explicit norm power.

6. For the generator identity, the small-mark majorant is uniform on a source neighborhood because the integrated absolute velocity-Hessian bound is finite there. Outside that neighborhood, the truncated potentials are bounded above by `P`; the only additional bounded-mark singularity occurs at `Y=0,w=-W` and is integrable precisely because `p<1` and the additive Levy density is bounded near this nonzero mark. This justifies passing the full compensated generator through the time integral. Integration by parts has the sign `L0P=-phi`, and both boundary terms vanish.

The note deliberately does not apply its additive receiving integrability to arbitrary joint difference atoms. That limitation is essential. This audit establishes the potential core only; a corrected barrier, arbitrary-coupling perturbation bound, and stopped finite-cutoff argument remain separate obligations.
