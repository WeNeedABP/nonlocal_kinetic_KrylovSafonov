# Independent audit of the two-density Hencl construction

Date: 2026-10-28. Auditor: /root/l1_quantile.
Result: NO_GAP_FOUND in HTC's stated Lipschitz-path theorem and scope.
Audited source: source_hencl_two_density_crossing_obstruction.md,
Git blob 74f96d1165ada4c328b1a3a56380c77d5e8ce458.

I read HTC in full and separately inspected Hencl's primary preprint,
especially the elementary matrices, alternating frozen sets, affine
parent fractions, and paired-matrix Sobolev estimate in Sections 2--7:
https://www.karlin.mff.cuni.cz/kma-preprints/2010-pap/2010-322.pdf

The adaptive-width change is substantive and was checked directly.
After k-1 inner compressions and one outer exit, the horizontal matrix
relative to the stage parent is [[d_k,+/-eta],[0,1]], with d_k between
L/2 and L+1. Its vertical counterpart is the transpose form. The row
ratio estimate uses eta*d<=delta_j*a and eta*a<=delta_j*d, so it remains
valid even when the parent matrix is badly conditioned. Positive
principal entries and the summable-angle cone bound follow. One row
vanishes on a new frozen set while the other remains nonzero.

Changing widths does not change s_k or the inner/outer area fractions.
At each active affine parent the Jacobian is constant and nonzero, so
the same fractions hold after pullback. Arbitrarily thin diamonds of a
fixed parent width can be packed by scaled copies in its open image;
the usual affine-cell subdivision retains all required boundaries.

Multiplying one horizontal and one vertical outer matrix produces
entries bounded by a constant times L, without a diagonal L^2 factor.
The outer-exit fraction is at most C/L. Thus the pth-power derivative
budget decays geometrically for each fixed p<2 after choosing L large.
The inner-depth limits have bounded relative derivative, and the
outer-depth tail has summable area. These facts justify the Sobolev
limits and the locality argument on the full-measure frozen union.
Small support diameters in both current image and preimage give uniform
map and inverse convergence, preserving a homeomorphism.

The global extension, physical-coordinate rotation, and CDF cutoff were
also reconstructed. Cone inequalities hold on all corresponding lines
by approximation from Sobolev-good parallel lines and continuity. They
therefore give Lipschitz quantile paths with opposite signed speeds.
The CDFs are continuous at every time, so every time marginal is
nonatomic; spatial densities are needed only at almost every time for
the complete spacetime occupation. Compact support makes the current
uniqueness argument valid. Endpoint support reversal forces every pair
to cross once and the cross-CDF to change from zero to one.

Uniformly transverse level foliations do not supply a hidden Lipschitz
bound for the inverse in its CDF-level parameters: the parameterization
can be singular even when the physical level curves have bounded slopes.
No such inverse bound is used in HTC.

The source correctly does not infer a cadlag derivative from a Lipschitz
path, and makes no martingale or stable-source claim. The separate HBP
packing upgrade must receive its own audit; it is not covered by this
frozen-source verdict.
