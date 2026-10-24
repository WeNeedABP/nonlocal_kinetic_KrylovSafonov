# Whole audit of the second-order covector refinement

CANDIDATE_VERSION: complete NCT1–NCT3 in nonlinear_covector_taylor.md, Git blob 8e03e2ac0cbf88b8538a9405305b51ef2710c02a.

REVIEW_MODE_AND_PROVENANCE: Root read the entire frozen candidate, the complete NPO proof, the complete TNG audit and relevant TAB statements, and reconstructed every changed interface on 2026-10-24. The author had discussed the mixed Taylor error and proposed exponent with root before the written review. Root is also the author of TNG. This is a separate written reconstruction with shared context, not a blind review or formal verification.

VERDICT: NO_GAP_FOUND in NCT1–NCT3's stated scope.

The conditional affine phase is exactly a0·V_t+c0+[(Da)^T V_s+grad c]·(X_t-xc), with xc=X_s+delta V_s. Its velocity coefficient is a0, so the lower bound |a0|>=a_* survives even though its spatial coefficient can be arbitrarily large. TAB's clock lower bound is uniform over that spatial coefficient. Coefficients are fixed after conditioning, not frozen in the future actual generator.

Expanding the nonlinear phase leaves (Da DeltaX)·DeltaV in addition to the quadratic spatial remainders. The candidate retains this term. On survival both terminal and starting velocities lie in the bounded comparison region, and exact transport gives |DeltaX|<=delta S, |DeltaV|<=S. Therefore the complete error is at most (RHa+Hc+La)delta S² for delta<=1. No derivative of the rough kernel or time derivative of a,c is used.

The stable conditional maximal tail yields Cdelta L^(-sigma). Substituting L=(r/(C0delta))^(1/2) gives exactly C C0^(sigma/2)delta^(1+sigma/2)r^(-sigma/2). The other error is Cr^(sigma alpha)delta^(-alpha). Balancing gives b2=sigma(2alpha+1)/(2+sigma+2alpha) and kappa2=sigma alpha(1+sigma)/(2+sigma+2alpha). The discarded initial time layer is harmless because b2-kappa2=sigma[1+alpha(1-sigma)]/(2+sigma+2alpha)>0 for alpha<1,sigma<2. Fixed positive terminal margins and the zero-remainder case are handled correctly.

For the C3 phase corollary, a=grad psi and c=psi_t have precisely the spatial derivatives needed; the NPO primitive and conditional restart then apply. Subtracting the older p=1 exponent gives the candidate's positive numerator sigma alpha[1+alpha(1-sigma)], so its stated strict improvement is correct with the same TAB exponent. It does not compare unrelated drift-dependent exponents.

All conclusions concern actual cutoff laws and the specified smooth receiving phases. Arbitrary Borel spacetime sets and arbitrary measurable velocity centers remain outside the theorem. No full-target conclusion is supported by this audit.
