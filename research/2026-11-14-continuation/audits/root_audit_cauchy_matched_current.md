# Root audit: complete Cauchy matched-reference current

Date: 2026-11-14 UTC. Reviewer: /root.
CANDIDATE_VERSION: CMC v1, `65c3baf8dc59f2ad74029af470652c0537c84bd3`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent root algebra and limiting reconstruction of /root/repo_setup's source; not formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED: all frozen-prior countertest statements, including the entire original generator and a positive fixed observation floor in each model. Native fixed-source chronology and the original target are expressly outside the construction.
VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Fragile limiting passage

With d=sigma=1, the joint reference scales as (tau^2 C_x,tau C_v), and its spatial marginal has Cauchy scale b=pi kappa/2. Changing output coordinates y=F/tau^2 preserves homogeneous risk. The actual likelihood after a physical velocity jump w=tau r is exactly CMC9. Its second r derivative has uniform output L1 norm: g_S derivatives are bounded, rho derivatives integrable, Gaussian derivatives integrable at fixed c>0, and every derivative of a shifted velocity factor carries tau. Its large-r L1 mass is uniformly bounded. Thus the complete paired generator has majorant C_c min(r^2,1)|r|^(-2), integrable over all r. This verifies a full-generator L1 limit, not merely weak convergence of priors. Correlation of C_x,C_v causes no problem because the bounds hold after their joint probability average.

The coefficient q_tau is one smooth shared function of x, equal to lambda and Lambda at the specified distinct physical parents. It has no I input. The fixed Gaussian epsilon=c tau^2 is held constant during each model's current differentiation; no moving-noise term is omitted. The finite parents depend on tau only as a sequence of separate frozen experiments.

## Positive coefficient reconstructed

For p_a=(p(. -a)+p(. +a))/2, u_a=1/2+(a^2/8)p''/p+O(a^4). Hence u_a^2=1/4+(a^2/8)p''/p+O(a^4) and its complementary square has the opposite quadratic term. The constant coefficients vanish after integration against L_0p or L_0p_a, each of integral zero. The leading complete current is therefore (a^2/16)(r_1-r_0) int(p''/p)L_0p, with exactly the stated positive sign.

For the Cauchy density, L_0p_b=pi partial_b p_b=(y^2-b^2)/(b^2+y^2)^2. Scaling y=bt gives

    int(p_b''/p_b)L_0p_b
      =2 b^(-3)[3(pi/16)-4(pi/16)+5pi/16]
      =pi/(2b^3)>0.

Relative derivative bounds persist after convolution with a small positive Gaussian. Uniform tightness and the pointwise bound C p justify continuity of the coefficient at c=0. Fixing c>0 first and then a>0 sufficiently small makes the quadratic term dominate the integrable quartic remainder for every fixed nonzero contrast.

Risk tends to a positive value while tau J tends to a positive value. Thus J/R diverges like a positive constant times tau^(-1). The complete large tail was included before this limit, and the weights were included before density/current passage. This rules out a prior-independent structural bounded clock for MSO. It does not supply the native fixed future reward, same-field vanishing work, or actual first-source strip, and therefore does not refute their signed-prefix estimate or the Holder target.
