# Independent audit of the near-local exact-target chain

Reviewer: assignment_coupling. This review reconstructs the arguments in the three source notes below rather than inferring their validity from their existing audits. The reviewer did not author those arguments. A representative clarification identified during this review is recorded in ANC3.

Frozen sources reviewed:

* `local_kinetic_viscosity_pucci_bridge_20261026b.md` (VP), Git `04ffb067a9eeee263f6c70ec7e6af0c090d9b868`.
* `near_local_weighted_holder_blowup_20261026b.md` (NLB), Git `2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879`, including the essential-norm representative clarification requested in this review. The earlier reviewed version was `641f2d21c126dde9c3f0aaaec72cc231fbc869b4`.
* `near_local_exact_target_corollary_20261026b.md` (NTC), Git `bb2b49a6f8421da2b1f8f40affb84e95fa748009`.

**Verdict: `NO_GAP_FOUND`**, with the essential-norm representative clarification now incorporated in the frozen NLB source. The conclusion is a proper partial theorem: all dimensions and arbitrary fixed ellipticity contrast, but only orders sufficiently close to two. The all-order saved target remains open. NTC's input list names the prior NLB hash; the only subsequent change relevant here makes the representative convention explicit and leaves its argument intact.

## ANC1. External input and viscosity extension

I checked the primary full text of [Hao--Zhang, arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1), specifically the uniform diffusion occupation estimates in Theorems 2.8/2.10, the link/hitting geometry of Definition 2.11 and Lemmas 2.12--2.14, and the complete geometric level-set proof in Lemma 4.4 and Theorem 4.5. The occupation estimate is uniform over progressively measurable uniformly elliptic diffusion matrices, with a sufficiently large finite exponent (one may take (p>1+2d)); the application has zero drift. The source's PDE regularity statements concern strong solutions. VP supplies an additional viscosity argument and does not silently invoke a strong-solution estimate for a viscosity limit. The source's probabilistic estimates and ink-spots theorem remain named external dependencies; this audit does not independently reprove that paper.

The left group law in VP2 gives

\[
 y\circ z^{-1}=(y_t-t,y_x-x-t(y_v-v),y_v-v).
\]

Left pullback commutes with both (T=\partial_t+v\cdot\nabla_x) and (D_v). At a minimizer of the inf convolution, a lower test transfers to a fixed left translate of the original supersolution. Thus the viscosity inequality is preserved with the stated orientation. The minimizing shifts are (O(\sqrt\epsilon)), ensuring local uniform convergence. For fixed (y), the penalty has a uniformly bounded upper Euclidean Hessian on compact sets; the infimum is therefore semiconcave in all variables.

At an Alexandrov point, the quadratic expansion with a small negative quadratic correction is a legitimate lower test. This yields the Pucci inequality almost everywhere. The distributional Hessian of the semiconcave function has a negative-semidefinite singular part. Differentiation of its matrix-valued measure gives almost-everywhere convergence of the mollified Hessian to the Alexandrov Hessian. Its positive eigenvalues remain bounded above, while the first derivatives remain bounded. Consequently the positive residual

\[
 [T u_\delta+\mathcal P^-(D_v^2u_\delta)]_+
\]

tends to zero in every finite local (L^p). This reasoning does not require full Hessian (L^p) convergence, an erroneous Jensen direction, or commutation of the nonlinear operator with convolution.

The smooth matrix selector in VP3 has eigenvalue

\[
 \lambda+\frac{\Lambda-\lambda}{2}
 \left(1-\frac{h}{\sqrt{h^2+\tau^2}}\right)
\]

on an eigenvector of (H). Its scalar excess above the minimizing Pucci contribution is nonnegative and at most ((\Lambda-\lambda)\tau/2). Summing proves the stated bound. A smooth global elliptic extension admits a nonexplosive diffusion, for example with velocity coefficient ((2A)^{1/2}), whose generator is (T+A:D_v^2).

Stopped Ito bounds the supersolution from below by its value on the hit set minus the positive residual occupation. Nonnegativity discards the remaining exit contribution. The uniform Krylov bound makes the residual error vanish independently of the selected smooth coefficient. The limits are taken with the semiconcavity parameter fixed first. No limiting Borel feedback or limiting diffusion is needed.

The transferred double-ball and critical-density inequalities suffice for the subsequent geometric proof. For a Pucci-class function of outer oscillation (D), both (u-m) and (M-u) are nonnegative lower supersolutions. One of them exceeds (D/2) on at least half the later test cylinder. Weak Harnack therefore raises its infimum on the earlier cylinder by

\[
 cD,\qquad c=2^{-1-1/p_0}/C_0,
\]

giving the claimed oscillation contraction without requiring one common linear coefficient for the two signs.

## ANC2. One-sided time geometry

I checked this point separately because an interior estimate with a fixed future margin would not imply the ancient Liouville input needed in NLB.

With the source's level-set integer (m), move the final early cylinder to ([-S-1,-S]\times B_1\times B_1), (S\ge m+10). The initial critical-density starts occur at times at least (-2), the backward-stack starts at least (-m-2), and the dyadic starts satisfy

\[
 t_z+r^2-2(r2^j)^2>-9
\]

because the last expanded scale is below two. The final link starts no earlier than (-S-1). Its target has bounded diameter, a fixed interior radius, and a positive structural gap from the moved earlier cylinder. The source link estimate remains applicable with constants depending on structural (S).

Every actual process used in these estimates has deterministic increasing time. Intersecting each outer domain with (t>-S-1-\eta) therefore leaves its hitting and exit events unchanged. This is an equality of the relevant probabilities, not a claim that the geometric clearance from the new lower boundary stays fixed. Hence its constants are uniform in (eta). Approximation parameters are sent to zero before (eta).

For oscillation normalization one first takes extrema on the outer forward box plus the small earlier strip, so nonnegativity really holds where the approximation is performed. Compact continuity then removes that strip. Translation gives contraction from (E_A) to (E_1) with the same earliest time. Iteration yields exponent (-\log(1-c)/\log A>0). Growth strictly below this exponent forces constancy on each fixed forward box as the outer radius tends to infinity. The map (u(t,x,v)=f(-t,-x,v)) transforms the ancient forward-parabolic Pucci inequalities to this orientation and preserves kinetic growth. Fixed Galilean base shifts add at most (O(R^2)) spatial displacement inside boxes of spatial radius (O(R^3)). Continuity covers the finite cap.

## ANC3. Essential norms and weighted compactness

The original target uses essential norms. To justify the pointwise whole-velocity bound used in NLB4, replace each exterior representative by its clipping to the original essential (L^\infty) bound. On the classical interior it is already within that bound by continuity, so the function and all derivatives there are unchanged. The replacement changes only a joint Lebesgue-null exterior set. Receiving-variable Fubini shows that the nonlocal integral is unchanged for almost every source point, since velocity translation sends receiving-null slices to increment-null sets. Thus the same equation with the same essential source bound holds almost everywhere. NLB5 expressly permits this formulation and extends the continuous truncated extremal inequality to test contacts. No prescribed exceptional value of the exterior representative is used. This is a clarification of representatives, not an additional regularity hypothesis or a pointwise replacement of the requested essential norm by a larger norm.

The symmetric kinetic quasi-distance has a uniform quasi-triangle constant for (sigma) in a fixed interval ([sigma_*,2]), (sigma_*>1). Concatenating central spatial increments introduces only time-increment times velocity-increment cross terms, with the required homogeneous degree (1+sigma). The distance to the complement of (E=(-2,\infty)\times B_2\times B_2) deliberately omits the top-time boundary. The local weight comparison follows directly from the quasi-triangle inequality.

The weighted seminorm is finite for every individual classical solution using compact first-derivative bounds, but those bounds never supply uniform compactness. A half-maximizing pair instead gives

\[
 A_n\ge\tfrac12 M_n(r_n/b_n)^\alpha,
 \qquad r_n/b_n\longrightarrow0.
\]

Centering at its later time keeps every backward rescaled point within the physical time domain. On radius (R_n=c b_n/r_n\to\infty), the original weights remain comparable to (b_n). The definition of (M_n), divided by the displayed lower bound for (A_n), supplies a uniform (C^\alpha_{\ell,\sigma_n}) bound on each expanding region. This is the source of compactness, so the contradiction proof does not assume its desired estimate.

The exact Galilean dilation gives a rescaled source bounded by (r_n^{\sigma_n}/A_n\le2/M_n\to0). The varying distances converge locally to (d_2) and have a common Euclidean (alpha/3) modulus on compact sets. The nonzero rescaled pair survives in the limit, possibly at top time zero. Thus the limit is nonconstant, continuous through its cap, and has global kinetic growth of order (alpha).

## ANC4. Tails and local viscosity limit

The growth estimate only holds up to (c_1R_n), so the far tail requires a separate check. For each fixed receiving radius (eta>0), the normalized exterior action is bounded by

\[
 C(2-\sigma_n)\int_\eta^{c_1R_n}(1+r^\alpha)r^{-1-\sigma_n}\,dr
 +C(2-\sigma_n)A_n^{-1}R_n^{-\sigma_n}.
\]

The first term tends to zero because (sigma_*>alpha). The pair normalization bounds the second by

\[
 \frac{C(2-\sigma_n)}{M_n}R_n^{\alpha-\sigma_n}\longrightarrow0.
\]

Thus division by the possibly small (A_n) creates no hidden tail forcing. These bounds are uniform for test centers in a fixed compact set. All original receiving points retain the same admitted physical time and position; the whole-velocity strip supplies the required values.

At an upper test contact, classicality and the maximum relation give the upper nonlocal extremal inequality with the test inserted in a fixed small velocity ball. If the equation only holds almost everywhere after ANC3, first use the uniform absolute outer-tail bound; the remaining transport derivative and inner classical extremal integral are continuous. Their inequality extends to all nearby points and hence to the selected contact. The lower-contact argument is identical with reversed inequalities. There is no coefficient compactness premise.

Taking (n\to\infty) and then shrinking the test radius yields the angular extrema

\[
 \tfrac12\int_{S^{d-1}}
 [\Lambda(\theta^TH\theta)^+-\lambda(\theta^TH\theta)^-],d\theta
\]

and its lower counterpart. Their matrices (A=\frac12\int a(\theta)\theta\theta^T,d\theta) lie between (c_d\lambda I) and (c_d\Lambda I), (c_d=|S^{d-1}|/(2d)). Weakening to the full Pucci sandwich is in the correct direction. No equality of the angular and full matrix classes is asserted. VP's ancient Liouville result now contradicts the surviving unit oscillation and establishes the normalized near-local estimate.

## ANC5. Exact original normalization and scope

For (
ho=1/16), (a=(2-sigma)
ho^sigma), and (sigma>1), one has (a\le1/16). The transformation in NTC maps the normalized equation neighborhood into the original equation region: time remains above (1/2-3/16), position has norm below (1/2+3a/2+3a\rho<1), and velocity has norm below (1/2+3\rho<1). Its entire receiving velocity strip remains inside the original boundedness domain.

The transformed transport is exactly (aTf), and velocity-increment scaling gives (a\rho^{-\sigma}=2-sigma). The dimensionless transformed kernel has the same bounds and increment evenness. No regularity or source--receiver symmetry is introduced.

Using the later point of a sufficiently close target pair as center puts both transformed points in the normalized core. The exact central spatial difference is

\[
 \frac{\Delta x-\frac12\Delta t(v+v')}{a\rho}.
\]

The kinetic estimate therefore gives Euclidean exponent (alpha/(1+sigma)), and hence the smaller uniform exponent (alpha/3). Constants may depend on the fixed (sigma=2s), exactly as permitted by the saved target. Large pair distances use the essential boundedness together with interior continuity. Taking caps strictly below the original final time and then their supremum avoids assuming derivative bounds at that final time.

The supported conclusion is: for each (d\ge1) and fixed (0<\lambda\le\Lambda), some (\bar s<1) exists such that the exact saved estimate holds for (\bar s<s<1). The threshold is existential and contrast dependent. This is neither a theorem for every (s\in(0,1)) nor a counterexample at lower orders.
