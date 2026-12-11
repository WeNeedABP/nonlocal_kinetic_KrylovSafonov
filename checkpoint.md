# Research checkpoint — December 2026 continuation

**DISPROVED.** AUTO. Observed start 2026-12-11 22:19:42 UTC (23:19:42 CET).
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

## Resolution and boundary

The mathematical handoff was prepared at 2026-12-11T22:51:20Z after 31 min 38 s.
The early boundary is an audited written disproof. The budget was
not exhausted. All assigned research and audit workers have returned.
Only preservation checks, synchronization and delivery follow this handoff.
Historical deadlines and earlier open-status text do not apply here.

**Theorem 1.** See [proof](research/2026-12-11-kinetic-continuation/proof/counterexample.pdf)
and [LaTeX](research/2026-12-11-kinetic-continuation/proof/counterexample.tex),
Git blob `3bcc0c4ab59f57c384413d8f1c098ac74f5d81a4`. In dimension 64 take
s = 1/20000, B = 10^8, a sufficiently large fixed integer b,
λ = b^(−512B) and Λ = λ + C(b) from the pointwise bound (3).
For a sequence of kernels with these constants the classical solutions
are in [0,1], with h = 0. At v = 0 and a common interior time per stage,
their values at positions 0 and −δₙ e₁ differ by ≥ 1/2 where
δₙ = b^(−0.001n). The Euclidean seminorm diverges for every α > 0.
This refutes the requested universal assertion. It leaves open a
classification of the remaining parameter tuples.

**Mechanism and verification.** Lemma 2 distinguishes two auxiliary
laws by position and velocity lattices. The averaged error b^(−1.02n)
beats the extra rate C(b)b^n. Removing the last level affected by each
long jump makes every subtraction follow the relevant resets.
Section 6 transfers to one smooth excess over the full stable kernel
by a stopped comparison on the original laws. No earlier research
theorem or numerical evidence is needed. The [audit](research/2026-12-11-kinetic-continuation/audits/root_resolution.md)
records self-review and links two separate whole-proof AI reviews of
each of the [component packet](research/2026-12-11-kinetic-continuation/audit_packet.md)
and [standalone proof](research/2026-12-11-kinetic-continuation/audit_packet_standalone.md).
All report NO_GAP_FOUND. These are written reviews, without formal
verification or external peer review.

**Other results.** [December index](research/2026-12-11-kinetic-continuation/SOURCE_INDEX.md).
KOC39, PPD39 and BFO39 prove the requested estimate when
2s ≤ c_d λ/Λ. Their absorption requires small order relative to
contrast. APO39 gives a separately self-checked annular moment variant.
FRT39/NRT39 and TJV39/UPC39 control specified receiving and power
costs on the earlier variational route. They leave an independent
moving covariance cost. The November microscopic obstructions lack
the prescribed starting law. Revisit these routes only under extra
hypotheses or for restricted ranges. They cannot yield the refuted
general estimate.

**Next action.** No unresolved proof obligation for this target.
For further validation, independently reconstruct the simultaneous
loss and list size estimates in §§4–5. The decisive tests are a failure
exponent strictly larger than one and a list exponent below 800000n
in base b after the subset cost. Alternatively, rederive (12) and
the stopped comparison for (13) using only the original occupations.
If a gap is found, isolate the first failed inequality and reopen
the corresponding step before relying on Theorem 1.

**Preservation.** The milestone commit
`73f5d9c1b217ffeeedfa904252ee0947fc840ff1` was pushed to the
branch above. The final proof and reports accompany this checkpoint
in the following commit. Use the branch head for its Git identity.
The launch workspace had no target checkout or local upstream. The
unrelated parent checkout was not used for publication. See the
[base verification](research/2026-12-11-kinetic-continuation/provenance/input_verification.json),
[archive map](research/2026-12-11-kinetic-continuation/provenance/preservation.json)
and [milestone versions](research/2026-12-11-kinetic-continuation/provenance/milestone_1.json).
Prior source blobs, dated catalogs and snapshots remain historical.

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
