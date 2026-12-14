# Research checkpoint — 24 November 2026

**OPEN_TARGET; ACTIVE_RESEARCH.** Authorized new ten-hour window.

## Fixed execution window and repository

Observed start: 2026-11-24 16:03:01 UTC (17:03:01 Europe/Zurich).
Fixed deadline: 2026-11-25 02:03:01 UTC (03:03:01 Europe/Zurich).
PROJECT_WINDOW_BUDGET=10 hours controls over the four-hour template text.
Keep this deadline fixed across resumptions. Context compaction is not a boundary.
Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
Saved source branch: research/2026-11-23-selected-repair.
Immutable base: 283c0619b5784d87797c70af86496948dce2b792.
Base tree: 9b0e5ea0406963abd868560a4610f5846e4e3f40.
Task branch: research/2026-11-24-two-slot-reserve, created at the base.
First research milestone is being checked for non-force publication.
Direct clone has no credentials; the GitHub connector supplies exact reads/writes.
The sparse API checkout preserves all 11,914 base file identities and
hash-checks materialized historical blobs. Missing historical blobs are
intentional, not deleted. No pre-existing local changes were present.
Local root: /workspace/scratch/1506fb0c9d15/nonlocal_kinetic_KrylovSafonov.
Ordinary task-owned commits/pushes are authorized. No merge or force update.

## Target identity and strongest established target results

Authoritative launch_message.txt blob: 524f80602f92cc3a7529e4dff5a6d3a849de0c50.
Readable docs/research/TARGET.md blob: 7cec0ec9965a2ec783f4c80b2af915ee29632f24.
The COMPLETE exact marked statement is retained below.
Proof must establish a positive Euclidean exponent for every admissible
kernel/solution at each fixed (d,s,lambda,Lambda). Refutation must defeat
every positive exponent at one fixed tuple. Increment evenness is not
source-receiver symmetry; actual classical solutions and full tails remain.

The inherited small-order, near-local, small-contrast and structured
results retain their original hypotheses. No target range is enlarged.

## New mathematical state

FIR38, SVH38, GEL38 and SFR38 provide checked exact response, entropy and
receiver identities. SGP38/NPC38/FAP38/NPS38 now exclude broad equal-power
static current estimates. NPS38 includes exact square partition, positive
gray regularization, small ORIGINAL gray mass, two native cohorts and a
positive original gap. Its original gray mass is delta^2/k after relabeling.
The earlier favorable TOTAL-Fisher gray correction is withdrawn.

MSB38 and MGC38 are independently reviewed auxiliary results: use power p
for original colors and eta=pk for gray. A declared constant gray relaxed
floor pays gray copy exactly once. All gray receiving Bregman/square terms
remain available, while the remaining rough-row relaxed term is signed.
The gray error is O(pk^2 log^2(1/p)) for k=p^(-a), 0<a<1/2; native
material/energy/endpoints vanish when H=p^(-b), a<b<1-beta+a beta.
The remaining mixed ORIGINAL-color current has not been established.

FMF38, independently reviewed, bounds Fisher for finite Gaussian mixtures
and makes pk-gray Fisher exponentially small in k for fixed separated
sources. It is not uniform under arbitrary atomic approximation.
MPP38 supplies a further static original-color obstruction in part of the
parameter region; avoiding it requires b>=1-beta+a(2beta-1) in that family.
MQC38 supplies a real complementary k delta^4 receiving credit there.
Neither calibrating fact proves a general current inequality.

The candidate correction p^beta k^(2beta-1) kappa^sigma G has a payable
k^(beta-1)G/(T-t) clock ONLY as a proposed remaining-original-color bound
after gray copy is paid; it is unproved. A weighted-carrier one-hot Moreau
alternative has favorable material sign but an unpaid carrier cross.

All static counterexamples leave the original native temporal history,
source birth and geometric stage order unrealized. They do not refute
the original Hölder target. Written NO_GAP_FOUND reviews are scoped
reconstructions, not formal verification or complete target audits.

## Latest update after the first preparation pass

The three-source shield SGM38 now excludes the proposed favorable mixed
static gray correction in its stated ranges. The four-source binary
screen ZBS38 attacks the enhanced static reserve even at zero source
native gray mass. Their exact source/complement lemmas and corrected
versions are independently reviewed; assembly status is in the current index.

WCM38/WCF38 are now checked auxiliary results. The weighted carrier has
its own raw source-feasible law and a positive material price for its gap.
A declared constant-floor joint Bregman reserve pays the entire amplitude
cross at history cost Ck(G0+D), with no gray-age debit or extra copy.
Natural observer scale eta=p remains under investigation. The exact
remaining obstacle is signed source-carrier covariance under the actual
constrained optimizer; bounded material price does not bound its multiplier.

A large uncompressed snapshot blob upload stalled and did not create the
expected remote object (404 checked). Execution recovered; mathematical
work by collaborators continued. The exact base inventory is now preserved
losslessly as gzip chunks with original and compressed Git hashes. No
new research commit is yet claimed here; publication is in progress.

## Next executable research actions

1. Complete version-specific reviews of SGM38 and ZBS38.
2. Derive a natural-power constrained carrier comparison, retaining exact
   raw dual feasibility costs and all unspent receiving terms.
3. Analyze persistence or necessary action of static screens on the genuine
   rotating kinetic history, not arbitrary scalar source/time jets.
4. Assemble only on the original native history before claiming a target
   theorem. The unrestricted problem remains OPEN.

Root owns navigation, preservation and publication. Three collaborators
work on finite-shift reserve, current transfer and adversarial examples.
Current source index: research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md.
Previous source index: research/2026-11-23-selected-repair/SOURCE_INDEX.md.

## Complete authoritative target — verbatim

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

