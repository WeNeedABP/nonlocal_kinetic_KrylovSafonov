# Independent audit of the density-cross kernel score

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the exact one-channel scope and stated
integrability assumptions.**

Audited source: `../notes/density_cross_uses_the_same_risk_weighted_kernel_score.md`,
DSF version 2, exact blob
`00d40e38cb1534fef2fff3cb541ab753c6ab2b76`.
The auditor independently derived the strict scalar contraction in
Section 4 during the collaborative investigation; that shared
provenance is recorded in the source.

The conditional covariance is bounded by
(Lambda-lambda)rho, with rho=u(1-u). Factoring the density increment
as Delta sqrt(p) times [sqrt(p')+sqrt(p)] and applying Cauchy--Schwarz
leaves exactly int rho^2 Gamma_L sqrt(p) as the first factor. The
second factor is at most 4 int p Gamma_Lu by translation symmetry,
and therefore at most 4D_u/lambda. Young's inequality gives precisely
the displayed coefficient in DSF4. In particular the square on rho
has not been discarded.

For each output pair, the reverse triangle inequality in L2(mu)
gives the Hellinger contraction DSF5, for arbitrary positive kernels
with their actual latent weights. After integration in the complete
mark measure, the pointwise inequalities

    [u(1-u)]^2<=u^2,
    [u(1-u)]^2<=(1-u)^2

permit insertion of the actual immutable bit on each latent term.
This proves DSF6 with the true correlation between the kernel score
and (I-u)^2. It does not replace that correlation by a product of
conditional expectations. Symmetric cutoff limits are valid under
the finite nonnegative forms stipulated in the source.

For the strict scalar refinement, writing the two conditional rows
q_0,q_1 gives

    c^2/(bs)=rho(q_1-q_0)^2/[q_0q_1+rho(q_1-q_0)^2].

Maximizing over rho<=1/4 yields
[(q_1-q_0)/(q_1+q_0)]^2, and the ellipticity bounds give theta^2.
This proves the strict contraction, including degenerate-color
endpoints by continuity. The source correctly does not insert it
into a two-endpoint jump estimate without accounting for the shifted
conditional coefficient and weighted loss.

Substitution into the previously audited RQB identity gives DSF9
with its remaining negative square, exact amplitude derivative,
and risk-weighted kernel score. The distinction between an output
translation of the whole likelihood and RHP's fixed-W physical
K shift is essential and is explicitly retained. Likewise neither
arbitrary-contrast absorption nor aggregation of the infinite
marked-channel diagonal is inferred from the one-channel bound.

No correction is required. The result is a positive factorization
of the density cross, not a resolution of the native signed-current
or terminal-ground-reaction obligation.
