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

FIFTH MILESTONE — TWO LARGER CHECKED WEIGHTED CLASSES: root_bounded_adjoint_weight_audit.md completely audits IWS/BAW/IWE. ONE common fixed bounded positive omega(v) with distributional L*omega=g and |g|<=M omega, globally in velocity, suffices for the Holder estimate with additional weight/defect parameters. The proof pays Hs-to-Hminus-s form by two frequency orientations, simultaneous-endpoint convolution and a diagonal hard-cutoff defect, actual original Borel-row laws, local adjoint energy, positivity and uniform overlap. An explicit d>=2 invariant family with arbitrary Borel spacetime amplitude has infinite square-sector defect for EVERY bounded positive weight and an essentially unbounded dual first moment for sigma>=1, but satisfies this theorem. Separately SWA closes the finite-square-sector class, including local velocity extension, with its quantitative extra budget. Both are proper classes; neither constructs a weight for arbitrary target rows. The earlier fixed-reversible theorem remains valid with original-tuple constants.

NEW CHECKED ACTUAL SOURCE REDUCTION: BCR projects the whole multiplicative source exactly to lambda times the old BASE law. Its normalized recent/old pair has an affine reaction and an exact centered spatial entropy identity. The carrier contradiction forces h times the signed base current to diverge after fixed-h observation removal; a uniform C/h signed upper bound would close it. The actual age label also has an aligned momentum equation and proportional physical Hessian, but PHS's deterministic Cantor split refutes uniqueness from that geometric structure alone. SIE proves the all-row incoming compact-entropy trace over the entire traversed rank interval, with no CIE premise in its scalar bounded-jump whole-graph H6 scope. It does not identify the receiving endpoint or bound its compression. Root IBA independently audits these statements and SWA/NSW/VWG/MCL.

FOURTH MILESTONE — COMPLETE CHECKED PROPER-CLASS THEOREM: the exact estimate now has an assembled proof for every original kernel admitting ONE fixed positive Borel velocity detailed-balance weight omega(v), independent of t,x. Original ellipticity normalizes its ratio, so constants depend only on d,s,lambda,Lambda. This includes K=B(v)J0(t,x,w) with arbitrary measurable joint t,x,w dependence. The additional weight hypothesis is not inferred from increment evenness. The complete frozen proof chain and independent checks are in research/2026-11-02-window/root_fixed_weight_holder_audit.md (e6dfb355b3181f45a1932bc9d7bd26431344fa55): RWS quantitative averaging, RWE actual evolution/weak-trace uniqueness/kernel/local-extension interfaces, WRP positivity/compactness/overlap, and ASH exterior-tail iteration. Actual bounded-density initial laws and local Caccioppoli avoid a killed-boundary uniqueness assumption; classical continuity recovers point values.

INHERITED SCOPE CORRECTION: XIH (research/2026-10-28-continuation/position_independent_exact_holder.md,94d5aba1342b871016686e06c4137afea11b685e) and audit c7f67091f5850bac927673bf26b7548d2c4cdea8 cover all k(t,v,w), conditional on their cited reduction chain. ASC (affine_scalar_exact_holder.md,057585e7da4b220762ed0883627d86c75bc4adcd) and root audit0e5f3491822014eea5c13cd4b2a7b51ecf195e9c cover kappa(a t+b dot x,v,w), including all autonomous kernels in d=1. Further focal-coordinate proper-class statements are saved in that directory. The source-receiver-symmetric regime omega=1 was already checked against Imbert–Silvestre (source_receiver_symmetric_known_regime.md,6231028fff96f9a554b6c6a0cefddbf346c72d0b). Root has inspected these statements and the named interfaces, not reaudited their entire historical reduction chains. The inherited near-local exact-target corollary also remains valid in its stated near-s=1 range. SAC/ASH/STV are constructive alternative proofs within broader inherited position-independent scope, not enlargements of that scope.

OTHER NEW CHECKED INTERFACES:
- STV: complete constructive A(t)B(v)j(w) Holder proof through bounded predictable switch derivatives, joint Sobolev image distortion, quadratic hitting and ASH iteration. Root audit: root_separable_clock_and_source_energy_audit.md.
- SLA/SDE: one fixed smooth leaking actual source preserves fixed-R carrier entropy divergence; one L2(dA_C) martingale gives age-uniform moving-terminal future-source energy with exact scheduled-atom cancellation.
- WSA/MCG: whole-source qualitative escape is enough. Auxiliary G=2^N has finite moments and the exact cap; its Doob ratio is scalar affine in the physical ratio. The convex entropy remainder gives favorable terminal heat and signed physical transfer O_R(l/h^2), while the individual fine current remains unpaid. MCL's log-age improvement has now been independently checked in root_interval_base_and_sector_audit.md; its fine physical young-current and observation-change debts remain.
- TSL/PPA14: bounded actual source-tag entropy lifts are W1p in proper CIE classes; compact untagged velocity entropy potentials are Lipschitz without an extra high-moment embedding.
- PSP: on localized positive-q sources, actual weighted partner measure/h tends to (w^2/q)delta_(u_pre) in every finite source-Palm Lr. CSP: for proper CIE, sigma<1 and sigma+a0<1, critical-source rank displacement/h diverges, and the normalized partner measure tends to |w|delta_(u_pre) in probability. These are PRE-source traces, not later receiving graph values.
- TNC: actual threshold-integrated normal current for arbitrary rows in the stated scalar bounded-jump whole-graph/moment scope. Threshold integration pays the inverse gap, the actual no-diagonal premise is explicit, and the source/cone signs are exact. The below-graph Borel restriction remains unpaid.
- Root reconstruction of TSL/PSP/CSP/TNC/WSA/MCG: root_source_traces_and_affine_flag_audit.md.

EARLIER RESULTS RETAINED: WCP/BHS/CPP/MCC actual pressure identities and complementarity; PPA one endpoint anchor on Pi_ac; MEC explicit tangency work; PWM/VPM/WSC weighted moment and positive-power source-clock payments; RHM/ASI/FTC/FAC/TLH signed cohort/lag comparisons; FPR exact young physical debt and nonclosing crude logarithmic C/h estimate; PRC/PUG/GRC/GPC contact gates paying all Gamma stages j>=2; direct receiving overlap and singular maximizer calibrations. Their exact scopes and frozen audits remain in SOURCE_INDEX and supporting files. OBL refutes the commuting-observation heat-loss shortcut. No extra hypothesis is silently promoted to the original target.

CHECKED ANALYTIC LEMMA: direct_variable_weight_averaging_gain.md extends the LINEAR integrability gain to arbitrary bounded positive omega(t,x,v), independently audited in root_interval_base_and_sector_audit.md. Compactness requires its separate transport derivative budget. Dynamic energy/renormalization still needs a proof; the lemma alone does not give a dynamic weighted Holder theorem.

## Exact open obligations

1. Actual base entropy: prove BCR9, a uniform signed C/h upper bound for the INDIVIDUAL base transport current as spatial observation vanishes at EACH fixed exponential age h. The source is exactly proportional to the old base law, and its tag has aligned momentum, but inverse-gap tagged pressure and the nonlinear receiving-ratio gradient are not paid. An ordinary base Markov property or proportional Hessian does not supply renormalization.
2. Rank/source geometry: prove a source-sensitive normal restriction/trace for TNC below the ordinary graph, or an equivalent legal receiving-rank chain rule. SIE's interval incoming trace is now all-row in its moment scope, but the endpoint may occupy a thin receiving subset. Compact entropy traces along the full normal current are a concrete next candidate; its cone signs alone are insufficient.
3. Direct/energy route: pay the first Gamma-resolvent stage and actual faces, or obtain an energy mechanism for arbitrary rows without assuming a bounded common adjoint weight, a finite square-sector defect, or an unproved dynamic weighted chain rule. The new weighted classes are closed in their stated scopes. The explicit all-weight obstructions rule out automatic square-sector reduction.
4. Negative route: construct an admissible bounded classical sequence for ONE fixed (d,s,lambda,Lambda) defeating EVERY Holder exponent. Singular laws, Cantor splits, receiving maps and current countermodels do not satisfy that contract.

## Active execution and continuation

LAST_MILESTONE_CLOCK: 2026-11-02T12:48:04Z; 4 hours 10 minutes 58 seconds after observed start. Fixed deadline remains 2026-11-02T16:37:06Z. This is an ACTIVE checkpoint, not an execution boundary. Continue substantive research across resumptions.

Root alone edits this checkpoint, README and publication metadata. The three research workers continue current closure, rank/source energy, and common-contact geometry. All new mathematical notes are in research/2026-11-02-window/.

NEXT_ACTION: Continue BCR's actual signed base-current bound and its source-sensitive relation to SIE/TNC. Use the continuous-rate diffuse reset, not a false proportional-Hessian uniqueness theorem. The new weighted proper-class chains and the variable-weight/log-age analytic interfaces have been independently audited; return to the unrestricted hypotheses.

PUBLICATION_STATUS: first milestone committed and pushed to main as cb9d07982c2fa16005bc735ba970c6e1e46a75b9 at observed verification time 09:13:26 UTC. Parent e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332; tree e9dad9a9cc21dabe2664ff925121268c3b996049. All 22 snapshot blobs and 3962 unrelated file blobs were verified. Non-force expected-head update succeeded. Subsequent local changes await the next milestone. Detailed receipt: research/2026-11-02-window/publication_milestone_1.json. The window remains ACTIVE.

SECOND_MILESTONE: committed and pushed to main as 7ac8f0d66165da2ebeb93cc456bb4d26a532756f; tree c27e657c64d21523eae14e89d3e2f8a574b65dcd; parent cb9d07982c2fa16005bc735ba970c6e1e46a75b9. All 43 changed snapshot blobs and 3980 preserved file blobs verified. Non-force expected-head update succeeded and remote main was rechecked at 10:15:17 UTC. Receipt: research/2026-11-02-window/publication_milestone_2.json. This local receipt/status update awaits the next commit. The fixed window remains ACTIVE.

THIRD_MILESTONE: committed and pushed to main as ec4364ea5c90842f5cdba36709b58db10bf5ab68; tree 6e78b9801d798c0695a7757b8fcaed45990e9204; parent 7ac8f0d66165da2ebeb93cc456bb4d26a532756f. All 37 changed snapshot blobs and 4019 preserved file blobs verified; 94 total snapshot files. Non-force expected-head update succeeded and remote main was rechecked at 11:30:57 UTC. Receipt: research/2026-11-02-window/publication_milestone_3.json. This local receipt/status update and subsequent research await the next commit. The fixed window remains ACTIVE.

FOURTH_MILESTONE: committed and pushed to main as e11b83dbd7018c3c018b8794c1dca55890d30ce3; tree d1b587ceaf291fca3bc010dc44ae6ede81ebd4bc; parent ec4364ea5c90842f5cdba36709b58db10bf5ab68. All 31 changed snapshot blobs and 4049 preserved file blobs verified; 118 total snapshot files, 4109 tree entries. Non-force expected-head update succeeded and remote main was rechecked at 2026-11-02 12:18:36 UTC. Receipt: research/2026-11-02-window/publication_milestone_4.json. This local receipt/status update and subsequent research await the next commit. The fixed window remains ACTIVE.
