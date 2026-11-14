# Root audit: transverse observation shifts

Date: 2026-11-14 UTC. Reviewer: /root.
CANDIDATE_VERSION: TSP v1, `994a4a062bce6ab8b88dc0817ace0b49598c5c65`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent root reconstruction of /root/covariance_gate's source; written mathematical review, not formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED: the homogeneous frozen-prior estimate TSP1 and its exact-current consequence; no spatial covariance sign or native closure is checked as proved.
VERDICT: NO_GAP_FOUND in the stated scope.

The signed density is m=(p_0 p_1/p)(k_1/p_1-k_0/p_0). Differentiating only D acts only on the fixed rho mask, so every first/second relative density derivative is bounded independently of epsilon and q's physical regularity. Quotient differentiation gives |partial_D^beta m|<=C p u(1-u), with bounded D log derivative of that latter positive density. The one-color case is zero.

After shifting D in the two diagonal terms, the exact difference is TSP5. Its first Taylor terms have opposite signs. Their constant u(F,D) parts cancel; the remaining first-order term contains the two pure F increments. This avoids an integral of |w| against the stable measure when sigma>=1. The second-order remainders cost C|w|^2R.

For a pure F increment delta, the D-score bound gives delta<=|Delta_diag u|+C|w|r(F+tau w,D). Since r(z)=z(1-z) is 1-Lipschitz, r at the translated point is at most r at the parent plus delta. Choosing one structural small radius absorbs the latter delta. Young's inequality then pays |w|p r |Delta_diag u| by an arbitrarily small fraction of the physical square plus C_eta p r^2|w|^2. The latter integrates to C_eta R. The actual small receiving row has a uniform positive lower bound from ellipticity and bounded logarithmic derivatives of g_0,h. The remaining finite annulus costs C R directly. This reconstructs the fragile scale-independent step.

The argument can be made at a symmetric positive cutoff and passed using the inherited fixed-floor score legality. The difference estimate itself has an absolutely integrable majorant. Large receiving losses never enter this manipulation and remain untouched. The posterior is still u(F,D); no separately fitted spatial posterior has been substituted. The theorem pays auxiliary D translations, while the spatial covariance remains unproved.

The same algebra also applies to MSO's augmented latent reference variables: after its terminal g_S(W) tilt, D still enters only through rho(W-D), and the physical diagonal is unchanged. This is an algebraic extension at the same fixed-floor scope, not a new comparison between the two posterior laws.
