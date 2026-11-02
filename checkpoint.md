# Research checkpoint — 2 November 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; NEW authorized eight-hour window ACTIVE.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; initial head e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332. The complete remote tree has 3993 entries and is not truncated. No AGENTS.md or OVERVIEW.md occurs in it. README.md is the established concise overview. No pre-existing local checkout or task files were present. Ordinary Git clone fails because the execution proxy is unavailable; the GitHub connector is working. Relevant files are materialized in /workspace/scratch/e2f507e26b69/nonlocal_kinetic_KrylovSafonov. Publication will use complete-base-tree commits and non-force expected-head ref updates, preserving unmaterialized and unrelated files. GIT_SYNC: COMMIT_AND_PUSH.

EXECUTION_MODE: AUTO. OBSERVED START: 2026-11-02T08:37:06Z. FIXED DEADLINE: 2026-11-02T16:37:06Z. PROJECT_WINDOW_BUDGET: 8 hours including orientation, explicitly newly authorized by the user. Zurich: 2 November 09:37:06 CET to 17:37:06 CET. The explicit eight-hour header and new-window authorization govern over the legacy four-hour wording. Do not reset this deadline on resumption. Active-work duration is not separately measured.

The previous completed window and its recovery are preserved verbatim in research/2026-11-02-window/initial_checkpoint.md and initial_readme.md, and remain in Git history. The current launch renews the research window, not any mathematical claim.

## Exact authoritative target

Source: launch_message.txt at initial main. Exact marked block follows.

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

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly over every stated measurable increment-even stable-comparable kernel and bounded classical solution. Negation requires one fixed tuple (d,s,lambda,Lambda) for which every alpha in (0,1) and every finite C fails. No source-receiver symmetry, continuity, factorization, contrast, density or moment premise may be added. Critical interfaces are the original chronological law, structural uniformity, source history and both endpoints, legitimate cutoff/limit order, physical position/time, and the classical-solution interface.

## Current mathematical state

The unrestricted target remains unresolved. No admissible bounded classical sequence for one fixed structural tuple has been produced.

SEVENTH MILESTONE — THE REGULAR ANCHORED-CLOCK REALIZATION GATE IS REMOVED ON A REPLACEMENT LAW: ABR first realizes the averaged Borel phase row with the exact original marginals, without claiming Markovity. EOS then uses Choquet in the GLOBAL compact controlled-forward-equation class. Barycentric equality of the full action occupation preserves BOTH Borel graph and feedback supports, avoiding the nonclosed zero-cost selection problem. A selected extreme component has the same graph and initial law, but may have different subsequent marginals. Extremality gives dominated homogeneous and sourced forward uniqueness; the full born-path cylinder argument pays conditional future independence at actual and randomized stopping times.

Root ECI uses that sourced-path uniqueness to compare finite inverse-clock-level sampling with ordinary uniform-time sampling. For an intrinsic continuous L2 clock whose mean phase measure is a m, state caps and the continuous-FV square identity show dA=a(t,Z_t)dt pathwise. No universal right-process family is required. All three workers independently audited the frozen ECI proof; EOS has two independent worker audits and the root EAR assembly audit. Primary Kurtz--Stockbridge Corollary 1.12 and Bishop--de Leeuw Theorem 4.2 were checked directly. FTC/PTC reprove every-time buffered nonatomicity for each selected law rather than inheriting it through a barycenter.

Consequently EAF establishes MAF's full REGULAR anchored-path bridge times off-pressure-path factorization on a suitable actual whole-graph replacement law, without MAC's former extra right-process premise. Actual source-Palm futures depend on the POSTJUMP phase; this does not give a base transition from the old graph state. Regular averaged-tag geometry corrections are bounded by positive tagged source pressure and hence o(1/h). All partners, ranks, pressures and labels are rebuilt from the selected law. The off-anchor phase clock, singular pressure, signed small-gap secant and nonlinear receiving derivative remain open. This is a genuine auxiliary improvement, not a proof of the unrestricted Holder target.

PAIRED/F0CAL SOURCE PROGRESS: PEC pairs genuine symmetric up/down births and cancels the birth boundary exactly, retaining both exit laws and a positive spatial current. Its true two-arm coupling uses no common future noise or reverse-time martingale. FSI's bi-Lipschitz focal chart turns the retained mark/source law into a bounded FULL phase birth density, and the actual inverse y clock gives dz=W a dy and row aK. The clock may vanish; only its a-weighted occupation inherits the graph, and the ambient q formula is restricted to paid differentiability points. ATC records the exact affine-tag covariance balance and the positive-pressure weighted square estimate, with its q=0 degeneration. Root PFA audits all three.

SIXTH MILESTONE — UNIVERSAL ACTUAL TRACE AND PARTIAL CURRENT: AES identifies the actual weighted partner clock by an all-time stochastic identity, with no rank BV or contrast premise. USP combines it with SIE and max-excursion control to prove the weighted incoming partner trace for all rows and all orders in the explicit scalar bounded-jump whole-graph H6 scope. Positive-q localized sources have every finite Palm Lr limit after age normalization; critical sources have displacement-normalized convergence in probability, not uniform integrability. HLS extends the identity to actual BCR/ASP history labels at fixed age. UPT gives the full unweighted positive-q trace only under proper CIE. These results supersede the weighted scope restrictions of PSP/CSP without changing the scopes of TSL or UPT. Root universal-source audit and independent worker audits are saved.

SEB proves a truly BV separated compact-entropy coordinate and source-a.s. unweighted traces away from the post-jump velocity. SSC constructs its actual finite normal cohort current, pays the birth/exit boundary and gives the critical interval occupation identity. PSC adds x to make the chart injective with a Lipschitz inverse: its AC ordinary occupation is supported where inverse slope q=1 and its AC count flux where q=0. The birth law is bounded by the complementary density 1-q. Singular current and paired-source interaction remain. OWC's one-way Cantor calibration satisfies these geometric features while failing even martingale dynamics; it is not a target counterexample.

CTI pays centered affine tag-interpolant compactness; SCP controls that component by positive actual source pressure with an o(1/h) age budget. TTC records the exact remaining posterior-gradient/averaged-tag defects, and MDF supplies bounded actual Doob tilts and mixed Monge-Ampere identities without assuming ordinary tag factorization. CPC gives collapsed entropy commutation but an explicit positive non-rank-one pair algebra shows that the algebra alone is insufficient. LCS/TCW/SKL retain the favorable signed stable state cost and the unresolved birth-resolution logarithm. Root partial-current audit reconstructs all of these interfaces.

CONDITIONAL MARKOV IMPROVEMENT: MAC identifies the complete history-tag distribution at the regular ordinary-velocity pressure endpoint, provided the actual law belongs to a Borel-right phase-Markov family. Its intrinsic partner clock, excessive occupation measure, exact characteristic measure and Revuz uniqueness input are independently audited. Finite interlacing prelimits are Markov, but the saved sharp failure law is only adapted; the requisite graph-preserving Markov realization is NOT proved. MAC also leaves singular pressure and the remaining signed nonlinear terms open.

FIFTH MILESTONE — TWO LARGER CHECKED WEIGHTED CLASSES: root_bounded_adjoint_weight_audit.md completely audits IWS/BAW/IWE. ONE common fixed bounded positive omega(v) with distributional L*omega=g and |g|<=M omega, globally in velocity, suffices for the Holder estimate with additional weight/defect parameters. The proof pays Hs-to-Hminus-s form by two frequency orientations, simultaneous-endpoint convolution and a diagonal hard-cutoff defect, actual original Borel-row laws, local adjoint energy, positivity and uniform overlap. An explicit d>=2 invariant family with arbitrary Borel spacetime amplitude has infinite square-sector defect for EVERY bounded positive weight and an essentially unbounded dual first moment for sigma>=1, but satisfies this theorem. Separately SWA closes the finite-square-sector class, including local velocity extension, with its quantitative extra budget. Both are proper classes; neither constructs a weight for arbitrary target rows. The earlier fixed-reversible theorem remains valid with original-tuple constants.

NEW CHECKED ACTUAL SOURCE REDUCTION: BCR projects the whole multiplicative source exactly to lambda times the old BASE law. Its normalized recent/old pair has an affine reaction and an exact centered spatial entropy identity. The carrier contradiction forces h times the signed base current to diverge after fixed-h observation removal; a uniform C/h signed upper bound would close it. The actual age label also has an aligned momentum equation and proportional physical Hessian, but PHS's deterministic Cantor split refutes uniqueness from that geometric structure alone. SIE proves the all-row incoming compact-entropy trace over the entire traversed rank interval, with no CIE premise in its scalar bounded-jump whole-graph H6 scope. It does not identify the receiving endpoint or bound its compression. Root IBA independently audits these statements and SWA/NSW/VWG/MCL.

FOURTH MILESTONE — COMPLETE CHECKED PROPER-CLASS THEOREM: the exact estimate now has an assembled proof for every original kernel admitting ONE fixed positive Borel velocity detailed-balance weight omega(v), independent of t,x. Original ellipticity normalizes its ratio, so constants depend only on d,s,lambda,Lambda. This includes K=B(v)J0(t,x,w) with arbitrary measurable joint t,x,w dependence. The additional weight hypothesis is not inferred from increment evenness. The complete frozen proof chain and independent checks are in research/2026-11-02-window/root_fixed_weight_holder_audit.md (e6dfb355b3181f45a1932bc9d7bd26431344fa55): RWS quantitative averaging, RWE actual evolution/weak-trace uniqueness/kernel/local-extension interfaces, WRP positivity/compactness/overlap, and ASH exterior-tail iteration. Actual bounded-density initial laws and local Caccioppoli avoid a killed-boundary uniqueness assumption; classical continuity recovers point values.

INHERITED SCOPE CORRECTION: XIH (research/2026-10-28-continuation/position_independent_exact_holder.md,94d5aba1342b871016686e06c4137afea11b685e) and audit c7f67091f5850bac927673bf26b7548d2c4cdea8 cover all k(t,v,w), conditional on their cited reduction chain. ASC (affine_scalar_exact_holder.md,057585e7da4b220762ed0883627d86c75bc4adcd) and root audit0e5f3491822014eea5c13cd4b2a7b51ecf195e9c cover kappa(a t+b dot x,v,w), including all autonomous kernels in d=1. Further focal-coordinate proper-class statements are saved in that directory. The source-receiver-symmetric regime omega=1 was already checked against Imbert–Silvestre (source_receiver_symmetric_known_regime.md,6231028fff96f9a554b6c6a0cefddbf346c72d0b). Root has inspected these statements and the named interfaces, not reaudited their entire historical reduction chains. The inherited near-local exact-target corollary also remains valid in its stated near-s=1 range. SAC/ASH/STV are constructive alternative proofs within broader inherited position-independent scope, not enlargements of that scope.

OTHER NEW CHECKED INTERFACES:
- STV: complete constructive A(t)B(v)j(w) Holder proof through bounded predictable switch derivatives, joint Sobolev image distortion, quadratic hitting and ASH iteration. Root audit: root_separable_clock_and_source_energy_audit.md.
- SLA/SDE: one fixed smooth leaking actual source preserves fixed-R carrier entropy divergence; one L2(dA_C) martingale gives age-uniform moving-terminal future-source energy with exact scheduled-atom cancellation.
- WSA/MCG: whole-source qualitative escape is enough. Auxiliary G=2^N has finite moments and the exact cap; its Doob ratio is scalar affine in the physical ratio. The convex entropy remainder gives favorable terminal heat and signed physical transfer O_R(l/h^2), while the individual fine current remains unpaid. MCL's log-age improvement has now been independently checked in root_interval_base_and_sector_audit.md; its fine physical young-current and observation-change debts remain.
- TSL/PPA14: bounded actual source-tag entropy lifts are W1p in proper CIE classes; compact untagged velocity entropy potentials are Lipschitz without an extra high-moment embedding.
- Historical PSP/CSP: their weighted conclusions have now been extended by USP to all rows/all orders in its stated scalar bounded-jump whole-graph/moment scope. Their earlier proofs are preserved. UPT and TSL retain their separate proper-CIE premises. All source partner limits are PRE-source traces, not later receiving graph values.
- TNC: actual threshold-integrated normal current for arbitrary rows in the stated scalar bounded-jump whole-graph/moment scope. Threshold integration pays the inverse gap, the actual no-diagonal premise is explicit, and the source/cone signs are exact. The below-graph Borel restriction remains unpaid.
- Root reconstruction of TSL/PSP/CSP/TNC/WSA/MCG: root_source_traces_and_affine_flag_audit.md.

EARLIER RESULTS RETAINED: WCP/BHS/CPP/MCC actual pressure identities and complementarity; PPA one endpoint anchor on Pi_ac; MEC explicit tangency work; PWM/VPM/WSC weighted moment and positive-power source-clock payments; RHM/ASI/FTC/FAC/TLH signed cohort/lag comparisons; FPR exact young physical debt and nonclosing crude logarithmic C/h estimate; PRC/PUG/GRC/GPC contact gates paying all Gamma stages j>=2; direct receiving overlap and singular maximizer calibrations. Their exact scopes and frozen audits remain in SOURCE_INDEX and supporting files. OBL refutes the commuting-observation heat-loss shortcut. No extra hypothesis is silently promoted to the original target.

CHECKED ANALYTIC LEMMA: direct_variable_weight_averaging_gain.md extends the LINEAR integrability gain to arbitrary bounded positive omega(t,x,v), independently audited in root_interval_base_and_sector_audit.md. Compactness requires its separate transport derivative budget. Dynamic energy/renormalization still needs a proof; the lemma alone does not give a dynamic weighted Holder theorem.

## Exact open obligations

1. Actual base entropy: prove a uniform signed C/h upper bound for BCR/ASP's INDIVIDUAL base transport current after observation removal at EACH fixed age h. Positive tagged pressure, the centered interpolant and regular geometry mismatch are now paid on the extreme replacement. The signed off-endpoint small-gap secant, center-shift terms and nonlinear receiving-ratio derivative remain.
2. Singular/current geometry: pay the singular-pressure part and an actual source-sensitive normal restriction/receiving chain rule. PEC gives paired birth cancellation and FSI gives a bounded full-phase focal birth, but the active clock can vanish and singular trajectory mass remains. PSC's AC complementarity does not authorize deleting singular flux or assuming vacuum divergence locality.
3. Use the paid replacement carefully: EOS/ECI/EAF remove the separate right-process premise for REGULAR anchored factorization on one selected whole-graph law. Every source and partner must be rebuilt there. Actual postjump phase births remain different from ordinary graph-phase births; dominated source uniqueness only compares the SAME full phase source. A universal right family is unnecessary for this established clock result.
4. Direct/energy alternatives: pay the first Gamma-resolvent stage and actual faces, or obtain an arbitrary-row energy mechanism without extra common-weight/sector/dynamic-chain assumptions. The three weighted additional-class theorems remain complete in their exact scopes.
5. Negative route: construct an admissible bounded classical sequence for ONE fixed (d,s,lambda,Lambda) defeating EVERY Holder exponent. The Cantor, one-way, pair-algebra and Markov-limit calibrations are not such a counterexample.

## Active execution and continuation

LAST_MILESTONE_CLOCK: 2026-11-02T14:49:56Z; 6 hours 12 minutes 50 seconds after observed start. Fixed deadline remains 2026-11-02T16:37:06Z. This is an ACTIVE checkpoint, not an execution boundary. Continue substantive research across resumptions.

Root alone edits this checkpoint, README and publication metadata. The three research workers continue current closure, rank/source energy, and common-contact geometry. All new mathematical notes are in research/2026-11-02-window/.

NEXT_ACTION: Work on the signed source secant and receiving entropy derivative using EAF's actual regular factorization and the affine-tag stress equation. In parallel, test paired source currents and FSI's bounded full-phase birth against the graph-supported ACTIVE occupation, retaining zero clock and exits. Use EOS's genuine postjump source-Palm conditional kernels, not an old base transition.

PUBLICATION_STATUS: first milestone committed and pushed to main as cb9d07982c2fa16005bc735ba970c6e1e46a75b9 at observed verification time 09:13:26 UTC. Parent e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332; tree e9dad9a9cc21dabe2664ff925121268c3b996049. All 22 snapshot blobs and 3962 unrelated file blobs were verified. Non-force expected-head update succeeded. Subsequent local changes await the next milestone. Detailed receipt: research/2026-11-02-window/publication_milestone_1.json. The window remains ACTIVE.

SECOND_MILESTONE: committed and pushed to main as 7ac8f0d66165da2ebeb93cc456bb4d26a532756f; tree c27e657c64d21523eae14e89d3e2f8a574b65dcd; parent cb9d07982c2fa16005bc735ba970c6e1e46a75b9. All 43 changed snapshot blobs and 3980 preserved file blobs verified. Non-force expected-head update succeeded and remote main was rechecked at 10:15:17 UTC. Receipt: research/2026-11-02-window/publication_milestone_2.json. This local receipt/status update awaits the next commit. The fixed window remains ACTIVE.

THIRD_MILESTONE: committed and pushed to main as ec4364ea5c90842f5cdba36709b58db10bf5ab68; tree 6e78b9801d798c0695a7757b8fcaed45990e9204; parent 7ac8f0d66165da2ebeb93cc456bb4d26a532756f. All 37 changed snapshot blobs and 4019 preserved file blobs verified; 94 total snapshot files. Non-force expected-head update succeeded and remote main was rechecked at 11:30:57 UTC. Receipt: research/2026-11-02-window/publication_milestone_3.json. This local receipt/status update and subsequent research await the next commit. The fixed window remains ACTIVE.

FOURTH_MILESTONE: committed and pushed to main as e11b83dbd7018c3c018b8794c1dca55890d30ce3; tree d1b587ceaf291fca3bc010dc44ae6ede81ebd4bc; parent ec4364ea5c90842f5cdba36709b58db10bf5ab68. All 31 changed snapshot blobs and 4049 preserved file blobs verified; 118 total snapshot files, 4109 tree entries. Non-force expected-head update succeeded and remote main was rechecked at 2026-11-02 12:18:36 UTC. Receipt: research/2026-11-02-window/publication_milestone_4.json. This local receipt/status update and subsequent research await the next commit. The fixed window remains ACTIVE.

FIFTH_MILESTONE: committed and pushed to main as 815a6062f6da3cbb67b7827eb47e1ecbc7504628; tree 6b26722c5e8803f79412016b4fd2345d605fa6df; parent e11b83dbd7018c3c018b8794c1dca55890d30ce3. All 17 changed snapshot blobs and 4076 preserved file blobs verified; 131 total snapshot files, 4122 tree entries. Non-force expected-head update succeeded and remote main was rechecked at 2026-11-02 12:50:14 UTC. Receipt: research/2026-11-02-window/publication_milestone_5.json. This local receipt/status update and subsequent research await the next commit. The fixed window remains ACTIVE.

SIXTH_MILESTONE: committed and pushed to main as a6a1c1072426a9ce342804223bc13333d3bb7184; tree a0674f97003badfa3e4158c60961990fd37a0ab3; parent 815a6062f6da3cbb67b7827eb47e1ecbc7504628. All 45 changed snapshot blobs and 4089 preserved file blobs verified; 172 total snapshot files, 4163 tree entries. Non-force expected-head update succeeded and remote main was rechecked at 2026-11-02 14:17:40 UTC. Receipt: research/2026-11-02-window/publication_milestone_6.json. This local receipt/status update and subsequent research await the next commit. The fixed window remains ACTIVE.
