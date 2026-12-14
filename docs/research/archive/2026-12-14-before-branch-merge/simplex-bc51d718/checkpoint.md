# Research checkpoint — 24 November 2026, milestone M1

**OPEN_TARGET; ACTIVE_RESEARCH.** This is an intermediate preservation milestone,
not the end of the authorized window. Continue substantive research after it.

## Execution and immutable deadline

Observed start: **2026-11-24 16:50:06 UTC** (17:50:06 Europe/Zurich).
Fixed deadline: **2026-11-25 02:50:06 UTC** (03:50:06 Europe/Zurich).
The explicit new PROJECT_WINDOW_BUDGET=10 hours controls over four-hour template
references. Preserve this deadline across resumptions. Latest observed clock
before this milestone preparation: 2026-11-24 17:12:33 UTC, 22m27s after start.
No active-work duration beyond observed wall-clock differences is claimed.
Clock, shell/Python, GitHub connector and actual collaboration remain available.

## Repository and authoritative target

Root: `/workspace/scratch/e60cc76d3882/nonlocal_kinetic_KrylovSafonov`.
Branch/upstream: `research/2026-11-24-two-slot-reserve` /
`origin/research/2026-11-24-two-slot-reserve`.
Observed origin: `https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov.git`.
Starting head: `283c0619b5784d87797c70af86496948dce2b792`;
starting tree: `9b0e5ea0406963abd868560a4610f5846e4e3f40`.
Main: `fb881e69d8a65f99c6d090b5c3767608730d6bb9`.
GIT_SYNC=COMMIT_AND_PUSH; ordinary task-owned commits and pushes authorized.

Direct CLI cloning lacked credentials. The exact sparse shallow Git checkout
was reconstructed from the authenticated connector: all 506 tree objects and
11,914 starting tracked entries match. Historical blobs not needed locally
remain remote. Eight inherited preservation gates, eleven layout tests and
eleven ancestry comparisons passed for the immutable starting commit. See
`research/2026-11-24-two-slot-reserve/provenance/repository_recovery.json`.
These are preservation checks, not mathematical certificates.

Authoritative source: `launch_message.txt`, blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`; readable contract
`docs/research/TARGET.md`, blob `7cec0ec9965a2ec783f4c80b2af915ee29632f24`.
The exact complete target is retained below.

## Compact contract

For every fixed d>=1, s in (0,1), 0<lambda<=Lambda, establish SOME alpha>0
and finite C depending only on that tuple, uniformly over all stated kernels
and bounded classical solutions. Its negation requires ONE fixed tuple for
which EVERY positive exponent and every finite C fail. A contrast-dependent
ceiling on exponents, static information countertest or failed proof does not
refute the target. Increment evenness is not source–receiver symmetry. Keep
Euclidean regularity, full velocity tails, exact domains, true classical
admissibility and all limiting orders.

## Current supported results

Exact proof/audit versions and scopes are in the current `SOURCE_INDEX.md`.

- **GSO38, checked static method obstruction:** the unrestricted static W7
  two-slot estimate fails even with two fixed positive colored cohorts,
  G<=1/H, compact smooth fields and full native-energy/tail accounting.
  It does not realize the native evolving history or a PDE solution.
- **SPC38, checked auxiliary reduction:** add v2=1-v0-v1 and use a NEW
  three-slot Q objective. Extra fine-gap cost <=kG; material and energy
  histories cost O(k/H) with honest entrance defects. Original source
  constraints remain; its bounded-test selector interface is checked at
  fixed stage/finite annuli. No full current estimate follows automatically.
- **SCR38, checked finite-mark algebra:** the exact simplex retains a
  positive rank-one receiving penalty beyond independent slot relaxation.
- **BHC38 / FSR38, checked static lemmas:** high-response binary Euler mass
  is predominantly cross-color on the actual triple; an exact additive
  finite-shift shrink credit survives on top of BRH's constant-row reserve.
  The discarded same-color noise costs O(log k/k), not O(p).
- **TAR38, checked proper-class theorem:** for every complete binary TWO-ATOM
  prior, the constant-row full stable current plus (k+1) native energy
  controls c(pk)^(sigma/2) kappa^(sigma-2) times the literal Fisher, with
  uniform constants and no Cp defect. It is not a general-mixture theorem.
- **SRC38, checked static calibration:** a soft rare simplex slot has a
  true complementary receiving contribution of order k A^2; all negative
  stable remainders are retained.
- **RSV38, checked method obstruction:** an admissible scale-resonant even
  row makes the normalized Gaussian coefficient-variance amplitude drop
  nonintegrable in logarithmic age, even after sourcewise shell centering.
  This is not an actual-law occupation or target counterexample.

The inherited BRH37 general-prior reserve and QSE/QSL actual-law results
keep their original exact scopes. No completed regularity sector is enlarged.

## Open obligations and active work

1. Lift TAR38 to arbitrary complete binary/simplex priors using the actual
   globally optimized source/output/base-source triple. Pair refitting is
   illegal. Retain high-response weights and all Gaussian/stable tails.
2. Prove the full selected rough-row estimate on the NEW source-feasible
   law, with its material terms and literal covariance copy counted once.
   The conditional pk-scale parameter window is not a proof of this estimate.
3. Test interacting soft simplex sources computationally and analytically;
   the rank-one local credit can cancel, so it cannot supply closure alone.
4. On the independent occupation route, retain the signed physical
   density/coefficient increment; its positive variance proxy loses an
   actual cancellation. A same-law signed history estimate remains open.

Next executable action: derive a global-prior replacement for TAR38's
common-atom negative-power bound and rarity attenuation, and compare it
to FSR38's literal receiving shrink energy. Alternative: test a multi-source
soft-simplex configuration or develop the signed occupation-current identity.

## Preservation and publication state

All preceding published navigation bytes are archived exactly at
`docs/research/archive/2026-11-24-before-continuation/`; the preservation
manifest records their original paths and hashes. Historical sources are
unchanged. This checkpoint is prepared BEFORE M1's nonforce publication;
the subsequent receipt records its actual commit and verified remote head.
Do not infer a completed push merely from this preparation text.
Workers remain active on the general-prior lift, soft-simplex tests and
signed occupation identity. Root alone maintains navigation/checkpoints.

## Exact authoritative target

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
