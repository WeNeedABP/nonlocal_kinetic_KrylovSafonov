# Whole review of the secant-density Bony identity

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSION: `secant_density_bony_20261025.md`, Git blob `ca851d4ec1113bdca884d75ad2d0ab932bb31d99`, SBN1--4 in full.

VERDICT: NO_GAP_FOUND in its smooth, mass-conserving, finite-moment scope. The signed-flux closure remains unproved.

PROVENANCE: The reviewer read and reconstructed the entire source. The reviewer had suggested mass coordinates, same-base collision cancellation, and a possible density-drop localization during the derivation. This is a separate algebraic review with overlapping research provenance, not an independent certification.

## Reconstructed identities

Writing a=F(t,x), the continuity equation gives F_t=-mu and X_t=u. A physical characteristic has mass-label speed m(v-u), so the conservative conditional kinetic equation in SBN1.1 has the asserted flux. It does not freeze a particle's mass label. The endpoint estimate uses only ell<=h, the bound |g_r|<=C/r, and the integrability of (c-a)^(-gamma) on the mass triangle. The power h^(2-q)/r is correct, and its kinetic-scale exponent is positive precisely in the stated NDP range.

The material derivatives of ell and s are respectively -A and c_c(w)-c_a(v). Their logarithmic quotient gives SBN2.1. On the diagonal of the mass triangle the outgoing flux contributes m(w-v), and omega tends to m^(-gamma). Including da=m dx gives the negative diagonal source -int m^q E chi. Differentiating the spatial cutoff gives the nonnegative outer flux with exactly the sign written. Collisions preserve m and the mass coordinate, so no collision derivative of the secant weight is missing.

The combined interior bracket in SBN2.6 is algebraically exact. Taylor expansion at x=y gives finite quotients involving u_x and m_x/m under the smooth assumptions. Estimating the two original inverse-separation terms separately would introduce a false logarithmic cost; the source explicitly retains their cancellation. Truncating the triangular domain away from its diagonal and then passing to the limit is valid with the stated decay and regularity.

For SBN3, every outer pair is contained in a fixed enlargement of an h-cell. Its mass-coordinate triangle has side mass M_k. Integrating (c-a)^(-gamma) there yields M_k^(2-gamma)/[(1-gamma)(2-gamma)]. Since 2-gamma=q, multiplication by h^(gamma-1) gives h^(1-q) times the sum of coarse cell masses to power q. Bounded overlap gives the stated coarse-density interpretation. The outer term is positive and has not been discarded.

For SBN4, exchange of the two velocity copies turns the centered increment of the odd reciprocal test into its negative. This proves exact cancellation at identical spatial source measures, regardless of base-velocity dependence of the kernel. After spatial convolution, both the phase measure and its source-intensity measure obey the relative derivative bound. Integrating that bound over an interval of length at most c delta_s gives the stated O(|x-y|/delta_s) difference factor. The intensity measure can be weighted by min(1,w squared) to make this a finite-measure comparison; the centered test is integrable against it. No derivative of a raw rough coefficient is used.

Finally, above order one the critical reciprocal sum with weights r^sigma has velocity degree sigma-1, so its absolute jump bound has degree -1. The available inverse-moment estimates do not justify that absolute endpoint. The source correctly keeps this as an obstruction to a proposed estimate, not a conclusion about failure of the target.

## Scope

No correction was requested. The note assumes enough smoothness and decay for its exact identities and first moments for the unbounded transport variables. It does not prove a limiting theorem for arbitrary singular laws, include physical-boundary loss, or control the signed secant and collision fluxes. In particular the coarse outer term is not an Lq contraction, and the displayed identities do not close NDP4.
