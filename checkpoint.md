# Research checkpoint — second 30 October 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour research window ACTIVE. No complete unrestricted proof or admissible counterexample.

## Repository and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; GIT_SYNC COMMIT_AND_PUSH. Recovered head 6dfe5ae886692242db39612787ae69063262c6ec, complete 3270-entry remote tree; base tree 00665cc0bc24614000d6522439b82abd25d3aea5. Local selected-source workspace: /workspace/scratch/150e915656ec/nonlocal_kinetic_KrylovSafonov. No initial local checkout or unrelated work. Direct clone failed at configured proxy; authenticated GitHub connector reads and complete-base-tree commits are available. Preserve all unmaterialized entries and use expected-head non-force updates. No AGENTS.md exists in recovered tree.

EXECUTION: AUTO. New PROJECT_WINDOW_BUDGET 8 hours, including orientation. OBSERVED START 2026-10-30T14:32:40Z; FIXED DEADLINE 2026-10-30T22:32:40Z (15:32:40 to 23:32:40 Europe/Zurich). Keep this deadline fixed across resumptions of this run. The explicit eight-hour authorization supersedes legacy four-hour wording and all earlier expired windows.

## Exact authoritative target

Source: launch_message.txt at recovered main, exact marked block:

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

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly for every stated measurable increment-even stable-comparable kernel and bounded classical solution; constants depend only on those parameters. Disproof requires one fixed parameter tuple for which every alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. Add no regularity, factorization, density, contrast, moment or geometric premise. Preserve the inherited classical interface: local C1(t,x), C2(v), compact-continuous derivatives, and bounded measurable exterior velocities; no broader conditional-PV convention is certified.

Critical interfaces: actual original classical realizations; same-law estimates; fixed structural constants; both ancient anchors and sharp spatial classifier; finite-mark removal; coupled cutoff/alpha limits; exact forward-generator identification; retention of physical time and position.

## Recovered evidence and next action

Previous complete checkpoint: research/2026-10-30-second-window/initial_checkpoint.md. README.md is the established overview. Consult research/2026-10-30-window/README.md and SOURCE_INDEX.md, and its root_final_continuation_obligations.md before using inherited conclusions.

Strong inherited facts: NCF/SSN common sharp-field law and O(alpha) curvature/source/energy budgets; Gaussian-born positive-source system; exact recent-cohort entropy and age equations (RTE/RAD); local all-order absolute spatial flux (LFX). All are conditional reductions or properly scoped partial results, not a solution of the unrestricted target. Remaining bridge: spatial communication or same-law tagged scalar forward identification.

NEXT_ACTION: reconstruct the actual recent-cohort age-direction entropy equation and estimate its transport commutator using full ancient common-field dynamics, retaining age damping, physical-time traces, local boundary flux and source histories through smoothing removal.

ALTERNATIVE_ACTION: exploit the exact positive fractional-potential mass equation or a geometric regularity consequence of fresh-source dynamics to exclude the readable physical-time spatial label.

## Work and persistence

Root owns checkpoint, overview, summary and upstream publication. Independent workers receive precise mathematical obligations and write in research/2026-10-30-second-window/. Initial target and timing recorded before substantive route work. Research remains active; auxiliary results below do not resolve the unrestricted target.


## First mathematical milestone — active second window

- USP: one exact 2-W weighted population is uniformly equivalent to the original prior, with bounded positive Gaussian self-source from time zero and total birth mass at most one. Both colors share its row. Nonzero initial data and distinct age-conditioned history rows are retained. Proof geometry_bounded_source_uniform_prior.md; independent reconstruction root_audit_uniform_source_and_positive_potential.md.
- LVM/LMT: local spacetime moments p<1+sigma are paid at every order with the exact stated initial/source moments; sigma>1 includes the local second moment. An additive stable law with zero or Gaussian initial velocity makes p=1+sigma sharp. Independent reconstruction root_audit_local_moments_and_observed_covariance.md.
- VOC: retaining a finite-variance velocity observation pays the transport covariance without original velocity moments. Removing that observation is not justified.
- DSP/PRC: in d=1 a stable-tail positive potential gives a bounded phase reaction relative to the SAME potential, while keeping the exact nonstandard current. A sigma<1 static auxiliary example shows the coefficient bounds and zero reaction mass alone cannot yield communication; it is not an original law. Independently reconstructed.
- CBP: a time-dependent finite-rate scalarization plus one weighted Brownian observation compares the ENTIRE observed birth path in both entropy directions, with cost C epsilon^(-sigma) T^(1+sigma-sigma H) for 1<H<1+1/sigma. It retains the initial right velocity derivative. Positive-age observation and Borel label stability remain unpaid. Independent audit geometry_audit_coherent_birth_path_entropy.md.
- EPD: a positive singular source forces superlogarithmic signed age-integrated transport commutator PLUS spatial cutoff flux, with smoothing removed at fixed positive age cutoffs first. This creates a precise at-most-logarithmic upper-bound success criterion, not such an upper bound. Independent reconstruction root_audit_entropy_production.md.

All new paths are under research/2026-10-30-second-window/. The current SOURCE_INDEX.md freezes exact source hashes and review scopes. No complete unrestricted proof or admissible counterexample has been obtained.

UPDATED NEXT_ACTION: use the full actual jump/ancient-field source relation to bound EPD's signed production at most logarithmically, retaining the physical-time and spatial boundary terms. The globally bounded USP denominator removes the previous n-dependent population approximation. Separately test whether CBP's coherent observation has a trace event stable enough to exploit scalar communication. Neither raw density nor Borel-label stability may be assumed.

## Upstream persistence receipt — first active milestone

The first new-window milestone was committed and main was updated by an expected-head non-force operation: 0a2a01c2d7cb9fe614f22b09a4f7be3bfe9db387, tree 16000c64070746751b5b2665a8e52df6e436a15f. Complete-tree comparison verified 3290 entries, every one of 22 snapshot files, and no unrelated upstream blob changes. Research continues within the unchanged 22:32:40 UTC deadline.

## Second mathematical milestone — active at 15:53:47 UTC

Elapsed wall time at this observed clock: 1 hour 21 minutes 7 seconds. The fixed deadline remains 22:32:40 UTC. Research continues; this is a persistence milestone, not an execution boundary.

- **GMS/QOC:** The exact spatial bit can be retained under fixed-horizon large-jump suppression and compact initial conditioning. The actual 2-W population then has global moments, bounded positive base source, a compact increment receiving matrix of full rank, and postbirth coverage at every stable order. GMS pays EPD's spatial infinity. QOC uses the actual lower jump intensity to prove stretched-exponential inverse old-cohort densities, allowing entropy transfer from the original prior to a fixed positive-age cohort with only an additive log of the prior entropy.
- **SCD/LTC:** Above sigma=1, centered linear tests give a sharper local second moment for short Gaussian-born cohorts. On GMS at every sigma, exponential original velocity moments reduce the transport-covariance coefficient to O(log^2(1/h)), uniformly through arbitrary common observation. The spatial logarithmic gradient remains unpaid.
- **OCE/OBE:** The signed observed collision remainder is at most C R^(-sigma) times recent mass even when conditional rows differ; its common-row entropy term is kept nonpositive. Fixed-scale receiving-source entropy is bounded using only the bounded BASE self-source and logarithmic moments. The exact Shannon subtraction H_phase-H_base is the conditional velocity entropy; its signed source term must be retained, without an infinity-minus-infinity operation.
- **FVO/IMO:** One explicit isotropic finite-variance rational observation is ordered by convolution as its scale increases, has the bounded log scores needed by OCE, and is itself a stable-dominated actual finite jump channel on full-tail laws. Its compact matched alternative applies to GMS. At R(h)=h^(1/sigma), the simultaneous collision bound is C/h and the covariance coefficient is O(h^(2/sigma-1)); only the common OBSERVATION-scale derivative has favorable sign.
- **ACS/ACE:** The averaged counting weight A_t=integral_0^t 2^{-(N_t-N_u)}du gives population 1+t-A_t, uniformly comparable to the original prior, and actual source qA_t/2 at the receiving state. Uniform exponential moments of qA pay matched observed phase-source entropy. The exact recent weight is 1+(A_(t-h)-A_t)/h, whose raw entropy is at most C+log(1+1/(qh)). At fixed q the path-space entropy can diverge logarithmically; at qh bounded below the changing-source family is uniformly integrable. Neither statement substitutes for fixed-source RSE.
- **CLO:** The entire-path comparison extends to a critical logarithmic velocity-observation profile. Its first log-power threshold is sharp for that protocol: at and below it two distinct additive scalar laws have mutually singular observed continuous paths. Conditioning on no fixed large jumps preserves this negative result. This is not a counterexample to the Holder target.

Independent frozen-scope audits are recorded in the current index, including root_audit_source_moments_and_observed_entropy.md, age_audit_critical_logarithmic_observation.md, flux_audit_finite_variance_scale.md, age_audit_isotropic_observation.md and age_audit_exact_counting_entropy.md. Exact source hashes, rather than these summaries, identify reviewed versions.

CURRENT_NEXT_ACTION: On a FIXED full-rank source law, derive an actual signed phase-minus-conditional-velocity cancellation or another kinetic estimate for EPD's unblurred spatial production. Keep physical-time traces. Do not replace fixed-age smoothing removal by a radius/age diagonal, differentiate a changing source as if only its observation changed, infer density from phase potential coefficients, or assume global monokineticity from a singular-part normal. A generic phase-entropy closure is ruled out by inherited genuine phase-singular laws; spatial structure must enter any valid argument.

SECOND_MILESTONE_PUBLICATION: prepared locally; append the verified upstream receipt after publication. Previous verified main remains 0a2a01c2d7cb9fe614f22b09a4f7be3bfe9db387 until that operation succeeds.
