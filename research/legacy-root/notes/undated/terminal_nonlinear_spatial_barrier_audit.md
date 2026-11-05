# Whole audit of the transported nonlinear spatial-phase barrier

CANDIDATE_VERSION: complete TNS1–TNS4 in terminal_nonlinear_spatial_barrier.md, Git blob 650a4bfa6d327f2176700ad209886a2999d30afc.

REVIEW_MODE_AND_PROVENANCE: Root read the complete frozen candidate, the complete bounded_drift_scalar_barrier.md (fe0f26c881efca2d6d490e785de4d57448596153), its complete reviewed interfaces, and the relevant TVB/TAB construction; all calculations below were reconstructed on 2026-10-24. Root proposed the earlier bounded-drift idea, while proof_route developed the exact transported nonlinear phase and wrote this candidate. Shared derivation is disclosed; this is a separate written mathematical check, not a blind or formal proof certificate.

VERDICT: NO_GAP_FOUND in TNS1–TNS4's stated scope.

For l=T-t, the test coordinate Z=psi+l(psi_t+grad psi·V) has transport derivative l[psi_tt+2V·grad psi_t+V^T D²psi V]. The cancellation of the two Dpsi terms is exact. At each velocity jump, X is unchanged and Z changes by l grad psi·w; hence its scalar jump measure is even and bounded between l^sigma ell and l^sigma L times the raw scalar stable measure. No Markov closure is needed and no additional compensation drift occurs. The lower gradient bound is needed only before exit, where the characteristics are used. Z_T equals the desired spatial phase exactly.

At sigma=1, the remaining clock is q=l²/2 and q'(t)=-l. The bounded drift is at most Bl, so the BDS scalar supersolution's complete generator inequality is multiplied by l. Its time horizon q<=1/2 is within the proved BDS scope. The terminal probability therefore has denominator r+T²/2. Constants and exponent may depend on B.

For sigma>1, q=l^(1+sigma)/(1+sigma), with derivative in physical time -l^sigma. The proposed logarithmic correction satisfies G_r'(l)=CB l(r^sigma+q)^(-1/sigma), exactly paying the spatial derivative cost Bl|U_y|. Its uniform integral is bounded by a constant times integral_0^l u^(-1/sigma)du, finite precisely in this regime. The negative G_r' term has the correct sign because l decreases with physical time. The drift-free exponent is retained, while the prefactor may diverge as sigma approaches one. The proof does not incorrectly reuse that prefactor at the critical order.

The composed bounded test needs C1 regularity in transport variables and C2 in velocity. A C2 phase supplies both: Z is affine in V and its transport derivative uses only second phase derivatives. For fixed r>0 all remaining-clock derivatives are finite at the endpoint. Nonnegative bounded test values at actual velocity overshoots are retained and can be discarded in the correct inequality direction; no first moment or artificial killing value is used.

TNS4 correctly freezes a different spatial function for each deterministic receiving time. Therefore its Borel-time family does not need temporal derivatives. Reducing alpha so alpha(1+sigma)<1 makes the displayed time integration valid, including the initial layer. Spatial C1,1 approximation has uniform Hessian bounds, uniform function error, and preserves the nonzero gradient on a slightly smaller fixed neighborhood for sufficiently small mollifier scales. Enlarging the tube radius by that error and passing to the limit is legitimate.

The theorem is a regular curved-level-set tube estimate, not arbitrary-set uniform integrability. The order restriction sigma>=1, stopped bounded velocity region, and quantitative phase bounds are retained. No claim about arbitrary measurable centers, lower orders, or the full target follows.
