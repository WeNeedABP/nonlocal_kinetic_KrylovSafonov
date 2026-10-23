# Verified Kakeya source interfaces for kinetic spatial dimensions two and three

Worker: `/root/conditional_bridge_audit/kakeya_source_check`, 2026-10-23.
This checks theorem statements and application hypotheses, not their complete
proofs. Ambient dimension is n=d+1. No latest-optimality claim is made.

## Classical maximal inequalities

Primary source actually inspected: Yakun Xi, *On Kakeya-Nikodym type maximal
inequalities*, arXiv:1505.05426v2, Theorem 1, equations (1.3)–(1.4), and
preceding definitions (HTML lines 54–80):
<https://arxiv.org/html/1505.05426v2>.
Xi supplies a primary reproof of Wolff's inequality. The original Wolff
PDF could not be retrieved; this check relies on Xi's proof source.

Let K_delta take the supremum of normalized unit-tube integrals over
translations with specified direction; N_delta takes that supremum over
tubes whose central segment contains a specified base point. For every
epsilon>0,

\[
\|K_\delta F\|_{L^q(S^{n-1})},\quad
\|N_\delta F\|_{L^q(\mathbb R^n)}
\le C_\varepsilon\delta^{-(n-2)/(n+2)-\varepsilon}
\|F\|_{L^p(\mathbb R^n)},\qquad
p=\frac{n+2}{2},\quad q=\frac{(n-1)(n+2)}n.
\]

| Kinetic d | Ambient n | p | q | Thickness loss |
|---|---:|---:|---:|---:|
| 2 | 3 | 5/2 | 10/3 | delta^(-1/5-epsilon) |
| 3 | 4 | 3 | 9/2 | delta^(-1/3-epsilon) |

## Exact three-dimensional full-dimension theorem

Primary source actually inspected: Larry Guth, Hong Wang, Joshua Zahl,
*A streamlined proof of the Kakeya set conjecture in R3*,
arXiv:2601.14411v1, equations (1)–(5), Theorem 1.1, Remark 1.2
(HTML lines 63–96), and tube/shading definitions at lines 103–104:
<https://arxiv.org/html/2601.14411v1>.

For a finite set of unit delta-tubes and measurable shadings Y(T)⊂T,

\[
\Delta_{\max}(\mathbb T)=\max_{K\text{ convex}}
\frac{\sum_{T\subset K}|T|}{|K|},\qquad
\lambda(\mathbb T,Y)=\frac{\sum_T|Y(T)|}{\sum_T|T|}.
\]

For each beta>0 there exists eta>0 such that, for every sufficiently
small delta, the assumptions
`Delta_max<=delta^(-eta)` and `lambda>=delta^eta` imply

\[
\left|\bigcup_TY(T)\right|\ge\delta^\beta\sum_T|T|.
\]

The shading assumption is an average over the family, not a separate
lower bound on each tube. Convex-set packing is required for every K,
not only balls. Direction separation supplies bounded Delta_max, as
Remark 1.2 states. The conclusion gives full Hausdorff and Minkowski
dimension; its displayed estimate retains thickness-dependent losses.

## Deductions identifying the missing kinetic interface

These are independent deductions, not further claims of either source.

An angular probability density a in L^(q') yields only

\[
\int a(\theta)K_\delta1_B(\theta)d\theta
\le C_\varepsilon\|a\|_{q'}
\delta^{-\gamma-\varepsilon}|B|^{1/p},
\quad\gamma=1/5\text{ or }1/3.
\]

Thus a stochastic argument must establish the angular weights, control
approximation errors, and absorb the thickness loss. Nikodym instead
requires a base-point L^(q') weight; a deterministic starting point
does not supply it.

The full-dimension theorem also needs a separate probability-weight
interface. A single tube satisfies Delta_max=1 and shading density one,
but may carry probability mass one while its volume tends to zero.
Its theorem conclusion is merely of order delta^(2+beta). Replacing
probability weights by duplicate tubes does not preserve convex packing;
discarding duplicates loses the weights. Neither bounded predictable
velocities nor a pathwise tube cover establishes the needed weighted
packing estimate. Full dimension alone does not exclude singular
occupation measures on null sets. No application to actual jump paths
or proof of projected occupation is claimed here.

Retrieval references: `turn90view0` (Xi), `turn89view0`
(Guth–Wang–Zahl). Parent must open the sources before citing them.

