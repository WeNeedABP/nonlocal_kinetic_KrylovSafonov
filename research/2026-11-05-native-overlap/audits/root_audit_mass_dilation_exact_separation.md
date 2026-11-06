# Audit of mass dilation and the exact native separation credit

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/native_overlap_mass_dilation_exact_separation.md`,
Git blob `5d572bba757e195e5a0a9d3c5402de46bc8c81bf`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: root reconstruction of the separate
native-overlap worker's written proof, following the root's initial
mass-dilation suggestion. The complete candidate and the precise FLR
synchronization/separation proof and matching audit were read. No formal
verification is claimed.

VERDICT: **NO_GAP_FOUND in the stated auxiliary result.** The physical
separation improves; the logarithmic kinetic rescaling debit remains.

## Positivity, scalar subtraction and the order of parameters

The merged log-power radius is increasing in its mass parameter. Its
product-form domination by the scaled power barrier has a constant
depending on beta but not on the multiplier L. Thus the old deficit
lower bound yields positivity with one coefficient K independent of L.
This is sufficient even though the power contribution by itself is not
monotone in L. The original exterior/classical diagonal is taken after L.

Subtracting `K L_gamma(r_t)` changes only a scalar function of time. It
preserves every phase minimizer, relative height, centered velocity
difference, and literal receiving value difference. At each fixed horizon
the shifted field remains phase-coercive and uniformly bounded below.
Global positivity of the shifted field is not needed for the minimum
argument; the global-minimum gap controls the adverse far tail.

The full velocity-curvature bound gains `L^-sigma`. Direct transport
differentiation leaves only the upper error
`gamma r_t^gamma/[sigma(2+t)]`. At fixed L and horizon it vanishes in
the native alpha limit. Hence the limiting upper source rate is indeed
`epsilon_L/(2+t)`, with `epsilon_L=C_beta K Lambda L^-sigma`.
The same minimum-envelope argument gives MDS9. No small bound on the
total defect measure follows from this upper rate, since the minimum
can fall. The candidate explicitly retains this distinction.

## Initial anchors and retained barrier terms

The same-time normalization puts both original anchors in the unit
phase box. Their native deficit errors are chosen o(alpha). At time zero,
the normalized phase power at either anchor is at most `1+C_beta L^-2`.
This proves the displayed uniform initial shifted-minimum upper bound.

For finite points of the two limiting colors, take common-subsequence
epigraph recoveries and use the exact FLR short-time continuation to
synchronize them. The continued heights have the needed upper bounds;
their explicit barriers still converge to the target barrier values.
The complementary deficits therefore give

    W_j(z_1)-W_j(z_0)
      >=1-alpha_j[h_0+h_1-K(B_0+B_1)+o(1)].

The same-time seminorm error is o(alpha_j), as required. Taking logarithms
proves MDS12 with the retained positive barrier credit. It also excludes
coincident finite phase points before taking a logarithm of their distance.

Inserting `m_i=n_i+K log r_t` cancels exactly the scalar time barriers.
The two initial constants `2K` cancel against the minimum value of
`K(2+R_0^beta+R_1^beta)`. What remains is the claimed relative-height
separation with the `L^-2` anchor error and `2 epsilon_L` time exponent.
No modulus for the barrier field is substituted for the original sharp
native modulus.

## Scaling and scope

The same-time gauge scales by the velocity factor when positions scale
by that factor to power `1+sigma`. Dividing the physical separation by
`r_t=L(2+t)^(1/sigma)` therefore contributes exactly
`-log L-(1/sigma)log(2+t)` to the logarithm of the scaled distance.
Making epsilon_L small does not remove this term. The usual natural
time-block scaling has the same time coefficient, with fixed-L constants.

This is a valid improvement in physical coordinates for fixed finite
relative levels and fixed parameter order. It is not a uniform gap on
expanding natural-scale blocks, a finite-height coverage theorem, or a
target resolution. A subsequent rendezvous argument must force a distance
within the physical bound, while retaining its actual relative heights.
