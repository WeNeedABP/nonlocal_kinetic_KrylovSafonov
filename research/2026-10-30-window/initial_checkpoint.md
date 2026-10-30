# Research checkpoint — 29 October 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. PAUSED BY USER after the preservation-only check on 30 October 2026. Authorized research window CLOSED at its fixed deadline; no complete unrestricted proof or admissible counterexample.

## Repository and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; GIT_SYNC COMMIT_AND_PUSH. Recovered head abfed665e14f030cd60416619a33b5310ee7d4aa, complete base tree 90f48f71206fd96df2543eb715fd9a061d0648a0. Local selected sources: /workspace/scratch/39c800e87b22/nonlocal_kinetic_KrylovSafonov. Direct HTTPS clone fails at the configured proxy; authenticated GitHub connector reads and base-tree commits are available. Preserve the complete remote tree and use expected-head non-force updates. No pre-existing task workspace or AGENTS.md in the complete 2815-entry tree.

EXECUTION: AUTO; NEW authorized 8-hour window, orientation included. Observed START 2026-10-29T16:16:04Z; FIXED DEADLINE 2026-10-30T00:16:04Z. The explicit PROJECT_WINDOW_BUDGET controls over legacy four-hour wording. Keep this deadline fixed across resumptions. Earlier windows are closed. Authorized time is not claimed elapsed work.

ACTUAL_EXECUTION_BOUNDARY: 2026-10-30T00:16:04Z. Reason: fixed eight-hour research deadline reached; unrestricted target remains unresolved. Observed elapsed wall time 28800 seconds from 2026-10-29T16:16:04Z (authorized window 28800 seconds). Research stops here; final checkpoint/commit verification may finish after the deadline. No background continuation is claimed.

## Exact authoritative target

Source: launch_message.txt. The complete marked block is retained exactly, including encoded spaces.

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

Prove the displayed Euclidean Holder estimate uniformly for each fixed d,s,lambda,Lambda over every stated kernel and bounded classical solution. Disproof requires one fixed parameter tuple for which every alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. No radial, factorization, regularity, density, contrast, geometry or occupation premise may be silently added. The inherited classical interface uses local C1(t,x), C2(v), compact-continuous derivatives and bounded measurable exterior velocities; a broader conditional-PV convention is not newly certified.

Critical interfaces: original classical realizations, uniform constants, the SAME actual selected law, finite marked-channel removal, spatial-label identification, coupled cutoff/smoothing/compactness limits, and scope of conditional results.

## Recovered research state

The previous consolidated checkpoint is preserved verbatim at [initial_checkpoint.md](research/2026-10-29-window/initial_checkpoint.md). README.md is the established overview; SUMMARY.md preserves earlier source indexes. The latest maps and handoffs are research/2026-10-28-window/README.md, its root_final_frontier_reconstruction.md, research/2026-10-28-continuation/README.md and FINAL_HANDOFF.md.

Inherited proper-class results include near-local/small-contrast, stationary d=1, angular/Hilbert/channel approximation, position-independent, affine spacetime, normal focal, Lagrangian phase, accelerated-autonomous and bounded-degree algebraic-interface classes. Their exact hypotheses and supporting audits remain at their existing paths. None establishes the unrestricted target.

LSP (limiting_spatial_label_partition_20261027a.md) reduces failure to an actual stable-comparable kinetic law carrying a nontrivial binary initial tag I=chi(t,X_t) for dt times law almost every point. Both tagged marginals solve one common forward equation. Excluding this arbitrary Borel spatial label remains central; neither phase density nor Markov uniqueness is supplied.

BCI/FFR8--9 identify the original-law finite-annulus between-tag current and prove fixed-prior small-smoothing vanishing, without paying the coupled infinite-activity limit. Binary Dini/KL budgets give no automatic power gain. Selected-crossing trace needs conditional/product-space uniform integrability. Whole-graph source routes retain extra premises and positive finite/continuous defects not shown to vanish.

## Active routes and actual workers

Root: all proof/audit and preservation work completed for this fixed window; exact continuation obligations saved.
binary_current: assigned proofs and scoped audits frozen; no ongoing work.
receiver_trace: assigned proofs and open outflow refinement frozen; no ongoing work.
coupling: assigned proofs, necessity criterion and scalarization audit frozen; no ongoing work.

NEXT_ACTION: on the exact TSC actual sharp family, prove or refute SPO's tagged smooth-test scalar forward defect for ONE fixed c; retain intervalwise absolute curvature, both anchors, source moments and fixed-scale O(alpha) classification. A fixed finite-annulus law change can be checked before its small-cutoff limit, but the diverging likelihood constants do not provide a uniform tag passage. Alternatively bound the original fresh-cohort coefficient covariance using exact common-field/independent-population structure. CRH's final-time outflow extension is a separate, narrower open interface.
ALTERNATIVE_ACTION: obtain a sharp-family pressure/transport or source-rigidity estimate, or a kinetic geometric argument using one common coefficient. ACO/URO rule out all universal smooth homogeneous difference-cost criteria at sufficiently high Cauchy contrast, even with arbitrary joint coupling of the two unequal rows. The conditional SDC bridge remains valid at parameters where a strict profile exists.

Parked failures retain their existing proofs: static Dini-to-power interpolation, generic phase-density claims, Hencl crossings without stable compensators, fixed-shape-amplitude coupling, and assuming a whole graph from LSP. The earlier 24 declined binary archive pieces remain parked, without retries.

## Persistence

LAST_VERIFIED_UPSTREAM_BEFORE_THIS_SNAPSHOT: main commit 6b650d0a21078aab77722d6b2b577a737dc58b12, tree 5147c828d53e5fa1a642948cd80e7184f7fa6392, verified 2026-10-30 00:11:17 UTC. This final boundary snapshot is based on that complete remote tree; its resulting commit is verified and reported separately.

SECOND_MILESTONE: NAD's same-law diagonal divergence is independently checked, and OCC gives the original finite-alpha lower budget without changing the physical law. The exact near-two nonlocal stationary adjoint construction NSA, bounded tempering NTP, independently audited actual-law bridge NSR, and dense-mixture integration DMI produce an actual autonomous scalar stable law with no spatial L2 patch and a finite small initial moment. Root's integration audit retains all interfaces. This is an obstruction to a universal pressure/density shortcut, not a target counterexample: there is no sharp two-anchor field or immutable tag. The second milestone did not yet include bounded-jump or anchor extensions; those are now checked in the third milestone below.

THIRD_MILESTONE: CBR retains the curvature-sensitive full binary current and pays the literal fresh-velocity source edge. ORT uses the original unclipped martingale and finite-count entropy to obtain receiver deficit O(alpha L_alpha) and a vanishing observation trace at an affordable scale. CAR preserves every original receiver cohort and derives exact two-age triangle/log-strip identities; the positive-age mixed upper bound remains open. Root independently audits each new calculation. TNR, independently audited, retains the exact bounded-jump cutoff in finite-source realization. Root independently checks FST/BCV and the compact-phase outgoing-layer construction CPS. AGH then produces one-anchor no-L2-patch laws by exact product domination, disintegration and gliding-hump mixing, with the full-support/compact-cone distinction and absence of a readable tag explicit. ACO/URO, independently audited, rule out every universal smooth homogeneous difference-only log/power criterion at sufficiently high Cauchy contrast, even with arbitrary joint Levy coupling of two fixed unequal rows. Park that broad profile-search class; this is not target failure.

FOURTH_MILESTONE: The old NBM source already paid the full-phase C/s observation trace and microscopic mixed current; the intermediate ORT novelty interpretation is corrected in binary_trace_scope_reconciliation.md and root_original_tag_and_first_source_audit.md. The genuinely new capped-count OLU receiver argument gives a position-only fixed-s risk and recovers the readable spatial tag on ORIGINAL laws with ORIGINAL lambda,Lambda, using joint path/control compactness. FSR records only a sufficiently thin channel's first receiver, retaining both source tag masses and O(alpha) source energy; its multiplicity-one occupation transfers NBM's C/s rate directly. Exact source-age log-strip current must then pay S(H-a0)log s-C. The positive-age upper estimate is still open. VCA independently rules out a projected finite-Lp maximum estimate from KABP's velocity-only contact packet alone at sigma<=1 (with the stated threshold above one); the full PDE is not contradicted. All these new statements have scoped independent root audits.

FIFTH_MILESTONE: PCC replaces finite mean L2 density by a strictly weaker pathwise collision-clock premise; a fixed positive future weight is used only for the CDF calculation, and the no-coincidence jump argument remains under the original law. Root reconstructs the criterion; its first-product-source premise remains unproved. MSP derives the binary pressure identity and preserves the uncancelled variance-contrast flux. Its additive stable birth correction is necessary at sigma<=1. BRP proves original-law positive-age ballistic risk persistence and the integrated floor c epsilon^sigma, with both rare-source factors retained; it is compatible with OLU's logarithmic upper bound. NQR, independently audited, adds arbitrarily slow positive-blur resolution to the actual nonkinetic Riesz construction; no classical field or kinetic spatial tag follows. AFR, independently audited, excludes a regular common-envelope real-phase Riesz model for asynchronously resetting intrinsic foci by original finite-channel energy. Root KPC sharpens the explicit single KES focus to integrable density bound C(T-t)^(beta-1), Lq occupation beyond q=2, and bounded pathwise clocks even through its singular endpoint; it uses KPD's literal independent velocity factor. Source indexes distinguish completed reviews from pending candidates.

SIXTH_MILESTONE: LHH's explicit local harmonic profile and HSP's strict concave-power perturbation support NSH's exact near-two NONLOCAL superharmonic function for the original NSA coefficient. The full receiving tail, angular-zero boundary layer, phase-axis regularity, overshoot and accumulating-inner-hit jump are paid; independent audit finds no gap. OCE's actual stopped-cutoff argument forces singular clock explosion after an origin hit without Markov or excursion assumptions. SCC combines NTP/NSR2 with NSH/OCE for infinite clocks despite two-sided density bounds. EAR independently reconstructs exact-coefficient retention in the finite-source realization using continuity off x=0 and PTC zero-axis occupation. PCK then gives, for each finite horizon, an actual law from one fixed independent spatial/velocity product with legitimate receiver and absolutely continuous occupation, but both clocks diverge with positive probability. PCK is independently audited. This rejects generic product-source clock arguments; it does not supply the sharp field, immutable tag or literal first-cohort history.

SIXTH_MILESTONE_ENDPOINT_BRANCH: ODF obtains exact sign-coherent focal Fourier bias under one infinite full kernel; CFU proves its actual law unique by a characteristic-function contraction. FPD's genuine microscopic Floquet chain and summable digit covariance errors yield PURE spatial endpoint singularity at prescribed countable dense times and a residual time set. ERH puts such examples in the inherited RSH proper Holder class by fixing the square budget before the radial gap length; root independently checks both statements and retains RSH's imported analytic premises. MWP/FWL give independently reviewed Fourier/Wiener propagation and positive-time smoothing for matched shells, uniformly over each terminal Fourier mode; their norm is stronger than L-infinity. No endpoint-to-occupation or bounded-data leap is made. KPC's audit is now complete. A stationary-solution/autonomous-coefficient scope conflation is corrected by a separate erratum; the scalar full-time positive class is instead the explicitly checked one-channel specialization of CWH, including its original classical realization and saved audits.

SEVENTH_MILESTONE: FCR pays original-law scalar replacement on flat clipped colours and all intermediate convex-level budgets; the transition linear action remains unpaid. ECR/PER prove vanishing-energy rigidity with two exact transpose tests and progressively weaker projected occupation bounds, including singular conditional velocities. SEA explicitly preserves a weak generator defect despite small energy and fixed tested sources; its full source is not small. Root independently checks these scoped claims.

SEVENTH_MILESTONE_CLOCK: NPW extends NSH to degree 2/3 and pairs OCE with a genuine spatial L2 test having infinite post-hit path integral. It excludes EVERY strictly positive terminal path weight with local L2 occupation, not just the two PCC clocks. The smooth product-start version has all polynomial initial moments and one interior patch; the PCK version covers every prescribed interior patch. LPT records the exact Lr threshold. Root independently audits both and retains all quantifiers. No tag or classical counterexample is supplied.

SEVENTH_MILESTONE_SPECTRUM: FGC gives common endpoint carriers for all earlier starts. PTD's three-word phase bias yields opposite all-time phase carriers, one common glued Borel coefficient and dense opposite spatial endpoint carriers. Root audits the full-kernel comparison and gluing. ELR extends TSR/LAR to real occupation and arbitrary positive-moment anchors; ACE obtains positive original reset energy for every decoder under paid adaptive gaps. SSL then proves real spatial L2 occupation for fixed sufficiently large odd geometric base from ANY initial probability, with full word/carry/reserved-damping payment and strong finite-head convergence. Binary and root independently check SSL. GCE combines actual full support/rank rigidity with one original annulus to obtain an all-decoder energy floor even for fixed gaps, uniformly through large finite heads. The full source chains remain explicit.

SEVENTH_MILESTONE_PENDING_AT_THAT_SNAPSHOT (resolved below): PEA is a complete author-checked candidate upgrading bounded Hilbert factorization from entropy to phase L^(1+delta), without an initial moment, and to spatial Lq with a moment. Independent audit is actively pending. Its factorization hypothesis is not inferred from arbitrary kernels. Next work also tests a dilation-uniform bounded-digit-cost Fourier class and retains the original classical realization before any Holder corollary.

EIGHTH_MILESTONE_POWER: PEA's full independent PAP audit reconstructs the no-initial-moment phase L^(1+delta) bound, its min-weight small-leg estimate and delta absorption, Bochner operator/weak chain-rule passage, Hilbert limit and spatial exponent. No gap was found within bounded Hilbert factorization. The extra factor bound is still not available for arbitrary kernels.

EIGHTH_MILESTONE_HOLDER: BCS extends SSL to a per-mark measurable complex Fourier measure with variation at most epsilon<a0 and bounded balanced spatial digit cost D, allowing arbitrary radial activity, velocity frequencies and kappa. Its actual law, all complex frequency words, dilation normalization, real spatial L2 and uniform Fourier tails are independently audited after correcting the shift sign. SCH gives a NEW complete d=1 classical Holder proper class with supplied GLOBAL Fourier extension: original coefficients and mark-only cutoffs retain BCS, finite-proposal phase AC pays exceptional PDE bases, conditional spatial L2 survives both original law limits, and buffered spatial-density communication contradicts OLU. Binary audits the original-classical interface; root audits analytic and communication interfaces. No limiting Fourier representation or unrestricted result is asserted.

EIGHTH_MILESTONE_SOURCE: SCE strengthens FCR occupation rarity to whole-path Doob rarity. Stopped Dynkin retains the FULL original generator and a nonnegative RECEIVING sink of mass O(alpha). First-source cohorts keep the exact unscreened product birth source by immediate loss of already bad histories. The sink's uncertainty debit is nonpositive and bounded. Root independently checks it. A single clipped action comparison still does not transfer the forward operator or its sources to a scalar law.

EIGHTH_MILESTONE_CURRENT: CCD derives separated-strip mollified crossproduct bounds from the inherited exact MI interaction identity for compact velocity tests of full stable laws. A new explicit bounded-acceleration focus has phase L^(1+delta), delta<1/2, spatial Lq for q<2, bounded moment sources and zero strip-current sources, but a nonzero singular cross-CDF defect. Root checks the formula and scope. The diagnostic fails stable/PTC/product-birth/full-tagged-support premises; excluding that defect with those actual inputs is the remaining obligation. The geometric source note reconciles the existing PSH/RCO/PC results and limits of a new Carnot A-free preprint.

NINTH_MILESTONE_RESPONSE: PJV and SAP prove original-law absolute jump response from the true near-binary martingale and terminal rare-error entropy. SAP requires only a bounded predictable integrand and its deterministic squared compensator budget. DJC then pays the full live-posterior cross term over all physical marks and the whole copy-time diagonal, using original jumps with independent copy marks, arbitrary-prior risk-weighted scores and the exact BV diagonal identity. EBD improves the error to C sqrt(alpha) log(e/alpha) via all bracket moments and exponential pairing. Independent audits find no gap in these scopes. The coefficient-revelation covariance is not a field increment: its diagonal integral remains bounded below by a positive anchor constant, and an upper contradiction is still missing.

NINTH_MILESTONE_CLASSES: SDH extends the complete BCS/SCH classical Holder class to every dimension with vector digit counting and the supplied global Fourier extension. FSD handles a fixed finite spatial generator list, independent of magnitudes or arithmetic relations; polynomial word counting gives bounded continuous spatial densities at every positive time and another all-dimensional classical Holder proper class. ODP proves spatial L2 for the free and first arbitrary dense-packet interaction terms; higher words retain an unpaid incoming-frequency/mark integration. Each has an independent root audit. No arbitrary measurable kernel representation is supplied.

NINTH_MILESTONE_PACKETS: PGB gives an original-row weighted Gram estimate and excludes uniformly biased dense focal packets without a coefficient Fourier hypothesis. CPG removes its periodization/moment loss through a real-line packet Schur bound, yielding integral |E[J exp(i N e.X_t)]|^2 dt<=C N^(-beta/(1+sigma)) for every actual original law and initially measurable |J|<=1, no density or moment assumption. Binary audits PGB and root audits the repaired CPG source. The exponent does not itself imply spatial density. Future-martingale weighting is under investigation and is not included as established in this snapshot.

NINTH_MILESTONE_SOURCE: PCS constructs a positive compact-velocity cone source comparable to full weighted occupation for every original stable row. Root audits it. CSC has separated cone currents with exactly identical positive sources but singular compression and no reverse occupation domination, even after a fresh velocity-density receiver; root audits this finite-state NONSTABLE diagnostic. All stable scales and the exact sharp martingale remain available beyond it. CCD's priority reconciliation retains the stronger inherited nonatomic/low-power crossing countertests; no generic current-only shortcut is claimed.

TENTH_MILESTONE_TRACE: SEC preserves the actual pure focal endpoint under smooth mark profiles, and RCG gives the exact reciprocal/position-clock transform. HME's summable quadratic shell likelihood and summable first-moment difference give true STRICT path-law equivalence with the correct PV drift, including the exit jump. SHT composes these into one global Borel increment-even Cauchy kernel with a conservative actual law, smooth independent phase-product start, and positive singular nonatomic transverse first-hitting-time component. Its global continuation uses finite-mark approximants after the exact stopped prefix, PTC-null clock planes, natural-filtration tests and a carried hit flag. Three independent composition/interface audits find no gap. No independent-pair or classical failure is claimed.

TENTH_MILESTONE_CONTRAST: SCT shows the SHT construction fits EVERY prescribed strict interval lambda<Lambda: narrow the positive velocity cone, extend g near v0^3, and choose epsilon/a0 small. It can therefore coexist with the inherited CLASSICAL small-contrast Holder theorem. Generic single-curve trace AC is a false intermediate requirement, even in a proven PDE regime. A universal stopping-time/fresh-receiver refinement and all-order reciprocal perturbation argument are being checked separately; this snapshot does not count them as established.

TENTH_MILESTONE_RESPONSE: Independently audited MWP extends original CPG Fourier decay to every live L2 martingale and terminal L2 path weight; its added physical-jump product term is paid by exact original energy. ASW pays actual-source final writing into a bounded spatial frequency band with cost C A K^d and full-mark gain. Neither sums arbitrary dense words. FWC/CFP independently check why future-weight Fourier gain alone does not pay a trace. BRS, audited, supplies bounded-moment mixing resets but forces their own net positive source to cost at least c alpha log q-C alpha; it does not transfer original energy.

TENTH_MILESTONE_SOURCE: CDR, independently audited, extends the complete EBD live diagonal bound C sqrt(alpha) log(e/alpha) to exact original Campbell birth cohorts, preserving observed birth time, fresh product source, all later jumps and clipping BV sources. Its exact identity isolates an order-one FRESH-COHORT coefficient-revelation current after the full live cross is paid. FSR's triangle/log-strip priority remains. An upper contradiction using exact sharp-field/common-coefficient or independent-pair structure is still missing.

ELEVENTH_MILESTONE_TRACE: ASH is independently audited at every 0<sigma<2 and every prescribed lambda<Lambda. The direct original even row, exact global existence, appended-target reciprocal generator, vanishing lower-order focal error, reciprocal exit moment, universal common carrier, original conditional PTC nonatoms, and literal first fresh receiver are paid. AHL, independently audited, lifts it to EVERY dimension with the exact projected normalization and a weighted mark-slab tail argument. A generic deterministic-hyperplane hitting-time AC premise is false even with genuine original fresh births. No independent-population spatial crossing or classical counterexample is obtained.

ELEVENTH_MILESTONE_DIFFERENCE: IDC and its independent audit establish a common singular nonatomic carrier for two independent focal endpoint differences, and a positive component in the difference of two actual Cauchy hit times. A full complex mixing tolerance is paid; two negative real Fourier means alone would not suffice. This difference is not an independent-pair spatial crossing time. ULC's earlier Cauchy restart argument is retained with its audit.

ELEVENTH_MILESTONE_SOURCE: CSM, independently audited, gives original clipping-source TV L2 norm O(alpha), and an all-birth fixed-rate Campbell full-cross bound C sqrt(alpha)[1+log(e/alpha)^2/log(e+log(e/alpha))]. The fourth overshoot moment is paid by the deterministic range/maximal phase envelope, and the observed-birth posterior is recomputed under the aggregate Campbell law. The order-one residual coefficient covariance remains unpaid.

ELEVENTH_MILESTONE_CONTROL: TSC, independently audited, constructs a separate actual law with bounds [lambda/2,Lambda+lambda/2] and full absolute velocity-curvature integral O(alpha). The finite-annulus sign control gives negative curvature drift; fixed-annulus supermartingales pass to a common limit and force a continuous decreasing compensator to dominate the full curvature clock. Its mean O(alpha), squared L2 norm O(alpha), corrected martingale and entropy pay the full live cross. This strengthens the one-field scalar-action premise; it does not identify a scalar forward generator or transfer source along a replacement law. Existing small-energy linear-action counterexamples do not automatically satisfy this stronger premise.

TWELFTH_MILESTONE_EQUIVALENCE: REO is independently audited. For every 0<sigma<2 the smooth-shell reciprocal row has finite bidirectional entropy rate and finite first-moment difference. Clamped relative ratios give true L2 likelihoods at each clamp; entropy uniform integrability and finite log give strict exact path equivalence in the limit. The PV drift cancels. The sparse target's BCS occupation transfers to original cone occupation AC, with a separate bounded positive path-weighted L2 estimate. Coarea gives AC stopped hits for almost every level on the strict crossing event; prescribed focal singular hits remain exceptional.

TWELFTH_MILESTONE_CLASSICAL: RSH proves local d=1 classical Holder regularity on a compact positive velocity interval for the supplied smooth reciprocal sparse-shell class. Exact normalized coordinates have Jacobian one, and the entropy error on a shrinking physical clock horizon is O(ell^sigma). BCS plus Pinsker gives conditional local L2 with a vanishing bounded-test error. This error vanishes in the INNER original sharp-law blowup before alpha tends to zero. Local conditional L2 survives the outer OLU limit and the SCH density-cylinder contradiction applies. The original-classical martingale realization retains the exact global state row; compact-test generator continuity pays a.e. PDE exceptions outside countable reset planes, and PTC pays those planes. Ambient continuity and constant shell phases are explicit. The theorem is a proper-class local result, not the unrestricted target.

TWELFTH_MILESTONE_RAW: RMT's independently audited exact statewise criterion for raw annular entropy is sum theta_j² M_j^(sigma−1)<infinity; graded smooth edges have weight M_j^(sigma−2)/max(eta_j,M_j^-1). First-moment cost remains finite for all sigma<2. RRH, independently audited, extends the RSH LOCAL classical theorem to raw indicator profiles for sigma<1, with uniform lattice-dilation constants and exact original generator/source continuity payment. At sigma>=1 the Lebesgue-state divergence criterion is not yet an actual-law occupation assertion; no classical failure follows.

TWELFTH_MILESTONE_PAIR: RSL, independently audited twice, proves that exact pointwise own-state-sum relative closure forces an affine target. Its four-corner focal phase flip also prevents uniformly vanishing normalized annular L1 error on fixed separated velocity cones. This blocks a particular direct transplant, not hidden-center conditioning, nonclosed relative dynamics or test-specific cancellation.

THIRTEENTH_MILESTONE_CRITICAL_PROFILE: CMS, root-audited, proves uniform reciprocal bidirectional entropy and first-moment comparison for ONE common bounded annular H^(sigma/2) profile. Annular inversion gives translations and the geometric Fourier sum is bounded by one fractional Sobolev norm. This extends RSH's complete local classical theorem at every order; unrelated profiles with separate bounded norms are not claimed.

THIRTEENTH_MILESTONE_BOREL_CLOCKS: BCR and its independent full interface audit remove the countable-reset clock restriction in that supplied global reciprocal sparse proper class. Exact scalar baseline existence plus PEA phase occupation AC and finite-head strictly positive likelihoods pay all PDE/base-agreement null sets. Individual classical Hessians pay omitted shell tails; uniform CMS/BCS comparison passes both limits. Full arbitrary-Borel original-law existence is not asserted.

THIRTEENTH_MILESTONE_RAW_PATHS: RAD and two audits prove actual reciprocal/target path-law mutual singularity for raw focal shells at every 1<=sigma<2. Actual conditional square-phase excitation and nested-time increments give divergence before live-cone exit; finite-strip stopped likelihood events separate the path measures. No singular spatial occupation or classical counterexample follows.

THIRTEENTH_MILESTONE_CAUCHY_PDE: CRH and two independent audits prove compact-original-interior d=1 classical Holder regularity for raw reciprocal shells at sigma=1 with arbitrary measurable clocks. Exact swap/cutoff, a logarithmic raw comparison and a complete nested-box absorption pay the new proof. The upper original time margin remains in its constants; final-time outflow extension and sigma>1 analogues are unproved.

THIRTEENTH_MILESTONE_EXACT_FORWARD_GAP: SPO and its root audit pay every product term on TSC's law except E integral 1_(I=i)(L_k-L_c)phi. Vanishing for each tag, every compact smooth phase test and ONE fixed scalar c would close this route. It is not a consequence already proved from the one-field absolute-curvature clock. Finite-annulus likelihood transfer loses the alpha rate required by the sharp fixed-scale classifier.

THIRTEENTH_MILESTONE_FIXED_CUTOFF: FAS, SCO and the root audit establish a true scalar-large-mark law change and its exact curvature-controlled drift. A slow cutoff gives an o(1) source and scalar smooth-test weak limit but does not preserve the alpha-rate classifier. For EACH FIXED cutoff, direct L2 likelihood transfer of the existing classifier DOES retain a nontrivial spatial tag after alpha->0. Its constants diverge as the cutoff vanishes, leaving the final information passage open.

THIRTEENTH_MILESTONE_NECESSITY: CMN and the root audit give the exact frozen all-one-shell entropy criterion rho in H^(sigma/2), via disjoint squares and a matching geometric Fourier lower bound. This is not arbitrary actual-phase necessity. CEO's original final-time outflow extension has a separate unproved bounded-data classical approximation gate.

New artifacts go under research/2026-10-29-window/. Root alone maintains this checkpoint, README.md and SUMMARY.md. At material milestones update evidence/status/indexes, create ordinary commits on the complete remote base tree, and verify main's non-force update. First checked milestone: SAC full-current squared ambiguity, TLP logarithmic actual rank trace, TCL critical-pressure-to-local-L2 label exclusion, TFS actual instantaneous flux obstruction, MPE matrix entropy identities, FSO/NCO coupling shape restrictions, and SDC strict-log direct-contact bridge. Exact scopes and audits for both milestones are in research/2026-10-29-window/README.md and SOURCE_INDEX.md. All target-closing production/profile/communication premises remain open. The fixed window is closed. The exact next mathematical actions are in research/2026-10-29-window/root_final_continuation_obligations.md. No background continuation is claimed.

FINAL_CONTINUATION: Primary: SPO tagged scalar forward defect, or communication for FAS4 fixed-cutoff scalar-large-mark laws with the sharp classifier retained. Secondary: original fresh-cohort coefficient covariance. Narrower proper-class extension: CEO/OPR penalized outflow approximation, including both spatial edges and artificial b<1. See root_final_continuation_obligations.md. OPR remains OPEN. Final SCO7c397ea627f217c2ec029bd5ea688e5c046deed6 supersedes its earlier hash only by clarifying the valid fixed-cutoff transfer.

PRESERVATION_CHECK: 2026-10-30T06:01:37Z (2026-10-30 07:01:37 CET). User requested recovery, repository completeness verification, preservation of any missing work, then pause. All 231 final research-manifest blobs matched upstream f27205b57490488f60d89579e36ea579b7e9e4a3; no missing substantive mathematical work was found. Restored 44 stale/missing local files exactly and archived five historical snapshot tooling/input files. See research/2026-10-29-window/preservation/preservation_check_20261030.md. Mathematical status and original research deadline are unchanged. No research is running.
