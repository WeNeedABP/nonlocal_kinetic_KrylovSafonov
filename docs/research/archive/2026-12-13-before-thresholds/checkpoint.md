# Research checkpoint — order dependence, 13 December 2026

**DISPROVED.** The general estimate fails. The value $s=1/2$ can
be strictly inside an interval of failure for fixed $d,\lambda,\Lambda$.

## Contract and status

The original [launch message](launch_message.txt) has Git blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`. Its marked text is reproduced
verbatim below, including the encoded spaces. It agrees byte for byte
with the marked text in [TARGET.md](docs/research/TARGET.md), the
prior checkpoint and all three versions of this follow-up's review packet.

The question asks for an exponent in $(0,1)$ and finite bound at each
fixed tuple, uniform over every admissible kernel, solution and source.
The negation requires one fixed tuple for which every such exponent
and bound fail for some admissible data. The original Euclidean norm,
open interior time interval, exterior velocities, sender-wise evenness,
pointwise kernel bounds and classical principal value all matter.

The [11 December proof](research/2026-12-11-kinetic-continuation/proof/counterexample.pdf)
resolved the universal problem at $d=64$, $s=1/20000$ and a large fixed
ratio. That specific tuple is distinct from the choices below.
The follow-up asks whether $s=1/2$ gives a general change of behavior.

## Stronger result

[Theorem 1](research/2026-12-13-order-transition/proof/order_transition.pdf)
and [source](research/2026-12-13-order-transition/proof/order_transition.tex)
(Git blob `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b`).
For every compact interval $I\subset(0,3/4)$ there are $d_0(I)$ and
$R_0(I)<\infty$ such that every $d\ge d_0$, $\Lambda/\lambda\ge R_0$,
$0<\lambda\le\Lambda$ and $s\in I$ admits classical examples with
$0\le f_n\le1$, $h_n=0$ and one admissible kernel per stage. At the
same interior time and zero velocity the two values differ by at least
$1/2$ while their spatial distance tends to zero. This excludes any
common modulus. The sequence may depend on $s$. The parameters can be
held fixed throughout $[1/4,2/3]$, so even orders above $1/2$ can fail.

**Mechanism.** In Lemma 2 the position target shifts each period by
the velocity offset. A path already on both lattices then follows the
new targets in free flight. Sections 4–5 control the cost of repeated
corrections by sign runs, realized squares and a finite iteration on
one window. For $P=1/(2s)$ this allows a tolerance exponent just
above $P/2$ and below $\min(P,2P-1)$ with a strict uniform margin.
One chooses the dimension and base before sending the number of levels
to infinity. Section 6 beats the extra jump rate in the decoder error.
Section 7 uses the original stopped occupations to approximate one row
and one payoff. The classical equation keeps the entire exterior.
Projection and simultaneous dilation cover higher dimensions and ratios.

**Review.** See the [current packet](research/2026-12-13-order-transition/audit_packet.md)
and [author's verification](research/2026-12-13-order-transition/audits/author_review.md).
The proof is standalone. No older theorem, numerical experiment or
claim of priority is required. The version record distinguishes the
earlier reviews from the written review of the final source.

## Open order question

The [order-set note](research/2026-12-13-order-transition/notes/order_set.md)
records the source versions and the separate argument from the
previous positive sectors at fixed parameters. Near zero it uses
KOC39, PPD39 and BFO39 for $2s\le c_d\lambda/\Lambda$. Near one
it uses NTC1–3 and its dependencies. With the interval above there
are at least two distinct boundary points of the failure set, one
in $(0,1/4]$ and one in $[2/3,1)$. The argument gives no
connectedness or exact locations. Neither endpoint $0,1$ belongs
to the original problem. Low dimension and lower contrast require
separate analysis. There is no general classification here.

**Next test.** At $P=2/3$ the current list exponent $dP$ per level
equals the limiting two-test gain $2d(2P-1)$. Try a joint covering of
the displacement and forecast errors from overlapping long marks.
For example first partition by the intervals with constant active
mark set and retain just the sums of $w$ and $(t-s)w$ there. Test
whether a strict saving survives even for one mark spanning nearly
all levels. Include the multiplicity and the probability budget
needed to beat the rate $C(b)b^n$. Alternatively, improve the child
period square bound in §5.2 and repeat the induction also for the
levels two or more steps finer. The [capped pulse variant](research/2026-12-13-order-transition/notes/periodic_resets.md)
is a separate working note reaching the same restriction, without
its own whole-proof audit. Older variational estimates still need
a time-dependent covariance bound. No such extension is required
for Theorem 1.

## Execution and preservation

The original AUTO window started at 2026-12-11 22:19:42 UTC, with
fixed deadline 2026-12-12 08:19:42 UTC. It closed early on the audited
disproof. This interactive follow-up began 2026-12-13 14:55:55 UTC
(15:55:55 CET). It does not renew the old window.

The target repository is
[lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov).
COMMIT_AND_PUSH via GitHub on `research/2026-12-11-kinetic-continuation`,
continuing `dd8a69443827e8eb0429bc1eb9a0fbe3cad1bb8a`.
The workspace has no local checkout of the target. The unrelated parent
checkout is excluded. Use the commit containing this checkpoint for its
Git identity. No merge to main. See the [source index](research/2026-12-13-order-transition/SOURCE_INDEX.md)
and [preservation map](research/2026-12-13-order-transition/provenance/preservation.json)
for the prior navigation and tool versions.

The mathematical handoff was reached at 2026-12-13 15:23:49 UTC,
27 min 54 s after this follow-up began. All assigned workers returned.
The [final whole-proof review](research/2026-12-13-order-transition/audits/order_release.md)
and the author review both report NO_GAP_FOUND. There is no remaining
proof obligation for the original universal question or the proposed
universal transition at one half. Verification is by written AI review,
without formal verification or external peer review. Preservation checks
and publication follow the handoff.

## Exact target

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
