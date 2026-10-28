# Construction-author audit of the rank-weighted BV upgrade

Date: 2026-10-28. Reviewer: /root/l1_countertest, author of the HTC base.
FROZEN_SOURCE_GIT_BLOB: 3c1a61d4d852c539b1eeaa0700f1a0183a00d138
VERDICT: NO_GAP_FOUND in the deterministic BV/cadlag strengthening.
This is a coauthor/interface check, not the separate independent audit.

The reviewer read HBP in full and checked its changes against HTC's
compression matrices. Allowing eta to vary from diamond to diamond does
not change the product of prior inner compressions: all such matrices
are diagonal with the same k/(k+1) factors. Consequently the outer-exit
matrix still has d_k on the active diagonal and eta_D off diagonal.
The paired-matrix norm and exact affine-parent area fractions survive.

The packing argument is constructive. Each finite rectangular batch
covers a fixed fraction of the current open remainder, and each central
diamond covers one eighth of its rectangle. Both rectangle dimensions
shrink to zero. Repetition covers almost all of the open region while
retaining the required relation eta_D/r_D and arbitrary diameter caps.
It does not assume a Vitali theorem for unbounded eccentricities. This
resolves the earlier objection to freely assigning summable angle caps
over all diamonds, which would not by itself justify a covering.

The future affine-cell restriction permanently fixes every earlier
polygonal piece edge. The final map on each such edge is affine; a
nonexceptional component level intersects an edge at most once. A finite
piecewise constant velocity correction therefore has uniformly finitely
many changes along its final level path. Exceptional constant-edge
levels are countable and have zero probability under eta_0(R)dR.

The rank-intersection probability uses the narrow ACTIVE OUTPUT
coordinate projection of the image diamond. It does not use a physical
space projection or an inverse-density bound. Since the support boundary
is fixed by the elementary map and all later maps, the final homeomorphism
maps its pulled-back interior onto the same diamond. Thus the width bound
is valid for the final paths. Multiplying correction amplitude by that
width, and dividing by diamond area, gives precisely C_P eta_D/r_D.
This pays both expected total variation and expected sup norm of the
correction. The sums are finite, so the correction series converges
uniformly along almost every final rank path to a BV cadlag function.

The current-identification step is essential. A continuous spatial CDF
has no atoms, so its sampled quantile rank is recovered from the sampled
position, almost surely. Equality of the path current and the CDF current
then identifies the a.e. path derivative with j_i/rho_i. The uniformly
convergent direction fields have this ratio on the nonzero frozen rows;
zero-row choices are irrelevant to the corresponding occupation. The
cadlag modification therefore preserves X_t-X_s=integral_s^t V_r dr.
At a terminal endpoint one may choose the left limit; isolated values
do not alter the identity or the stated finite variation conclusion.

The resulting paths are deterministic from their initial color rank.
Neither this review nor HBP supplies a velocity martingale, an actual
stable compensator, or a counterexample to the classical Holder target.
