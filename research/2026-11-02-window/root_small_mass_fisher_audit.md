# Independent audit of small-mass heat stability

Date: 2026-11-02. Auditor: /root.
CANDIDATE_VERSION: current_small_mass_heat_stability.md, blob 8f7faef388fe459d7b13f0f2da8fcf582aff056a.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction of SMH1--7 after the infinite-Fisher qualification was repaired. No formal verifier used.
VERDICT: NO_GAP_FOUND in the stated auxiliary bounds, with the exact loss, cap, independence and sign qualifications retained.

## Reconstructed core

With Gaussian covariance Sigma, its score in direction e has variance A=e^T Sigma^(-1)e. The score of any Gaussian convolution is the posterior mean of that Gaussian score, so convexity yields an exponential-square bound under the normalized output law. For w<=p with mass W0, its relative entropy against p/Q is at most log(Q/W0). This proves the small-subpopulation bound of order A B[1+log(Q/B)], without a moment assumption on the latent p measure.

Pointwise weighted variance gives exactly
Delta J=I_e(b||m)-integral (p b/(p+b))|score p-score b|^2.
The first term costs A B(1+D_b) by a Gaussian posterior entropy bound, and the second costs A B[1+log(Q/B)] by the subpopulation estimate and ordinary Fisher bound for b. This also reconstructs the asymmetric signs.

A qualification was necessary in the initial draft: uncapped n can give J(m,n)=J(m,n+b)=infinity. The revised source defines the absolutely integrable pointwise density increment first and calls it an ordinary difference only when finite. Gaussian m, Cauchy-convolved n and b=m demonstrate why the qualification matters. Actual finite-cap applications have finite Fisher integrals.

The entropy addition identity separates B D_b+B log(B/M) from the binary mixing entropy and -B. The latter is bounded by its mass entropy, yielding the displayed finite value increment. Along common heat, the KL decreases and A decreases. Integrating the finite Fisher increment therefore gives the small-q bound; the finite value defect gives the large-q bound. The split integral has denominator alpha(1-alpha).

## Signed refinement

Binary mixing entropy increases under common heat, while the relative entropy of b against m decreases. Consequently the lower heat-increment bound costs only B[1+log(Q/B)], independently of D_b. This proves the removal upper bound with its actual sign.

The shifted age-kernel order is elementary and exact:
1-exp(-a u)>=a u/(1+a u), a=ell^(-1)-1.
It implies k_h(u+l)<=theta k_ell(u) whenever l>=ell/(1-ell). Thus the actual terminal past is the coarse numerator minus a positive correction of mass O(1/H); this is a measure order using the same births and responses. It is stronger than a mass comparison.

The resulting O(log H/(H ell)) signed removal payment is valid under the stated independent full future Gaussian Gram. The bounded future addition and old-denominator response still have their separate payments. SMH19 is an UPPER heat comparison; it cannot be substituted as an upper bound where chronology uses the negative of that heat difference.

## Application and limits

The application uses the already inspected LAM same-source decomposition and the DHC full-Gram/infinite-clock ordering. The relevant large cap is at most C/(ell H), while the correction mass is O(1/H); mass times logarithm is bounded. Priors remain independent of the auxiliary Gaussian Gram, even when they depend on the actual physical future clock. Neither an empty finite-clock inverse moment nor a frozen original future is used.

SCOPE_CHECKED_AND_NOT_CHECKED: this review covers the algebra, Gaussian estimates, exact shifted-kernel order and their stated inherited-observation application. It does not establish the fine physical Student-current upper bound, a strict entropy recursion, or the target Holder estimate. The separate lag-strip chronology is reviewed separately.
