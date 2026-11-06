# Affine compensation and scalar signed-cell enclosures

Date: 2026-10-26. Provenance: `/root` used the compensated point cost
in its signed mass-box duality probe; `/root/assignment_coupling` derived
the scalar physical-cell refinement; `/root/entropy_flux` independently
implemented the same reduction and quadratic interpolation enclosure in
`signed_physical_spline_probe_20261026b.py`.
Status: exact finite-annulus cost interface, not a sign certificate.

Fix the actual even finite annulus marginals in SWT. For ANY real ell,
every feasible joint coupling, including null marks, has

    integral ell(w_0-w_1)dPi=0.

Thus its raw action is unchanged if its cost is replaced by

    H_ell(d)=g(W+d)-g(W)-ell d,  d=w_0-w_1.        (ACE1)

This is valid for arbitrary within-bin shapes: each complete annulus
marginal has zero first moment. It also remains valid after removing
the SAME finite common submeasure from both marginals, even if that
submeasure itself is not even, because the two residual first moments
then agree. Null-null cost remains zero.

For signed physical intervals [l_0,r_0] and [l_1,r_1], their difference
set is exactly [l_0-r_1,r_0-l_1]. Hence the exact cost upper is the
ONE-dimensional supremum of H_ell on that interval. The corresponding
null difference interval is equally immediate. No two-dimensional mark
grid is needed. Taking ell=g'(W) removes the linear variation near zero.

For a one-dimensional subdivision [d_0,d_1] of length h, suppose
g''(W+d)>=m on that interval. Interpolation at the two endpoints gives

    sup_(d_0<=d<=d_1) H_ell(d)
       <=max(H_ell(d_0),H_ell(d_1))+(-m)_+ h^2/8. (ACE2)

Indeed H_ell''=g'', and the error above its linear chord is at most
(-m)(d-d_0)(d_1-d)/2; if m>=0 convexity puts the maximum at an endpoint.
A global bound |g''|<=H2 gives the simpler H2 h^2/8 error used in the
implementation. This is a supremum enclosure, not a quadrature error.
It remains valid for signed or negative costs.

For the same-sign same physical bin of width h_i, the difference
interval is [-h_i,h_i]. With ell=g'(W) and an upper curvature bound
g''<=M_i there,

    sup H_ell <=(M_i)_+ h_i^2/2.                  (ACE3)

This supplies a quadratic honest diagonal bound for unequal unknown
within-bin shapes; it does not assert exact synchrony. If M_i<=0,
the rectangle supremum is exactly zero because d=0 is available and
all compensated costs are nonpositive.

For general cells, the Lipschitz constant of H_ell is
sup |g'(W+d)-ell| on its actual difference interval. The uniform mesh
error in SWT4 may use this smaller constant. Every chosen ell gives a
valid upper matrix for the same actual generator. Taking the smallest
of several separately verified complete upper bounds is legitimate;
the best ell at finite mesh need not be g'(W).

All endpoint evaluations, derivative bounds, and optimization upper
bounds still require enclosure before numerical output is a certificate.
This note does not certify the saved point-cost or spline experiments.
