# Independent audit of PSC and its bounded-shear extension SAO

Date: 2026-11-09. Reviewer: /root/paired_trace.

Verdict: **NO_GAP_FOUND in the written actual-selector identities and their stated restricted occupation conclusions.** This is an independent mathematical review, not formal verification and not a resolution of the unrestricted target.

## 1. Exact reviewed versions

Both sources were read completely and their Git blob identities were verified before this audit:

- PSC: `../notes/actual_proximal_shear_covariance.md`, blob `bc2b2605cce1decbf737a4c9561fc2789debd7e5`.
- SAO: `../notes/transport_aligned_saddle_actual_occupation.md`, blob `449fc05319ae611154f029e2078d4925fbb7b1f9`.

The TAS input identified in SAO is `../notes/transport_aligned_saddle_fan_curvature_obstruction.md`, blob `48975e8b05bb4e0d80439146d27d3e27dba9b5bb`. That construction has a separate root audit requested; this review checks the new actual-minimizer/occupation argument, rather than presenting the reviewer's own TAS derivation as an independent audit of TAS.

## 2. PSC's quadratic identity is exact

Set gamma=2b/(A+2b). In PSC3 the kinetic argument satisfies

    x+gamma t z-t(v+gamma z)=x-tv.

The coefficient of v dot z in the two quadratic terms is A gamma+2b(gamma-1)=0. Their remaining cross term is 2b(1-gamma)c dot z, and their z-squared coefficient is

    A gamma^2/2+b(gamma-1)^2=b(1-gamma).

This reproduces PSC3 with the stated sign and constant. In particular the center is shifted by z while the velocity is shifted by gamma z; replacing either shift by the other would be incorrect when A>0.

## 3. The localization covers every global competitor

From h>=0 and D<=H, every base global minimizer lies in B_(M+sqrt(H/b)). Its translate by gamma z is in the quadratic core under PSC4 and gives the shifted objective the upper bound H+K_R.

Nonnegativity of the ORIGINAL full profile then confines every shifted global minimizer to B_(M+R+sqrt((H+K_R)/b)). PSC4 puts that entire ball, and every back-translate by gamma z, inside the same core. Applying PSC3 in both directions proves the equality of global minima and the translation of the entire minimizing set. The proof does not discard remote competitors or assume that a local critical point is the global minimizer.

The possibility that the additive constant in PSC3 is negative is harmless: the stated localization bounds its absolute value from above by K_R, while nonnegativity of the actual objective enforces nonnegative minimum values automatically.

The actual policy qualification is essential and correctly stated. A leftmost choice in one dimension, or the successive coordinate-minimum choice on compact minimizer sets in higher dimension, commutes with translations. With the continuous/coercive minimizing problem and the stated Borel choice, the policy is causal and measurable. Arbitrarily inconsistent tied-winner choices across offsets are excluded by the theorem, not silently identified.

## 4. The Euler-family calculation requires no minimizer derivatives

At time zero all positions agree because the shear coefficient is gamma t. If X_k^z=X_k^0+gamma t_k z, PSC5 and the canonical policy give V_k^z=V_k^0+gamma z. The next ACTUAL Euler flight gives

    X_(k+1)^z=X_(k+1)^0+gamma t_(k+1) z.

The same equality holds throughout each straight interpolation interval. It is an exact finite-mesh identity and therefore persists in every coherent joint limit with the common family and its event mark retained. This does not require strong convexity, uniqueness, differentiation through a tie, or an area-formula passage for a limiting monotone map.

The common-event restriction is legitimate. Before conditioning, every selector uses only the revealed center history and current state. The base-height event is a function of the common residual history, independent of the additional uniformly sampled offset. It is used to restrict an already constructed family. The source explicitly rules out separately freezing offsets and requires all shifted positions to remain in the original comparison/source region on the retained event.

PSC7 follows by differentiating the exact graph translation only where that graph is differentiable. It is not used to prove the nonsmooth identity and does not add a hidden differentiability premise.

## 5. The density and two-color constants check

For a fixed common residual history and t>0, the map from uniform z in B_R to X_t^0+gamma t z has Jacobian (gamma t)^d. This yields PSC8 exactly.

On either base event, the base velocity bound implies |X_t^{i,0}|<=|x_i|+T L_0. Thus the stated strict condition on gamma T_0 R places the SAME B_J inside both offset images for every t in [T_0,T]. The common event has probability at least p, and (gamma t)^(-d)>=(gamma T)^(-d). These facts give exactly the constant in PSC9. The shifted height cap H+K_R comes from the original global-minimum identity, not a transfer of an L1 height budget to another law.

The source-paid application remains conditional on NSE/NEL's own hypotheses, a uniformly controlled initial base height, original source and receiving regions, and a coherent native passage. The parameter order H,M, then R, then verification of the GIVEN V_* and spatial region is retained. There is no assertion that an arbitrary prescribed profile can enlarge its quadratic core or that arbitrary native profiles belong to PSC1.

For the tail example, one can choose a smooth patched radial power with |D^2 phi(v)|<=C< v>^(eta-2) outside the fixed patch, eta<min(1,sigma). Splitting small and large increments verifies the claimed uniform full absolute collision bound. The existence of such a chosen baseline is sufficient; growth comparability without derivative control is not being used as a general theorem about every smooth tail. The bounded C^beta examples, beta>sigma, have the displayed second-difference bound and zero transport of F_n(x-tv), so their full-source compatibility calculation is valid.

## 6. SAO removes the unnecessary coercivity of the bounded profile

For h(t,x,v)=F(t,x-tv), with m<=F<=M_*, the quadratic objective is continuous and coercive even though h need not be. The exact shift

    (x,c,v)->(x+t z,c+z,v+z)

leaves both terms in that objective unchanged globally. Therefore SAO1 is an equality of global minimizer sets and heights, without PSC's local-core requirement. The same actual Euler induction gives SAO2.

The original competitor v=c yields D<=M_*, while h>=m gives

    b|V-C|^2<=D-m<=M_*-m.

This verifies SAO3 without any source estimate or tail replacement.

For TAS, the bounded profile is exactly F_±(y)=M±phi_e(-y/4), with m=1 and M_*=2M-1. The original coefficients and full receiving values have not been changed by the selector construction.

## 7. SAO's original-domain event and occupation bound check

The displayed choice b>=16(M_*-m)/R^2 makes delta_b<=R/4. On the Brownian event sup|sqrt(2)B|<=R/4, each base velocity has magnitude at most R/2, and hence |X_t^0|<=tR/2. Exact covariance then bounds every offset velocity by 3R/2 and every offset position by 3tR/2. With R<1/8 and T<=1 these lie strictly inside the original source velocity and spatial balls. No exit has been suppressed.

The Brownian small-ball event has positive probability independent of e and is independent of the sampled offset. The conditional image ball B_(tR)(X_t^0) contains B_(tR/2)(0), hence contains the fixed B_J with J=T_0R/4. The density is 1/(|B_R|t^d), so integrating the common event gives SAO4 with the stated lower constant p/(|B_R|T^d). All heights remain at most M_* by the global original competitor bound.

The finite-index measure domination is quantitative and passes to coherent retained occupations. This is stronger than mere support overlap and does not assert that all tied-winner policies have the same law.

## 8. Surviving scope and exact open point

PSC and SAO prove actual proximal communication for specified shear-covariant classes. SAO correctly reconciles that communication with TAS's diverging curvature on a DIFFERENT straight receiver fan. It does not assign a selected-law curvature budget to the latter fan and does not make a target counterexample claim.

The unrestricted missing implication remains a source-paid replacement for exact shear covariance under arbitrary physical position dependence. Neither the original source alone, a bounded ordinary flight variation, nor the absolute fan cost ruled out by TAS has been shown to provide it.

No source file or historical argument was modified by this review.
