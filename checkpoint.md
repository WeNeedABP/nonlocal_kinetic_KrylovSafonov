# Research checkpoint — 29 October 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. New research window ACTIVE; no complete unrestricted proof or admissible counterexample.

## Repository and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; GIT_SYNC COMMIT_AND_PUSH. Recovered head abfed665e14f030cd60416619a33b5310ee7d4aa, complete base tree 90f48f71206fd96df2543eb715fd9a061d0648a0. Local selected sources: /workspace/scratch/39c800e87b22/nonlocal_kinetic_KrylovSafonov. Direct HTTPS clone fails at the configured proxy; authenticated GitHub connector reads and base-tree commits are available. Preserve the complete remote tree and use expected-head non-force updates. No pre-existing task workspace or AGENTS.md in the complete 2815-entry tree.

EXECUTION: AUTO; NEW authorized 8-hour window, orientation included. Observed START 2026-10-29T16:16:04Z; FIXED DEADLINE 2026-10-30T00:16:04Z (Zurich 17:16:04 29 October to 01:16:04 30 October). The explicit PROJECT_WINDOW_BUDGET controls over legacy four-hour wording. Keep this deadline fixed across resumptions. Earlier windows are closed. Authorized time is not claimed elapsed work.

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

Root: actual-law spatial communication, power-occupation theorem, exact sharp-family integration and audits.
binary_current: exact unclipped martingale and two-anchor control of the surviving mark-row replacement/current defect; the scoped cosine Fourier estimates are preserved.
receiver_trace: coarse-tag-dependent fine forcing under one common kernel, after proving and auditing dense pure endpoint carriers; common carriers alone do not retain opposite tags.
coupling: independent power-occupation audit and sharp-field/current rigidity after ruling out every generic positive L2 terminal reweighting; universal smooth homogeneous difference costs remain parked at high Cauchy contrast.

NEXT_ACTION: bound FSR's positive-age mixed curvature/reveal current using its exact sharp field, two-anchor/first-source history and O(alpha) martingale energy, or obtain a family-specific clock/communication estimate. PCK now disproves generic finite clocks even from a legitimate product receiver and with occupation absolute continuity. OLU recovers spatial readability on the original laws and original ellipticity interval. NBM already supplied the full-phase C/s trace and microscopic budget; the earlier ORT novelty error remains explicitly reconciled. The actual positive-age upper estimate is still missing.
ALTERNATIVE_ACTION: obtain a sharp-family pressure/transport or source-rigidity estimate, or a kinetic geometric argument using one common coefficient. ACO/URO rule out all universal smooth homogeneous difference-cost criteria at sufficiently high Cauchy contrast, even with arbitrary joint coupling of the two unequal rows. The conditional SDC bridge remains valid at parameters where a strict profile exists.

Parked failures retain their existing proofs: static Dini-to-power interpolation, generic phase-density claims, Hencl crossings without stable compensators, fixed-shape-amplitude coupling, and assuming a whole graph from LSP. The earlier 24 declined binary archive pieces remain parked, without retries.

## Persistence

LAST_VERIFIED_UPSTREAM_BEFORE_THIS_SNAPSHOT: main commit 9fcf9d763d7992ddd5863033f02b775cd71ba454, tree 91322300c14c513e63fe977b62f77b91c688ff41, verified 2026-10-29 19:57:28 UTC. The seventh milestone is being prepared on that complete tree. Last observed clock before this update: 2026-10-29 20:43:03 UTC, 4 hours 26 minutes 59 seconds after the fixed start. Execution continues; this is not the end boundary.

SECOND_MILESTONE: NAD's same-law diagonal divergence is independently checked, and OCC gives the original finite-alpha lower budget without changing the physical law. The exact near-two nonlocal stationary adjoint construction NSA, bounded tempering NTP, independently audited actual-law bridge NSR, and dense-mixture integration DMI produce an actual autonomous scalar stable law with no spatial L2 patch and a finite small initial moment. Root's integration audit retains all interfaces. This is an obstruction to a universal pressure/density shortcut, not a target counterexample: there is no sharp two-anchor field or immutable tag. The second milestone did not yet include bounded-jump or anchor extensions; those are now checked in the third milestone below.

THIRD_MILESTONE: CBR retains the curvature-sensitive full binary current and pays the literal fresh-velocity source edge. ORT uses the original unclipped martingale and finite-count entropy to obtain receiver deficit O(alpha L_alpha) and a vanishing observation trace at an affordable scale. CAR preserves every original receiver cohort and derives exact two-age triangle/log-strip identities; the positive-age mixed upper bound remains open. Root independently audits each new calculation. TNR, independently audited, retains the exact bounded-jump cutoff in finite-source realization. Root independently checks FST/BCV and the compact-phase outgoing-layer construction CPS. AGH then produces one-anchor no-L2-patch laws by exact product domination, disintegration and gliding-hump mixing, with the full-support/compact-cone distinction and absence of a readable tag explicit. ACO/URO, independently audited, rule out every universal smooth homogeneous difference-only log/power criterion at sufficiently high Cauchy contrast, even with arbitrary joint Levy coupling of two fixed unequal rows. Park that broad profile-search class; this is not target failure.

FOURTH_MILESTONE: The old NBM source already paid the full-phase C/s observation trace and microscopic mixed current; the intermediate ORT novelty interpretation is corrected in binary_trace_scope_reconciliation.md and root_original_tag_and_first_source_audit.md. The genuinely new capped-count OLU receiver argument gives a position-only fixed-s risk and recovers the readable spatial tag on ORIGINAL laws with ORIGINAL lambda,Lambda, using joint path/control compactness. FSR records only a sufficiently thin channel's first receiver, retaining both source tag masses and O(alpha) source energy; its multiplicity-one occupation transfers NBM's C/s rate directly. Exact source-age log-strip current must then pay S(H-a0)log s-C. The positive-age upper estimate is still open. VCA independently rules out a projected finite-Lp maximum estimate from KABP's velocity-only contact packet alone at sigma<=1 (with the stated threshold above one); the full PDE is not contradicted. All these new statements have scoped independent root audits.

FIFTH_MILESTONE: PCC replaces finite mean L2 density by a strictly weaker pathwise collision-clock premise; a fixed positive future weight is used only for the CDF calculation, and the no-coincidence jump argument remains under the original law. Root reconstructs the criterion; its first-product-source premise remains unproved. MSP derives the binary pressure identity and preserves the uncancelled variance-contrast flux. Its additive stable birth correction is necessary at sigma<=1. BRP proves original-law positive-age ballistic risk persistence and the integrated floor c epsilon^sigma, with both rare-source factors retained; it is compatible with OLU's logarithmic upper bound. NQR, independently audited, adds arbitrarily slow positive-blur resolution to the actual nonkinetic Riesz construction; no classical field or kinetic spatial tag follows. AFR, independently audited, excludes a regular common-envelope real-phase Riesz model for asynchronously resetting intrinsic foci by original finite-channel energy. Root KPC sharpens the explicit single KES focus to integrable density bound C(T-t)^(beta-1), Lq occupation beyond q=2, and bounded pathwise clocks even through its singular endpoint; it uses KPD's literal independent velocity factor. Source indexes distinguish completed reviews from pending candidates.

SIXTH_MILESTONE: LHH's explicit local harmonic profile and HSP's strict concave-power perturbation support NSH's exact near-two NONLOCAL superharmonic function for the original NSA coefficient. The full receiving tail, angular-zero boundary layer, phase-axis regularity, overshoot and accumulating-inner-hit jump are paid; independent audit finds no gap. OCE's actual stopped-cutoff argument forces singular clock explosion after an origin hit without Markov or excursion assumptions. SCC combines NTP/NSR2 with NSH/OCE for infinite clocks despite two-sided density bounds. EAR independently reconstructs exact-coefficient retention in the finite-source realization using continuity off x=0 and PTC zero-axis occupation. PCK then gives, for each finite horizon, an actual law from one fixed independent spatial/velocity product with legitimate receiver and absolutely continuous occupation, but both clocks diverge with positive probability. PCK is independently audited. This rejects generic product-source clock arguments; it does not supply the sharp field, immutable tag or literal first-cohort history.

SIXTH_MILESTONE_ENDPOINT_BRANCH: ODF obtains exact sign-coherent focal Fourier bias under one infinite full kernel; CFU proves its actual law unique by a characteristic-function contraction. FPD's genuine microscopic Floquet chain and summable digit covariance errors yield PURE spatial endpoint singularity at prescribed countable dense times and a residual time set. ERH puts such examples in the inherited RSH proper Holder class by fixing the square budget before the radial gap length; root independently checks both statements and retains RSH's imported analytic premises. MWP/FWL give independently reviewed Fourier/Wiener propagation and positive-time smoothing for matched shells, uniformly over each terminal Fourier mode; their norm is stronger than L-infinity. No endpoint-to-occupation or bounded-data leap is made. KPC's audit is now complete. A stationary-solution/autonomous-coefficient scope conflation is corrected by a separate erratum; the scalar full-time positive class is instead the explicitly checked one-channel specialization of CWH, including its original classical realization and saved audits.

SEVENTH_MILESTONE: FCR pays original-law scalar replacement on flat clipped colours and all intermediate convex-level budgets; the transition linear action remains unpaid. ECR/PER prove vanishing-energy rigidity with two exact transpose tests and progressively weaker projected occupation bounds, including singular conditional velocities. SEA explicitly preserves a weak generator defect despite small energy and fixed tested sources; its full source is not small. Root independently checks these scoped claims.

SEVENTH_MILESTONE_CLOCK: NPW extends NSH to degree 2/3 and pairs OCE with a genuine spatial L2 test having infinite post-hit path integral. It excludes EVERY strictly positive terminal path weight with local L2 occupation, not just the two PCC clocks. The smooth product-start version has all polynomial initial moments and one interior patch; the PCK version covers every prescribed interior patch. LPT records the exact Lr threshold. Root independently audits both and retains all quantifiers. No tag or classical counterexample is supplied.

SEVENTH_MILESTONE_SPECTRUM: FGC gives common endpoint carriers for all earlier starts. PTD's three-word phase bias yields opposite all-time phase carriers, one common glued Borel coefficient and dense opposite spatial endpoint carriers. Root audits the full-kernel comparison and gluing. ELR extends TSR/LAR to real occupation and arbitrary positive-moment anchors; ACE obtains positive original reset energy for every decoder under paid adaptive gaps. SSL then proves real spatial L2 occupation for fixed sufficiently large odd geometric base from ANY initial probability, with full word/carry/reserved-damping payment and strong finite-head convergence. Binary and root independently check SSL. GCE combines actual full support/rank rigidity with one original annulus to obtain an all-decoder energy floor even for fixed gaps, uniformly through large finite heads. The full source chains remain explicit.

SEVENTH_MILESTONE_PENDING: PEA is a complete author-checked candidate upgrading bounded Hilbert factorization from entropy to phase L^(1+delta), without an initial moment, and to spatial Lq with a moment. Independent audit is actively pending. Its factorization hypothesis is not inferred from arbitrary kernels. Next work also tests a dilation-uniform bounded-digit-cost Fourier class and retains the original classical realization before any Holder corollary.

New artifacts go under research/2026-10-29-window/. Root alone maintains this checkpoint, README.md and SUMMARY.md. At material milestones update evidence/status/indexes, create ordinary commits on the complete remote base tree, and verify main's non-force update. First checked milestone: SAC full-current squared ambiguity, TLP logarithmic actual rank trace, TCL critical-pressure-to-local-L2 label exclusion, TFS actual instantaneous flux obstruction, MPE matrix entropy identities, FSO/NCO coupling shape restrictions, and SDC strict-log direct-contact bridge. Exact scopes and audits for both milestones are in research/2026-10-29-window/README.md and SOURCE_INDEX.md. All target-closing production/profile/communication premises remain open. Work continues within the fixed window; no background continuation after the final response is claimed.
