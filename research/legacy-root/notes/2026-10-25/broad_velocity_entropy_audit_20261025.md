# Review of broad velocity observation and projected entropy

CANDIDATE_VERSION: broad_velocity_entropy_20261025.md, Git blob52a8dacef07964e6cc3842f35a60d5e8481bf3bd.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate LLM worker `/root/signed_flux`, 2026-10-25. The reviewer read the entire frozen candidate and reconstructed all three calculations. The reviewer shares the project context and had independently explored related Gaussian conditional-entropy identities before receiving the candidate. This is additional mathematical scrutiny, not a formal certificate or an external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: BVE1's finite-second-moment observation lemma, BVE2's exact cross-flux identity and bound, and BVE3's correlated-shear cancellation. No forward process construction, uniform occupation bound, entropy closure, or target Holder estimate is asserted or reviewed.

VERDICT: NO_GAP_FOUND.

## Reconstruction of BVE1

Write q_x=G_L*nu_x. For each fixed x with finite conditional second moment, the joint relative-entropy mixture inequality gives

    0<=D(q_x|G_L)<=E_(nu_x)U^2/(2L).

The right side is integrable against m(x)dx, because spatial convolution preserves the original second velocity moment. Since E_(q_x)V^2=L+E_(nu_x)U^2,

    integral q_x log G_L
       =-(1/2)log(2 pi L)-1/2-E_(nu_x)U^2/(2L).

Substitution in D(q_x|G_L)=H(q_x)-integral q_x log G_L gives precisely the displayed renormalization in BVE1. Integrating in x and using H(p_L)=H(m)+integral m H(q_x) proves both inequalities. The finite upper bound for relative entropy and the finite second moment also give finite entropy; no prior density is needed. The spatial torus with a positive smooth convolution kernel ensures finite H(m). The restriction concerning full stable laws is correctly retained: a finite second moment is not silently available for an un-killed stable law.

## Reconstruction of BVE2

Differentiation under the Gaussian mixture gives

    L partial_v p_L =-v p_L+p_L E[U|x,V=v].

Multiplying by p_x/p and integrating gives BVE2.1, since integral v p_x vanishes on the torus. This cancellation is justified by the finite first velocity moment and the bounded logarithmic spatial derivative of the positive smooth torus convolution kernel. Conditional Jensen yields integral p_L Ubar^2<=M2. Cauchy--Schwarz then gives BVE2.2. Fisher contraction in the spatial convolution gives F_x(p_L)<=integral |phi'|^2/phi<infinity, so the products are integrable. There is no claimed large-L derivative limit; the candidate explicitly labels the projected compression discussion as formal motivation only.

## Most fragile step reconstructed: BVE3's exact cancellation

For the stated correlated observation,

    y=x+h v=X+hU+zeta,
    v=U+eta.

Thus (y,v) is the independent product-Gaussian observation of the predictor pair (X+hU,U), with the same velocity second-moment bound. The torus shear (x,v)->(x+hv,v) preserves volume. Differentiation gives p_x=q_y and p_v=h q_y+q_v, hence

    I_xv(p)=h I_xx(p)+integral q_y q_v/q.

The covariance is indeed Sigma_xv=-hL and Sigma_vv=L. Direct Gaussian integration by parts in the transport commutator gives hL p_xx-L p_xv. Its contribution to H'(p) is -hL I_xx(p)+L I_xv(p), so its contribution to the negative entropy derivative is

    hL I_xx(p)-L I_xv(p)=-L integral q_y q_v/q.

The sign and the factor h are therefore correct. The positive term cannot be kept while replacing I_xv(p) by the product-coordinate cross term: that would omit exactly h I_xx(p). Wrapped spatial Gaussians on the torus give the same differentiation identities and avoid boundary terms. The result leaves open an auxiliary-flow argument with additional covariance derivatives, exactly as the candidate states.

SOURCE_AND_HYPOTHESIS_CHECKS: The proof uses Gaussian differentiation, the finite-measure log-sum inequality, the entropy chain rule, conditional Jensen, Cauchy--Schwarz, and the volume-preserving shear, all explicitly reconstructed here. No uninspected external theorem is load-bearing. All moment, smoothing, torus, and normalization qualifications in the candidate are necessary or sufficient as stated.

ISSUES: No material gap found in the three auxiliary claims. This verdict has no implication that the full research target is resolved.
