# Independent audit of the coefficient-bit Gaussian score countertest

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Target: BSC27 version 1,
`../notes/alternative_coefficient_bit_score_gaussian_overlap_countertest.md`,
frozen blob `e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f`.

**Finding: NO_GAP_FOUND for the stated static countertest.**

I read the complete note and independently reconstructed the overlap
change of variables, beta integrals, signs, positive constants, and
balanced compact-support extension. This does not establish a native
positive-age or target counterexample, and the note states that limit.

## 1. Exact two-atom posterior and overlap measure

The logarithm of P_1/P_0 is L(y-hL), so u is the stated logistic
function, u'=L U, and g=L u-y. Substitution
y=hL+logit(u)/L gives BSC3. Also P U=P_0 u and
dy=du/(L U), which yields exactly

    P U dy=Z_L exp[-logit(u)^2/(2L^2)]
                        u^(-h)(1-u)^(h-1)du.

For 0<h<1 its beta weight is integrable. The exponential factor is
at most one. The bounded rational coefficient functions and their
products with U logit(u) are integrable under that weight. Thus all
dominated-convergence passages used in Sections 1--2 are valid.

## 2. Physical current and heat calculation

Using C=Delta U,

    C'+Cg=Delta U[L(1-u-h)-logit(u)/L].

Substitution into the complete BCV9 current gives BSC5. The beta
mean of U is h(1-h)/2, so its leading limit is BSC6. The logit
term divided by B L^2 vanishes by the preceding integrability.

For any displayed potential F, the common-heat formula is exactly
-partial_tau int P F(u)=int P F''(u)(u')^2. Put
v(u)=u^(1-h)(1-u)^h. Direct differentiation gives
v''=-h(1-h)u^(-h)(1-u)^(h-1)/U. The conditions F=O(U^2)
and F in C2 make both integration-by-parts boundary terms zero.
This proves BSC7 without differentiating an asymptotic limit.

The substitution t=u/(1-u) gives

    E_beta[1/(a_0+Delta u)]=a_0^(-h)a_1^(h-1).

Polynomial division of Delta^2 U/A then gives BSC8--9, including
the reversed arithmetic weights relative to A_h. Partial fractions
give b Psi_b=(Psi_A+Psi_(2b-A))/2. The full residual limit BSC11
therefore has exactly the displayed sign.

## 3. Positivity and the claimed failure

For a_0=1,a_1=100,h=0.9,theta=1/8, the physical coefficient is
A_h=10.9. The inequality 100^0.9<64 gives

    V(1,100;0.9)/2-A_h+theta
       >13.05-10.9+0.125>0.

The complementary V is nonnegative by weighted arithmetic-geometric
mean, so the coefficient-bit residual is positive as well. This is
an analytic strictly positive bound independent of numerical rounding.
The coefficient bounds and theta are fixed, b=300 is at least
3Lambda, and the original Gaussian leverage equals one. Hence the
residual divided by kappa B grows like a positive multiple of L^2.
No structural constant C_* can supply BSC1 or its Psi_A/2 variant.

## 4. Balanced colors and fixed compact latent support

Adding the tag-1 atom at -4L preserves A=a_0+Delta u and C=Delta U.
The new color-1 posterior mean lies between -4L and L, so
|u'|<=4L U and |g|<=4L+|y|. Both heat and current integrands are
bounded by a fixed polynomial in L,|y| times the ambiguity mass.

More explicitly, expressions such as P U^2(u'/U)^2 are homogeneous
rational functions of the three nonnegative Gaussian component
densities, with denominator a power of their sum. After normalizing
that sum to one, their derivatives with respect to an added component
are bounded by a fixed polynomial in L,|y|. Thus on y>=-L the added
component changes the primary integrals by at most a polynomial
times its Gaussian tail beyond distance 3L, which is negligible
relative to L^-1 exp(-0.405L^2).

On y<-L the original rare right component has mass
O(exp(-2.4L^2)), while the new overlap is bounded by the Gaussian
Hellinger integral exp(-2L^2). Polynomial moments of that Hellinger
Gaussian remain only polynomial in L. This proves the stated
negligibility of the complementary region for every leading ratio.
The primary pair is merely multiplied by (1+epsilon_L)/2 relative
to Section 1; homogeneity leaves all ratios unchanged.

Finally v_new=v_old/L sends the latent set to {-4,0,1}, the Gaussian
variance to L^-2, and the leverage to L^2. Both physical current and
unit-direction heat derivative gain the same factor L^2, while B
is unchanged. The normalized residual still grows as L^2. Both color
masses are exactly one half and all latent moments are now uniformly
bounded, as claimed.

## 5. Scope and next obligation

This disproves precisely the static completion with a +C_* kappa B
remainder for the Brier coefficient-bit potential, and the stated
positive-PA half-potential variant. Positive Gaussian-mixture
semiconvexity of both coefficient channels does not imply that
completion. It does not contradict BCV's exact identities, BCC's
explicitly no-score square, or the positive-channel orientation of
MCO. No complete original-color positive-age chronology has been
constructed here. A different entropy/potential or a genuinely
native additional hypothesis remains open.
