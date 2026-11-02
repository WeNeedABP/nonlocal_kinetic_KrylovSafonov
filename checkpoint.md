# Research checkpoint — 2 November 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; NEW authorized eight-hour window ACTIVE.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; initial head e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332. The complete remote tree has 3993 entries and is not truncated. No AGENTS.md or OVERVIEW.md occurs in it. README.md is the established concise overview. No pre-existing local checkout or task files were present. Ordinary Git clone fails because the execution proxy is unavailable; the GitHub connector is working. Relevant files are materialized in /workspace/scratch/e2f507e26b69/nonlocal_kinetic_KrylovSafonov. Publication will use complete-base-tree commits and non-force expected-head ref updates, preserving unmaterialized and unrelated files. GIT_SYNC: COMMIT_AND_PUSH.

EXECUTION_MODE: AUTO. OBSERVED START: 2026-11-02T08:37:06Z. FIXED DEADLINE: 2026-11-02T16:37:06Z. PROJECT_WINDOW_BUDGET: 8 hours including orientation, explicitly newly authorized by the user. Zurich: 2 November 09:37:06 CET to 17:37:06 CET. The explicit eight-hour header and new-window authorization govern over the legacy four-hour wording. Do not reset this deadline on resumption. Active-work duration is not separately measured.

The previous completed window and its recovery are preserved verbatim in research/2026-11-02-window/initial_checkpoint.md and initial_readme.md, and remain in Git history. The current launch renews the research window, not any mathematical claim.

## Exact authoritative target

Source: launch_message.txt at initial main. Exact marked block follows.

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

## Contract

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly over every stated measurable increment-even stable-comparable kernel and bounded classical solution. Negation requires one fixed tuple (d,s,lambda,Lambda) for which every alpha in (0,1) and every finite C fails. No source-receiver symmetry, continuity, factorization, contrast, density or moment premise may be added. Critical interfaces are the original chronological law, structural uniformity, source history and both endpoints, legitimate cutoff/limit order, physical position/time, and the classical-solution interface.

## Current mathematical state

The unrestricted target remains unresolved. The inherited near_local_exact_target_corollary_20261026b.md proves the exact target for s sufficiently close to one for each fixed d,lambda,Lambda; the precise statement was inspected, not the entire inherited chain reaudited.

The current source index gives frozen versions and explicit audits. Since the first published milestone:
- WCP: arbitrary-row scalar actual weighted crossings identify canonical physical Monge--Ampere curvature and quantile pressure, using universal BPT subquadratic gain and H^p martingale uniform integrability. Under a whole graph the pressure is carried by precise q=0. This does not give an unrestricted unweighted crossing count or BV rank variation.
- BHS: the full pressure and quantile Stieltjes measure are mutually singular under a whole graph. The proof checks Alberti's primary-source rank-one theorem and gives direct harmonic-overlap/Minty estimates. Bare measure singularity is not normal-cone complementarity.
- CPP: in finite global second-moment scalar scope, Det D2 H=-e, the conditional velocity second moment. For direct nonnegative H mollification, pi_delta q_delta tends as a positive measure to e-u^2. Its mass vanishes under a whole graph. This stronger compatibility still does not control pi_delta partial_t q_delta in the energy law.
- FDC/QSL/SCL/FRC: actual finite-density crossing support, source quantile-slope response, and full source crossing clocks on the weighted ordinary AC part. Proper CIE/moment assumptions and good-age distinctions remain explicit; no receiving Borel trace follows automatically.
- DEG/IMC: a positive double-envelope residual telescope pays intermediate fractional gradient energy without original-potential curvature; the intermediate pushforward has bounded density and a positive common part with its complement's law. Same physical base and true source row are retained. Common physical winner/position remains unproved.
- RMM/SMC/DMC/BMC: residual-implied maximizer power/logarithmic modulus and sharp smooth calibrations. For every fixed sigma<2, bounded classical source and full residual can coexist with a singular limiting physical-maximizer receiver law. The original solutions are uniformly Lipschitz, so these do not refute the target.
- QFD/QVC/QDC/LJB/CDC: checked common-potential quadratic spatial distortion, scalar density coordinates, exact Legendre jump/Jacobian identities and complementary Doob algebra. Their curvature, independence, same-state and tail premises remain explicit; no uncontrolled row derivative or spatial feedback is discarded.
- NPC: checked nonlocal power/coefficient-mismatch coercivity and convex perspective potential. Separate mark-band potentials do not telescope.
The first milestone's MSM, SMH, LSC, PAC, RSP and QSR results and all supporting audits remain preserved and indexed. In particular, the actual fine physical current is still unbounded by the required independent estimate and the exact entropy coefficient remains ONE.

## Exact open obligations

1. Rank route: derive a legal source-sensitive energy/renormalization or receiving-rank trace from the actual source identities and canonical product limit. The remaining direct-mollification term is pi_delta partial_t q_delta; zero product without a rate does not control it. Finite second moments and scalar scope are not silently removed.
2. Actual entropy route: prove the signed integrated full-phase Student covariance-shear upper bound C_R/h at vanishing spatial blur, with actual chronological source, both boundaries and coefficient ONE retained. General small-mass logarithm sharpness is not yet an actual-source obstruction or closure.
3. Direct classical route: use the paid intermediate-center fractional energy and common receiving-law component at a common original physical position. Different winner velocities and center-dependent Galilean bases remain material.
4. A negative resolution requires an admissible classical sequence for ONE fixed (d,s,lambda,Lambda) defeating every Holder exponent. All present hitting laws and auxiliary singular calibrations fall short of that contract.

## Active execution and continuation

LAST_MILESTONE_CLOCK: 2026-11-02T10:13:53Z; 1 hours 36 minutes 47 seconds after observed start. Fixed deadline remains 2026-11-02T16:37:06Z. This is an ACTIVE checkpoint, not an execution boundary. Continue substantive research across resumptions.

Root alone edits this checkpoint, README and publication metadata. The three research workers continue current closure, rank/source energy, and common-contact geometry. All new mathematical notes are in research/2026-11-02-window/.

NEXT_ACTION: test a source-sensitive temporal difference/energy argument using the canonical vanishing pressure product; investigate an actual-source improvement of the general heat-loss comparison; carry intermediate contact energy/overlap through the common physical-location interface.

PUBLICATION_STATUS: first milestone committed and pushed to main as cb9d07982c2fa16005bc735ba970c6e1e46a75b9 at observed verification time 09:13:26 UTC. Parent e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332; tree e9dad9a9cc21dabe2664ff925121268c3b996049. All 22 snapshot blobs and 3962 unrelated file blobs were verified. Non-force expected-head update succeeded. Subsequent local changes await the next milestone. Detailed receipt: research/2026-11-02-window/publication_milestone_1.json. The window remains ACTIVE.

SECOND_MILESTONE: mathematical snapshot prepared for a complete-base-tree commit. Update the receipt and this status after the non-force expected-head publication succeeds. The fixed window remains ACTIVE.
