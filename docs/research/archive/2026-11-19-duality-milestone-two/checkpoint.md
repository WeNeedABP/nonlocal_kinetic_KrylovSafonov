# Research checkpoint — duality and kinetic regularisation, 19 November 2026

**OPEN_TARGET; active newly authorized research window.** The preceding integrated checkpoint is preserved at `research/2026-11-19-duality-regularisation/provenance/checkpoint-before-run.md`.

## Execution and repository

- Observed start: **2026-11-19 14:59:36 UTC** (15:59:36 Europe/Zurich).
- Fixed deadline: **2026-11-19 21:59:36 UTC** (22:59:36 Europe/Zurich).
- Authorized budget: seven hours; the explicit PROJECT_WINDOW_BUDGET and new-window authorization supersede inherited four-hour wording.
- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; observed main tip `e06c2ac8a80f0848d37235abcea25d49100bca60`.
- Local materialization: `/workspace/scratch/2dcb3b2f1e65/nonlocal_kinetic_KrylovSafonov`. No existing local checkout or user work was present. Shell clone lacks credentials; the authenticated GitHub connector works. Reads are pinned to the observed main tip; writes will preserve the complete base tree through Git Data commits and non-force ref updates.
- Research branch: `research/2026-11-19-duality-regularisation`, created from the observed main tip. GIT_SYNC: COMMIT_AND_PUSH, explicitly authorized. First research milestone was committed and pushed as `f0961997949bb9dda96f571684bf03a46fcebff8`. Subsequent milestone publication is performed only after preservation verification; the actual GitHub ref is authoritative.
- One complete untruncated remote tree inventory was retrieved (9,532 entries including trees). Historical mathematical files and catalogs remain frozen.

## Contract

For each fixed `(d,s,lambda,Lambda)`, prove the stated Euclidean interior Hölder bound uniformly over all increment-even kernels and bounded classical solutions. A refutation must fix one tuple and defeat every positive exponent and finite constant. Preserve full velocity tails, original equation/exterior values, arbitrary measurable base dependence, and all quantifiers. Increment evenness is not source–receiver symmetry.

## Current results and active action

The integrated frontier and complete target have been recovered. The unrestricted target remains open. Existing proper coefficient classes and source-law conditional gates retain their original scopes; no old result is imported without its exact proof and audit.

User-directed route: adjoint duality plus kinetic regularisation/Hörmander mechanism, with a specific check of earlier Niebel/local kinetic Aleksandrov work before repeating an argument. Next action: derive the exact adjoint/mollifier commutator under source-increment symmetry and identify a norm in which regularisation can be paid without coefficient continuity.

Root owns this checkpoint and current navigation. Separate workers will own disjoint research/audit files.


### First substantive milestone

- Fractional velocity penalties give full-tail forecast-envelope source `C b^(sigma/p)` and contact p-moment control for `sigma<p<=2`. A separate written audit found no gap at the stated stopped/conditional scope. Choosing p near sigma removes a quadratic certificate restriction, but does not make contact errors small relative to rare communication mass.
- Critical little-Holder velocity graph exclusion and a logarithmic tube rate have a separate written audit; the premise is not supplied by semiconcavity alone.
- An all-order positive Bessel matrix potential and exact scale/transport identities are written; a separate written audit found no gap in its auxiliary identities. They preserve the distinction between original mass mu and regularised mass Psi_m*mu.
- Proofs, precise assumptions, exact hashes and audits: `research/2026-11-19-duality-regularisation/SOURCE_INDEX.md`. No auxiliary result is a theorem for the unrestricted target.

**Next executable action:** derive a coercive dual estimate for the exact Bessel pair with its mixed transport term, and test cohort-relative source/contact payment in the fractional forecast envelope. Preserve the original law, full receiving marks, true exits, and fixed-T native limiting order.

### Second substantive milestone, active at 15:38 UTC

- The fixed-m original/Bessel pair has a proved weighted kinetic relative-Fisher estimate. An independently audited delta-prior example shows why changing its carrier from the original smoothed mass to the Bessel mass fails; at covariance Q_p the reverse-carrier threshold is theta>p.
- A new reciprocal-potential lemma gives `Psi_m*(f/(Psi_m*f)) <= C(1+|log h|)` for kinetic Gaussian-smoothed priors, including the bounded and logarithmic Bessel kernel cases. Consequently the exact common-source derivative of `h^(pb(q-1)) integral f^q g^(1-q)` has logarithmic sup norm, and all finite signed sources are integrable in h for every sigma. Separate written audit: no gap found at this auxiliary scope.
- The physical/auxiliary pair ledger is now exact at the natural p=2/sigma, with the critical reaction term and boundary face retained. It does not yet prove coercivity. The Bessel transport commutator is principal at kinetic scaling.
- The forecast signed defect `e=(delta^2 U-delta^2 g)_+` is integrable over all marks and leaves paid curvature and original-receiver reserves. The corrected same-Y reset result and this reserve have a separate audit. The hidden-fiber low-receiver case is still open.
- Reverse-KL/Hellinger alternatives now have a separate passing audit. The two-focus receipt is recorded as review pending; it is not used to infer time-retaining communication.

**Next executable actions:** test a shift-relative entropy of the Bessel observation as a legitimate variational-gradient correction; retain its principal transport sector. In parallel, examine whether the actual near-focus marked cohort pays the hidden-fiber receiver mismatch. The source-safe critical perspective remains a second candidate. No full-phase adjoint density assertion is allowed: the inherited HPS example rules it out.

## Exact target

Source: `docs/research/TARGET.md` (blob `7cec0ec9965a2ec783f4c80b2af915ee29632f24`), originally the marked block in `launch_message.txt` (blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`). Retained verbatim below.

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

