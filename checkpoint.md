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

## Current evidence and unresolved obligation

The previous final source index is research/2026-11-03-evening/SOURCE_INDEX.md. Statements in the initial checkpoint are inherited claims until their source is inspected. The precise FCS/TCO/LFR proof and audit files are being inspected now. Their claimed prelimit bound is alpha+K_(n,r) >= c r^p minus explicit approximation/exit/tail errors, where p=sigma(1+sigma) in d=1 and sigma+2sigma^2 in d>=2 and sigma=2s. K_(n,r) is positive core response on the NEW tagwise finite-core sign laws, not the old TSC law.

NEXT_ACTION: at one fixed small structural radius r0, formulate and pay the SIGNED fixed-terminal core expectation on selected classical sharp-profile realizations with a fixed additional ancient buffer. Finite-n stopped Ito retains cancellation; a deterministic two-jump full-phase component suffices. EHC shows that positive-variation estimates cannot be inferred for arbitrary shrinking-buffer realizations. The approximation limit precedes alpha tending to zero. A universal fixed-buffer bound is not yet proved.

ALTERNATIVE_ACTION: develop a direct kinetic oscillation mechanism and test possible sharp-profile counterexamples to the core bound. Three actual workers have these distinct research/audit assignments; root is the sole checkpoint writer and publication owner.

REJECTED_OR_PARKED_ROUTES: original-law curvature budgets do not automatically transfer to the new sign laws; generic fixed-time mixing is invalidated by focal examples; uniform one-sided envelopes alone do not pay the core rate. Exact limitations and reopening conditions remain in the previous source proofs.

ARTIFACTS_AND_ACTUAL_WORKER_STATE: orientation and selected supporting sources exist locally; initial snapshots preserve previous state. Two new auxiliary results now have written independent reconstructions: EHC (unbuffered realization contamination and fixed-buffer repair) and LCC (maximal log-time completion and original-law stopping-grid coupling). See the current source index. Initial publication is being prepared; no new upstream commit is claimed until verified. Continue substantive work while authorized time and actual execution permit.

## First new mathematical checkpoint

EHC source and parent audit: research/2026-11-04-window/challenge_endpoint_heat_contamination.md and root_audit_endpoint_heat_contamination.md. The exact same-row perturbation has source O(epsilon rho^-sigma), but on every rebuilt fixed-r sign law its positive core work can exceed any prescribed amount. This is only an unbuffered approximation artifact. Selecting a fixed ancient future buffer removes that heat construction; generic buffered payment is open.

LCC source and separate-agent audit: research/2026-11-04-window/root_log_time_completion_coupling.md and regularization_audit_log_time_completion.md. A deterministic growing cutoff becomes constant in log time. Its maximal completion displacement over N trials is O(r^(1-sigma/2)sqrt(log N)+r log N). Coupling full conditional original-plus-completion segments yields a common stopping grid with positive probability after polynomially many trials. Old grid supermartingales survive; no continuous-time joint-filtration assertion is made. A faithful normalized stopped decoder is unproved, and the known physical dilation/range costs prevent closure from the sharp modulus alone.

CHECKED means written mathematical scrutiny, not formal verification. The exact target remains unresolved and the authorized window remains ACTIVE.
