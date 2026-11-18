# Research checkpoint, 18 November 2026 late continuation

**Target v1 remains unresolved. Research active.** The newly authorized seven-hour window began at the observed clock **2026-11-18 15:19:51 UTC** and has fixed deadline **2026-11-18 22:19:51 UTC** (16:19:51–23:19:51 Europe/Zurich). This explicit new seven-hour budget supersedes historical windows and the generic four-hour wording. Preserve the deadline across resumptions. Last observed milestone clock: **2026-11-18 15:47:11 UTC**, 27 minutes 20 seconds elapsed; research continues.

## Repository, preservation and publication

The launch's `kinetic_krzlovSafonov` has no exact connected match. The sole connected match, `lukasniebel/nonlocal_kinetic_KrylovSafonov`, is explicitly named by its original launch and contains the complete saved target/investigation. Starting branch/head: `main`, `b48a1cd266b85235dcc1f7f1ba929b809ab02f40`. No earlier local checkout or local work existed in this workspace. Direct clone lacked authentication; authenticated GitHub connector access works. A verified sparse local git checkout retains the full repository index and exact Git objects for materialized sources.

Remote main advanced to `5d2ae5fd7aec1f5b8a934a75274aeae9fe74bbe2` during orientation. Its full tree `1143cdcae43b63552b25d0eb227b356ff342545a`, all changed research sources and navigation were integrated without losing this run's clock. Work continues on separate branch **`research/2026-11-18-late-continuation`**, created remotely at that commit. No force update is authorized or needed. The first new milestone commit is being prepared; no new pushed commit is claimed by this checkpoint yet. Ordinary task-owned commits/pushes are authorized.

Use the existing [README overview](README.md) and [current source index](research/2026-11-18-late-continuation/SOURCE_INDEX.md). The prior initial checkpoint/navigation and concurrent checkpoint remain under `research/2026-11-18-late-continuation/inherited/`. Do not overwrite the historical windows.

## Exact contract and source

Authoritative exact target: `launch_message.txt`, Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`; also `docs/research/TARGET.md`. The complete unchanged marked block is retained below. A proof needs a positive exponent and finite constant at every fixed structural tuple `(d,s,lambda,Lambda)`. A refutation fixes one tuple and defeats every positive exponent with admissible bounded classical solutions and bounded forcing. Increment evenness is not source–receiver symmetry. Retain the Euclidean norm, paired principal values, all receiving tails, true exits, original profile/law identity, actual individual clocks and the order of limits.

## Established and conditional frontier

Inherited full-class ranges: sufficiently small order in every dimension (sigma <= c_d (lambda/Lambda)^2), a larger scalar small-order range, sufficiently near order two at each fixed contrast, and small contrast at every fixed order. The unrestricted intermediate-order/high-contrast problem remains open. See the overview's exact proof links; inspect source statements before load-bearing reuse.

Inherited checked auxiliaries: BCP30 all-order two-scale cohort concentration; DCO30 nested actual-clock overlap budget; RSC30 accepted-support cancellation; FNH30/FGH30 full-mark powered-loss reductions. PFE30 obstructs an indiscriminate whole-cohort high-energy extension. JEP30/TGE30 add genuine jump-escape packing and quantitative thin-tube estimates **with extra material regularity of actual velocity planes**; FKG30 controls optimizer gradients and fast-noise tails, leaving the moderate-noise signed current. These concurrent additions are preserved, not silently assumed to prove missing premises.

New checked auxiliary results in this window:

- **GLR31:** scalar geometric-clock Lyapunov retries, unmatched mass and unnormalized moment <= C(epsilon^sigma/ell)^beta for beta>0; all accepted labels and stopping clocks genuine. Independent and root audits find no gap within this asynchronous scope.
- **GTM31:** precise lag moments, natural-scale subcritical stopping moments, and complete global common-characteristic matching at finite own stopping times. Independent audit finds no gap. Same physical time, negative logarithmic lag, and target regularity are not proved.
- **NPF31:** explicit noncircular power-law fine floor pays all inherited FGH30 face, source, gray and box costs. Root audit finds no gap in the conditional reduction. Signed FGH26 remains unproved.
- **DSB31/SEB31:** exact divergence-free singular beams and smooth-entrance small-drift singular beams calibrate occupation/current inferences. Root audit checks their stated scope; neither is an admissible stable-noise target counterexample.
- New independent audits verify FGH30's conditional reduction and TVC30 v2's genuine total-variation calibration.

**NEX31 v2 is under audit, not yet checked.** It uses actual tag-dependent sign-control rows, truncated exponential losses, exact full-mark logarithmic Fenchel remainder, opposite-tilt product control and a fast output reference for true box exits. The intended final gate is signed NEX26. Version 1 is frozen under `versions/`: root found a real nonlocal drift error because equality of own error and folded height holds only at the sender, not at opposite receivers. V2 changes the actual laws explicitly and drops the unsupported fold reserve. The unrestricted target and NEX26 remain open.

## Active work and next executable actions

Root and alternative worker: independently audit NEX31 v2's actual construction, exponential receiving tails, positive compact populations and true-box secants. Native-current worker: estimate its exact signed reserve-minus-shape-dilation integral on the same actual laws. Communication worker: seek a Bellman/renewal contraction from GLR31/GTM31 or a genuinely improved matching schedule. Alternative geometric route: remove or justify the JEP30/TGE30 material-modulus premise using actual stable jumps, not deterministic current calibrations.

Maintain source hashes and scope in the index. If a proof candidate emerges, freeze it and independently audit the entire original-target implication. Continue substantive research while this fixed window and actual environment permit; this checkpoint is a milestone, not an execution boundary.

## Exact target (verbatim)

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

