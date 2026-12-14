# Selected-repair research checkpoint — 23 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** New user-authorized ten-hour window.
Observed start: 2026-11-23 07:25:45 UTC (08:25:45 CET).
Fixed deadline: 2026-11-23 17:25:45 UTC (18:25:45 CET).
The explicit PROJECT_WINDOW_BUDGET=10 hours controls over the later four-hour template references. The deadline remains fixed across resumptions.

## Repository and exact target

Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
Base main: fb881e69d8a65f99c6d090b5c3767608730d6bb9.
Base tree: 3d3c58ac63e52405448cb83ee15d9c47f0a429c4.
Task branch: research/2026-11-23-selected-repair (first milestone committed and pushed at ae4528f43475e42e975f07793c50fbf9eeff7039; this new milestone is identified by its containing Git commit).
Access: GitHub connector with a selectively materialized local working tree; complete Git inventories preserve untouched objects. GIT_SYNC=COMMIT_AND_PUSH via ordinary non-force GitHub object/ref updates.
Authoritative target: launch_message.txt, blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50; readable contract docs/research/TARGET.md, blob 7cec0ec9965a2ec783f4c80b2af915ee29632f24. Exact marked block retained below.

## Compact contract

Prove for every fixed (d,s,lambda,Lambda) some positive Euclidean interior exponent and finite constant uniform over all stated measurable increment-even stable-comparable kernels and bounded classical solutions; or refute at one fixed tuple for every positive exponent and finite constant. Keep the original domain, full velocity tails, essential source norm, actual classical hypotheses, source-increment evenness without source-receiver symmetry, and all dependencies. Restricted lemmas and process/toy countertests do not resolve the target.

## Recovered frontier

The merged 23 November frontier is the existing synthesis. Full-class small-order and near-local sectors, small contrast, and recorded structured classes retain their scopes. The unrestricted target is open.
The 22 November SLO/RTO construction supplies one genuine common source-feasible optimized history, an independent revealed capped future covariance, the shifted signed gap and a uniform native negative strip. NCA identifies exact constraint repair; NFR pays the matching constant-floor observer current. PGC pays unscaled pooled native action and O(1/H) unweighted exponential feature action.
GRC36 is CONDITIONAL. New SLC37 relaxes its sufficient error premise to any strictly sublinear Psi(R)/H at fixed finite relative/inverse-age exponents, with the exact parameter criterion and varying-exponent qualifications in its note. The required complete native current estimate remains unproved.

## Current concrete research state

Observed milestone preparation: 2026-11-23 08:27:09 UTC, about 61 minutes after
the fixed start. The window remains ACTIVE and its deadline is unchanged.

SLC37 supplies the conditional closing parameter criterion. ACK37/RGC37 retain
a complete source-completed baseline current and decision reserve, but the
generic R/H debit does not close. PGR37 isolates a genuinely R-independent gray
remainder. ACP37 constructs the affine cap contrast with actual O(1/H) action.
PMI37 proves its full physical weighted-kernel products are small, including
every receiving factor and tail.

GSC37/CPC37 control the complete negative Gaussian/capped-copy kernel by a
score clock at fixed small positive observer intensity. USP37 constructs a
universal translated superpotential. EAM37 proves all fixed exponential
amplitude moments, honest inverse normalizing mass moments, and normalized
physical product bounds. These results have version-specific independent audits.

WCC37 is the audited exact corrected entropy lower-current reduction. QRC37 is
the independently audited quadratic-risk version with the actual finite-copy
adaptation square, O(1/H) field source debit, O(1/(R age)) mixed field debit,
and a near-full constant-floor decision reserve with explicit allocations.
The remaining signed term is observation loss times
`K B_q(w)+Gamma_q(K,w)`. It is not yet a paid cap-contrast product. No closed
propagation theorem or new target parameter range is claimed.

NPG37 gives native fixed-positive-age overlap and a quantitative upper bound
on a possible zero age. It excludes the finite-state RBD/RBF example as a
fixed-age native example, but does not improve the needed lower age floor.
RSP37 proves a paid paired velocity-refresh construction and a spatial purity
budget; general position-dependent native overlap remains to be established.
NKM37 narrowly excludes universally nonnegative normalized kernel operators.

## Next executable action and ownership

Root integrates exact current identities, independently audits source and
receiving algebra, and owns navigation/checkpoint/publication. Established-results
worker tests centered quadratic loss against the actual copy/decision reserve.
Potential worker tests exact mass and output cancellation with all covariance
correlations retained. Challenge worker tests native spatial overlap from the
paid velocity-refresh budget, while providing independent version-specific audits.

To close the route, pay the WCC/QRC mixed kernel term with the honest reserves
and an error satisfying SLC37; or prove the native overlap gate directly. Any
use of changed-objective optimizer optimality needs that objective's own SLO law.
Keep the complete original sources, full tails and fixed terminal observer.

## Preservation and publication

The first 36-path research milestone was committed and pushed normally to the
task branch at ae4528f43475e42e975f07793c50fbf9eeff7039. It preserved every parent
research object and passed complete tree, source, target and ancestry checks.
This second milestone archives exact first-milestone navigation bytes under
docs/research/archive/2026-11-23-selected-repair-milestone-ae4528f4/ and adds
hash-specific preservation records. Frozen proof versions remain intact;
the QRC initial one-word formula correction has its exact preceding version.
The containing Git history records this milestone's publication status.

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
