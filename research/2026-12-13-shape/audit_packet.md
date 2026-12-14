# Audit packet for order dependence

Use the complete marked problem below from `launch_message.txt`
(blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`). For fixed
$d$ and $R=\Lambda/\lambda$, the additional conjecture asks whether failure
at two orders forces failure at every order between them. Check each
theorem on its stated scope. Distinguish the uniform assertion over
all kernels from one fixed choice of the normalized coefficient.
Use [O §1](../2026-12-13-characterization/proof/overlap.tex) for
the local classical convention.

## Frozen candidates and calculations

Each identification is a Git blob. The first two pages of the
compiled guide summarize the results. Its four parts reproduce
the standalone TeX bodies with independent numbering. Read the
standalone proofs and cited dependencies in full for each review.
The finite sign method is in optimal.md, the terminal adaptation
in limit.md. For the joint moment estimates use extra.md before
addon.md. The Python programs are the exact fenced listings,
with stdout in the paired text files.

| Path | Blob |
| --- | --- |
| [code/addon.py](code/addon.py) | `4c949f37ab3025e8ad88c824c44f1fb288179db1` |
| [code/addon.txt](code/addon.txt) | `b3792d2458c4a5d98ecbe6ce2d358ecfe4a2ddf8` |
| [code/extra.py](code/extra.py) | `dba9d87bfeff8193841a3b3a41c778f3d5b6ce71` |
| [code/extra.txt](code/extra.txt) | `e542ff646d7c9e704db8a1aa51360cbb9b925982` |
| [code/tilt.py](code/tilt.py) | `4a1b03c6f7679370f4ddb7ee7a9854463f912875` |
| [code/tilt.txt](code/tilt.txt) | `24510390f295104ac10480a9994d8e8db373a73d` |
| [notes/interpolation.md](notes/interpolation.md) | `0af7721a0114b4637caee7c869fb1e6ea022bdab` |
| [proof/addon.md](proof/addon.md) | `d893c1f8a61f13c97da0002f74a81a66003ba63e` |
| [proof/bit.md](proof/bit.md) | `c61081c6a306fd90ae799bf2ff55e8a850d51cb9` |
| [proof/certificate.pdf](proof/certificate.pdf) | `b4d6d08c7e50edca47acaed106a9c5c5214c1e3f` |
| [proof/certificate.tex](proof/certificate.tex) | `0015b6a658b8df3c19283cf6ecf53b4b3eb2a5e4` |
| [proof/dual.md](proof/dual.md) | `3e8d4da693f981779a8ad7b2ad98792a38d6a6d0` |
| [proof/effective.md](proof/effective.md) | `d3860a556341ced102551d2c078c2cbd37481400` |
| [proof/extra.md](proof/extra.md) | `55eb55af4e0891786edcdf598065ec69e05a420a` |
| [proof/fixed.pdf](proof/fixed.pdf) | `78bc24d4060308a6b96eeb464e81ceb5c06f4398` |
| [proof/fixed.tex](proof/fixed.tex) | `1a440b1d5b5b031bb5c47538196e085689e5f785` |
| [proof/inverse.pdf](proof/inverse.pdf) | `9a65ce78b034e217e8eb55cd3b19ac34a86ae339` |
| [proof/inverse.tex](proof/inverse.tex) | `2ede363869a0e2fb75ab1b982a2e06ca35f328bc` |
| [proof/limit.md](proof/limit.md) | `f27170cce595bb061b140294373cf084a4ee3cdc` |
| [proof/modulus.md](proof/modulus.md) | `99018b0c4c2159150e647cb5eef1102e9601195e` |
| [proof/optimal.md](proof/optimal.md) | `62410b9bdfd18498ebffd3bb4477208f20a30f89` |
| [proof/paper.pdf](proof/paper.pdf) | `df6c808d080224d97b531d3d475c072dfcb15f8b` |
| [proof/paper.tex](proof/paper.tex) | `824cfbc507a3a0d1ded18708c576fb2d2fa49877` |
| [proof/rate.pdf](proof/rate.pdf) | `b6a402f561d0e2ac5f6f35ee2ef0f32d7cfa52fb` |
| [proof/rate.tex](proof/rate.tex) | `c9fcde033af00d43a653f4863350b2696461157e` |
| [proof/tilt.md](proof/tilt.md) | `8cfb620aea7feaeb2e79e2ea825a1f2bb7260917` |
| [O](../2026-12-13-characterization/proof/overlap.tex) | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| [T](../2026-12-13-thresholds/proof/thresholds.tex) | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| [Controlled profiles](../2026-12-13-characterization/notes/connected.md) | `8d27e035ab4f0f599af9bf7f3f8e66e158a64d56` |

Check compact-block uniformity, admissibility, transfer of the prescribed
order and bounds, both signs and time orientations, forward uniqueness,
precision of all finite searches, and which parameters are held fixed.
The [original packet](versions/initial_packet.md) has its original
relative paths, read from this directory. Subsequent assignments added
the other frozen paths and hashes separately. The [second packet](versions/rate_packet.md) predates the modulus corollary and uses the same path convention.

## Exact original problem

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
