# Scoped review of the moment entropy and heat-flux obstruction

CANDIDATE_VERSION: US2 and US3 in uniform_switching_20261025.md, frozen whole-file Git blobb1d59eb8277cc8278bc98f6d799eccb31d6ef50a.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate LLM worker `/root/signed_flux`, 2026-10-25. The author requested review of US2–US3 and had previously sent the reviewer a synopsis of the compression cancellation. The reviewer read both complete subsections and independently reconstructed the algebra and the full-kernel initial-time realization. Shared project context is disclosed; this is not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact smooth finite-moment identity US2.1 and the actual full-stable initial-time diagnostic US3.1–US3.2, including bounded moment tests. US4's numerical experiment and any subsequent feedback constructions are outside this review. No UTA or Holder conclusion is reviewed.

VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED:

From p=m theta and D_t m=-m u_x, the pressure equation gives

    m D_t theta+2m theta u_x+c3_x=A.

Therefore D_t(log theta-2log m)=A/(m theta)-c3_x/(m theta). The mass-weighted chain rule on the torus yields S'=integral A/theta-integral c3_x/theta. Since (1/theta)_x=-theta_x/theta^2, the second term equals -integral c3 theta_x/theta^2, with exactly the sign in US2.1. The source-free mass and momentum hypotheses, positive theta, finite moments and finite second jump moment are all explicitly retained. Telescoping across finitely many continuous-law interfaces introduces no entropy jump.

For US3, integration by parts three times gives integral v^3(-b''')=6 integral b, while its zeroth, first and second moments vanish. The even b'' has zero mass and first/third moments, and second moment2 integral b. Compact support of these perturbations inside the region where rho0 is uniformly positive permits one fixed epsilon for all n and x. Thus m=1/(2pi), u=0, theta=theta0+epsilon a cos(nx), and c3=m epsilon c sin(nx). Their product gives the positive c_* n in US3.2. Reversing the odd perturbation reverses this sign. The periodic integral is independent of the positive integer n.

The full stable law does not have finite polynomial moments at positive times, but the candidate does not use them there. Each fixed compactly supported smooth test phi_i has bounded L phi_i by the second-difference estimate for |w|<=1 and the finite large-jump rate. At time zero its transport flux agrees with the polynomial next moment because the original density is supported in[-2,2] and the test agrees with the polynomial on[-3,3]. The tested source g_i is bounded by a fixed constant times m. The entropy is a smooth function of the three tested moments on their uniformly nondegenerate initial range, so the source contribution to its initial derivative is O(1), independently of n. The spatial transport derivative is exactly the one already computed, giving S_n'(0)=+c_*n+O(1) or -c_*n+O(1).

SOURCE_AND_HYPOTHESIS_CHECKS: The constant full kernel lambda|w|^(-1-sigma) is increment-even and belongs to the original ellipticity class for any Lambda>=lambda. The additive kinetic process provides the actual law; its generator applies to the stated smooth bounded moment tests, with the smooth compact initial density justifying the initial transport derivative. No rough coefficient existence theorem, unbounded stable polynomial pairing, or exchange with a long-time limit is used.

ISSUES: No material issue found in US2–US3. The example is instantaneous and has no implication that an integrated flux bound, UTA, or the target estimate is false.
