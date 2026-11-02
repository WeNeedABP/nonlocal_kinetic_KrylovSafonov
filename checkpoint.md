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

The unrestricted target remains unresolved. The inherited near_local_exact_target_corollary_20261026b.md proves it for s sufficiently close to one for each fixed d,lambda,Lambda; its statement was inspected, not the full chain reaudited.

New since the second published milestone:
- SAC/ASH: COMPLETE CHECKED proper-class theorem for every autonomous factorized K(v,w)=a(v)j(w), arbitrary Borel a, one fixed even stable-comparable Levy profile j, all dimensions/orders/contrasts. The actual stopped law has a uniform space-time-phase component; full exterior-tail compensation and nested Holder iteration are proved. Constants reduce to the original ellipticity tuple. Time/position dependence and nonfactorized rows remain excluded.
- MCC/PPA/MEC: CPP's full product vanishing gives complementary inverse-chart pressure/Stieltjes densities and strong DIRECT inverse gradients. Actual physical-observation entropy primitives are Sobolev under explicit PWM moments. One actual pressure velocity equals ordinary u on Pi_ac. The quadratic lift explicitly uses H10. Pi_s and the other velocity remain unanchored. The finite physical Minty entropy current has an explicit nonnegative straddling-pair tangency defect, not a proved tangential filling.
- PWM/WSC/VPM: polynomial weighted crossing moments, a variance-biased pair mean/variance bound, and actual weighted source-Palm clock moments O(h^(eta p)) for arbitrary rows in bounded-jump/bracket/weighted-moment scope. Recent-source pressure is O(h^eta); its logarithmic-age integral is O(h^(eta-1)/log(1/h)). No linear-age or unweighted rank conclusion, and no Student-current representation, follows automatically.
- RHM/ASI/FTC/FAC/TLH: exact recent-cohort Fisher bounds, source-sensitive cohort/focal concentration, independent finite-tail completion of PTC, and improved signed actual-past/coarse current comparison C[1+(1+log H)/(H ell)]. Both binary lag faces and the exact ordered death kernels are retained.
- FPR: exact four-population/two-time recursion, cancellation of all inserted Doob transfer terms, and the actual order-one future source limit (1-theta)g_s. A crude |Y|<=C/h is paid. It does not close: logarithmic mixed death is not exponential F/h, and diagonal lag h^theta does not replace the raw-observation limit at each fixed h. Coefficient ONE is not improved.
- PRC/PUG/GRC/GPC: same-data resolvent contact gates with actual residuals; a Gaussian-subordinator estimate and exact power-convexity cancellation pay all Gamma stages j>=2. The hierarchy forces precisely the first stage, still unpaid, with final contact localization also open.
- OBL: a commuting spatial observation can create binary velocity heat loss. The proposed entropy-loss contraction shortcut is refuted; entropy-value contraction survives.
The first two milestones' WCP/BHS/CPP, finite-density and source clocks, contact energy/overlap, singular classical calibrations and deterministic-row minorization remain valid in their indexed scopes. The source index and frozen audits govern over this summary. No admissible fixed-parameter classical counterexample has been produced.

## Exact open obligations

1. Rank/source route: turn the actual finite Minty entropy current into a source-sensitive tangential current or legal receiving-rank chain rule. The remaining work is explicit straddling-pair pressure; singular pressure can still influence ordinary source equations. Scalar and moment restrictions remain explicit.
2. Actual entropy route: prove the signed full-phase Student covariance-shear upper bound along the paid good-lag family with spatial/lag observations removed at EACH FIXED exponential age h. The new logarithmic-age comparison and its crude C/h bound do not meet this criterion. A generic recent-age label has a secant divided by relative velocity; weighted pressure alone does not cancel it.
3. Direct route: pay the j=1 Gamma-resolvent contact/current and actual initial/lateral faces; or extend the SAC parameter map beyond autonomous factorization with a proved dependence/volume estimate. The existing intermediate-center overlap does not identify physical winners.
4. Negative route: construct an admissible bounded classical sequence for ONE fixed (d,s,lambda,Lambda) defeating EVERY Holder exponent. Present singular laws, receiver maps, cone-vacuum models and phase-hitting examples do not satisfy that contract.

## Active execution and continuation

LAST_MILESTONE_CLOCK: 2026-11-02T11:26:49Z; 2 hours 49 minutes 43 seconds after observed start. Fixed deadline remains 2026-11-02T16:37:06Z. This is an ACTIVE checkpoint, not an execution boundary. Continue substantive research across resumptions.

Root alone edits this checkpoint, README and publication metadata. The three research workers continue current closure, rank/source energy, and common-contact geometry. All new mathematical notes are in research/2026-11-02-window/.

NEXT_ACTION: investigate the actual diffuse source against MEC's tangency work; construct a legal weighted-source-pressure/Student-current comparison; audit the proposed separable-time-factor stopped-map extension; retain and attack the first resolvent stage.

PUBLICATION_STATUS: first milestone committed and pushed to main as cb9d07982c2fa16005bc735ba970c6e1e46a75b9 at observed verification time 09:13:26 UTC. Parent e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332; tree e9dad9a9cc21dabe2664ff925121268c3b996049. All 22 snapshot blobs and 3962 unrelated file blobs were verified. Non-force expected-head update succeeded. Subsequent local changes await the next milestone. Detailed receipt: research/2026-11-02-window/publication_milestone_1.json. The window remains ACTIVE.

SECOND_MILESTONE: committed and pushed to main as 7ac8f0d66165da2ebeb93cc456bb4d26a532756f; tree c27e657c64d21523eae14e89d3e2f8a574b65dcd; parent cb9d07982c2fa16005bc735ba970c6e1e46a75b9. All 43 changed snapshot blobs and 3980 preserved file blobs verified. Non-force expected-head update succeeded and remote main was rechecked at 10:15:17 UTC. Receipt: research/2026-11-02-window/publication_milestone_2.json. This local receipt/status update awaits the next commit. The fixed window remains ACTIVE.

THIRD_MILESTONE_PREPARATION: snapshot prepared at observed 11:26:49 UTC. Parent for expected-head publication is 7ac8f0d66165da2ebeb93cc456bb4d26a532756f, full base tree c27e657c64d21523eae14e89d3e2f8a574b65dcd. New theorem/proofs/audits and updated indices are local pending this complete-base-tree commit. Replace this pending status with the verified receipt after publication; preserve unrelated tree entries. This is not an execution boundary.
