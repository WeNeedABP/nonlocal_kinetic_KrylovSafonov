# Research checkpoint — December 2026 continuation

**OPEN_TARGET.** AUTO. Observed start 2026-12-11 22:19:42 UTC (23:19:42 CET).
Fixed ten-hour deadline 2026-12-12 08:19:42 UTC (09:19:42 CET), including
orientation. Never reset this deadline on resumption.

Repository [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov).
No checkout in the launch workspace. Using GitHub directly, COMMIT_AND_PUSH.
New branch `research/2026-12-11-kinetic-continuation` based on two-slot
`7d34b41dbbc504cb095077e75e19969dcf56d579`. Main fb881e69d8a65f99c6d090b5c3767608730d6bb9
and simplex sibling bc51d71820b10864d9bdd4e217ffb9b53e21ee88 left intact.
Source `launch_message.txt` blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50.
The exact marked text matches docs/research/TARGET.md and the prior checkpoint.

Prove the estimate at each fixed tuple, uniformly over every increment-even
kernel and bounded classical solution. To refute it one fixed tuple must
defeat every positive exponent and every finite bound. Preserve the
Euclidean norm, full velocity tails, essential bounds, domain and quantifiers.

## Milestone 1 — active research, not a closeout

Launch workspace is inside an unrelated parent checkout, left untouched.
New work uses the target GitHub branch above. Base tree
dece9e6ba788d782616ce900b2a9c09cf150296a. Exact archival map under
research/2026-12-11-kinetic-continuation/provenance/preservation.json.
Earlier clocks are historical. This new window has not expired.

See [the dated index](research/2026-12-11-kinetic-continuation/SOURCE_INDEX.md)
for source hashes and reviews. **KOC39 + PPD39 + BFO39** give the exact
estimate for 2s ≤ c_d λ/Λ, in every dimension. These are written
proofs with separate reconstructions. The exponent is existential.
The absorption coefficient in PPD39 still needs small order relative
to contrast. No uniform all-order estimate follows.

**FRT39/NRT39** transfer Gaussian loss control to the complete stable
receiving marks of the frozen two-tag optimum, including receiving
amplitudes for one k-fold energy payment. For Γ=pΣ and k≥1/p the
coefficient is finite at the Σ scale, with a gap logarithm. **TJV39/UPC39**
cover power-induced covariance at unit scaling on their stated bands.
Their separate audits do not establish an integrated comparison.
The old microscopic selected-history obstructions still lack the
prescribed birth. Do not infer a vanishing coefficient or spend the
same copy credit twice.


## Complete candidate under review

The [frozen audit packet](research/2026-12-11-kinetic-continuation/audit_packet.md) combines two
multiscale jump laws, a rate-weighted decoder and the smooth common-row
transfer. It proposes a counterexample in dimension 64 at s=1/20000
and one fixed large contrast. Check the simultaneous losses across
all scales, the finite list of possible disturbances, and the full
classical realization. The candidate is awaiting whole-proof review.

**Next action.** Independently reconstruct all scale counts and the stopped
transfer, then produce and check a single readable LaTeX argument. The
coding author and root are checking. Two separate fresh-context referees
received the exact packet. If the decoder fails, locate its earliest
invalid cost and test amended pulse geometry or return to the independent
NRT39 calendar comparison.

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
