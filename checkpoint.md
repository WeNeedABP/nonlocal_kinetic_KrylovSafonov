# Research checkpoint — recovered branch handoff, 6 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED.

## Recovery scope and current authorization

This handoff integrates preserved research; it does not start or continue a timed mathematical research window. The recovered checkpoint at `b84ef4c` was a mid-window sixth mathematical milestone. Its recorded 6 November deadline is historical; neither window closure nor the recovery of every later commit is established.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov.
ORGANIZED_MAIN_BEFORE_RECOVERY: c747b08b2d998cc936ae8bfee9d74942d7809563.
COMMON_ANCESTOR: 8a4de38661f3fbb25ac5ae613f63a1bc90751685.
LATEST_RECOVERED_RESEARCH_COMMIT: b84ef4c26ed4f389b0c84f55ad7003303ccbf232.
RECOVERED_BRANCH_COMMITS: 7; six mathematical milestones and one historical catalog commit.

The delta contains 121 added files and five updated navigation files, with no branch deletions. All 97 files in the recovered research window and the 24-file historical catalog are unchanged. The [recovery report](docs/research/recovery-2026-11-06/README.md) records the exact chain, search limits and prior navigation versions.

## Read next

[SUMMARY.md](SUMMARY.md) → [current state](docs/research/CURRENT_STATE.md) → [open obligations](docs/research/OPEN_PROBLEMS.md) → the exact proof and matching audit. Use [results](docs/research/RESULTS.md), [approach history](docs/research/APPROACHES.md), [claim records](docs/research/claims.json), and the [new catalog](docs/research/catalog-2026-11-06-recovered/README.md).

## Supported progress and unresolved gates

- **Native route:** FLR/LPB/CFE/FCE remain the inherited contact framework. MTP/CML/NFD improve source, common-time geometry and finite-projection density; density does not establish overlap at one fixed finite height.
- **Scalar fan:** SOF pays the common outer range event in the actual ordered scalar family. Its limiting endpoint map still needs absolute continuity, or a replacement criterion giving both target coverage and null-image control. Scalar progress does not establish the target in every dimension.
- **Common-profile work:** NUP/NTR/NEL preserve the same positive profile and control simultaneous positive work exponentially. Time-weighted switches retain their mesh dependence; work control does not alone prove no switching or a probability lower bound.
- **Actual-law alternative:** QOC's own-phase deficit is uniform in source age; spatial decoder fidelity still keeps an inverse-age curvature cost. QBT separately bounds ballistic observables but retains unresolved source/noise costs in its tested macroscopic regime. QPS/QPE operate at short age and retain an unpaid affine-carrier/communication interface. Do not combine these regimes without one compatible parameter ledger.
- **Signed alternatives:** GCF/GLC retain the complete transformed drift and signed height-level contribution. The inherited CSL/YCD route still owes covariance and singular initial-fiber trace control.
- **Restricted results:** all earlier additional premises and constant dependencies remain explicit; the recovered Brownian/coarse-observation conclusions are auxiliary proper-class results, not new unrestricted Hölder theorems.

NEXT_RESEARCH_ACTION_IF_AUTHORIZED: OPEN-1's actual scalar endpoint-map regularity test, preserving original source/receiver identities; consult its all-dimensional acceptance condition.
SUPPORTING_TEST: OPEN-2's signed GSE/GLC upper-debit estimate, retaining the complete drift and space/time/height-level faces.
ALTERNATIVES: OPEN-3's actual-cohort/carrier communication, or OPEN-4's complete signed core response.
FINAL_GATE: OPEN-6 only after a target-sufficient gate is proved and all original quantifiers are checked.

## Non-repetition guardrails

Do not infer common overlap from dense finite projections, separate contacts, range bounds, endpoint tubes or order alone. Do not drop the inverse source-age cost, trade a time-weighted switch estimate for an unweighted count, or transfer arbitrary Borel decoders through weak convergence. Keep actual laws, full receiving tails, true exits, scalar/all-dimensional scope and parameter order explicit. A method obstruction does not refute the original target.

## Exact target

The following block is unchanged from the original launch. See [TARGET.md](docs/research/TARGET.md) for the readable contract.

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

## Preservation and structure

The root retains six entry files. Legacy sources remain under `research/legacy-root/` and computations under `experiments/legacy-root/`; all dated windows keep their internal structure. The new window is `research/2026-11-05-native-overlap/`.

The frozen [physical migration](docs/research/migration-2026-11-05/README.md) preserves all 5,267 pre-cleanup files. The [recovery version map](docs/research/recovery-2026-11-06/preservation.json) additionally preserves every edited navigation/tool version from the 5,300-file organized main and all five branch navigation originals. Run `python tools/verify_recovery.py` together with the catalog and migration checks.
