# Integrated repository checkpoint — 19 November 2026

**The unrestricted target remains OPEN.** This is a preservation and navigation checkpoint combining all five branch tips listed in the [integration snapshot](docs/research/integration-2026-11-19/snapshot.json). It is not a new research window. Exact original checkpoints are preserved separately.

## Recorded research state

| Window | Available tip and final observation | Reading boundary |
|---|---|---|
| Afternoon main | `da2eb315fe6bf071c5ed886ea092eadf9d1b9da7`; 18 November 22:15:55 UTC | Closed; complete final exact-selector correction and Shannon replacement retained |
| Late continuation | `58482afd6e5d44c392ac7366aed5ec78f7a97da8`; 18 November 22:19:53 UTC | Closed; original receivers, capping, conditional retention and same-law gaps retained |
| Morning continuation | `393ad2a2350cc0a40926cce1cfc1db86b02f1de3`; checked 19 November 13:03:56 UTC, committed 13:05:54 UTC | Available record only; no final deadline closeout found |

Source times above are preserved in UTC; on these dates Europe/Zurich is one hour later. The morning index/checkpoint's 'thirteenth milestone being prepared' predates the commit containing it. The older window README reports an earlier state. Historical active text and launch instructions do not authorize further work.

## Current supported conclusions and open gates

1. **Afternoon work stays independent.** HAO/HBP/GHR/GMR supply stronger occupation within their exact coefficient or actual-law remainder hypotheses. The complete main index, including SFI30 v3/VHC30 v4's corrected saved selector and CFR30's actual Shannon color-to-field replacement, is retained at its current path. OMC remains conditional on OM0; the signed clipped-field/row covariance and actual normal trace are still unpaid.
2. **Late compatible-source work retains its scope.** RAP/LAP construct full stable nonsmooth compatible-source laws under their global bounded-classical or safe-contact local hypotheses. CCB/CCR preserve original curvature and original receivers through capping. UFP/CCF31 give a common row and conditional retained color, with real exits, initial errors and source-law premises. These do not establish positive common receiving mass, physical receipt-time transfer, or PES15/CRV11.
3. **Morning proper classes are explicit.** AFC/UFC32 treat scalar affine forecast coordinates `bx+(c-bt)v`, not arbitrary independent position/velocity dependence. Switching and good-interval extensions retain their parameters. GPI32 retains the full unweighted stable relative-square perturbation norm over all marks and its extra constant dependence.
4. **The strongest recorded quantitative communication gate is conditional.** RWO32 supplies a lower source-margin scale `T^P`, `P=3+2sigma+min(d,sigma)`. What is missing is `D_(alpha,j)(T) <= omega(T) T^P + native errors`, with `omega(T)->0`, on the SAME maximal-horizon causal feedback histories. Fix small `T`, then take the inner `j` limit, then the outer `alpha` limit. Separate actual forecast laws must each pay their own original source.
5. **Separate alternatives remain separate.** ODP/ZDH's posterior law still needs positive common original-position occupation on that same law. CCP capacity tails do not imply realized-jump tails. CBO keeps the full filtration product correction. Static calibrations, finite simulations and one-height source-law examples are not target counterexamples.

The [full integrated frontier](docs/research/integration-2026-11-19/RESEARCH_FRONTIER.md) gives exact hypotheses, source/audit paths and blobs, corrections, and six distinct remaining routes. CHECKED/NO_GAP_FOUND mean written version-specific scrutiny, not formal verification. No historical experiment was rerun and no full dependency graph was re-proved in this integration.

## Preservation and retrieval

All 602 new research files are at their original dated paths, all 296 main-only research files survive, and all previous branch commits remain connected through merge ancestry. Original navigation versions and the inherited earlier afternoon index are recorded by [preservation.json](docs/research/integration-2026-11-19/preservation.json). The [new catalog](docs/research/catalog-2026-11-19-integrated/README.md) has a precise immutable payload scope; older catalogs retain their original bytes. The [report](docs/research/integration-2026-11-19/README.md) records validation and boundary conditions for later branch deletion.

## Complete authoritative target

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
