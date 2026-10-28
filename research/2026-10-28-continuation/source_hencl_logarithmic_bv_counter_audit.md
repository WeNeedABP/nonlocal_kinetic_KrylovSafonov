# Independent audit of logarithmic Hencl packing with BV velocities

Date: 2026-10-28. Reviewer: /root/counter_new.
Verdict: NO_GAP_FOUND in the strengthened deterministic construction.
Reviewed complete HLG source: source_hencl_logarithmic_bv_construction.md,
Git blob 6b68770293120371608fd2a75f6ead2ab6d948e6.
Also read HTC, HBP, HLC, HFS and the Gaussian-rank extension in full,
and independently checked the packing and stage recurrences before
reading the assembled HLG proof. Their already audited homeomorphism
and quantile-current constructions remain explicit dependencies.

## 1. Exact schedule and compatible geometric caps

The new formulas give R_k=L alpha^(-(k-1))+alpha and
d_k=L+alpha^k exactly. Multiplication by the preceding inner diagonal
matrix leaves the raw off-diagonal entry eta_D unchanged. The exit
weights satisfy q_k<=((1-alpha)/L)alpha^(k-1), while epsilon is at
least (1-alpha)/L and at most 1/L. In particular q_k/epsilon is at
most alpha^(k-1), a sufficient uniform normalized-depth bound.

The crude matrix, determinant and inverse estimates in HLG3 follow
from products of the two-dimensional outer matrices. Their diagonal
row ratio is bounded using the maintained cones and
||A||^2/det A. M_j overestimates both that ratio and the row-direction
comparison constant, so gamma r satisfies the cone and HBP expected
variation caps simultaneously. The stated r_max cancels the inner
inverse factor alpha^(-(k-1)); the remaining factor 4^(j-1) is paid
by 2^(-3j). Thus the homeomorphism diameter caps really are compatible
with the logarithmic estimates, rather than imposed afterward.

## 2. Rhombus packing entropy

The lattice determinant is 2 Gamma r^3, exactly the rhombus area.
The tiles cover the plane with disjoint interiors; shared boundaries
are fixed pointwise. The phrase disjoint closed rhombi is read with
the source's explicit qualification allowing shared edges. This is
harmless for the piecewise homeomorphisms and for area estimates.

Selecting tiles with closure in the open remainder misses only its
3r boundary strip. Edge rectangles and endpoint disks give the stated
CP r+CN r^2 bound. The new perimeter and edge-count estimates imply

    r_next >= c Gamma r^2 (A_next/A),

since Gamma r<=1 and A_next/A<=1; the square-root edge-count candidate
is no smaller than this candidate up to a universal constant. Taking
logs gives HLG4.4. Multiplication by A_next is essential: the factor
2 is absorbed by 2delta<1, and
a log(1/a)<=delta log(1/delta) for 0<a<=delta. The entropy sum therefore
closes even when individual remainder ratios are extremely small.
Convexity of the initial polygon gives A/P>=r_U/2 and
A>=pi r_U^2, paying its initial scale. Initial side counts stay bounded.

## 3. Conditional weights, inradii and the noncircular choice of constants

Inner image diamonds have inradius at least c alpha Gamma r^2.
Each outer image half-cell is a triangle with inradius at least
c Gamma r^2 because 1-s'_k>=1/2. Every new diamond lies inside one
previous affine cell, so no unbounded intersection-side count is
silently introduced. Outer triangles and inner diamonds remain the
only new affine parents, and their old edges remain fixed.

Within one affine parent, original-area sampling is exactly image-area
sampling up to a constant Jacobian. Conditioning on inner survival or
outer exit does not reweight its diamond choices, because the fractions
s_k and 1-s_k are common to that depth. Thus the packing estimate yields
the claimed K_0^k conditional logarithmic growth. K_0 is universal;
log(1/alpha) enters only the additive term. Fixing alpha K_0<1/4 then
makes the normalized outer-depth average finite. The resulting stage
multiplier K_2 is independent of L, so L may legitimately be chosen last.

The image-to-original inradius inequality uses ||A_E||, not its inverse:
an image inball pulls back to contain a ball of radius r_image/||A_E||.
Together with physical active area epsilon^j and paired-matrix norm
(CL)^(ceil(j/2)), this gives the summable geometric budget in HLG6.3.
The odd-stage factor depends on the fixed L only and causes no new
restriction on the geometric ratio.

## 4. The conditional future estimate and all-coupling conclusion

Starting inside any escape cell E, the future frozen histories have
weights theta epsilon^(n-1), and relative derivative norms at most
C(CL)^(ceil((n-1)/2)). Their p_bar sum proves the uniform conditional
Lp bound in HLG7.1. It is not being inferred from a global norm.
Hölder with the convex-cell logarithmic boundary estimate now pays
the precise HLC density-weighted potential integral.

For opposite colors frozen at different stages, the earlier point
lies outside the later point's stage-n escape cell. Its distance to
the later point is at least that point's distance to the cell boundary.
The resulting pointwise potential inequality controls EVERY dominated
opposite-tag subcoupling. Across tiles the same outside-cell argument
still applies; the physical coordinate change costs only a constant.

Gaussian tile weights sum on a compact time strip because the two
integer tile indices differ by a uniformly bounded amount there.
The same weights pay global Lp, the logarithmic potential, and HBP's
rank-weighted variation sums. HFS's strict-CDF argument and Gaussian
moments remain valid. No Shannon Dini estimate beyond the stated
LDB/LDN/DDD scopes is inferred.

The conclusion is a materially stronger deterministic countertest:
the all-subcouplings logarithmic budget and resulting Dini blur do not,
even together with the displayed density, full spatial support and BV
path properties, force cross-rank constancy. The velocities still have
no actual stable jump compensator or martingale property, and full
tagged phase support is absent. The audit does not upgrade it to an
actual-law or classical-PDE counterexample.
