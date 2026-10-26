# Independent reconstruction of all-clock color replacement and full-stable early Hessian example

CANDIDATE_VERSION: `full_clock_color_replacement_20261026b.md`, blob `ee5580d7671a020f3b6d2cdf5066f05970c1f1c1`; `full_stable_early_hessian_obstruction_20261026b.md`, blob `b46c8173b6f232198efc3c81473b57b946ecec86`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate written reconstruction by `/root`, 26 October 2026, of proofs authored by `/root/clock_hessian`. The parent supplied neither derivation. This is independent-agent LLM scrutiny with shared project context, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete FCR1--8 and FSH1--4 in their stated scalar auxiliary scopes. The original exact target was read. SCB's two-color definitions, TCG3's Schur scaling/negative-moment argument, FCE1--2's coordinate convention/copied covariance, and EHS2's binary prior formulas were inspected. No full-clock version of the whole FCE balance, uniform cutoff passage, local-exit entropy bound, global kinetic contraction, or target Holder estimate is certified.

VERDICT: NO_GAP_FOUND in the specified auxiliary results.

## FCR: fragile calculations reconstructed

For A_h distributed as h^(1/alpha)A_1, integrating 1/(rho+A_h) over all h gives C rho^(alpha-1), while truncating at H gives H/rho. TCG3's lower bound by a multiple of the minimum of two separated stable clock masses supplies every required negative moment. Integrating the minimum over rho gives the stated H log(1+q^alpha/H) upper bound; the small-q regime really has q^alpha behavior and is not replaced by q.

The weighted tail rearrangement is exact: for a size statistic with tail at most A/z, the measure e dmu has tail at most min(G,A/z). Layer cake for log(1+Z/H), split at log(1+A/(HG)), leaves (A/H)log(1+HG/A)<=G. The resulting function of G is increasing and concave. This justifies occupation averaging including the stopped part filled by zero.

The instantaneous-color receiving kernel needs a separate calculation. With H=1, its inner rho integral is at most C/s below s=1 and C s^(-1-alpha)log(e+s) above. Substitution z=w^2/s gives the large-w exponent |w|^(-1-2alpha), with integrable z^(alpha-1/2)|log z| at zero. Restoring H gives exactly C H |w|^(-1-sigma)log(1+|w|^sigma/H). Applying the ORIGINAL kernel's lower stable bound then permits the second rearrangement. Oddness and the frozen derivative bounds ensure the Gaussian density upper bound even for q-dependent maps. No regularity of the receiving observable is used in these two estimates.

For the lower example, f_R vanishes throughout |v|<=R/4. On q in [R^2,2R^2], the mean terminal color is bounded below, so Jensen gives a squared martingale-color lower bound at every intermediate s. Restricting h to [H/2,H] and to a positive-probability upper bound on the copied Schur complement yields H log(1+q/H^(1/alpha)). Integrating this q annulus gives H R^-sigma log(R^sigma/H). Stable maximal estimates ensure the same order on actual occupation. Source and energy are O(R^-sigma) by exact stable scaling. This verifies the logarithmic necessity in the stated broad class; it is not an irregularity example.

## FSH: full jumps and conditional continuity reconstructed

For the multiplicative scalar jump map c(y)B_q, the small-q compensated L2 construction is justified by integral_0^1 q nu(dq)<infinity and the global Lipschitz coefficient; the finite q>1 part is interlaced and localized without assuming a second moment. Gaussian mixing gives c(y)^sigma times the full symmetric stable generator, with zero compensation drift by symmetry. For F(r,y,v)=g(y-rv), its transport derivative is zero and the stable generator and energy scale exactly as r^sigma. Mapping back to target coordinates uses f(t,x,v)=F(t_star-t,-x,v), as in FCE1. These are bounded-source classical observables; no microscopic or large-jump deletion is hidden.

At r=0, the binary posterior logit w has density proportional to cosh(w/2)exp[-(w-k)^2/(2D)] with k=log(pi/(1-pi))<0. The function m^2(1-m)^2(1-2m) is odd and negative for w>0, while this density is larger at -w than w. Pairing the two half-lines proves strict positivity. The copied covariance's negative off-diagonal entry makes the vertical logit coefficient nonzero. Continuity and the uniform score bound allow selection of a fixed small early fraction with positive averaged current.

The infinite-activity extension does not use a nonexistent no-jump event. The conditional joint law of (Z_r,Z_0) gives E beta(P_r,P_0)<=E min(2,|Z_r-Z_0|)->0. For each fixed external positive Gaussian, convolution and its first two velocity derivatives converge pointwise under the indicated joint hidden-law convergence. Positivity controls quotients on compact observation sets. The tail estimate

    integral_A p |m_vv| <=2 E[|S_2|1_A]+4 E[S_1^2 1_A]

follows from p m_vv=q_vv-m p_vv-2p_v m_v and conditional Cauchy--Schwarz. Independence of the external Gaussian and tightness of the hidden states make these tails uniformly integrable. Thus compact convergence upgrades to convergence of the Hessian current. The lower external vertical conditional variance gives a uniform total bound, permitting integration over copied covariance and annulus parameters. The actual conditional-prior convergence then implies Phi_r->Phi_0>0.

The resulting cT current exceeds any fixed multiple of the specified energy/source-only terms, which are O(T^(1+sigma/2)). Initial entropy, the complete signed interval current, later ages, and exit terms are explicitly NOT removed. Accordingly this refutes only the stated early-current shortcut.

ISSUES: No material defect found. The lower-bound source norm depends on R in FCR7 as stated; the FSH horizon comparison is an auxiliary whole-space process comparison, with its local target coordinate mapping given above. Neither should be promoted to a full-target counterexample or a closed entropy estimate.

SOURCE_AND_HYPOTHESIS_CHECKS: Stable integrals require 0<sigma<2 (equivalently 0<alpha<1); receiving density bounds use strict l>0; FCR uses bounded colors and the original lower kernel bound; FSH uses one smooth bounded positive coefficient and a nonconstant initial binary prior. These premises were retained throughout.
