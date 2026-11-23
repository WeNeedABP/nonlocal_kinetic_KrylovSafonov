# Selected-repair research checkpoint — 23 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** New user-authorized ten-hour window.
Observed start: 2026-11-23 07:25:45 UTC (08:25:45 CET).
Fixed deadline: 2026-11-23 17:25:45 UTC (18:25:45 CET).
The explicit PROJECT_WINDOW_BUDGET=10 hours controls over the later four-hour template references. The deadline remains fixed across resumptions.

## Repository and exact target

Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
Base main: fb881e69d8a65f99c6d090b5c3767608730d6bb9.
Base tree: 3d3c58ac63e52405448cb83ee15d9c47f0a429c4.
Task branch: research/2026-11-23-selected-repair (this milestone is prepared for an ordinary branch commit; its commit is identified by the containing Git history).
Access: GitHub connector with a selectively materialized local working tree; complete Git inventories preserve untouched objects. GIT_SYNC=COMMIT_AND_PUSH via ordinary non-force GitHub object/ref updates.
Authoritative target: launch_message.txt, blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50; readable contract docs/research/TARGET.md, blob 7cec0ec9965a2ec783f4c80b2af915ee29632f24. Exact marked block retained below.

## Compact contract

Prove for every fixed (d,s,lambda,Lambda) some positive Euclidean interior exponent and finite constant uniform over all stated measurable increment-even stable-comparable kernels and bounded classical solutions; or refute at one fixed tuple for every positive exponent and finite constant. Keep the original domain, full velocity tails, essential source norm, actual classical hypotheses, source-increment evenness without source-receiver symmetry, and all dependencies. Restricted lemmas and process/toy countertests do not resolve the target.

## Recovered frontier

The merged 23 November frontier is the existing synthesis. Full-class small-order and near-local sectors, small contrast, and recorded structured classes retain their scopes. The unrestricted target is open.
The 22 November SLO/RTO construction supplies one genuine common source-feasible optimized history, an independent revealed capped future covariance, the shifted signed gap and a uniform native negative strip. NCA identifies exact constraint repair; NFR pays the matching constant-floor observer current. PGC pays unscaled pooled native action and O(1/H) unweighted exponential feature action.
GRC36 is CONDITIONAL. New SLC37 relaxes its sufficient error premise to any strictly sublinear Psi(R)/H at fixed finite relative/inverse-age exponents, with the exact parameter criterion and varying-exponent qualifications in its note. The required complete native current estimate remains unproved.

## Active action and worker ownership

Root: derive the complete fixed-terminal covariance-averaged constrained current, tracking original material terms, aligned height credit, observer payment and remaining reserve.
Parallel mathematical tasks: constrained-current cancellation; a native-history challenge to uniformity; and a possible occupation/potential mechanism on the same law. Assignments and concrete results will be recorded in the dated window index. No historical research window is restarted.
First probe: use the exact fractional-knapsack dual and source-completed current to test whether the R/H part cancels before taking the selected negative part; identify the earliest surviving term.
Fallback: express the surviving selected term through actual conditional occupation and test a bounded-potential correction with all receiving increments retained.

## First substantive milestone

- SLC37: independently audited conditional closure for strictly sublinear penalty losses, including `R^a/H` for a<1, polylogarithmic factors, and precisely tracked slowly growing clocks.
- ACK37: exact complete source cancellation and covariance-averaged knapsack formula; version-specific review status is in SOURCE_INDEX.
- RGC37: independently audited complete relative gray clock with observer intensity a/2 and a retained a/4 decision reserve. The remaining generic debit is linear R/H.
- GWC37/GTC37: independently audited auxiliary stopped and globally weighted transport clocks. The gray-weighted cost is O(log H/H) for the stated actual-history clocks; no domination of the selected posterior current is claimed.
- CTC37/PGR37/RBD37: honest critical cutoffs, exact posterior gray decomposition and a finite-state rare-birth diagnostic are recorded with their current audit status. RBD's initial reference-row clarification is preserved as an exact version.

The next executable mathematical action is to pay the hard-label source-selected
current left by the posterior decomposition, using actual kinetic history and
the retained decision reserve. The gray estimate alone does not close the proof.
Root owns navigation/checkpoint/publication; workers continue constrained-current,
history/occupation and independent challenge/audit calculations. The window is
ACTIVE; no elapsed-window or final-resolution claim is made here.

## Preservation

Previous maintained navigation/tool bytes are retained under docs/research/archive/2026-11-23-before-selected-repair/. Frozen research sources, audits, indexes, catalogs and numerical data are unchanged. New notes belong in research/2026-11-23-selected-repair/.

## Exact authoritative target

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
