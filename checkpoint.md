# Research checkpoint — 2 November 2026 evening continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-02 20:09:12 UTC.
FIXED_DEADLINE_UTC: 2026-11-03 04:09:12 UTC.
PROJECT_WINDOW_BUDGET: 8 hours, including orientation. The explicit new-window header governs over legacy four-hour wording. This deadline must not be reset on resumption. Zurich: 2 November 21:09:12 CET to 3 November 05:09:12 CET. Active computation duration is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; initial head 204ff674782a45cf76ccd7ee71fe865bb3a09700; initial tree 50840a087d3816d790310611d0b4474329d4b5d3. Remote main is the publication target, GIT_SYNC: COMMIT_AND_PUSH. There was no pre-existing local checkout or unrelated workspace work. Ordinary clone failed because the configured execution proxy was unreachable; the GitHub connector works. The local repository materialization is /workspace/scratch/d4130d53fc5c/nonlocal_kinetic_KrylovSafonov. It is a selective materialization, not a complete Git checkout. Publish with a complete-base-tree commit and a non-force expected-head update; preserve every unmaterialized original blob. The complete remote tree has 4262 entries and is not truncated. No AGENTS.md or OVERVIEW.md occurs in it. README.md is the established overview.

PROCEDURE: mathematical_research_goal.md read completely. Original checkpoint and README preserved verbatim in research/2026-11-02-evening/initial_checkpoint.md and initial_readme.md. All prior proofs and source files remain in the base tree.

## Exact authoritative target

Source: launch_message.txt at initial main 204ff674782a45cf76ccd7ee71fe865bb3a09700. The following marked block is retained verbatim.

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

Prove the displayed Euclidean interior Holder estimate uniformly over every admissible measurable increment-even stable-comparable kernel and bounded classical solution, for each fixed d,s,lambda,Lambda. Negation requires one fixed tuple for which every exponent alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. No continuity, factorization, weight, density, contrast, moment or whole-graph premise may be added to the target. Auxiliary results must retain all their extra premises. Actual chronological laws, common physical time, true exit records, cutoff order, structural uniformity and classical admissibility are critical interfaces.

## Reconciled inherited state

The full target remains unresolved. The most recent commit updates SUMMARY.md to prioritize research/2026-11-02-strategy/physical_martingale_mixing_strategy.md, after the older checkpoint's completed window. This new priority is an IDEA, not a proved bridge. It seeks a predictable physical response identity for the same actual sharp two-anchor family; permanent binary label, original profile martingale, signed coefficient-colour current, transport and time/exit faces are retained. The exact finite-current reduction is FMC; fixed-annulus binary algebra is BCI. MRP gives a selected actual profile martingale with small receiving-increment energy. No whole velocity graph is assumed by this route.

Inherited proper-class Holder results and the scalar bounded-jump whole-graph entropy/clock programme are preserved with their exact extra hypotheses. Their source index is research/2026-11-02-window/SOURCE_INDEX.md. No full-target proof or admissible classical counterexample was inherited.

## Current mathematical state — third milestone, ACTIVE

Last observed clock for this update: 2026-11-02 22:13:16 UTC, elapsed 2 hours 4 minutes 4 seconds from the fixed observed start. This is a live research checkpoint. The fixed deadline remains 2026-11-03 04:09:12 UTC; there is no execution boundary yet.

### Checked common law, actual sources, and full marked conversion

EPM preserves the EXACT continuous U martingale, initial joint phase/label law and full even stable bounds under one untagged Markov selection with actual-stop future kernels. The compact class explicitly includes U martingality. Later marginals, coefficients and sources must be rebuilt. BEM/BQC/SHC identify positive quadratic and Shannon defects, their adapted optional clocks, true postphase traces, the possible terminal information atom and legal same-law continuations. The state posterior is not a forward martingale.

FSC/SCB and MSC construct a compatible marked reverse compensator, including predictable opportunities. The full frozen current is R+E: R is an unpaid canonical-source refitting term (only a centered symmetric improper difference), while |E|<=2 sqrt(L B), sharpened for pure labels to C L[sqrt(B log(e/L))+log(e/L)]. For the verified additive reflected copy B_h<=CT/h. OPH pairs E EXACTLY with the original terminal U, retains its overshoot, covers dominated testing rows including FMC bins, and integrates the error over the complete copied interval (0,H). The marked score is REVERSE predictable, not a forward physical martingale transform.

FWT supplies an actual forward-adapted reflected source clock for any finite weighted full-row event source, with all small jumps retained, genuine postphase characteristic and an exponential compensator moment. SCT gives the optional POSTVALUE original-martingale trace identity. Adaptation is proved through ordinary-age projection; no universal off-support marked process family is assumed.

### One legal ordinary and receiving posterior trace

CRP is checked by root and an independent covariance audit. A single all-time strict-future averaging functional represents the cadlag posterior process. Mix ordinary uniform time, one positive full-mark weighted source and its canonical clock BEFORE invoking EPM. The retained sampling flags then give ONE Borel gamma on their common birth support, with gamma=b on ordinary occupation, b_C=gamma(post) on every receiving mark, and b_N=gamma(pre). Thus the physical jump quadratic and KL costs are EXACT, bounded by total L and L_Sh, with nonphysical/continuous/terminal residual sources retained. The receiving measure is equivalent to dt mu_t^X(dx)dv, but ordinary phase occupation need not have a density.

### Stronger spatial risk and the microscopic spatial face

SPI gives an intrinsic spatial-information reduction. EBR improves it by averaging over a receiving ball B_R rather than a fixed unit ball: its lower coefficient is c R^(-sigma), so the general beta-moment exponent is beta/(sigma+beta). Splitting the ACTUAL even row into large jumps and a small-jump L2 martingale proves the weak critical tail P(sup|V-V0|>R)<=CT R^(-sigma), without a critical moment. The sharp raw anchors or fixed-annulus initialization have bounded initial velocities and EPM preserves them. Therefore integral r_X(t)dt<=C sqrt(L), and the entropy counterpart is C sqrt(L)log(e/L) for pure initial labels. The static tail/Dirichlet exponent is sharp; no dynamic counterexample is asserted.

PST uses the ORIGINAL continuous sharp U, not regularity of the ordinary spatial posterior. A row-canceling weighted source samples the uniform receiver B_R at rate cR^(-sigma). Capping this actual clock at threshold one bounds its pathwise mass by two, so SCT pays its trace by C alpha. The discarded cap event and velocity tail both cost CR^(-sigma), outside the near-binary threshold division. With S=log(1/h), the classifier gives C[R^sigma/S+R^(-sigma)+exp(-cS)], hence C[S^(-1/2)+sqrt(alpha)]. This supplies a uniform spatial-only copied trace and pays the lower h face J=E_phase-E_space at h=alpha^p. OLU/LSP ALREADY contained a weaker capped finite-channel spatial-tag compactness method; the improved rate and compatible-copy face payment are the new contribution. The logarithmic exponent one half does not by itself cross the older OVP summability threshold.

### Exact remaining physical balance

SFT works with the original process killed at its TRUE velocity exit, preserving death colors on their own source measure, overshoots, time atoms and all time faces. The original conditional covariance Cov(I,V|X,alive) has integrated norm <=CR sqrt(L). After spatial convolution, a DIFFERENT covariance p Cov(m_R,u_R|X+noise,alive) remains. Its exact entropy identity includes the complete perspective removal segment at each exit-time atom.

For the compatible copy, the residual-current rectangle is the coarse spatial covariance plus the positive spatial-copy debit and FOUR conditional-velocity information faces J. PST now pays the lower copied-horizon face. The original covariance and exit errors vanish simultaneously on h>=alpha^p with R_alpha(h)=h^(1/sigma)alpha^(-1/(2(sigma+1))) when 0<p<sigma/[2(sigma+1)]. The other THREE J faces and the signed coarse transport/copy combination remain unpaid. A new exact copy conditional-velocity regression/centered-flux derivation is in progress and must be audited before use.

### Older entropy route and honest obstructions

CRC identifies the full old projected source clock, all atoms and its continuous sector. UNC gives normalized moments and the positive leading-log split; CAR shows fixed compensator atoms pay only O(1/h). EDR identifies source-age logarithmic exponents and a dimension-one loglog obstruction. The Brownian-reset calibration is outside the target and shows that clock continuity/moments alone are insufficient.

OMG isolates the actual-rank BV mass required by a DIRECT original-current Minty lift; existing old mass bounds concern the synchronously observed current. The new injective convex-Minty two-Cantor-stream countertest is independently checked and refutes the proposed positive dominated-subflow shortcut even in that geometry, but has zero jump floor. Diffuse even mixing breaks the simple two-stream whole graph; a full stable countermodel has not been constructed.

AFD gives a bounded density for the scalar FREE extrapolation of an actual annular source, all original small jumps retained in its sign-product proof. Capped free-source convex potentials have bounded Hessian; adding them is only a bi-Lipschitz chart change and does not pay EMD's tag debt. FCM gives an actual-source FREE common minorant; BCM pays its characteristic birth modulus simultaneously for random birth gaps. First-source sampling retains O(alpha) fidelity. Their explicit minorant-versus-logarithmic-gain constant still does not yield a contradiction. These are not actual-future density or overlap theorems.

## Exact remaining obligations

1. Control SFT's coarse spatial covariance, positive spatial-copy debit and three remaining J faces as ONE signed expression on the fixed normalized sharp two-anchor family. Audit the in-progress copy-regression identity and its all-sigma integrability before invoking it.
2. Obtain a positive structural loss/communication or oscillation gain with original chronological laws and genuine exit records; then invoke the existing audited nonlocal tail/Holder bridge.
3. Alternatively prove the same-law additive-constant entropy inequality h E R_non >= integral log(1+g_h^src)d beta_src-C, or pay the precise inverse-Minty tag-asymmetry mass/cancellation. Leading-log or free-source overlap alone is insufficient.

No complete proof, admissible classical counterexample, ordinary full-phase density theorem, automatic whole velocity graph, or favorable sign of the coarse commutator is claimed. All extra scopes and countertests remain explicit.

## Publication, workers and preservation

Milestone 1 was COMMITTED AND PUSHED to main as 5e07826fce095f8ad37879f304126aa59b37960a, tree b5ba35098c04a64cc428190c5ea59a0157e2f9b9, parent 204ff674782a45cf76ccd7ee71fe865bb3a09700. Remote verification at 2026-11-02 20:32:52 UTC checked all 21 snapshot files and preservation of 4229 prior blobs. Receipt: research/2026-11-02-evening/publication_milestone_1.json. Milestone 2 was COMMITTED AND PUSHED as b47418a3e76c94cd9bf29f53a919e954b5f2c848, tree cd91d67e7595b697490d2764f0050a8b9472c914, parent 5e07826fce095f8ad37879f304126aa59b37960a. Remote verification at 2026-11-02 21:43:38 UTC checked all 49 snapshot files and preservation of 4246 preceding blobs. Receipt: research/2026-11-02-evening/publication_milestone_2.json. A prior publication call was interrupted without advancing main; the successful retry was verified from the actual remote ref. Later receiving-trace and spatial-information work remains local pending its next audited snapshot.

Root owns README, checkpoint, SUMMARY, source index and publication. The earlier workers finished or stopped with the interrupted publication call; all their notes were preserved. Active workers are trace_geometry (geometry and independent audits), copy_current (spatial current/copy identities and nested source budgets), entropy_gate (source entropy, Minty and free-source geometry). New notes and frozen audit receipts are in research/2026-11-02-evening/. The source index records exact scopes and hashes. Every unmaterialized original repository blob is preserved through full-base-tree publication; no complete local checkout is assumed.

NEXT_EXECUTABLE_ACTION: derive and audit the stable-copy conditional-velocity/centered-flux identity combining the coarse spatial transport and positive copy debit; test its information interpolation together with the three remaining J faces. The alternative route examines exact logarithmic source-fidelity geometry and the actual Minty tag-asymmetry term.

BOUNDARY_REASON: none; genuine execution continues within the fixed eight-hour window.
