# Independent audit of SVM35

20 November 2026. Reviewer: `/root/original_law`.
Reviewed the complete `notes/alternative_same_source_velocity_mollification_and_material_trace.md`,
Git blob `f6765b8143cc9fe80ad058c4c8c5ad2c6f4d543a`, against its stated
original-source/full-receiver convention and the exact CMF34/SCT34 scopes.
**No substantive gap found in the scoped auxiliary estimates.** This is a
written mathematical review, not a formal proof certificate or a solution
of the unrestricted target.

1. The value error and derivative estimates center every convolution at the
   same original source. The weighted kernel square integral has scaling
   e^(sigma-2m). No source coefficient is convolved or differentiated.
2. For large marks, the receiving displacement w-y remains comparable to w,
   and the separate mean-shift term costs e^sigma times the source square
   work, followed by the tail mass e^(-sigma). For marks at most 2e, the
   derivative kernel centered at the shifted point is still supported
   within 3e of the original source. Its weighted square norm has the same
   bound. Both parts therefore prove the asserted source-point full
   Gamma(g_e)<=C Gamma(g) estimate.
3. The frozen-row kernel J=L_(k(source,.)) rho_e has zero integral. Its local
   bound is O(e^(-d-sigma)) and its far bound O(|y|^(-d-sigma)). Squaring
   against |y|^(d+sigma) and integrating gives exactly O(e^(-sigma)). The
   resulting collision estimate uses source square work at the original
   velocity; it does not borrow estimates at shifted source states.
4. The product formula for phi(g_e-g) has the stated sign and the full
   bilinear jump term. The source and endpoint conventions are sufficient:
   phi vanishes at the true birth, horizon and exit endpoints, including a
   jump overshoot. When different cohorts have different birth times, the
   note explicitly retains the age record or the actual endpoint terms.
5. Gamma(g_e-g)<=2 Gamma(g_e)+2 Gamma(g) pays the product jump term by
   Cauchy--Schwarz. The e^(-sigma/2) term from the collision estimate is the
   dominant power. With E_g+B_g=O(alpha) and
   e=alpha^(1/(2sigma)), the claimed O(alpha^(1/4)) weak trace follows.
6. The smooth test norm is retained throughout. There is no licensed
   substitution of sign(Yg_e), a rough original posterior, or a rapidly
   varying decoder. The result therefore gives neither absolute material
   variation nor a source-free commutator theorem. This is exactly the
   remaining interface identified in the note.

The useful gain is a genuine full-tail velocity smoothing at the same
original source, compatible with the bounded feature and its actual jump
square budget. A further argument must still use its weak material trace
at a test scale whose norm is paid; this audit does not remove SCT34's
coloured-row residual or assert same-time full-phase communication.
