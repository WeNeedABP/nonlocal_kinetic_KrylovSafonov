# Root audit: compact annular tensor sources and the exact defect

Date: 2026-11-09 UTC. Reviewer: `/root`.

Reviewed the complete CAT note, `notes/compact_smoothed_annular_tensor_sources_and_exact_defect.md`, frozen blob `df55de80ffd1d51ed3d21342b8c5e78d5913e71a`, and the relevant exact-source and copied-current dependencies. The root discussed the desired smoothing/refit comparison with the author, but did not derive or write this tensor construction. This audit is scoped to the statements actually proved there.

## Checks

1. The annular tensor has finite mass of order `a^(2-sigma)`. Convolution with a compact smooth kernel at scale a puts all derivatives on that kernel, with support in `B_(2a)`. This gives the stable-profile derivative majorants without differentiating the measurable angular row.
2. The finite direction frame has exactly `d^2` unit-trace projectors. For each pair, the plus/minus coefficients contribute `2M p` to each involved diagonal and exactly `K_ij` to the off-diagonal. The diagonal remainder and isotropic background therefore reconstruct `K+B p I`. All coefficients are positive and comparable to the same stable density, including in dimension one.
3. The fixed direction labels and annular labels are genuinely revealed. Their reference risks use one common prior and one common stable convolution family. The opposite-monotonicity inequality and the summable annular logarithms prove the stated normalized birth estimate. The attached row need only satisfy the structural bounds.
4. The actual channel sum is dominated by the original lower stable floor because its j-th coefficient is bounded by a constant times `(a_j/R)^2`. The countable square-root sum is finite. The positive compensated-count weights therefore pay the JOINT tag/state/direction/annulus comparison and the true incoming/POST source, with the usual four signed faces.
5. Direct expansion gives `d_j=n_j+m_j phi_a-n_j*phi_a`. This is even and has zero mass and zero second-moment matrix. Its sum is absolutely dominated away from zero by `C |r|^(-d-sigma) 1_(|r|<=2R)`: the overlapping compact terms form a geometric series whose largest term is at radius comparable to |r|. Integrating against a second difference justifies the full signed operator identity. The improved fourth-derivative bound is a weak-test estimate and is not promoted to pointwise smallness of the row.
6. The copied perspective calculation yields exactly the covariance term minus the SIGNED row-weighted square in CAT21. Inserting the common field pays only its conditional physical second difference. The receiver/posterior commutator and the signed square remain in CAT22. Their signs do not follow from the raw-field action bound.
7. The transport commutator has the stated positive divergence sign: writing `v=(v-y)+y` inside velocity convolution gives `div_x int y phi_a(y)mu(x,v-y)dy`. A changing smoothing scale has an additional scale derivative. The note does not silently use this different smoothed population to evolve the instantaneous birth.

## Scope and verdict

**NO GAP FOUND in CAT's stated auxiliary claims.** The tensor actually constructed is a SUM of annularly smoothed tensors plus a specified isotropic background. It is not the original unsmoothed tensor, nor one fixed smoothing of the full core. The ordinary-prior source tensor is distinguished from the live weighted tensor. Raw common-field control of the exact signed defect is established; control of its full copied information current, positive-age regularity, and the unrestricted target remain open.

