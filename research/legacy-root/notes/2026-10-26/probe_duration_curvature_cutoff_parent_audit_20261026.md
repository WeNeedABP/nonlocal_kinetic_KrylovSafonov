# Parent audit of the short-probe curvature benchmark

Reviewer: `/root`. Date: 2026-10-26.
Complete source: `probe_duration_curvature_cutoff_20261026.md`, frozen
`5fb0da146146f8237f6011ac133596e8b9f17e87`. The LON/ONC/SPR/SCI
interfaces were previously read and reconstructed in this window.

Verdict: **NO_GAP_FOUND as a conditional auxiliary calculation.** The
required regularized observable or actual-probe curvature budget is not
constructed. This report supplies no target conclusion.

The sign is correct: lower second differences imply
L_(J_<e)g>=-C M_l e^(2-sigma), so deleting that microscopic residual
gives the needed UPPER drift b-L_(J_<e)g. A semiconvexity statement with
the opposite sign would not justify this use of optional stopping.

Only the probe kernel is changed. The original pair and its receiving
gap/Gamma budgets remain original. Conditional on its launch record,
the probe lasts at most l/c. Thus a uniform curvature bound incurs
C m_l l M_l e^(2-sigma), not C m_l M_l e^(2-sigma). Suppressing only
the probe's finite proposals costs exp(C l e^(-sigma)). The original
launch value, crossing/coarea lower comparison and square-root energy
errors are unchanged. Dividing by m_l>=c l gives exactly PDC2.3.

With e=l^a and M_l<=C l^(-q), bounded suppression requires a<=1/sigma
and vanishing normalized curvature requires a>(q-1)/(2-sigma).
For q>=1 these are compatible exactly when q<2/sigma; q<1 permits a
sufficiently small positive exponent. At equality there is no vanishing
power gain without a separate small constant. The fixed-M choice
e=B l^(1/sigma) gives normalized cost C M l^(2/sigma), hence the stated
derivative-dependent delta bound after respecting geometric margins.

For sigma<1, first differences instead cost
C l L_l e^(1-sigma). The L_l=O(l^-1) conditional benchmark therefore
is affordable. For a nonuniform curvature field the expectation must
be under the actual truncated PROBE law, with launch indicator retained;
neither a source-law bound nor an additive-law bound may be substituted.

The separate inner SCI approximation can be chosen after the geometric
and outer deletion scales, since the test is individually classical.
Its fixed-horizon source error tends to zero independently; it does not
convert the outer probe error into a fixed-horizon error. Conversely,
this order of choices gives no uniform bound on the test's curvature.

The threshold q=2/sigma is also the curvature scaling of an order-one
profile at the probe's natural stable velocity scale l^(1/sigma).
Thus the new arithmetic is useful but the subcritical regularization
premise remains substantial. Sup/inf convolution, path closeness, and
low-source energy alone do not supply both original receiving traces
and the required upper drift.
