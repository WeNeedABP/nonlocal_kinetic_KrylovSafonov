# Independent audit of the compact positive-potential probe

CANDIDATE_VERSION: `near_local_potential.md`, frozen Git blob `678204e0f5294b988b38365e4d0a6a7eed1d1013`, read in full and hash-checked on 2026-10-24. Observed reconstruction clock: 14:21:36Z.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written review by `/root/theorem_interface/small_contrast_probe`, requested by the parent author. The reviewer had read SUMMARY first, the exact target, and the complete research procedure. It reconstructed NP1–NP6 rather than relying on the earlier positive-collision audit. Relevant dependency files and their hashes were inspected. The reviewer previously wrote a separate small-contrast perturbation obstruction, but did not author the present candidate. This is an independent model-worker calculation check with inherited context, not a blinded external expert review or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: NP1–NP6, in one velocity dimension and `1<sigma<2`. Checked the compact triangular probability kernel, exact moments, distributional collision identity, Radon–Nikodym scalar reduction, commutator sign, finite large-jump measure, weighted posterior-flux estimate and its convolution contraction. Checked the two limited negative diagnostics. No projected occupation estimate, entropy absorption, near-local Holder theorem, process-existence theorem for general coefficients, or full-target conclusion is established.

VERDICT: **NO_GAP_FOUND within the stated auxiliary scopes.**

ISSUES: No material gap found. NP1's diagnostic velocity u is fixed, and the inverse derivative uses the explicitly stated symmetric primitive. NP3 assumes an existing probability law and does not manufacture one. NP4 identifies an actual missing estimate and is not a closure claim. The generic transport perturbation in NP5 is not the original target transport. The NP6 family varies with beta, so it disproves uniform approximation over those source solutions, while leaving convergence on each fixed smooth test intact.

## Dependencies inspected

| File | Git blob | Scope used |
|---|---|---|
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` | Complete procedure read |
| `positive_collision_probe.md` | `5325936207e8076a3e83dd7ae3488714d8192cc5` | PC1 triangular identity and PC2 commutator conventions |
| `positive_collision_audit.md` | `cfa41223ec5513e8f196caa2ca0c48c3fa407c26` | Prior scoped check; not a substitute for reconstruction |
| `local_nonlocal_barrier.md` | `147b3a3abb6adcc35a00bcea26993dec2df55638` | Exact LB2–LB3 packets and source convention |

No new external theorem application is needed for the audited statements. The stable confinement estimate used in NP5 follows directly by splitting jumps at a fixed fraction of the exit radius, estimating the large-jump rate, and applying the small-jump martingale maximal inequality.

## NP1: the primitive and exact cancellation

For a fixed velocity u and `g=kappa_beta |v-u|^(beta-1)m(t,x)`, the locally integrable symmetric primitive is

\[
 P(v)=\frac{\kappa_\beta}{\beta}
       \operatorname{sgn}(v-u)|v-u|^\beta m.
\]

Its distributional velocity derivative is g. There is no atom in this derivative because P is continuous at u. Multiplying by beta gives `(v-u)g` exactly. Consequently the `beta partial_x P` commutator cancels precisely the difference between transport with coefficient v and transport with coefficient u. This is a diagnostic on an admissible positive prior, not a solution of the diffusion equation and not an estimate in a finite-energy class. The candidate preserves that limitation.

## NP2: normalization and moments from the positive triangular integral

For `a=|y| in (0,1)`, direct integration gives

\[
 \int_a^1(r-a)r^{-1-\sigma}dr
 =\frac{a^{1-\sigma}}{\sigma(\sigma-1)}
       -\frac1{\sigma-1}+\frac a\sigma.
\]

This verifies NP2.1, including the signs. The kernel is nonnegative by its integral definition, even, supported in [-1,1], and locally integrable because `1-sigma>-1`.

For each `q>=0`, Tonelli gives the useful identity

\[
 \int_{\mathbb R}|y|^q J_\sigma(y)dy
 =2\int_0^1r^{-1-\sigma}
            \left(\int_0^r y^q(r-y)dy\right)dr
 =\frac{2}{(q+1)(q+2)(q+2-\sigma)}.
\]

For q=0,1,2 and multiplication by beta=2-sigma, these are exactly

\[
 1,\qquad \frac{\beta}{3(1+\beta)},
 \qquad \frac{\beta}{6(2+\beta)}.
\]

The distributional identity is verified by testing against phi and using

\[
 \delta_w^2\phi(0)
 =\int_{-|w|}^{|w|}(|w|-|y|)\phi''(y)dy.
\]

The factor one-half in A_< cancels the two increment signs. Thus `J_sigma''=A_< delta_0`, and `j_beta''=beta A_< delta_0`. Fourier transformation gives the positive multiplier `beta psi_<(eta)/eta^2`; its limit at zero is one because

\[
 \lim_{\eta\to0}\frac{\psi_<(\eta)}{\eta^2}
 =\frac12\int_{|w|<1}w^2|w|^{-1-\sigma}dw
 =\frac1\beta.
\]

## NP3: scalar collision, commutator, and weighted flux

The truncated positive collision potential is bounded between
`lambda J_sigma*mu` and `Lambda J_sigma*mu` as measures. Since `g=beta J_sigma*mu`, its Radon–Nikodym coefficient can be written as `N_<=a g/beta` with `lambda<=a<=Lambda`. At zero g the coefficient may be assigned any value in that interval. The potentials have finite total mass at fixed time, bounded by `Lambda/beta`, because mu has mass one.

The full forward equation is

\[
 T\mu=\partial_v^2N_<+G.
\]

The large-jump rate is at most `2 Lambda/sigma`; gain and loss therefore give `||G||_TV<=4 Lambda/sigma`. Convolution by the probability kernel preserves that bound. Direct computation of the transport commutator gives

\[
 T(J\mu)=J(T\mu)+\partial_x F,
 \qquad F=\int(v-u)j_\beta(v-u)\mu(dx,du).
\]

Using NP2.3,

\[
 J\partial_v^2(a g/\beta)=A_<(a g).
\]

This proves precisely NP3.3, with a **positive** `partial_x F` term. Compact velocity support of the convolution kernel means that tests of compact velocity support only involve original velocities in a bounded enlargement. Hence no first velocity moment is required to justify the weak identities.

For the weighted inequality, use the probability experiment consisting of an original sample (x,u) with law mu and an independent increment y with density j_beta, observed at (x,v)=(x,u+y). The posterior mean of y is the Radon–Nikodym derivative F/g. Jensen gives

\[
 \int (F/g)^2\,dg\leq\mathbb E[y^2]
 =\frac{\beta}{6(2+\beta)}.
\]

This argument remains valid when the x marginal is singular: it is a conditional expectation on finite measures, not a division by an assumed Lebesgue density in x. Applying any probability convolution is another observation channel; Jensen again contracts this same weighted square norm, proving NP3.5. Both assertions are uniform over the radial kernel and prior. For an atomic prior the ratio F/g is v-u, which confirms the candidate's warning that pointwise beta-smallness is unavailable.

A useful interface follows directly from the compact support: for any velocity set U and projected set B, the original mass of `B times U` is at most the g-mass of `B times (U+[-1,1])`. Thus a future uniform joint-integrability estimate for g on the enlarged finite velocity strip really would imply the needed original stopped projected occupation estimate. This observation does not supply that integrability estimate.

## NP4 and NP5: the missing estimate cannot be replaced by a generic flux theorem

Testing the smoothed flux divergence against the derivative of `(1+g)log(1+g)` produces exactly

\[
 -\int F_h\,\partial_x\log(1+g_h).
\]

The weighted L2 flux estimate alone pairs with ordinary first spatial derivatives of the logarithm. The candidate does not assert these derivatives are controlled by order-sigma stable dissipation; it explicitly leaves the required posterior-sensitive estimate open. No unsupported absorption is used.

For NP5 choose `b_epsilon(v)=v chi(v/epsilon)` with chi zero on [-1,1] and one outside [-2,2]. Before V exits [-epsilon,epsilon], X is exactly zero. Stable scaling or the large-/small-jump maximal estimate gives probability at least one-half of no exit by `c epsilon^sigma`, for a fixed sufficiently small c. Hence the occupation of the null line x=0 is at least `c epsilon^sigma/2`. The perturbing flux is `(v-b_epsilon)mu`; its density relative to mu is bounded by `2epsilon`, so its weighted square norm is at most `4epsilon^2`. This verifies the claimed failure of a generic small-flux nonconcentration principle. It does not satisfy the original exact transport law and is correctly excluded as a target counterexample.

## NP6: the near-local source-packet calculation

The LB2–LB3 formulas were reread and recomputed. Their scaling `k_j^2 r_j^3=1` gives one fixed negative contribution `-c_chi` to the local velocity Hessian per packet. At the source-free evaluation point, the backward source equation gives `TU_N=N c_chi`.

For the stable symbol,

\[
 a_{2-\beta}
 =2\int_0^1(1-\cos w)w^{-3+\beta}dw
       +2\int_1^\infty(1-\cos w)w^{-3+\beta}dw.
\]

Using `1-cos w=w^2/2+O(w^4)` in the first integral gives
`beta a_(2-beta)->1`; the tail is uniformly bounded when beta<=1/2. Also `d_(chi,2-beta)->c_chi` and is uniformly bounded. Finally

\[
 \sum_{j=1}^N4^{-j\beta/2}
 \leq\frac1{1-e^{-\beta\log2}}\leq C/\beta.
\]

Therefore the sign and bound in NP6.1 are correct. With `N=ceil(beta^-2)`, the negative local transport term dominates the positive correction of order beta^-1. Sources and local potentials remain uniformly bounded. This disproves the specified uniform barrier-approximation step, not a near-local regularity theorem.

The full target, projected PO, and the posterior-flux absorption step NP4 remain unresolved after this audit.
