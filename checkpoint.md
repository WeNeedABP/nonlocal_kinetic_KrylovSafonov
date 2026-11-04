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

## Current mathematical state — second milestone

OBSERVED_UPDATE_UTC: 2026-11-04 09:05:45 UTC (observed clock; precise publication times are in publication_log.md). Window remains ACTIVE. First verified new upstream head: 1cfd267c8167690d74e29477aa61a5245f1d3aab, read back at 08:15:46 UTC. The second bundle is being prepared; do not claim it is pushed until the receipt is appended. Root owns shared state files and publication.

The previous positive-response gate is now sharpened to a SIGNED response on original classical target-failure blowups. SCG and NCI are checked. NCI retains a fixed ancient buffer, the original rows and source, near-sharp local Holder control, the complete velocity receiving tail, and actual post-exit values. For fixed r, the signed J plus vanishing alpha/source/exit errors is at least a positive structural communication mass. Same-row small perturbations have a small signed response by an exact endpoint/coarse identity; EHC's large positive variation cancels in that identity.

CSL is checked: at fixed alpha,r,eta, its tanh selector gives a canonical actual finite-proposal law; native convergence gives full path-law TV convergence. A genuine coarse weak-star subsequential original row is retained. The signed response has a derivative-free endpoint/coarse limit. NBC is checked: the constant baseline core separately has a convergent adjoint frequency pairing at fixed alpha, including singular initial fibres and the true exit sink. Its available bound loses 1/alpha; rough row multiplication is not controlled by density regularity alone.

YCD is checked: as alpha decreases to zero at fixed r,eta, the finite-core densities are compact in C([delta,H];L1) for every delta>0. A joint Young measure retains the actual correlation E[k delta^2 F]. The selector produces a nonnegative covariance, bounded below by c_eta Var(delta^2 F). The singular initial-fibre pairing is retained separately; a weak interior limit need not preserve it. YCD7, understood after time-averaging terminal horizons, is the exact remaining signed functional. No favorable upper bound is proved.

LCC and RSP are checked. The maximal normalized completion displacement is O(r^(1-sigma/2)sqrt(log N)+r log N). RSP's true stopped-prefix construction preserves full original path laws and supermartingales in an alternating stage filtration. Common time/phase mass per unit log-time trial is at least c r^(sigma+2sigma^2). SRF is checked: for a selected common time, sufficiently wide Gaussian observations of the original phases have Bayes classification error at least 1/8. The same stopped observation lacks a faithful common-profile decoder; existing fixed-terminal trace theorems are not a substitute.

BOD is independently checked in its pure-jump, finite-second-moment initial scope: a positive segment matrix gives an exact local kinetic forward equation for a specified heavy-tail observation of a bounded-jump law. The quotient matrix is uniformly elliptic and smooth in phase, so its one-time laws are those of a local kinetic diffusion. Hao--Zhang Theorem2.7 supplies the observed L^gamma occupation estimate. Deleting physical jumps above R preserves smaller compensators and costs at most exp(C T R^-sigma) in domination. Taking T/R^sigma proportional to log(1/alpha) can pay nonnegative old-law budgets, but not the spatial decoder. Prior BMK/CGL already give Gaussian mesoscopic occupation control; BOD is a different exact representation, not the first such occupation theorem or an improvement of their spatial noise scale.

NEXT_EXECUTABLE_ACTION: derive a signed upper payment for the specified CSL/YCD functional, using native dynamics and its fixed time buffer. Test positive-time L2 adjoint regularity to separate the rough-row defect from the initial trace. In parallel, determine whether velocity receiving energy plus actual transport pays the spatial part of BOD/BMK observations, keeping the true deletion price. Three workers remain active on complementary analysis/audits.

EXACT_OPEN_OBLIGATIONS: (1) signed core/endpoint payment at fixed r on the actual selected law, including correlated coefficient/curvature and any initial trace loss; or (2) a faithful common-profile decoder on precisely the selected or diffusive observed experiment, with all horizons and source/exit costs paid. Either successful route still requires the final contradiction/normalization audit. No fixed-parameter counterexample to the target is available.

REJECTED_OR_PARKED_ROUTES: unbuffered positive variation is not controlled by approximation alone (EHC); arbitrary old-to-new budget transfer, free replacement of original rows, deletion of receiving tails, and time-forgotten overlap are invalid. LCC/RSP raw sharp-modulus estimates lose to physical dilation. BMK/BOD occupation bounds do not themselves transfer color. Hilbert factorization remains a genuine extra restriction; its time-dependent extension was rechecked. Relevant supporting proofs, not summaries alone, govern each conclusion.

## Evidence, preservation, and continuation

All new mathematical notes and reviews are in research/2026-11-04-window; SOURCE_INDEX.md records frozen Git blob identities and exact scopes. Checked means written independent mathematical reconstruction, not formal verification. Initial README, SUMMARY and checkpoint are preserved verbatim. Publication uses the complete upstream base tree and a non-force expected-head update; unrelated source materializations are excluded. See publication_log.md for verified receipts and tree-preservation counts.

The authoritative target block above is unchanged. The fixed deadline is still 2026-11-04 15:46:33 UTC. This is an active checkpoint, not an end-of-window report. Continue substantive research while execution permits and time remains.
