# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. New 28 October continuation window ACTIVE. No complete unrestricted proof or admissible counterexample.

## Repository, branch and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov.
TASK BRANCH: research/continuation-2026-10-28b, created from main at 334618b78943dc99502a3a640645c4ce9b95ac32 (tree 63d6ea7a12c6d577953ce5d74221b0a2af7cd5ba).
INITIAL RECOVERED MAIN: f0facf83758920f6cf2fb3cba366c25200ba59b2.
WORKSPACE: /workspace/scratch/d04a30a39087/nonlocal_kinetic_KrylovSafonov; selected sources, not a complete clone. HTTPS clone lacked credentials; authenticated GitHub connector reads and base-tree commits are available. GIT_SYNC: COMMIT_AND_PUSH. Preserve every unmaterialized file and use non-force expected-head updates. No pre-existing local work; no AGENTS.md in the initial complete 2331-entry tree. README.md is the established overview.

EXECUTION: AUTO; NEW authorized eight-hour window, orientation included. Observed start 2026-10-28T15:32:15Z; FIXED DEADLINE 2026-10-28T23:32:15Z. All recorded window times are UTC. The explicit eight-hour authorization controls over the four-hour template wording. Keep this new deadline fixed across resumptions. See execution_window_20261028_8h_b.md. Work is active; authorization is not a claim that eight hours have elapsed.

Main advanced during this run. Its fifth milestone at 334618b includes overlapping original-classical row-budget realization and a stronger angular radial-window-variance theorem. It is preserved on this branch. Our overlapping RSH/RTB proofs are independent reconstructions, not claimed novel relative to that commit. The concurrent checkpoint is preserved in checkpoint_before_20261028b_concurrent.md; the initial checkpoint is checkpoint_before_20261028b.md. Do not overwrite continuing main changes with this branch's checkpoint.

## Exact authoritative target

Source: launch_message.txt. This complete block was compared byte-for-byte with that source at orientation and is retained unchanged, including encoded spaces.

<TARGET_PROBLEM_BEGIN>

```latex
Fix $d\geq 1$, $s\in(0,1)$, and $0<\lambda\leq\Lambda$.
Write $B_r=\{z\in\mathbb{R}^d:|z|<r\}$ and set
\[
&#x20;   D=[0,1]\times B_1\times\mathbb{R}^d,
&#x20;   \qquad
&#x20;   Q=(0,1]\times B_1\times B_1.
\]
Let $K(t,x,v,v')\geq 0$ be a measurable kernel satisfying
\[
&#x20;   K(t,x,v,v+w)=K(t,x,v,v-w)
\]
for every $(t,x,v)\in Q$ and $w\in\mathbb{R}^d\setminus\{0\}$,
together with the ellipticity bounds
\[
&#x20;   \lambda |v'-v|^{-d-2s}
&#x20;   \leq K(t,x,v,v')
&#x20;   \leq \Lambda |v'-v|^{-d-2s}
\]
for every $(t,x,v)\in Q$ and $v'\neq v$.
No continuity or small-oscillation assumption is imposed on the
dependence of the kernel on $(t,x,v)$.

Suppose that $f:D\to\mathbb{R}$ is bounded and is a classical solution of
\[
&#x20;   \partial_t f(t,x,v)+v\cdot\nabla_x f(t,x,v)
&#x20;   =
&#x20;   \operatorname{P.V.}\!\int_{\mathbb{R}^d}
&#x20;   \bigl(f(t,x,v')-f(t,x,v)\bigr)
&#x20;   K(t,x,v,v')\,\mathrm{d}v'
&#x20;   +h(t,x,v)
&#x20;   \qquad\text{in }Q,
\]
where $h\in L^\infty(Q)$ and the principal value is taken at $v'=v$.

Do there exist constants $\alpha\in(0,1)$ and $C<\infty$,
depending only on $d,s,\lambda,\Lambda$, such that every such solution
satisfies
\[
&#x20;   \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
&#x20;   \leq C\left(
&#x20;       \|f\|_{L^\infty(D)}
&#x20;       +\|h\|_{L^\infty(Q)}
&#x20;   \right)?
\]
Establish or refute this estimate uniformly over all kernels satisfying
the stated hypotheses.
```

<TARGET_PROBLEM_END>

## Contract

Establish or refute the displayed Euclidean interior Holder bound uniformly over all stated kernels for every fixed d,s,lambda,Lambda. Refutation requires one fixed parameter tuple for which every positive exponent and finite constant fails on an admissible kernel/solution. Increment evenness is not source-receiver symmetry. No radial, factorization, density, continuity, contrast or geometric assumption may be silently added. The saved classical interface uses local C1(t,x), C2(v), compact-continuous derivatives, with bounded measurable exterior velocities; no broader conditional-PV convention is newly certified.

## Strongest supported results and exact scope

Inherited exact-target regimes: near-local_exact_target_corollary_20261026b.md (s sufficiently near1 for fixed d,lambda,Lambda); small_contrast_holder.md (all orders at sufficiently small contrast); stationary_holder.md (stationary d=1); research/2026-10-28-window/label_rigidity_affine_phase_holder.md (all-dimensional affine-phase solutions). These do not settle the general target.

Concurrent main's new strongest radial proper-class theorem is research/2026-10-28-window/entropy_approximation_radial_window_variance_holder.md, with original_classical_angular_row_budget_realization.md, entropy_approximation_angular_remainder_entropy.md and root_fifth_results_audit.md. It assumes a uniform fixed radial-variance budget B on every sufficiently long log window, with direction/base/window-dependent radial mean. Root has read its exact statement; full inherited proof/audit scope remains recorded there.

This continuation's sources are under research/2026-10-28-continuation/:

- RSH/RTB: row_sliding_window_holder_theorem.md and row_time_dependent_baseline_extension.md. Exact Holder estimate under a fixed per-row square budget on sufficiently long logarithmic windows about one deterministic time-dependent increment baseline. Constants depend additionally on B; no numerical threshold. Original-classical realization ROR and fixed-cutoff interlacing density TBI preserve the actual row class and pay essential-source null sets. RWC retains the closed budget in actual relaxed-control limits. RGL excludes an all-time label using restart/dilation-uniform EAD entropy and positive-volume communication. Separate audits found no gap in stated scopes, importing EAD's earlier analytic chain. These overlap the concurrent row result and are preserved as independent reconstructions.
- RCD/RFJ: rank_cross_tag_density_criterion.md and rank_full_jump_density_criterion.md, with separate audits. In d=1, dual local integrability of the two TAGGED MASS densities excludes an immutable spatial tag under full tagged support and positive bounded annular jump intensity. Whole spatial rho in L2_loc suffices. Neither current-density integrability nor velocity moments nor bounded-jump suppression is needed. Nonadapted reference-path weights are used only in the pathwise continuity equation. The final predictable annular-count contradiction is explicit. The density premise is NOT proved from stable ellipticity.
- FCR/FDB: counter_bv_focal_rigidity.md and counter_approximate_focus_debt.md, with separate/root audits. An exact deterministic BV drift-cancelling focal matrix is C0-tI. More generally, when E integral ||C||^sigma is small, the FULL actual drift/reset variation cannot vanish even in probability. The result includes predictable BV reset schedules and retains their jumps. It excludes dropping these terms in dense endpoint-focusing constructions, not every possible counterexample.
- VRA/BEL: source_velocity_resolved_anomaly.md and source_branching_entropy_layer.md, with separate audits. A hypothetical whole Borel velocity graph forces its observed entropy anomaly to converge to a diffuse velocity jump-segment source and to have diverging relative entropy/Lp moments. The known finite-jump branching example realizes logarithmic entropy divergence. No upper bound excluding persistent stable noise is proved; the whole-graph premise is stronger than LSP's spatial label.

Reviews are written mathematical scrutiny, not formal verification. Exact source hashes and review scopes belong in this directory's SOURCE_INDEX.md and audit files.

## Additional retained failure structure

LSP (limiting_spatial_label_partition_20261027a.md) turns failure into one actual stable-comparable law with a nontrivial initial tag I=chi(t,X_t) for dt times law-a.e.; both tagged forward marginals share one coefficient. It does not imply Markov uniqueness.
Concurrent SCL (research/2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md) retains uniform same-time logarithmic cost for ALL weighted subcouplings, conditional random defect budgets S_s/alpha with only L1 control, and all-couplings phase nonintersection. Rare-event conditioning still costs inverse event mass. These do not yet give a receiving-mean trace at a spatial crossing.

## New audited milestone and active obligations

AWH: research/2026-10-28-continuation/row_angular_hilbert_window_holder.md (source 0b64fc679584db026487d014aca8e9a77b1a8181), with whole-interface audit 594d54a21e0ccaf56b9eae7f1e95897979a083b9, proves the estimate under a fixed angular bound C_A, shared Hilbert norm R and square-error budget B on every sufficiently long log window below |w|=1. Constants depend additionally on C_A,R,B. The window's increment factor is shared across ALL phase bases; factors may change between deterministic windows. AHE's ONE-smoother vector entropy (bb5dd8a68045c68edd1230d1c2add19aca887eea, audit 3cb462fbc1216085e84b1124bf59507840214851), HGC Gram compactness (c72f893075097809571c97a369a79bb7adf02c12, audit f4dd9628e09d38cf6f72d29bc7435c0e5b5f14dd), HSH, HSI and original-classical ROR/TBI supply the stated interfaces. Separate source/audit files preserve quantifiers. No numerical sufficient length or unrestricted implication is asserted.

RLD: rank_local_density_exclusion.md (b73a9df44e28a7ab6fe24439c0e070482d0aeb7b, audit 745b26de72b4e1533a77e466a7362f0e115ae9e7) improves the d=1 criterion to ONE open spacetime box with dual tagged mass densities. A past-measurable cadlag path reconstruction and diffuse infinite stable activity give the contradiction without conditioning on a future staying event. The existence of even one such density patch remains unproved. SFC's finite-crossing consequence (139bace0481dccc02c119bf866fb999184969295, audit ecfdffd20f8dd73b1f3a3d5804e55355ecde8669) has only a logarithmic count tail and does not imply crossing-time absolute continuity.

HCO/DHO: row_balanced_hadamard_complexity_obstruction.md and row_actual_law_hadamard_obstruction.md establish quantitative obstacles to forcing AWH's extra hypothesis from ordinary ellipticity and moment facts. For balanced matrices of size 2N, c <= R/sqrt(N)+sqrt(B/(omega L)); one fixed coefficient saturates the trivial constant-approximation error on worst windows. The actual-law version retains large complexity from ONE fixed smooth compact initial density. Independent audits found no gap in these scopes. These are not irregular classical solutions and do not refute the exact target.

SDF: counter_sparse_focal_refinement_limit.md (553e52cf552fd509c455ee812d2e5f63303f319e, audit 78b8f1502a9c86cc7d76fcf58c6655e42696a5db) shows that dense focusing with one fixed asymptotically sparse shell mask and vanishing focal coefficient in actual occupation leads to a global row-budget limit and hence cannot carry the LSP tag. Changing non-sparse masks remain outside its premises.

### Third active milestone: all-scale binary information

LDB/LDN (rank_log_transport_dini_label_blur.md and rank_log_transport_dini_noise_extension.md) prove that SCL's budget for EVERY same-time subcoupling controls the integral of binary blurred-label risk against dh/h. One finite nested matching simultaneously pays every dyadic minority mass. Logarithmic noise moments suffice, hence stable noise at the exact triangular spatial scale. LSPT gives explicit integrable separating potentials and spatially separated good cores. DDD extends this to dependent/ballistic displacements and a uniform adversarial bounded-shift risk. Original W(V) weighting remains; bounded-velocity alive measures inherit the result by domination. Separate audits found no gap.

BDC (row_binary_dini_commutator.md), BSD (row_binary_shannon_dini_interface.md), and BRC (row_binary_relative_entropy_comparison.md) pay the unrestricted binary coefficient covariance for ONE exact triangular smoother. BDC uses the second relative velocity score from two-half convolution and |Cov(I,k|O)|<=C b(1-b), giving error C D_h/h. BSD pays actual killing information via a three-jump polynomial kernel lower bound, log exit moments and alive branch-mass entropy. BRC removes the large-jump tilted departure posterior using an exact finite-alphabet KL mixture identity. The resulting ordinary-posterior vertical KL and mixed-reference energies have finite dhdt integral and vanishing microscopic tails. All have separate audits. No negative h-power weight, uniform tail rate across laws, or macroscopic communication estimate follows yet. ARE's signed reveal boundary remains unpaid.

LOF/LFS (source_l1_ordered_flow_criterion.md and source_l1_flow_stable_exclusion.md) give a local L1 criterion when a dominated full-support reference marginal admits regular ordered spacetime coordinates. A null-image/coarea argument replaces the product-density chain rule. Adaptedness is explicit in the corrected LFS source. Sources and audits are saved; the coordinate geometry remains an additional unproved hypothesis.

HLP/HLS (counter_no_high_lp_patch.md and counter_no_high_lp_patch_smooth_start.md), jointly root-audited, construct an actual d=1 predictable stable law from C_c^infinity initial phase density, with global spatial occupation Lq for all q<2 and no open Lp patch for any p above an explicit large finite threshold. Fourier bias on geometric shells, concentration neighborhoods, focal transfer and a countable positive mixture are all retained. This does not exclude L2 or a small fixed exponent above two and is not an immutable-tag or classical-target counterexample. The state-only Borel coefficient extension HLB is now root-audited against the precise published superposition theorem; HLE also reaches the explicit threshold equality. These strengthenings preserve the limitation at L2.

MCI (row_microscopic_complexity_implantation.md, corrected source c574a5832b4e02b3e6f9dd3d25353de359333894) implants divergent prelimit Hadamard complexity below a vanishing radius while leaving original classical values/contact unchanged and source error negligible. Complexity divergence requires strict lambda<Lambda. The implants vanish on every fixed annulus and in the weighted relaxed-control topology, so this does NOT establish limiting complexity. Root audit and a separate vector-check audit now cover this corrected version. DPO's audited static example and the free Cantor diagnostic show that Dini control does not automatically pay direct density-product or singular-rank traces.

### Fourth active milestone: crossing geometry and information limits

TCO/SPT (source_transverse_cross_overlap.md and source_separation_potential_tail.md) are jointly root-audited against the exact TFS full-support input. In d=1, actual opposite-tag transverse crossings force a positive lower bound for the local product of spatially mollified occupations at EVERY sufficiently small scale. This gives a shorter proof of the one-open-dual-density-patch exclusion. Any pointwise logarithmic separating potentials must have local tails at least c exp(-2R), hence infinite exp(2Phi) moment. These bounds are compatible with integrable potentials/Dini uncertainty; no contradiction follows yet.

NPI (row_dini_information_no_power_interpolation.md, source 5d2f61d110af19ac0d70ed3ea3d647782816418a; independent audit b3ae27bfea120ee9b4b4e1dac90fe45bb206b56e) constructs ONE compact-spatial L1 prior and its exact triangular posterior family, with the all-subcouplings log budget, Dini variance and finite full vertical/mixed information, but divergence of EVERY negative-power weighted mixed information integral. The independent velocity prior is Cauchy; no physical-time kinetic law is asserted. Thus generic interpolation of the displayed budgets is insufficient. Compact alive velocity and actual dynamics remain meaningful extra inputs.

SDD's finite-alpha stopping-time discounted Dini budget has now been root-audited. The common filtration must preserve both actual supermartingales. CRP records the exact selected-receiver domination cost and the O(r) finite-jump chance during a transverse tube passage. No pointwise identification between the live-defect budget and the spatial separating potentials is made.

HLB's state-only Borel kernel upgrade is root-audited, conditional on the precise Roeckner-Xie-Zhang superposition theorem, with all phase marginals preserved. HLE's explicit large-threshold equality case is root-audited. NFG's nonlinear focusing statements are also root-audited after making strict contrast explicit for its positive-occupation example alone: smooth whole-branch driftless focus is spatially trivial, but partial stopped focus really exists. MNC's independently audited all-dimensional smooth-null-layer and rough known-frame exclusions extend MFC without asserting joint spatial occupation density.

The active L1 question now isolates genuine geometry: time-Lipschitz ordered quantiles need not give a Lusin-N rank along a single smooth observed path. A new explicit construction is being checked; it does not yet have two absolutely continuous tagged occupations. The stable-source/two-population obligation remains open.

### Fifth active milestone: actual phase singularity and the two-density obstruction

HPS/SSP (row_shell_resonance_pure_phase_singularity.md and row_smooth_shell_pure_phase_extension.md) are independently audited. A simple deterministic even stable shell kernel forces EVERY nonnegative finite nonkinetic forward spacetime measure with finite signed forcing to be purely singular. The normalized resonant exponential tests have one fixed nonzero constant mode; all other modes tend to infinite frequency with bounded coefficient l1 norm. Uniform domination licenses testing away from the fixed singular part. The actual focal lift, started from a smooth compact phase density, has purely singular FULL PHASE occupation on every preterminal strip, while its spatial marginal is locally bounded. Smooth shell bumps make the coefficient C-infinity away from w=0. This holds for ANY strict contrast, including arbitrarily small contrast. It is not a classical Holder counterexample. The important obstruction is that even a nonzero phase-AC component cannot be propagated from a finite AC receiver under these hypotheses alone.

CNP (row_compact_velocity_no_power_interpolation.md, source13f172ea86e0a133aab8f2061780750ee36adb2f, root audit439bd87da3d1922e1769cf58755abf279812992a) strengthens NPI to compact phase support and Shannon Dini control. A killed-stable occupation prior pays full vertical KL; amplitude averaging selects ONE fixed smoother/prior with finite mixed information; explicit scale-band lower bounds defeat EVERY extra negative power. No actual physical-time kinetic equation or immutable all-time spatial tag is asserted. SSD's general positive shear-mixture calculation and macro-velocity signed countertest identify why changing the auxiliary smoother alone does not pay the missing term; it is separately root-audited.

HTC (source_hencl_two_density_crossing_obstruction.md, source74f96d1165ada4c328b1a3a56380c77d5e8ce458) adapts Hencl's primary construction with explicit matrix cone control. It gives two segregated ordinary Lp occupations/currents for any prescribed p<2, continuous nonatomic CDFs at EVERY time, and opposite uniformly Lipschitz paths that cross. HBP (rank_hencl_bv_packing_upgrade.md, source3c1a61d4d852c539b1eeaa0700f1a0183a00d138) refines the packing using expected variation over the probability rank, giving bounded BV/cadlag velocities with finite expected total variation. HFS (source_hencl_full_spatial_support.md, source5ef110d4bb159bc99b9436a1fe353ee1ccac2c43) adds full tagged spatial support at every time and strict cross-rank change on every interval. Separate independent audits certify all three scopes. The velocity is deterministic given initial rank; no martingale, full phase support or stable compensator is present. Thus the earlier GENERIC two-L1 density/path rigidity question is now answered negatively. The stronger ACTUAL-SOURCE version remains open.

QCE's smooth Cantor-rank envelope, MSC's moving singular quantile carriers, and TCT's all-time-AC transverse Cantor-time example are separately audited diagnostics. TCT also has a persistent finite compound-Poisson version with a singular crossing-time component. They preserve the distinction between time-erased coarea and the specified level-zero time trace. Their source scopes do not include stable lower intensity near zero.

Positive actual-source geometry also improved: MCL excludes local arbitrary Borel classifiers of C1 scalar phases; LSL extends this to any locally Lipschitz scalar phase; MBC permits arbitrary deterministic locally BV affine spatial phases, including singular continuous/jumping translations, rotations and scales. Each has a separate audit. The proofs use actual tagged full support, a conditional ballistic tube, and exact AC/BV image bounds. These are qualitative restricted-geometry results, not unrestricted estimates.

TMA (coupling_transverse_multistep_bound.md, sourcea487a001bc6eaa4c40346d20afa2657060fdc189, root audit6ffcc08c3d106ee0446cfcacbd61b73663f6027d) bounds ANY common-filtration coupling's alignment probability during a transverse radius-r passage by C r delta^(-1-sigma). Arbitrarily many small jumps are included, and the order is sharp for velocity alignment. Natural-scale exit/reentry renewal and noncoadapted endpoint couplings are not excluded.

1. Convert Dini/full binary information and the finite-alpha conditional live-defect supermartingale into an actual source/selected-jump or positive-horizon communication estimate. Keep the receiver spatial mean distinct from the live phase field.
2. Prove one dual-density patch, or the extra LFS ordered-coordinate property, for the ACTUAL sharp law. Do not replace these by generic L1 occupation, atomlessness, full spatial support or cadlag paths: HTC/HBP/HFS now refute that shortcut. PWI only gives weighted L2 on measurable covariance levels; HLP leaves the critical exponent open.
3. Determine whether stable production makes the distinguished zero-level pair-crossing trace absolutely continuous. Coarea/random shifts yield almost-every-level statements, which do not alone pay level zero.
4. A post-limit/scale-selected posterior criterion remains viable; raw prelimit coefficient approximation is obstructed by MCI. Dense non-sparse focusing constructions must retain all reset drift and an actual compensator.
5. Earlier alternatives remain open: the changing-reset-law critical predictor/UI at FRTC's scale, or payment of the original positive-horizon mixed reveal current.

NEXT_ACTION: pursue actual-source crossing/communication using the new quantitative terminal/crossing capacity; test the hinge/Minty finite-boundary lift and quantile critical-slope defect. These source routes retain explicit whole-graph/spatial-occupation premises. The affine and normal-focal coefficient classes are now proved with scoped independent audits; they do not imply unrestricted dependence. Research continues until the fixed deadline.

### Further actual-source refinements at the fifth snapshot

AVS (row_autonomous_velocity_singularity_smooth_space.md, source5f78f1e140f75db3cb166590e10f0c04935012a6) is independently and root-audited. For EVERY stable order and ANY strict contrast, one autonomous x-independent velocity kernel, smooth off the jump diagonal, has purely singular phase occupation from smooth compact product data, while its spatial density stays uniformly smooth at all times. An original finite annular channel has a smooth full-phase receiver. Thus phase-AC resolvent propagation is unavailable even in this simpler geometry. TIP's sigma>=1 mixed-coordinate autonomous extension is separately root-audited, including critical-order compact phase localization without a global velocity moment.

TPM (rank_translating_periodic_martingale_obstruction.md, sourced727bc4a64f9bc859f85352919eac5eba74e4bd1) is root-audited. Spatial L2 and a true integrable martingale imply locally L2 velocity through conditional Jensen; translating-periodic spatial marginals then force rigid velocity by convexity of E(X-ct)^2. Hence BOTH Hencl marginal families cannot be repaired by alternative martingale superpositions. Gaussian rank profiles preserve the diagnostic's full spatial support and all spatial moments. This uses particular marginal periodicity and is not an unrestricted stable-law theorem.

FRE's free-path criterion with phase Riesz energy I_s, s>1, is independently audited against the primary radial-projection theorem. It pays crossing-time absolute continuity and excludes segregated crossings under its extra free-transport/energy premises. The critical rectifiable-phase variant and the curve-diffuse actual occupation/entropy interface are new notes with their own current audit statuses. HLC gives a sufficient weighted boundary-distance budget for all-subcouplings logarithmic separation in a Hencl freezing construction; the new separately audited HLG construction now achieves that compatibility. The earlier sources remain frozen; HLG is a new realization.

## Sixth active milestone: exact x-independent theorem and actual phase geometry

NDF (coupling_nonlocal_doblin_fourier.md, source0f184cb691962419934f90accfa723bed27e1a36), independently audited at6c5efb72f3213cace9b093f862d74cadf1b161c6 and root-reconstructed, proves uniform complex terminal-velocity kernel decay C exp(-c t |xi|^(sigma/(1+sigma))) for any consistent Markov velocity family independent of X with even stable bounds. A finite actual receiver channel gives a common killed continuation; two velocity loops give phase cancellation. Constants are uniform in finite-interlacing cutoffs. The tube sublemma itself applies to any predictable actual law.

XIH (position_independent_exact_holder.md, source94d5aba1342b871016686e06c4137afea11b685e), full independent interface audit c7f67091f5850bac927673bf26b7548d2c4cdea8, closes the EXACT target for k=k(t,v,w), all d, all sigma and full contrast. Original classical sequences retain x independence; TBI pays equation null sets without x-dependent coefficient repair. The fixed J channel and its count are retained jointly before removal, so the residual laws converge to the actual LSP residual law. NDF passes through both limits to smooth tagged spatial densities; full tagged support contradicts segregation. No Markov property of the relaxed limit or phase density is assumed. The source's initial candidate status is superseded by this version-specific independent audit. This is a proper-class theorem, not an unrestricted resolution.

PVC/NMC scalar clock Fourier estimates are separately audited (coupling_scalar_clock_counter_audit.md, e074a2d7ebdd97c83791a45bc76847123d7e7747). VCF extends the auxiliary estimate to a uniformly nondegenerate vector clock. The autonomous d=1 and all-dimensional one-affine-coordinate exact-target interfaces are active work, not yet claimed here.

SPE (source_supercritical_phase_energy.md,949229a264af502508ae6230ff7a87a02d079adf), audit1dc4102ef6e257901be4670d6d95be8c4f7f2d74, proves actual d=1 time-erased phase Frostman exponent sigma-1+1/sigma>1 for sigma>1 on velocity bands away from zero. Conditional first-moment maxima, convex velocity occupations and bounded expected excursion counts pay the estimate without initial moments. PPE (source_pathwise_phase_energy.md,248a3fc24e4a16f9a8409bb05019a94e3b0f12ec), audit459404ca987123c4dc7816448136292e033421c7, restarts conditionally and integrates the two times: almost every individual phase-path occupation has finite energy of each lower order. Thus these actual occupations annihilate all phase sets of Hausdorff dimension at most one. Fixed-time phase AC and the actual-to-free crossing transfer are not claimed. The subcritical curve-mixture analogue is newly written with its own review status.

HLG (source_hencl_logarithmic_bv_construction.md,6b68770293120371608fd2a75f6ead2ab6d948e6), independent audit3d22c3823a8f645a49cf7c2c63f7bc832da5945b, combines the all-subcouplings logarithmic budget, segregated Lp occupations for prescribed p<2, all-time atomless/full-support spatial marginals, all spatial moments, and bounded BV/cadlag crossing velocities. It still has no actual martingale/stable production. PIM (rank_periodic_integrated_martingale_rigidity.md,fdf91338e4dd032f13377c325d2e2fa59e6e3009), audit41290bf5483465102193ecf51004fc933bff7b64, removes TPM's spatial moment assumptions: true integrable martingale velocity plus translating-periodic position marginals over more than one period forces the rigid translation. Relative convex expectations and class-D localization avoid infinity minus infinity. This excludes martingale repairs of these specific marginal families, not arbitrary nonperiodic laws.

The source/entropy route remains open. CDO gives actual spacetime occupation diffuseness on every sigma-finite H1 set. RJG quantifies the necessary recent-jump graph concentration, but its compensator upper bounds allow that concentration. Weighted pressureless convex-entropy sources have not been shown to concentrate on rectifiable sets; general divergence-field locality alone is false. Exact statements and independent reviews are retained in the source index.

## Seventh active milestone: affine/focal exact regimes and quantitative actual concentration

ASC (affine_scalar_exact_holder.md,057585e7da4b220762ed0883627d86c75bc4adcd) is independently audited in affine_scalar_holder_countertest_audit.md4fe2eb69c0ffdd31cb6cc0cf1ddb4e93de687c7c and root-reconstructed. It proves the exact target for kappa(a t+b.x,v,w), uniformly in a,b, all d and orders. ACH (autonomous_one_dimensional_exact_holder.md,64810fd2d8fae518d08c57393d4465ff69583ccd), audit90429042bbfb4510d6fe35cec1718f99220b1179, is the autonomous d=1 subcase, allowing time-dependent solutions. Finite affine speed uses smooth killed arrival vectors (time,transverse position); divergent speed yields smooth exact confined spatial marginals. Generic radii, false-survival checks, pathwise time-to-plane substitution and common open tube support pay the full interfaces. No Markov property of the final Q is assumed.

FPH (focal_kernel_exact_holder.md,b76783d4bd6fa256cbd3e6757b4735d948f180ff), independent auditsc60f8090c7f857ce6c72da5cb8ef3a836d1a7c2f ande5f498a58e521ce0d3968a9074d09d825e52dac2, proves the exact estimate for kappa(t,x+(tau-t)v,w), all d/orders, uniformly in scalar tau. An exact projective change on one interval away from the limiting focus produces a position-independent velocity family. Marked residual laws are transformed before the limit. The time-change factor gives stable bounds multiplied by a(t)^(2+sigma). A singular forward spatial marginal at the focal time is not excluded or contradictory.

LTF (coupling_time_dependent_linear_transport_fourier.md,967f32cd70df5c97f3097277d9c38ce60f505ead), auditf1370f1ec3659db817b98c12ecdbbd9431db16eb, extends NDF to deterministic C1 uniformly invertible transport X'=M(t)V. The possibly unbounded common starting-velocity phase cancels exactly. SFH (symmetric_focal_kernel_exact_holder.md,dd1475c8dab5d9d17c311369ce1ed1a7b92b405b), audit4dcc171ce2c7c035a41d2abfa711c9f6f59d8b42, then permits different orthogonal focal times. NFH (normal_focal_kernel_exact_holder.md,9e7210dadbf55a100d7afb4a9daf27231bc290d5), auditb158ddb7da749edd66f2c6afebbb530456cafe5b, extends to ALL REAL NORMAL S in kappa(t,x+(S-tI)v,w), uniformly in S. Complex blocks and partially divergent eigenvalues are covered. A fixed real similarity-condition bound L is allowed with constants depending on L. Unbounded-condition/defective nonnormal matrices are not covered; the nilpotent encoding note shows why this boundary is substantive.

QPH (quadratic_scalar_phase_exact_holder.md,8b9c91ae6086a0f18fdff10823b3a7892eb0ae67), audit0aeef54228f680f9ce95e9ad7a16c0600c7b8b35, gives a further exact proper class for sigma>=1: kappa(x1+a t+q t^2/2,v_perp,w), |q|<=B, with no v1 dependence. Constants additionally depend on B. Accelerating the velocity leaves a bounded drift, paid by BDF8402a0b116db73246ab251ccabfdb4570b319e7b and audit77708beae43ce36bbc45ac86d9856d8d7c3c3d86. For sigma<1 the curvature scaling is not uniform. NSP's curved-phase obstruction is not a theorem for arbitrary nonlinear phases.

PTC (source_power_terminal_projection_concentration.md,b2e48bd3e2adf15c23fc469d1f9b6860b004ccca), independent auditse186a2682c2534d91c2c9efce5d7206a1a6d5408 and42a7a25cae5f99aa48b277d21672b37f973daebf, proves a structural beta>0 terminal small-ball estimate for EVERY scalar linear phase projection of ANY actual predictable stable law. FCR's original endpoint escape, annular maximal tails and induction in radius/time ratio pay the scalar bound; the exact focal stochastic integral and operational clock pay linear phase projections. No density is asserted. SPC (source_spacetime_and_crossing_capacity.md,1cff9d0396746aaf247d60ac28aa324ca99ccecb), auditd61e6f0f2bad32ba435792fcfcf42d65bfd3e7c7, yields spacetime occupation Frostman exponent1+beta away from initial time, finite local energy above one, and beta-dimensional capacity for any selected actual pair-crossing time under bounded relative velocity. Singular positive-dimensional crossing laws remain possible. Inverse-gap moments are a direct layer-cake corollary.

SCM's subcritical curve-mixture representation is audited. STP source6337e147ce7628e8d09a32a884bb4efd3402bcf6, with complementary auditsa9abc50ffdb91b590837243a50b624cd7f9a8b94 and78e6480c07bb318ad7890e678caa0f967d213eb8, shows that almost every sigma<1 actual phase-path occupation has AC radial projections from EVERY center, including path-selected centers. The physically timed tangent intercept (X_t-tV_t,V_t) instead has pathwise range dimension<=sigma, so the actual-to-free transfer is not automatic. BPD's audited ballistic/Dini overlap estimate retains SAME physical time but gives only Dini-small proxy overlap, not exact segregation.

HPJ source5afab05744409a23efa0cef7856e86becb06a5e9, audit1383dc629877d2367f30e765e499fc97b3697d43, verifies that HBP/HLG already have pure-jump BV velocities and AC expected jump-variation time measures. Their predictable compensators remain atomic because initial rank determines all paths. Thus the actual conditional compensator, rather than mere mean time diffuseness, is essential. UBF's independently audited nonlinear-frame exclusion permits uniform spatial Lipschitz phases with BV time motion in local supremum norm; arbitrary Borel labels need not factor this way.

The source/quantile route has new exact but CONDITIONAL reductions. PLD4117388d323db5f3274ecb4916f9ffb25daebeec, audit2d7f43a3e4eb57de6e4df27d89b6b498bea619df, identifies the AC part of a positive partial-Legendre defect with rho times conditional velocity variance in mass coordinates. QAE7556d9a14261b2ecc3f8af1914345d7280c7b22e, auditc12cbe9cc51c5f3b083a6b669ebeb27bf0d2ec0c, excludes a whole graph if TOTAL quantile acceleration is a finite measure; that variation is unproved. QDC525170e4197cef48f2aa7ad67e98b76c0bb266c9, audita4bd8c201a0b0743c96aeb6a0b867ddd576bb964, pays a nonnegative quantile-slope contact budget and forces defect onto exceptional zero-slope ranks. FSLfe7f2b2a60cf33e7f9cd182f0bf86a427b7c5af7, audit62ae432bb9dd9194ce6718ed8721298b16f8dcee, extends these local arguments to the FULL stable sigma>1 law using finite r<sigma moments and actual compact-position velocity-square occupation. These are not arbitrary-component restrictions.

MAR (counter_minty_airy_reparametrization.md,cff6855a772b8308ee44f92c6c9774b08426398a), audita6af61bcae06a9cd736d0f912eb21778d7af6d58, gives an exact bounded Hamiltonian current after convex-resolvent parametrization. The finite divergence/boundary lift is STILL UNPROVED. HHE's noncritical hinge-source foliation and the passage from LSP's binary spatial tag to any whole-graph premise remain separate obligations.

## Eighth active milestone: phase pairs and the exact source-boundary debt

LPH (lagrangian_phase_kernel_exact_holder.md, ad4d4fe21876c13a7cee6fb7d2435bcfb098491b), independently audited at7680d9b50571c484010525f446327ff43c6fc4ee, gives the exact target for kappa(t,C(x-tv)+Dv,w), rank[C D]=d and CD^T=DC^T, uniformly over the pair. Normalization CC^T+DD^T=I is compact and preserved by kinetic blowup; the determinant pencil cannot be identically singular. LEFT inverse H=(D-t0C)^-1 C and the original raw Fourier identity pay the interface. No extra velocity argument is present.

PGT (phase_pencil_passive_gaussian_tag_reduction.md,84238009d7622200bb6cfaddcd993fb265b81968), root-audited, projects an exact spatial tag to active position when the RAW kernel ignores both passive position and passive velocity. Fixed product Gaussian channels have arbitrarily large finite rates; their positive endpoint convolution submeasures pass to the designated limit. PLE (phase_pencil_exact_lower_dimension_embedding.md,6f6532aac7e0831b461f9fd278ebe258e3974547), independently audited, embeds the ENTIRE unrestricted dimension-m problem into an always-singular full-row-rank phase pair in dimension2m. General pencil classification does not close an induction.

LAR (phase_pencil_lipschitz_amplitude_reduction.md,3eff0f0e04d5e4cc4e589cece157b439af17d12e), independent auditf4df83742cc069ab63d842b924148174d5152a08, reduces the COMPLETE uniform target to individually base-Lipschitz amplitudes, with no bound on their norms. Fixed enlarged kinetic cylinders pay exterior changes only through a uniform tail; near-extremal centered-difference amplitudes and a continuous regularized least-squares selector preserve the stable interval/evenness and bounded source. NFR (phase_pencil_nonnormal_full_target_reduction.md,0f79c8fd927179a1d4277fb0b3ddb882931d04f7), independently audited, then proves that a uniform focal theorem for S_N=[[0,N I],[0,0]] in dimension2m implies the COMPLETE unrestricted target in dimension m. The higher-dimensional premise is unproved. The original NFE remains preserved in its narrower scope.

GFD (general_closure_spacetime_fourier_decay.md), root-audited through its six sections, proves directional spacetime Fourier decay |xi|^-epsilon uniformly in temporal frequency for EVERY actual predictable kernel and smooth buffered time/velocity weights. The off-resonance bounded generator test and PTC pay epsilon=beta/(1+sigma+beta). Independent copies give a nonnegative time-averaged squared-characteristic bound; compact phase weights are allowed in the separate local version. These are not density or norm-level averaging estimates. FIC (conditional_rank_finite_interlacing_crossing_trace.md,b83eb3d596e6830cf365c5ca46a731d84d3709e0), audit2712601567b5935bea2fb966ef0473c48844811b, pays AC crossing-time laws for fixed finite-interlacing raw models with the stated AC initial conditional position. The density bound deteriorates with cutoff/last-jump age, so infinite-activity trace uniform integrability remains unpaid.

IHL (source_inverse_hinge_level_regularities.md) and its independent audit pay exact inverse-BV formulas and T_y in L^(2+q) under the actual whole-graph/occupation premises. The bounded-jump local PTC interface is explicit. The full source is L^(1+epsilon) in inverse coordinates for sigma<=1; the supercritical case needs the stated additional exponent inequality. ERI's epsilon-regularized inverse is full W^(1,p),p>2, with exact vector/source pushforwards, but a reverse finite-boundary theorem is NOT proved.

MCB's convex cone countertest (minty_boundary_cone_cancellation.md,44c6fe4230faea8fbfa29a2620c3ca7176ee152e), independently audited, shows physical q=0 can have a signed canonical lifted boundary whose opposing masses cancel on one collapsed fiber. MFR (minty_boundary_finite_measure_reduction.md,5d82b54b068f6f40c4c2f6caa3d58fbbc2e48dc9), independently audited, proves that IF the lifted boundary is locally Radon, its restriction above differentiability points of U is automatically the AC source lift; only finiteness remains as that step's extra premise. The binary-level consequence MBL (minty_boundary_binary_level_reduction.md,2d5fbca44b6b2e5fa8473c6357f63e5323da030a) is independently audited: finite canonical boundary would exclude the whole graph with positive actual source. Finiteness and the whole-graph premises remain unproved. ESC's independently audited C1 saddle countertest has bounded hh/mixed derivatives and moving singular yy carriers; its conjugate definitively fails W2,1, so it does not refute the actual Airy possibility. ELB (entropy_compatibility_lipschitz_inverse_boundary_failure.md,9235f49f20c0f41a7ff236c653c19bc168c60b89), independently audited, shows that even a Lipschitz inverse and canonical sign current with zero physical boundary need not have a Radon lifted boundary. ELB lacks the Airy momentum equation and actual stable production.

Next executable work: retain those last two structures in a finite-boundary proof or countertest; alternatively pay a uniform selected-crossing trace or positive-horizon binary communication estimate. The current source routes still require whole-graph/occupation premises not implied by LSP. No complete target resolution is claimed.

## Preservation and actual work state

Root owns checkpoint/overview/index. Current workers: entropy_compatibility and minty_boundary (actual Airy/source lift), ihl_audit (independent interfaces), lph_audit (phase reductions and actual source), conditional_rank (crossing/clock probes), and general_closure (binary information). Earlier workers' completed files and audits are retained. Main's newer results and all historical proof sources remain in the branch base tree. The user's earlier decision to leave 24 binary archive pieces unuploaded is preserved: no retries or renewed request. No binary recovery is part of this continuation.

This is an ACTIVE milestone, not a terminal handoff. The seventh push d2247b942687486d8c41a603680e2fc0ecf19546 succeeded at21:00:23Z; earlier commits and complete preservation details are recorded in execution_window_20261028_8h_b.md. New material is being saved in an eighth milestone. Confirmed task-file commit status is recorded there after each successful push. The fixed deadline remains23:32:15Z.
