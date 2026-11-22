# Research checkpoint — 22 November 2026

## Active run and mathematical contract

**OPEN_TARGET; ACTIVE_RESEARCH.** New user-authorized research window: 10 hours from observed start **2026-11-22 08:09:04 UTC** (09:09:04 CET), fixed deadline **2026-11-22 18:09:04 UTC** (19:09:04 CET). Never reset the deadline on resumption. The explicit PROJECT_WINDOW_BUDGET controls over inherited four-hour prose.

Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; starting branch `main`, head `0a04d2e31ea495a6d9a360483f42154d694d959e`. Selective local materialization at `/workspace/scratch/dd58e7bf0bfb/nonlocal_kinetic_KrylovSafonov`; CLI clone lacks authentication; GitHub connector read/tree/commit/ref tools are available. No local Git checkout exists yet. Ordinary task-owned commits/pushes authorized; root handles non-force publication preserving the complete starting tree. Research directory: `research/2026-11-22-rigorous-transfer/`.

Exact authoritative target: `docs/research/TARGET.md`, blob `7cec0ec9965a2ec783f4c80b2af915ee29632f24`, copied from original `launch_message.txt` blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. Read completely at orientation; verbatim block retained below. Fixed-tuple universal Euclidean Hölder estimate for bounded classical solutions, all increment-even stable-comparable measurable rows. No receiver symmetry or coefficient regularity may be added. A disproof must defeat every positive exponent/finite constant at one fixed tuple.

## Current supported progress

The unrestricted target remains open. All initial navigation versions are preserved byte-for-byte under docs/research/archive/2026-11-22-rigorous-transfer/initial-navigation; seven starting versions including repository_layout.py are registered in provenance/preservation.json.

1. A complete stationary d=1 theorem with unrestricted measurable source-even rows is written and independently reconstructed, with full-tail oscillation iteration and a primary-source parabolic KS interface. This is a proper solution class, not the time-dependent target.
2. The finite-stage global phase envelope has attained legal contacts, local C1,1 regularity, an a.e. transport identity without smooth moving faces, and the deficit-sensitive full-tail collision price.
3. RCL35 supplies true-exit reference propagation; q=a alpha pays structural contact height under its explicit exponential-floor premise, full original contact energy and receiving gap.
4. GQL35 varies the quadratic exponentially along the SAME reference, exactly cancels its contact-variance drift after division by q, and derives an inverse-logarithmic mean-square contact-displacement bound. The latest exact review status is in SOURCE_INDEX.md. It does not make the contact law an original occupation.
5. SPR35 applies CMF to actual-calendar-time spatial marginals, erasing velocity and passive restart labels with O_R(alpha) ambiguity. HMR35 retains unscaled fractional original height moments through fixed finite scheduled resets, crediting the existing concave-power machinery.
6. An independently checked periodic-stripe diagnostic excludes closure from contact data alone: the full original source away from contacts is indispensable.

Read the actual proof and exact matching review before reuse; current hashes and scopes are in research/2026-11-22-rigorous-transfer/SOURCE_INDEX.md. No formal verification or whole-target proof is claimed.

## Exact remaining obligations and active next steps

The decisive positive lower bound for SAME-CALENDAR-TIME spatial overlap on the source-paid original/reset laws is missing. Small spatial ambiguity now suffices for a contradiction, but the old time-erased floor has the wrong information direction. Alternatively derive the full contact-selection transport current; vanishing quadratic displacement alone cannot substitute native field evaluations or promote a contact measure into an original process law.

Root and contact_envelope pursue the growing-quadratic/current interface. original_communication is testing the exact mass/momentum/pressure identities of paid truncated-jump and reset laws; conditional covariance coercivity and rough posterior multiplication are not proved. proof_challenge audits the new lemmas and develops the direct PDE proper-class mechanism. No stationary reduction of the unrestricted problem is established.

Park generic full-phase adjoint Lq, phase-flattening-only, unpaid terminal Gaussian refresh comparison and naive velocity convexification. Preserve true exits, every receiving tail, actual-law identity and the fixed-alpha/classical-stage limiting order.

## Publication and execution

First research milestone is being assembled on branch research/2026-11-22-rigorous-transfer using the complete starting Git tree. No new commit or push is claimed until the GitHub tools confirm it. The seven historical/navigation archives are hash-checked; the six repository preservation gates and complete tree/source equality will be recorded at publication. Local materialization remains selective, with no authenticated CLI clone.

The fixed deadline remains 2026-11-22 18:09:04 UTC. Work is active; neither the deadline nor an execution boundary has been reached or claimed at this checkpoint.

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
