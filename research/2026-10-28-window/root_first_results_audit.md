# Root reconstruction of the first new mathematical results

Date: 28 October 2026. Reviewer: /root, distinct from each listed author.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct written reconstruction by the parent agent after reading the complete candidate files and the indicated saved inputs. This is additional mathematical scrutiny, not formal verification or external peer review.

## Frozen candidate versions

- `reset_trace_path_entropy.md`: `7afa85b361c9c2758a9e533e3df66b01736ec6cd`
- `reset_trace_projected_entropy_criterion.md`: `478c79273dc7200c41523f783f15d2b6b7d828c1`
- `label_rigidity_critical_hyperplane.md`: `bb58c0655d632c0699c0adfedfcb3b70d8d68abc`
- `counterexample_probe_slow_plateaux.md`: `f62dce5cd0625b1ceaec0c6a8782366072633e1b`
- `mixed_current_covariance_obstruction.md`: `60e2101cf768cba55aeea9f6ce9b2b5ce5020006`

## PRE: actual fast-reset path entropy

SCOPE_CHECKED: PRE1–PRE7 and the complete inherited finite_gaussian_reset_equivalence_20261027a.md. The original LSP law is assumed to have the stated positive initial velocity moment. No uniqueness or new-process existence is imported.
VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED: with J=q gamma_q(v+w), w=sqrt(q)(z-b), the ratio J/K is q^(1+sigma/2) gamma_1(z)|z-b|^(d+sigma)/k(w). The dimensional terms cancel exactly. The upper entropy inequality is Phi<=∫J log(1+J/K), and the lower inequality is Phi>=∫J log(J/K)-q. The negative part of ∫gamma_1 log|z-b| is uniformly bounded in b. Hence the coefficient of q log q is exactly 1+sigma/2. The actual generator applied to (1+|v|²)^(beta/2) has a uniformly bounded stable contribution; the reset contribution is q(m_q-phi). This supplies the required logarithmic moment under Q_q before taking expectations of the likelihood sum.

The likelihood sum is nonnegative, so Tonelli and compensation give its expectation once the entropy density bound establishes finiteness. There is no unproved Novikov assumption. The almost-sure bound uses ∑|ΔV|^(d+sigma)<∞, a consequence of d+sigma>sigma and finite large-jump count. It proves L_q→0 under P. Neighboring-rate entropy follows from the scalar log-sum inequality and the Gaussian relative entropy; its bound does not require a second velocity moment. The distinction between full path asymptotic singularity and spatial marginal behavior is retained.

## PET: projected-likelihood concentration and a conditional resolution criterion

SCOPE_CHECKED: the measure-theoretic deduction in PET1–PET5, conditional on the exact LSP base trace and FSD/CPO positive-risk floor as stated. The full older FSD/near-local chains were not re-audited here.
VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED: the same deterministic label chi makes the density of (U,X,I,G) under the two laws equal to the projected density w_q(U,X). The base posterior squared loss averaged over G is a measurable e_q in [0,1], with base integral delta_q and reset integral at least rho. Randomizing this loss into an event preserves relative entropy and gives H_q>=rho log(1/delta_q)-log 2. Holder and the same bounded loss give the stated Lp bound. Splitting w_q at rho/(2 delta_q) forces at least rho/2 reset mass on the high-density set. Thus uniform relative integrability, the stated subcritical Lp rate, or projected entropy o(log log q) would each contradict the risk floor. None of those upper bounds is supplied by this argument.

## CHX: critical spatial hyperplane exclusion

SCOPE_CHECKED: the elementary actual-law single-jump lemma and exact-hyperplane exclusion, CHX1–CHX4. Applications to the PSH singular projected component use PSH as a separately recorded input. New quantitative tube extensions, if added later, require their own check.
VERDICT: NO_GAP_FOUND after the stated mark-filtration clarification.

MOST_FRAGILE_STEP_RECONSTRUCTED: choose a jump of size M delta^(1/sigma) in the sign escaping the frozen plane. The chosen channel has mass c M^(-sigma)/delta. A cutoff epsilon M delta^(1/sigma) gives small-martingale bad probability C epsilon^(2-sigma) M^(-sigma). Choose epsilon first to make that coefficient smaller than the selected-jump probability, then M to bound the no-other-large-jump hazard. No independence of the residual dynamics and selected jump is needed. The resulting velocity excursion is O(M delta^(1/sigma)) and position deviation from the frozen ballistic point is O(M delta^(1+1/sigma)). Critical field variation costs H M^(1/(1+sigma)) delta^(1/sigma), which the escape M delta^(1/sigma) dominates at fixed large M. Endpoint |V_t| controls the normal variation. The marked event can be constructed on a permissible independent-mark enlargement; its disjointness from the original endpoint graph and its conditional probability pass to the original filtration. Since V has no deterministic-time jump, the graph event is F_(t-)-measurable. The uniform conditional gap then contradicts Levy upward convergence on any positive graph event.

The same reconstruction supports a fixed uniform spatial modulus with finite liminf of omega(r)/r^(1/(1+sigma)): choose a sequence of radii with bounded ratio and run the conditional gap along the corresponding decreasing time increments. This is still an added spatial regularity condition and is not supplied by Lusin continuity alone.

## SLP: slowly vanishing plateau obstruction

SCOPE_CHECKED: SLP1 and SLP2's fixed-profile calculations; SGP7's sufficient construction is a retained input, not needed for the new lower bound.
VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED: after division by A(r), receivers at fixed nonzero rescaled radii tend to the same fixed log-periodic profile. At a positive plateau the limiting second difference is nonpositive. Local derivative control pays the singular small-jump integral, and logarithmic slow variation supplies the tail bound A(ra)/A(r)<=a^eta plus r^sigma/A(r)→0. A fixed ball of negative-plateau receivers gives a uniform negative mass. Thus no finite ellipticity ratio can compensate the vanishing positive mass. For the power family the positive mass is O(beta), whereas the negative mass is bounded below, forcing contrast at least c/beta. For sigma<1 the local estimate o(1)|z| already integrates, so the A'' asymptotic can be omitted; bounded exterior modifications add only a lower-order tail near r=0.

## MC: mixed-current payment obstruction

SCOPE_CHECKED: MC1–MC3, including the actual short-time process construction and exponent comparison. Relative positive-horizon copy derivative bounds are used as stated in the previously source-checked ISS input.
VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED: conditional expansion of the passive quadratic utility gives 2 Cov(F,k|O) Δm−E(k|O)(Δm)², so original color jump energy is not its covariance term. The finite four-anchor prior makes an even pair of large observation shifts decrease the zero-label squared posterior. A coefficient bump supported only at that anchor produces positive current at a fixed finite contrast, after overwhelming the finite nonpositive baseline. Because F depends only on position its velocity jump energy is exactly zero. The actual process is an additive stable process plus bounded-rate symmetric proposals. Entering F's transition from initial plateaux requires sup|V|>=1/T; the stable maximal tail yields integrated source O(T^(1+sigma)) for sigma>1. The current stays bounded below on a fixed copied-horizon band and thus integrates to cT. This refutes C G_T^theta with a T-independent constant when theta>1/(1+sigma), including theta=1/2. It does not refute the fixed-positive-physical-time nearbinary objective.

## Source check for the new entropy route

The parent reopened Hou–Zhang, arXiv:2410.18614v2 (4 December 2024), Theorem 1.1 and Remark 1.3, at https://arxiv.org/html/2410.18614v2. The quoted vertical logarithmic derivative bound applies to an additive stable kinetic density with state-independent multiplier; the isotropic copy satisfies that hypothesis. The source's Remark 1.2 treats time/state inhomogeneous extensions as future work. No such extension is used by EAD's copy argument. EAD's full entropy and Holder closures are separately reviewed by its scoped reviewer; they are not certified merely by this source check.

## Whole-target status

The exact original estimate remains UNRESOLVED. These are auxiliary results and proper-class extensions or method obstructions. No admissible counterexample and no complete unrestricted proof has been audited.

## Addendum: broader homogeneous-front exclusion

SCOPE_CHECKED: MKF1–MKF4 in counterexample_probe_monotone_kinetic_front.md, including the future-minimum envelope extension. VERDICT: NO_GAP_FOUND in the written argument as reconstructed.

For the elliptic step limit, the lower touching parabola at a point approaching -1 has curvature tending to zero; its small-jump cost vanishes, while the fixed exterior step produces strictly positive M^- mass. For a bounded profile F with end limits a<b, the two-sided sandwich and strict jump extremum principle force a<F<b everywhere unless F is constant. The future minimum G(z)=inf_(y>=z)F(y) is attained, continuous, nondecreasing, and has those same distinct limits. A lower test of G at z with slope p>=0 transfers to F at a tail minimizer y>=z, because G(z+w)<=F(y+w) for every w. The patched extremal inequality is M^-G<=M^-F_test<=-b(y)p<=0 when b>=0. Thus G is the elliptic viscosity supersolution ruled out by the step-limit test. If endpoint values coincide, any nonconstant F attains an exterior global extremum; reversing F handles the opposite endpoint order. In the kinetic ansatz b(z)=z²/(1+sigma). The original essential source bound is passed using the (x,z) Jacobian and Fubini before extending the extremal inequality by continuity. This rules out the stated stationary selfsimilar architecture, not general kinetic irregularity.

The newer CHX6–7 tube/determinant extension is being reconstructed independently by /root/mixed_current; its verdict is recorded separately rather than inferred from CHX1–4.
