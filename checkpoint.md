# Research checkpoint — active window, 9 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; substantive research ACTIVE.

## Repository and execution

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; local root `/workspace/scratch/4ff4aeab7446/nonlocal_kin_krylov`; branch `main`, upstream `origin/main`.
- Start commit: `1301b54e249300db80a89fd724669595831cf708`; exact full base tree `0151ed51dcd6dd09596a752114799d9d2747723f`.
- NEW authorized budget: eight hours; the explicit PROJECT_WINDOW_BUDGET governs repeated four-hour prose.
- Observed start: **2026-11-09 08:23:21 UTC** (09:23:21 Europe/Zurich).
- Fixed deadline: **2026-11-09 16:23:21 UTC** (17:23:21 Europe/Zurich). Preserve it across resumptions of this run.
- Latest timing check for this milestone preparation: **09:12:57 UTC**, elapsed **49 minutes 36 seconds**. This is not an execution boundary.
- Actual mode: interactive tools, observed clock and three independent workers. No background work after a response is implied.
- GIT_SYNC: ordinary task-owned commits/non-force pushes expressly authorized. First milestone publication is being prepared; no successful push is asserted by this pre-publication snapshot.
- No pre-existing local checkout or uncommitted work was present. The selected GitHub connector resolved the repository. An exact shallow sparse checkout was reconstructed and its commit and all tree hashes verified. Unconsulted historical blobs remain unmaterialized; the full base tree is retained.

## Contract and exact authority

Authoritative source: marked block of `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`; identical statement in `docs/research/TARGET.md` and below. For each fixed `(d,s,lambda,Lambda)`, prove some positive uniform Euclidean Hölder exponent and finite constant for all stated classical solutions/kernels, or refute for one fixed tuple and every positive exponent. Preserve full tails, source bound, increment-even versus source–receiver distinction, true exits, actual law/profile identity and limit order.

## Checked results in this window

Exact sources, blobs, scopes and written reviews: `research/2026-11-09-signed-current/SOURCE_INDEX.md`. CHECKED means that scoped written review, not formal verification.

1. OPRT: canonical ordinary physical posterior on actual receiving measures; full-row jump energy <= physical risk increase. True source birth gap AND birth-to-ordinary-trace refit are paid.
2. OPE: convex/Bernoulli-KL version, with native C D log(e/D) cost. A subsequent observation contracts only under the SAME receiving prior.
3. OPS: one deterministic future-trace version at every fixed bounded actual stopping time; E sup|I-B| squared <=4 r(T). Full phase, not a spatial-only singular-crossing trace.
4. LSTL: old last-source positive-age square and its endpoint-refit component converge to the instantaneous receiving energy/refit, after fixing the law and finite-clock prefix.
5. LHV: critical local high-velocity occupation R^(-sigma-1) and canonical local spatial-risk exponent (sigma+1)/(2sigma+1), with a weak-critical initial velocity tail. The provenance addendum credits older local moments and exponents above one half; global tail optimization returns sqrt(D).
6. CFC: common folded finite-core actual law with positive-time density, raw-curvature/BV/fidelity and OPRT energy on that SAME law, retaining the explicit classical core error. No uniform radius/overlap.
7. WPR/SW/TR and MHC: exact weighted-refit and history-risk identities, an instantaneous row-switch atom test, an exact finite-state chronology certificate, and an infinite-activity history observation limitation. These test methods, not the target.

## Conditional results and exact remaining obligations

- The inherited OSW/VSW ledger on one common law remains the active copied-current reduction. CRP's additive closing theorem is conditional; no potential satisfying its signed derivative is constructed.
- Physical receiving trace payment does not pay the posterior refit of the SAME field when the phase prior changes mu to muG under a mixed kinetic observation. This is the remaining copied receiving interface; all favorable squares and true physical/copy faces stay present.
- Short selective histories require a complete two-face derivative, including future-conditioning of hidden sources, adaptive selection/readout changes and any forgetting face. A small physical label-shift error alone does not pay those terms.
- CFC requires a fixed-radius native core payment or a radius-uniform occupation/compactness estimate. Choosing r after an individual classical Hessian loses YCD's fixed-radius compactness; an FPR trace cannot simply be inserted into YCD's different/tag-dependent law.
- Earlier scalar endpoint-map regularity, current-color spatial trace and same-time cohort communication remain unresolved outside the specific new physical trace scope.

## Active work and next action

ARTIFACTS_AND_ACTUAL_WORKER_STATE: `/root/coefficient_potential` is testing selective/short-history potentials and exact gain/hiding/conditioning terms. `/root/receiving_trace` is developing backward-window native label-shift payment and same-prior observation interfaces. `/root/native_regularization` is testing the common folded finite-core law's shrinking-radius compactness. Root reviews exact versions, works on the remaining interfaces, and alone maintains navigation/publication.

NEXT_ACTION: Derive the complete short-memory two-face identity for the SAME native observation and physical law. Test whether the first-order observation change cancels, leaving an integrable h/tau^2 remainder for h≈H(tau)^sigma; otherwise isolate the surviving signed term. Retain future-history conditioning and adaptive selector derivatives.

ALTERNATIVE_ACTION: On CFC's OWN common finite-core law, use its full posterior receiving energy to seek a positive-time estimate uniform as r decreases, or establish a fixed-radius payment of the raw core curvature. Neither may be replaced by a different-law density bound.

PARKED_FAILURES: arbitrary instantaneous rough-row potentials without coefficient variation payment; replacing history hiding J by incoming revelation G; assuming a hidden floor stays uniformly elliptic after future-history conditioning; full infinite history with a benign zero-history face; generic positive coefficient telescopes; erased-time density or full-phase stopping traces substituted for spatial-only communication. Reopen only with a changed estimate addressing the failed term.

Historical source bytes and original catalogs remain unchanged. Exact inherited navigation is in this window's `inherited/` directory.

## Exact target (unchanged)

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
