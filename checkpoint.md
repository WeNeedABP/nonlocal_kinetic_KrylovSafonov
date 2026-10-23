# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Active research; target v1; unresolved. Exact target retained below.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; local checkout unavailable (read-only placeholder .git); GitHub repository lukasniebel/nonlocal_kinetic_KrylovSafonov, default branch main; GIT_SYNC COMMIT_AND_PUSH via GitHub API if necessary.

## EXACT_TARGET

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

## CONTRACT

Task: establish a uniform Euclidean interior Holder estimate for every bounded classical solution and every measurable, increment-even kernel with the stated two-sided bounds. Constants may depend only on d,s,lambda,Lambda. Negation: for some fixed admissible d,s,lambda,Lambda, for every alpha in (0,1) and every finite C there is an admissible kernel and bounded classical solution with bounded source violating the displayed estimate. Critical interfaces: increment-evenness does not imply symmetry in (v,v'); velocity-only regularization must transfer to x,t; bounds and equation hold only for |v|<1 and |x|<1, but f is bounded at all velocities.

## EXECUTION

Interactive execution with actual tools and independent workers available. Observed start 2026-10-23T12:11:42Z (14:11:42 Europe/Zurich). Authorized cap 3 hours, deadline 2026-10-23T15:11:42Z. No background continuation is assumed; actual boundary and timestamps will be recorded.

## CHECKED_RESULTS

ER1–ER3 and CP1–CP3: independently reviewed with NO_GAP_FOUND in partial_audit.md, within their stated smoothness scopes. ER1 is the exact extremal sandwich/converse realization; ER2 is kinetic scaling; ER3/CP3 exclude uniform transpose cancellation. CP1 forces any possible Euclidean exponent to satisfy alpha <= 2s/(1+2s), but does not exclude smaller exponents.

NB1: positivity under the extra per-(t,x)-fiber abundance condition. NB2: the stated universal bounded-global oscillation contraction OS implies the exact target via a tail-safe clipping induction and Euclidean conversion. Independent partial audit found no gap in this conditional implication; OS is unproved.

SE1, scalar_entropy.md: for scalar-increment coefficients a(t,x,v)|w|^{-d-2s}, an EXISTING weak probability solution of the forward equation has a uniform spacetime nonnegative entropy bound, from arbitrary initial probability. This is an auxiliary a-priori theorem, not process existence or the target. scalar_audit.md found no gap at the recorded frozen proof version; current introduction only records that status.

DO1, dyadic_obstruction.md: the general jump-labelled posterior-variance closure fails. IM1–IM3, invariant_measure_probe.md: fixed ellipticity admits smooth finite-shell invariant laws with unbounded entropy and non-uniform integrability. invariant_audit.md found no gap. N8 in source_checks.md and FT1–FT2 in finite_time_nonconcentration.md strengthen this to forward spacetime concentration from the SAME bounded initial density, including a fixed compact real kinetic receiving region. finite_time_audit.md found no gap. These are forward-law obstructions, not counterexamples to backward Holder regularity.

VS1–VS4, velocity_slab.md: written direct power/capped barriers yield uniform velocity-slab occupation and a deterministic slab-source estimate for the full kernel class. Independent audit is in progress. PH1–PH2, projected_hitting.md: written conditional projected-(t,x)-occupation-to-large-set-hitting implication and confinement; the required projected occupation modulus is unproved.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

Full estimate remains unresolved. Missing: OS, a uniform kinetic oscillation reduction for the exact extremal class, or a counterexample eliminating every positive exponent at fixed parameters. The strongest active sufficient mechanism is a uniform stopped spacetime occupation modulus for the spatial projection (t,X_t), followed by PH1 and a complete growth/oscillation argument. The process statements also require existence/representation or a justified approximation argument. Slab occupation and pointwise Fourier decay alone have not supplied the required modulus. Available divergence-form theorems need extra cancellation, and inspected local second-order results do not directly cover jumps.

## ACTIVE_ROUTES

Main route: derive a spatially projected measure-to-point/occupation lemma from the full-class velocity-slab barriers and transport. Concrete last result: PH1 needs only projected (t,x) nonconcentration, not full joint forward-law nonconcentration. Velocity averaging must give a relative-measure or L1 compactness bound, not merely weak Fourier decay. Alternative: coefficient-designed profiles satisfying ER1, with explicit classical solutions and bounded forcing.

## REJECTED_OR_PARKED_ROUTES

Naive divergence-form application fails the cancellation interface (ER3/CP3); freely transported constant-kernel plane waves are damped (CP2). Two forced jumps plus a small residual displacement gives open-set accessibility, not arbitrary-measurable-set hitting. A uniform full joint forward entropy or occupation-modulus route is now REFUTED by FT1–FT2, even with common bounded initial data. It must not be revived without materially different assumptions or quantities. Scalar-increment entropy works because the same posterior coefficient is used for every jump; DO1 blocks that closure in general. The full forward obstruction does not refute the projected spacetime route.

## ARTIFACTS_AND_ACTUAL_WORKER_STATE

checkpoint.md was created first; launch_message.txt and the complete procedure were saved next. SUMMARY.md indexes all research Markdown with source hashes. First milestone was committed and pushed on main through the GitHub API: 1c127012e9d41ffb2caf4788d7b2730ae9a86d41. Later auxiliary results are being synchronized in the next milestone. The local placeholder prevents ordinary local git operations; API tree/commit/ref updates preserve untouched repository files and use an expected-head lease.

Observed checkpoint update: 2026-10-23T12:48:43Z (observed shell clock). Actual active assignments: proof_route wrote velocity_slab; finite_time_audit reviews it after completing N8/FT audits; nonlocal_bridge checks projected hitting; theorem_interface investigates terminal spatial focusing; partial_audit investigates rigorous averaging. Other reviews and counterexample probes are completed. No whole-target candidate or whole-target audit exists.

## NEXT_ACTION

Prove or disprove a uniform projected spacetime occupation modulus from velocity-slab nonconcentration plus the kinetic jump equation. Test a quantitative L1/Besov velocity-averaging argument on positive measure solutions, keeping the full jump-labelled coefficient class. Success must control arbitrary small (t,x) sets; pointwise Fourier decay is insufficient. In parallel audit the full-class slab barrier and the exact conditional hitting statement.

## ALTERNATIVE_ACTION

Try nonseparable bounded smooth profiles satisfying the extremal sandwich at shrinking scales, using ER1 converse to realize any successful profile by a kernel.

