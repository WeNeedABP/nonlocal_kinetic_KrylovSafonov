# Independent audit: source-paid finite-activity kinetic occupation estimate

Date: 2026-11-19. Reviewer: `/root/regularisation_challenge`.

Candidate read completely: `../notes/duality_source_paid_finite_activity_krylov_estimate.md`, frozen Git blob `8496f62ba3df9bcec168bef774eea1199727b2ae`.

**Verdict: NO_GAP_FOUND in K1–K15 and the stated actual-law scope.** This is not an audit of a complete resolution of the repository target.

## Exact source and semigroup

K1 makes the departure and receiving terms in K2 two literal finite signed measures. Their combined variation is at most twice the expected L1 activity, without a velocity moment or a receiving-row substitution. Since both rows are even, the symmetric compensation term cancels. The same-history martingale formula, tested against the constant-row backward semigroup with a positive final buffer, gives K4. The free-flow term cancels within the backward test; it need not be estimated by an unconditional first velocity moment. Finite annuli, localization, stochastic continuity, and the K1 absolute domination justify the displayed limiting order.

I reconstructed the reference Gaussian-mixture argument in K5. Two separated subordinator windows give a positive covariance lower bound after the fixed kinetic shear; their negative moments control both the density maximum and the two first-derivative L1 norms. The homogeneous phase dimension is Q=d+2d/sigma, with spatial and velocity derivative exponents 1+1/sigma and 1/sigma respectively.

## Endpoint and translations

For G(t,z)=1_(0<t<H)p_t(z), the level-set estimate follows by integrating the mass bound 1/lambda only over ages t<(C/lambda)^(1/Q). Thus G is weak L^(1+1/Q), and its integral over any set of measure a is at most C a^(1/(Q+1)). Each point-source kernel is obtained by a time translation and a determinant-one kinetic shear. Integrating this same estimate against the variation of the actual source proves both occupation absolute continuity and K6.

The Lp time integral is finite exactly when Q(p-1)<1. Minkowski yields K7, and the dual exponent r>Q+1 and time power 1-(Q+1)/r in K8 are correct. No endpoint strong estimate is inferred.

Integrating min(1,|a|t^(-1-1/sigma)) gives the spatial exponent sigma/(1+sigma). Integrating min(1,|b|t^(-1/sigma)) gives all three K10 cases, including the logarithm at sigma=1 and the distributional velocity BV conclusion only for sigma>1. The same source time retains its actual remaining age in all integrations. These are occupation-output translations, not initial-state transition moduli.

## Selector payment and limits

The one-sided selector has u-q<=Delta D_+/(eF); the retained reserve lower bound gives K12 with the same actual carrier. On a fixed preterminal interval e>=e_min, the audited same-law logarithmic source passage gives K13. For an own birth, the deterministic floor F(t)>= [S(T-t)]^beta and F(0)=(ST)^beta produce the logarithm in K14 without an artificial cap logarithm. Dividing the source bound by e_min gives the powers e0^(-1) and e0^(-sigma/2) in K15.

The fixed-stage deterministic activity envelope supplies existence and initial absolute continuity before the source-improved estimate, so the use of that estimate is not circular. The note correctly retains all actual cohort masses and any added true signed source variation. Its constants need not be uniform as the terminal focus is approached, and unrestricted comparable rows need not satisfy K1. Neither terminal phase density nor lower overlap is claimed.
