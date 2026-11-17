# Research checkpoint — active ten-hour continuation, 17 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; authorized window ACTIVE.
No complete proof or fixed-tuple counterexample is established.

## Fixed timing, exact target and repository

- Observed start: **2026-11-17 08:04:46 UTC** (09:04:46 Zurich).
- Fixed deadline: **2026-11-17 18:04:46 UTC** (19:04:46 Zurich).
- Explicit ten-hour PROJECT_WINDOW_BUDGET controls residual four-hour prose.
  Keep this deadline fixed across all resumptions of this run.
- Last milestone clock: 09:18:45 UTC; elapsed 1 h 13 m 59 s. This is not an
  end-of-run clock or a claim that execution continues after a final reply.
- Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
- Local root: /workspace/scratch/41f3f63a74dd/nonlocal_kin_krylov.
- Branch/upstream: main / origin/main. GIT_SYNC: COMMIT_AND_PUSH.
- Initial head: 5205aae875caa56c2a90d521d77fce7693287ec6.
- Verified first publication: d4aceb26772b78990e437fdadfaac641ce2250bd.
  Full tree d4cc45461bfe95bb0b163b003b980f5a47b2f946 preserves every initial
  file and exactly the first manifest's changes. Local HEAD/index match it.
  The second bundle is being assembled; its publication is not presumed.
- Selected GitHub connector supplies repository access. Direct CLI clone
  lacks credentials. Exact Git trees/full sparse index are reconstructed;
  only relevant files are materialized. Do not delete unmaterialized paths.
- Authoritative complete target: launch_message.txt, blob
  524f80602f92cc3a7529e4dff5a6d3a849de0c50; identical block in
  docs/research/TARGET.md, blob 7cec0ec9965a2ec783f4c80b2af915ee29632f24.
  The exact block is retained below without changes.

For EACH fixed (d,s,lambda,Lambda), some alpha in (0,1) and finite C must
work uniformly for all admitted kernels and classical solutions. A
refutation must fix ONE tuple and defeat EVERY positive alpha and C.
Preserve Euclidean norms, full tails, paired principal value, true exits,
bounded h and all stated classical hypotheses. Row increment evenness
is not source-receiver symmetry. Proper-class premises are not universal.

## Current mathematical state

**Target v1 UNRESOLVED. The authorized ten-hour window remains ACTIVE.**
Start 08:04:46 UTC; fixed deadline 18:04:46 UTC.
Observed milestone clock: 09:18:45 UTC (elapsed 1 h 13 m 59 s).
First bundle is pushed to main at `d4aceb26772b78990e437fdadfaac641ce2250bd`;
its complete recursive tree was checked against all initial paths.
This next snapshot is being assembled; no future publication is presumed.

## Reviewed mathematical advances

- **PCM27:** a Student marginal and conditional total covariance retain
  the FULL ambient velocity covariance under partial position observation.
- **BAM27:** anchored numerator/denominator comparisons give uniform
  original-color conditional moments without any spatial birth moment.
  The anchor is integrated before division; it is not revealed.
- **CND27 v2:** the fixed-dimensional lift has a common cylindrical native
  decoder with unchanged original source/count weights. Version 1 had an
  unsupported compact-source premise; the audit found it and v2 uses the
  actual small-order spatial tightness. The original source need not change.
- **PJD27/PJF27:** projected pressure is bounded by A_epsilon R+B_epsilon J,
  where B_epsilon=C epsilon^(-4b/p_*), with no inverse covariance loss.
  An explicit shrinking-noise schedule pays this with retained damping.
  The physical clock is bounded; the Student tail-power cost remains.
- **SEE27/SPB27:** exact Student extension energy, identified zero/infinite
  observation endpoints, profile mixtures and refits. Every boundary and
  profile-index flux is retained.
- **BND27:** the paid scalar Bessel supersolution has an adverse lower-noise
  normal flux. A genuine product-edge observation example proves that
  interior positivity and PFF-type fine decay do not remove it.
- **CCA27 v2:** weak spatial tightness plus a velocity moment p>2 suffice
  for the compact-core affine lower risk. Its OGC corollary keeps its
  original stronger hypotheses.
- **APF27:** actual annular evolution gives spatial covariance at positive
  age; the literal product source then has a nonvanishing focal affine
  risk even as additional observation noise vanishes. Full source/birth
  weights are retained. Its focal propagation is still open.
- **RJF27:** the absolute joint current is o(risk) throughout ORD's allowed
  Student-profile range, on that exact q=1 one-color family.
- **RLT27:** the exact reset-count likelihood threshold improves the
  bounded-error transfer calculation, but does not supply a final-flight
  strong trace.

Exact sources, scopes and matching reviews are in the current SOURCE_INDEX.
These are internal written reconstructions, not formal certification.

## Current reductions and exact obligations

**CWG27 v2** has passed its independent scoped audit: the complete PFF width budget,
fixed-noise time compactness and actual full row fluxes appear to preserve
a spatial color graph and one common natural forward row in the weak limit.
It explicitly mixes birth records before observation; continuously revealed
records require their own compactness. It asserts no density or Markov
uniqueness. **SLO27**, independently checked, retains the full cross-moment forcing and unspent
score squares. A direct slope pairing only recovers the original ledger.
**BFE27**, independently checked, identifies a fractional boundary energy under stated positive
spatial Gram-density hypotheses; those are not supplied for native limits.

Next actions: use the checked SLO/BFE identities and CWG reduction; derive/pay the complete focal
collision current from APF to the native fine face; or exclude the actual
spatially segregated common-row configuration. Keep the literal original
source, true exits, full marks and fixed-alpha order in every route.

## Work ownership and continuation

Root owns navigation, source index, preservation and publication.
Workers audit_pressure, joint_current and alternative_route remain active.
All task artifacts are under research/2026-11-17-morning-continuation/.
Their exact hashes/statuses are in SOURCE_INDEX.md. No complete-candidate
status is inferred from a scoped auxiliary review.

Continue substantive mathematics within the fixed window. Do not stop at
this checkpoint merely because a reviewed bundle has been saved.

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
