# Independent audit of projected occupation and slab-only obstructions

CANDIDATE_VERSION:

- `averaging_probe.md`, whole-file Git blob `4f11e8a0970433da58810c17ad0a5ed2713cc84f`.
- SHA-256: `27ee287ce8c14c797e9b749277e92cb53019a993e1847ede71ee93bbfe4a165b`.
- The entire candidate, including AP1, AP1a, AP2, AP3, and the stated limitations, was read. The exact target and research procedure had already been read in this continuous reviewer session.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:

Manual review by the separate `/root/invariant_audit` worker. The reviewer reconstructed the test-function identity, its extension beyond compact support, the measure-theoretic approximation, the weak-Lp conclusion, and both Cantor-measure obstructions. The author's status labels and the parent's preliminary assessment were not used as evidence. No external theorem lookup, numerical calculation, or formal proof assistant was used. This is written mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:

Checked AP1 under its explicitly assumed velocity-slab occupation estimate, for positive finite weak forward measures with the stated endpoint traces, a finite signed source, and a nonnegative increment-even jump kernel satisfying the stated upper bound. Checked all fixed projections `e dot x - a t`, uniformity in the fixed pair `(e,a)` when the slab constants are uniform, the extension to every Borel spatial set, and AP1a's absolute continuity and weak-Lp conclusion. Checked AP2's one-dimensional spacetime obstruction and its smooth-density approximation, and AP3's higher-dimensional full-spatial-marginal obstruction.

Not checked here: a proof of the slab hypothesis from ellipticity; `velocity_slab.md` is a possible independent source of that hypothesis, not a hidden premise discharged by this audit. No estimate for arbitrary spacetime sets is proved by AP1. AP2 and AP3 have zero diffusion and are not counterexamples to the exact target or to a statement that retains the full lower ellipticity structure. This audit does not establish or refute the target Holder estimate.

VERDICT: **NO_GAP_FOUND in AP1/AP1a and in the explicitly restricted AP2/AP3 obstructions.**

ISSUES:

1. No material gap or required repair was found.
2. The extension to noncompact tests genuinely needs the coupled velocity-radius `N` and spatial-radius `N^2` cutoffs; dropping the velocity cutoff first would leave an uncontrolled transport term in the absence of moments. The candidate keeps the required coupling. The full argument is reconstructed below.
3. The approximation of measurable sets must use compact subsets of open sets and measure regularity. Mere convergence in Lebesgue measure of smooth approximations would not suffice before absolute continuity is known. The candidate uses the correct compact/open method; the details below make this explicit.
4. The weak-Lp estimate uses the set bound only once superlevel sets have Lebesgue measure at most one. This follows from the total mass at sufficiently high levels. The low levels are controlled separately by mass. The phrase “for sufficiently large L” in AP1a covers exactly this requirement.
5. The ordinary meaning of “jump kernel” includes nonnegativity, so the upper bound is read as `0<=K<=Lambda |w|^{-d-sigma}`. A one-sided upper bound on an arbitrarily signed kernel would not suffice. This is consistent with the candidate's target-kernel convention.
6. Preserve the scope distinction: AP1 controls a fixed spatial set after integration in time, or a fixed affine moving projection. AP2 concerns spatial sections that vary with time, and AP3 concerns full spatial sets in dimension two. Neither example contradicts AP1.

MOST_FRAGILE_STEP_RECONSTRUCTED:

The noncompact reciprocal-velocity test is admissible without any first velocity moment: the transport error from a radius-`N^2` spatial cutoff is supported where a radius-`N` velocity cutoff bounds the speed, and is therefore `O(1/N)`. Collision terms have an integrable centered-difference bound independent of `N` at fixed `r`. This establishes the global weak identity. Its test bound then extends to arbitrary Borel sets without presupposing absolute continuity, yielding an actual density and weak-Lp control.

SOURCE_AND_HYPOTHESIS_CHECKS:

The proof uses the stipulated weak equation and slab bound, elementary Taylor estimates for centered jump differences, dominated convergence for finite measures, regularity of finite Borel measures on Euclidean space, the Radon-Nikodym theorem, the layer-cake formula, and elementary properties of the Cantor probability. The sign, boundedness, measurability, endpoint, and integrability conditions needed at each use are supplied or verified below. No outside regularity or averaging theorem is invoked.

## 1. The test and its generator bounds

Fix a unit vector `e`, a real number `a`, and `0<r<=1/2`. Let `chi` be the fixed smooth even cutoff in the candidate and put

\[
g_r(y)=\frac{\chi(y/r)}{y},\qquad
G_r(v)=g_r(e\cdot v-a).
\]

The zero neighborhood in `chi` makes `g_r` smooth across zero. Its exact scaling is `g_r(y)=r^{-1}g_1(y/r)`. In particular,

\[
\|g_r\|_\infty\le C r^{-1},\quad
\|g_r'\|_\infty\le C r^{-2},\quad
\|g_r''\|_\infty\le C r^{-3}.
\]

These constants are independent of `e` and `a`. Increment evenness permits the centered-difference representation for `L_K G_r`. The small-jump difference is bounded by `C r^{-3}|w|^2`; the large-jump difference is bounded by `C r^{-1}`. Therefore

\[
|L_KG_r|
\le C\Lambda\left(
r^{-3}\frac{r^{2-\sigma}}{2-\sigma}
{}+r^{-1}\frac{r^{-\sigma}}{\sigma}\right)
\le C_{d,\sigma}\Lambda r^{-1-\sigma}.
\]

The integrals are finite exactly in the assumed range `0<sigma<2`. No state regularity of the kernel is used, and the bound is needed only at the base points charged by `dt mu_t`.

For `b` smooth, compactly supported, and between zero and one, let `m=int b` and `H(y)=int_{-infinity}^y b`. Then `0<=H<=m` and `H'=b`. The proposed test is

\[
\Phi(t,x,v)=H(e\cdot x-at)g_r(e\cdot v-a).
\]

Its transport derivative is the nonnegative bounded quantity

\[
(\partial_t+v\cdot\nabla_x)\Phi
=b(e\cdot x-at)(e\cdot v-a)g_r(e\cdot v-a)
=b(e\cdot x-at)\chi((e\cdot v-a)/r).
\]

This cancellation is exact. In particular it leaves no factor of `|v|` or `|a|` in the main term. At a jump only `v` changes, so the collision term is exactly `H(e dot x-at)L_K G_r`, with no spatial commutator.

## 2. Noncompact weak tests without velocity moments

Choose fixed smooth cutoffs `zeta` and `theta` on velocity and position space, equal to one on the unit ball and zero outside a fixed larger ball. Set

\[
\Phi_N(t,x,v)=\Phi(t,x,v)\zeta(v/N)\theta(x/N^2).
\]

For each finite `N`, this is compactly supported in the spatial and velocity variables, so the assumed weak identity and endpoint traces apply. Its transport derivative is the desired main term multiplied by the two cutoffs, plus

\[
\Phi(t,x,v)\zeta(v/N)\,v\cdot\nabla_x\theta(x/N^2).
\]

The velocity cutoff restricts `|v|` to at most a fixed multiple of `N`, while the spatial derivative has size at most `C/N^2`. Thus the error is bounded everywhere by

\[
C m r^{-1}N^{-1}.
\]

Integrating against `dt mu_t` bounds it by `C m r^{-1}TM/N`, tending to zero. This is the precise reason no first moment is required. No derivative of a time-dependent cutoff appears, since the cutoffs themselves are fixed functions of `x/N^2` and `v/N`.

For the collision term define `G_{r,N}(v)=G_r(v)zeta(v/N)`. At fixed `r`, its supremum and its second derivatives are bounded independently of `N>=1`, by the product rule and the displayed bounds on `g_r`. Consequently its centered differences are bounded by

\[
C_r\min(|w|^2,1),
\]

uniformly in `N`, the base point, `e`, and `a`. Multiplying by the kernel upper bound gives the integrable increment majorant

\[
C_r\Lambda\min(|w|^2,1)|w|^{-d-\sigma}.
\]

For fixed `(t,x,v,w)`, the centered differences converge to those of `G_r`. Dominated convergence in the increment variable gives pointwise convergence of the collision operator at the relevant base points. The resulting collision terms, after multiplying by `H` and the spatial cutoff, are uniformly bounded at fixed `r` by a constant times `m`. Since `dt mu_t` has mass at most `TM`, a second dominated-convergence step passes their integrals to the limit.

The transport main term is bounded by one and converges pointwise. The endpoint terms are bounded by `C m/r` and converge against the finite endpoint measures. The source terms converge against the finite variation measure `|F|` by the same bound. Hence the weak identity extends to `Phi` itself exactly as stated. All constants in this passage are uniform in the fixed pair `(e,a)`.

Here “endpoint traces” is used in its usual precise sense: the weak formulation contains the corresponding initial and terminal measures for tests meeting the time endpoints. If one starts only with interior time tests, the stated trace property supplies this identity by time approximation. No moment estimate is introduced by that step.

## 3. The occupation modulus and its optimization

The extended weak identity and absolute values on its endpoint, collision, and source terms give

\[
\int b(e\cdot x-at)\chi((e\cdot v-a)/r)\,d\mu_t\,dt
\le C m\bigl((2M+B)r^{-1}+\Lambda TM r^{-1-\sigma}\bigr).
\]

The omitted part has `1-chi` supported strictly inside `|e dot v-a|<2r`. Positivity of the measure, `0<=b<=1`, and the assumed slab estimate bound this part by `S(2r)^kappa`. Thus

\[
\int b\,d\nu_{e,a}\le C\bigl(r^\kappa+m r^{-1-\sigma}\bigr),
\qquad 0<r\le1/2.
\]

For `0<m<=2^{-(kappa+1+sigma)}`, the choice

\[
r=m^{1/(\kappa+1+\sigma)}
\]

is permitted and gives exponent

\[
\eta=\frac{\kappa}{\kappa+1+\sigma}\in(0,1).
\]

For the remaining `m<=1`, the total-mass bound `nu(R)<=TM` gives the same power estimate after enlarging the constant. If a later open-set approximation has `m>1`, the same bound also follows trivially from total mass with a constant at least `TM`. The case `m=0` is immediate because a nonnegative continuous function with zero integral vanishes.

This proves the uniform test inequality `int b dnu<=C(int b)^eta`. Its constant has only the parameter dependencies stated in the candidate, and in particular has no additional dependence on `e` or `a`.

## 4. Extension to all measurable sets and weak-Lp

The measure `nu=nu_{e,a}` is a finite Borel measure on the real line. For an open set `O` of finite Lebesgue measure and a compact set `K` contained in `O`, choose a smooth function `b`, compactly supported in `O`, between zero and one and equal to one on `K`. Then

\[
\nu(K)\le\int b\,d\nu
\le C\left(\int b\,dy\right)^\eta
\le C|O|^\eta.
\]

Inner regularity of the finite Borel measure gives the same bound for `nu(O)`. For a Borel set `A` of finite Lebesgue measure, outer regularity of Lebesgue measure supplies open supersets with measures decreasing to `|A|`. Monotonicity gives `nu(A)<=C|A|^eta`. In particular every Lebesgue-null Borel set is `nu`-null. Thus `nu` has a nonnegative integrable density `q`, and the bound extends to Lebesgue-measurable sets using completion. This argument never assumes that smooth Lebesgue approximations also converge against a possibly singular measure.

Write `A_L={q>L}` and `M0=nu(R)<=TM`. The mass bound gives `|A_L|<=M0/L`. For all sufficiently large `L`, this is at most one, so the set estimate applies and yields

\[
L|A_L|\le\nu(A_L)\le C|A_L|^\eta.
\]

If the superlevel set has positive measure, division gives

\[
|A_L|\le(C/L)^{p_*},\qquad
p_*=(1-\eta)^{-1}>1.
\]

The zero-measure case is trivial. At smaller levels, the mass estimate suffices to bound `L |A_L|^{1/p_*}`, since `1-1/p_*>0`. This establishes the global weak-Lp bound claimed in AP1a. Layer-cake integration gives the stated local `L^p` bounds for `1<p<p_*`; indeed mass also controls the low levels globally. The candidate does not assert the generally unavailable strong endpoint `L^{p_*}` bound.

## 5. AP2: why spacetime sets are different

The translated Cantor probability has the stated uniform interval bound. At the level with interval length comparable to `r`, any interval of length `2r` meets only a fixed number of Cantor cylinders, each with mass `2^{-n}`. Since `3^{-n}` is comparable to `r`, this is at most a constant times `r^{log 2/log 3}`.

For `mu_t(dx,dv)=delta_{tv}(dx)zeta(dv)`, differentiating a compactly supported smooth test under the integral is legitimate because velocities lie in `[1,2]`. It gives precisely the weak free-transport equation. The total mass is one and the time-integrated slab estimate has the same uniform power. The transport right side is exactly zero.

The spacetime spatial marginal is supported on the compact Borel set `E={(t,tv):1<=t<=2, v in C}`. Each time section is `tC`, a null set. Fubini therefore gives zero two-dimensional Lebesgue measure, while the marginal assigns `E` mass one. This proves the asserted failure of any generic implication from positivity, the global slab bound, and merely an upper norm bound on the transport right side to spacetime absolute continuity.

The smooth-density version is also valid. Convolve the initial joint measure at time one with nonnegative compactly supported smooth approximate identities, then apply the free transport flow. The resulting densities are nonnegative, smooth, and solve the transport equation exactly. Their velocity marginals are convolutions of the Cantor law with probability kernels, so the uniform-in-center slab bound is preserved. Their supports remain in one fixed compact box, and their spacetime spatial marginals converge weakly to the singular measure above. Uniform integrability on that box would force every weak measure limit to be absolutely continuous, a contradiction.

There is no inconsistency with AP1: a fixed velocity trajectory with speed at least one traverses a spatial interval during time integration. AP1 tests a single spatial set, whereas AP2's set has time-dependent spatial sections. A primitive for a general spacetime indicator would produce an additional uncontrolled time derivative, so the AP1 test cannot simply be reused for it.

## 6. AP3: higher-dimensional full spatial occupation

Take `V(y)=(y,y^2)` with `y` distributed by the same Cantor probability. For any unit vector `e` and any real `a`, let `P(y)=e1 y+e2 y^2-a`. Its sublevel set `|P|<r` on `[1,2]` has at most a fixed number of interval components because it is bounded by roots of two quadratic equations.

On a component of length `ell`, choose three equally spaced points, or approach its endpoints from within. Their polynomial values have modulus at most `r`. The second finite difference gives `|e2|<=C r/ell^2`; the first difference, together with the bounded position of the interval, gives `|e1|<=C r/ell^2`, using `ell<=1`. Since `e1^2+e2^2=1`, one obtains `ell<=C sqrt(r)` uniformly in `e` and `a`. Applying the Cantor interval bound to the fixed finite number of components gives velocity-slab mass at most `C r^{kappa0/2}`. Large values of the displayed interval-length upper bound are absorbed into the constant by the probability bound.

The measure solution `X_t=tV(y)` again satisfies free transport. Its full time-integrated spatial marginal has mass one on the compact image

\[
\{(ty,ty^2):1\le t\le2,\ y\in C\}.
\]

The source set `[1,2] times C` has planar Lebesgue measure zero. The displayed polynomial map is Lipschitz on the compact parameter square, so its image also has planar measure zero. The full two-dimensional spatial occupation can therefore be singular despite the uniform slab information.

Every fixed one-dimensional projection still satisfies AP1: use zero jump kernel, zero source, the uniform slab exponent `kappa0/2`, and the same mass and endpoint bounds. Thus the assertion that these projections have densities is consistent with the singular full spatial marginal. The obstruction applies to a deduction that keeps only the generic transport and global slab data; it does not include the positive lower diffusion bound.

## Audit conclusion

AP1 is a valid deterministic occupation theorem for fixed affine spatial projections. In dimension one it gives uniform integrability, and more precisely weak-Lp control, of the time-integrated spatial marginal on arbitrary fixed measurable spatial sets. The noncompact-test argument requires no velocity moments.

AP2 and AP3 correctly identify the scope limits of that conclusion. The remaining spacetime or kinetic oscillation step is not supplied, and no resolution of the exact target follows from this audit.
