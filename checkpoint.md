# Research checkpoint — 4 November 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-04 07:46:33 UTC.
FIXED_DEADLINE_UTC: 2026-11-04 15:46:33 UTC.
PROJECT_WINDOW_BUDGET: 8 hours including orientation. The explicit budget and new-window authorization govern over legacy four-hour wording. This deadline remains fixed across resumptions. Zurich: 08:46:33–16:46:33 CET on 4 November 2026. Active-computation time is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; starting upstream head 437a2f89de882463e6965e152020128b33215465. GIT_SYNC: COMMIT_AND_PUSH. Local selective materialization: /workspace/scratch/11d3c6a12147/nonlocal_kinetic_KrylovSafonov. This is NOT a complete Git checkout. No pre-existing local files or unrelated changes were found. GitHub connector read/write publication is available; preserve the complete upstream base tree and use expected-head non-force updates. Initial recursive tree contains 5095 entries, not truncated. No AGENTS.md or OVERVIEW.md occurs. README.md is the established overview and will be reused.

PROCEDURE: mathematical_research_goal.md read completely. Previous checkpoint and overview preserved verbatim in research/2026-11-04-window/initial_checkpoint.md and initial_README.md. All prior source files and history remain intact. Research resumes from the final finite-core positive-response gate, not from an earlier checkpoint.

## Exact authoritative target

Source: launch_message.txt, recovered at immutable main 437a2f89de882463e6965e152020128b33215465 (original statement retained from 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325). The following block is verbatim.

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

Prove the stated Euclidean interior Holder estimate for every fixed d,s,lambda,Lambda and every admissible bounded classical solution. A refutation must exhibit one fixed tuple for which every positive exponent and finite constant fails. Increment evenness is not source-receiver symmetry. No continuity, factorization, density, weight, contrast restriction, whole-graph premise, or extra moment assumption may be added. Auxiliary theorems retain all additional premises.

Critical interfaces: actual laws, common physical time, the original common profile, true source and receiving tails, POST-exit values, cutoff/approximation order, structural uniformity, and exact quantifiers.

## Current mathematical state — third milestone

OBSERVED_UPDATE_UTC: 2026-11-04 10:59:04 UTC. Window remains ACTIVE, with fixed deadline 15:46:33 UTC. Latest verified upstream head before this bundle: c82047f66cfa5fe0d00f9d7e69384903908633d1, read back at 09:08:46 UTC. New third-milestone files are LOCAL/PENDING until the next verified publication receipt. Root owns shared state and publication.

### Signed core and native source

SCG/NCI/CSL/NBC/YCD remain checked in their exact scopes. Native classical failure profiles retain original rows and vanishing source, near-sharp local Holder control, a fixed ancient buffer, every actual receiving tail, and actual post-exit values. At fixed radius and selector width, the law and positive-time densities are compact, but YCD retains correlated original-row/curvature Young measures, a nonnegative selector covariance, and a possible singular initial-fibre trace loss. Its averaged-horizon signed functional is not paid.

BAM now proves full critical positive-time L2 regularity for the constant baseline plus finite coarse-jump adjoint: D_v^sigma, D_x^(sigma/(1+sigma)), and transport. Critical strong convergence requires strongly convergent L2 forcing, verified at fixed alpha but not as alpha vanishes. A torus selector calibration has strong density convergence and a nonvanishing critical product; it violates the native small-source condition at velocity maxima and is not a target counterexample.

NED, in its strengthened SUP-over-active-maxima version, proves that the original source and fixed buffer pay the time integral of velocity receiving deficits at all active confined global extrema. It handles essential sources and Borel exterior values through finite-annulus Pucci passage. NET constructs selected relaxed Euler contact curves following a prescribed ballistic direction, with height, positive/negative curvature, and common receiving-fibre deficits bounded linearly by the initial/global-envelope loss. Its essential-tail radius is explicitly paid. No Jacobian, occupation coverage, collision-time trace, or change-of-law theorem follows. NPL supplies globally positive complementary fields with controlled logarithmic source. The natural-scale inward logarithmic penalty matches homogeneity but its far polynomial confinement needs C<2M while source domination needs C>2M; this specific ansatz remains parked.

### Actual finite-clock theorem and diffusion overlap

PCM/LCK/ACK/APK first established literal Poisson-time smoothing, spatial occupation bounds and, for continuous marks, phase occupation bounds in one dimension. FBN/FCP extended block and interpolation estimates to all dimensions. FCP's useful regular population is retrospective and is NOT assigned a free forward equation.

TJK supplies the needed ADAPTED population in every dimension. For pure finite clocks with |w|<=R epsilon, even predictable mark density <=M epsilon^(-d-2), total rate >=lambda epsilon^(-2), and uniformly positive upper/lower covariance rates, the actual phase occupation AFTER THE THIRD JUMP has a uniform Lq bound for one structural q>1. The earlier occupation is at most 3 epsilon^2/lambda. The proof integrates two continuous marks, splits the small inter-event gap dyadically, and interpolates its actual small mass against its density cost. The flag N>=3 has an exact forward balance with a bounded Taylor-chord matrix measure and a third-jump birth measure of mass at most one.

TSCM converts that balance into compact velocity averages using a written measure-to-compact-data reduction and Perthame--Souganidis 1998, Theorem2 plus its full-time-derivative remark. It proves TOTAL-VARIATION compactness of actual time-position occupation as epsilon tends to zero. FDR then retains the integrated covariance in the actual path limit and identifies a progressive uniformly elliptic velocity diffusion with X'=V. A conditional small-ball eigenfunction estimate, Girsanov reachability, kinetic density-point argument and rescaled Hao--Zhang occupation estimate prove that every such limiting spatial occupation density is positive almost everywhere. Total-variation transfer contradicts vanishing risk of any varying common position-only decoder. Consequently there is a uniform positive asymptotic decoder-risk floor for this finite continuous-mark class. FDR and TJK/TSCM have separate written audits; no terminal-density uniform integrability is claimed.

LPC gives the same strong spatial compactness for fixed coordinate-lattice clocks with arbitrary predictable rates bounded above/below. Its adapted population begins after every coordinate has jumped following the first birth. Actual-source lag layers, counting-measure phase Lq bounds, and sampled BMK Gaussians pay the density. Filling disjoint velocity cells preserves the spatial marginal exactly and yields a horizontal current small in Lq. The root audit checks the construction and extends FDR's risk floor to this class. Both continuous and lattice classes EXCLUDE additional infinite small-jump noise. Truncating a stable core at a profile-dependent lower cutoff loses the uniform clock constants and is not a bridge.

### Observed currents and other checked routes

LCC/RSP/SRF remain checked: original full path laws can be coupled at a selected common time; a wide Gaussian observation has risk at least1/8, but native fidelity at that observation and horizon is unpaid. BOD is an exact specified heavy-tail observed diffusion representation in its pure-jump finite-initial-moment scope, with paid deletion of LARGE jumps. BMK/CGL already provide Gaussian mesoscopic occupation; neither gives an arbitrary-resolution spatial decoder.

VOF observes only velocity, preserves the actual position, and retains a small horizontal-action current. Actual TSC curvature pays a common exact-position decoder even after the stated large-jump deletion. VCC and GCC rigorously pay coefficient-information work under that faithful observation; GCC also bounds velocity information energy. The exact horizontal mixed information current remains. HQC exhibits quantized latent transport with small horizontal action and segregated labels, blocking an abstract small-action shortcut; it lacks the exact native observation and covariance identities. Signed current cancellation does not imply absolute variation or spatial compactness.

### Next actions and exact remaining obligations

NEXT_EXECUTABLE_ACTION: test an actual infinite-core transfer with cutoff-uniform constants and true native decoder fidelity; in parallel test lower common coverage of NET's two selected near-extremal families. A lower common occupation component could suffice even if parameter laws contain singular excess mass. Keep the original row/source, fixed buffer, exact physical time and receiving/exiting values throughout.

EXACT_OPEN_OBLIGATIONS: (1) a small signed CSL/YCD response at fixed r, including the correlated curvature term and singular initial trace; OR (2) an actual-law infinite-small-core occupation/overlap or faithful observed-decoder theorem with all cutoff, horizon, source and exit prices uniform. Either route still needs the final normalization/contradiction audit. No fixed-parameter counterexample satisfying the exact target quantifiers is available.

REJECTED_OR_PARKED_ROUTES: positive variation of arbitrary shrinking-buffer realizations (EHC); unpaid old-to-new budget transfer; weak path convergence used as total-variation decoder transfer; assigning a forward PDE to a retrospective selected population; suppressing infinite small jumps at no price; terminal-density estimates inferred from time occupation; static entropy or far-barrier cancellations with discarded boundary/source terms. Current source-scope notes reconcile FRA/DO/HZS/NKO/QSP/UCT/BHR/SCB and the near-local theorem. All proper-class results retain their additional premises.

## Evidence, preservation, and continuation

All new notes and reviews are in research/2026-11-04-window; SOURCE_INDEX.md records frozen Git blob identities and exact scopes. Checked means written independent mathematical reconstruction, not formal verification. Initial README, SUMMARY and checkpoint remain preserved verbatim. Publication uses the complete upstream base tree and a non-force expected-head update; unrelated source materializations are excluded. See publication_log.md for VERIFIED receipts, readback times and preservation counts.

The authoritative target block above is unchanged. The fixed deadline is 2026-11-04 15:46:33 UTC. This is an ACTIVE checkpoint, not an end-of-window report. Continue substantive research while execution permits and time remains.
