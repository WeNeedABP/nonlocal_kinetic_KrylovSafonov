# Research checkpoint — new ten-hour continuation, 17 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized window ACTIVE.
No complete proof or fixed-tuple counterexample is currently established.

## Execution and repository

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`.
- Root: `/workspace/scratch/41f3f63a74dd/nonlocal_kin_krylov`.
- Branch/upstream: `main`, `origin/main`; GIT_SYNC: COMMIT_AND_PUSH.
- Starting head: `5205aae875caa56c2a90d521d77fce7693287ec6`.
- Complete starting tree: `bfdac4faf9dd49c7d3a27ce02ee85ed5c9d9320e`.
- Observed start: **2026-11-17 08:04:46 UTC** (09:04:46 Europe/Zurich).
- FIXED deadline: **2026-11-17 18:04:46 UTC** (19:04:46 Europe/Zurich).
- The explicit ten-hour PROJECT_WINDOW_BUDGET controls residual four-hour wording.
  This deadline is new for this launch and must remain fixed across its resumptions.
- Direct clone lacks command-line credentials; the selected GitHub connector works.
  Exact base commit and all tree objects/full sparse index reconstructed; only
  targeted files materialized. No pre-existing local repository work existed.
  Root owns preservation and publication; separate workers own scoped notes/audits.
- Prior navigation/checkpoint bytes preserved in this window's `inherited/`.
  The previous expired window does not control this launch. No historical
  background task is assumed running. No new commit has yet been published.

## Exact authority and contract

Authoritative source: `launch_message.txt`, Git blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`; identical marked target in
`docs/research/TARGET.md`, blob `7cec0ec9965a2ec783f4c80b2af915ee29632f24`.
The complete target is retained verbatim below, including escaped spaces.

For EACH fixed (d,s,lambda,Lambda), some alpha in (0,1) and finite C must
work for EVERY admissible kernel and bounded classical solution. A disproof
must fix ONE tuple and defeat EVERY positive exponent and finite constant.
Preserve Euclidean norms, full receiving tails, principal value, bounded h,
actual classical hypotheses and true exit values. Increment evenness does
not imply source-receiver symmetry. Extra premises remain on proper-class
results and every stochastic law/profile identity and limit is explicit.

## First mathematical milestone

**Exact target v1 UNRESOLVED; this NEW ten-hour window remains ACTIVE.**
Observed start: 2026-11-17 08:04:46 UTC; fixed deadline: 18:04:46 UTC.
The initial head is `5205aae875caa56c2a90d521d77fce7693287ec6`.
The exact target and original navigation were recovered without changing
any mathematical hypothesis. Complete initial trees and the 7,481-file
index were reconstructed; targeted local files are verified by Git hash.
The first task-owned publication is pending at these bytes.

## Supported changes to the frontier

Every CHECKED claim below has a frozen source and a separate scoped written
review in [this window's index](research/2026-11-17-morning-continuation/SOURCE_INDEX.md).
This is internal mathematical scrutiny, not formal verification.

- **ORD26:** the previously pending review found no gap in its fixed-law,
  fixed-width one-color obstruction to separate weighted-pressure payment
  by risk plus retained affine damping. No signed-current failure follows.
- **RJC27:** on a nonempty narrower Student-profile range of the SAME actual
  OAF/ORD family, the ABSOLUTE joint pressure/score contraction is o(risk).
  Both reward-dependent factors are retained. This validates the importance
  of estimating the joint current directly; the immutable bit is still zero.
- **OCL27 / OGC27:** original product-born colors supply linear current
  estimates at every fixed positive noise width. OCL uses conditional third
  moments and requires sigma>3/2; OGC uses separate global moments and works
  at all orders after the stated fixed rebuild. Both have explicit divergent
  inverse-width clocks and retain all ordinary physical feature damping.
- **PPC27:** the FULL ambient-D law admits an m-coordinate Student observation
  with the same every-output covariance floor. Conditional p_* moments cost
  epsilon^(-beta), when beta>m and beta+p_*<D+2sigma. Binary pressure then
  obeys |T_I|<=C epsilon^(-1-3beta/p_*) Phi_sigma(epsilon)^(-1) R_I.
  D is chosen once; no lower-dimensional natural-law identity is used.
  The native partial-coordinate decoder/face interface remains separate.
- **SSC27:** exact Student log-scale differentiation retains a localized
  residual production. The complete moving-width ledger involves the
  PROJECTED pressure P=int m tr(H Sigma^(-1)H^T), which is at most M_e,
  together with negative feature work and negative noise-core residual.
  The bare tail-margin scale clock is sharp at genuine product birth.

## Exact remaining gate and next action

Pay the JOINT immutable pressure, retained full feature damping and actual
observation-change production on the same original-color law. Fixed-noise
linear clocks diverge too quickly for PFF's logarithmic fine risk. The
larger weighted residual M_e is not a necessary intermediate quantity;
its obstruction does not settle the smaller projected pressure P.

Connect the verified raw-position fine family to a nonvanishing compatible
coarse observation, retaining original birth/time weights and the fixed-alpha
classical order. A recent population still owes its literal original-parent
source and optimizer refit. Alternatively close a genuine native two-color
communication or zero-noise inverse-pressure argument.

Active follow-ups: audit the full-profile remote-reward extension and the
stronger compact-core risk floor; derive the exact Student profile/refit
hierarchy; continue the actual reset/last-flight chronology. The root
entropy probe was reconciled with EPG/QUD: their noise exponents remain
critical or worse and cannot be republished as an unsmoothed density bound.

## Work ownership and publication

Root owns shared navigation, source index and publication. Workers
`audit_pressure`, `joint_current`, `alternative_route` remain active.
First publication is being assembled from the separately reviewed frozen
sources. All artifacts are in `research/2026-11-17-morning-continuation/`.
No work is represented as continuing after a final response; this run is
currently executing within its fixed window.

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
