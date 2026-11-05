# Research checkpoint — 4 November 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-04 07:46:33 UTC.
FIXED_DEADLINE_UTC: 2026-11-04 15:46:33 UTC.
PROJECT_WINDOW_BUDGET: 8 hours including orientation. The explicit budget and new-window authorization govern over legacy four-hour wording. This deadline remains fixed across resumptions. Zurich: 08:46:33–16:46:33 CET on 4 November 2026. Active-computation time is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; starting upstream head 437a2f89de882463e6965e152020128b33215465. GIT_SYNC: COMMIT_AND_PUSH. Local selective materialization: /workspace/scratch/11d3c6a12147/nonlocal_kinetic_KrylovSafonov. This is NOT a complete Git checkout. No pre-existing local files or unrelated changes were found. GitHub connector read/write publication is available; preserve the complete upstream base tree and use expected-head non-force updates. Initial recursive tree contains 5095 entries, not truncated. No AGENTS.md or OVERVIEW.md occurs. README.md is the established overview and will be reused.

PROCEDURE: mathematical_research_goal.md read completely. Previous checkpoint and overview preserved verbatim in research/2026-11-04-window/initial_checkpoint.md and initial_README.md. All prior source files and history remain intact. Research resumes from the final finite-core positive-response gate, not from an earlier checkpoint.

## Exact authoritative target

Source: launch_message.txt, recovered at immutable main 437a2f89de882463e6965e152020128b33215465 (original statement retained from 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325). The following block is verbatim.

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

Prove the stated Euclidean interior Holder estimate for every fixed d,s,lambda,Lambda and every admissible bounded classical solution. A refutation must exhibit one fixed tuple for which every positive exponent and finite constant fails. Increment evenness is not source-receiver symmetry. No continuity, factorization, density, weight, contrast restriction, whole-graph premise, or extra moment assumption may be added. Auxiliary theorems retain all additional premises.

Critical interfaces: actual laws, common physical time, the original common profile, true source and receiving tails, POST-exit values, cutoff/approximation order, structural uniformity, and exact quantifiers.

## Current mathematical state — fourth milestone

OBSERVED_UPDATE_UTC: 2026-11-04 12:16:13 UTC. Window remains ACTIVE, with fixed deadline 15:46:33 UTC. Latest verified upstream head before this bundle: a3cdb7c0177f58d1880abc27c77326a5815c3da1, read back at 11:02:45 UTC. Fourth-milestone files are LOCAL/PENDING until the next verified publication receipt. The prior full tree preserved 5088 existing blobs, changed five state leaves and added 40 leaves. Root owns shared state and publication.

### Exact kinetic envelope laws and a new common decoder gate

JSE uses the inherited KJS Galilean joint envelope, not a new convolution geometry. The output and active input transport together while its penalty stays fixed, and the same receiving mark preserves that penalty. A widened sign row pays the full native input absolute curvature and a nonnegative receiving-envelope gap. Finite-native classical input compacts, true exits, explicit inner/outer debts and retained active controls produce a literal stable-comparable law with X'=C. Its height and both work clocks are O(alpha), independent of fixed envelope parameters A,B. Input/output squared displacements cost alpha/A and alpha/B. A rebuilt fixed core pays C(A+B)r^(2-sigma) and still retains both work clocks. Infinite small-mark feedback remains; no common occupation theorem follows automatically.

OEG takes high SUP and low INF Galilean envelopes with penalty alpha b. Their constant UPPER inner core has a one-sided error bounded by C alpha b(1+t^2)r^(2-sigma); widened outer sign rows retain full absolute curvature. The essential-source interface uses finite classical extremals and the original Borel tail. A linear weak Dynkin argument pays nonsmoothness: constant-core commutation, local measure Hessians, and a bounded finite-outer commutator integrated against the literal law's absolutely continuous positive-time phase occupation. No nonlinear convolution shortcut is used.

The sharp modulus gives G-H<=1-delta, with delta/alpha tending to D_(b,T)=(1+log(bp))/(2p)-log C_T^circ. Separate own-law receiving averages form disjoint near-bit sets, hence ONE position-only decoder on the two NEW actual laws. Its risk is at most C_T sqrt((1+b r^(2-sigma))/D_(b,T)) in the stated iterated limits. With b=r^(-q), 0<q<2-sigma, this tends to zero like 1/sqrt(log(1/r)) at fixed T. This resolves old-to-new fidelity for this construction only. Its full stable tails, shrinking fixed-core communication constants, and the local-diffusion onset/horizon bridge are still open. JSE and OEG each have independent agent audits and a root audit.

### Actual occupation theorem, additive core, and universal risk floor

TJK/TSCM/FDR and LPC remain checked in their original scopes. Finite bounded continuous-mark clocks have an adapted post-third-jump phase Lq occupation bound and O(epsilon^2) earlier occupation. Their exact birth/Taylor-current balance gives total-variation compactness of actual position occupation. Actual path/bracket limits are progressive uniformly elliptic velocity diffusions with X'=V. Small-ball reachability plus local occupation estimates give positive-a.e. integrated densities, yielding positive common spatial risk. The lattice version uses adapted coordinate coverage and disjoint velocity cells. No terminal-density assertion is made.

AIC extends the continuous-mark theorem to an ADDITIVE infinite inner driver whose compensator is deterministic relative to the FULL filtration, plus a finite outer clock between fixed deterministic mark measures. After initial enlargement by the entire inner path, first replace the outer source compensator by its deterministic upper bound, THEN integrate future inner increments and apply unconditional BMK to the actual source. This order is essential. The adapted balance and total-variation conclusion survive. Arbitrary variable inner feedback is excluded.

UDR proves the limiting diffusion risk floor depends only on d, covariance bounds and a compact initial set, not on the finite-clock cutoff parameters. Each FIXED admissible class eventually attains that floor, but its onset may deteriorate. It gives a valid iterated fidelity criterion for completing an inner core; that criterion is not proved for arbitrary Borel native decoders. CRC quantifies the existing annular estimate's cutoff price. VCR proves a full variable inner path can reveal an outer first-jump time exactly by normalized fine-jump counts, even when inner variance and kinetic displacement tend to zero. This is a conditioning obstruction, not a position-density or target counterexample.

### Native geometry and the weighted barrier

SCL sharpens confinement uniformly on fixed strips and proves integrable logarithmic separation for two near-extremal selected paths; it does not exclude isolated transversal meetings. NSE randomizes the envelope center with Brownian motion, pays height/curvature and a common exact-position decoder, but its physical position derivative is an active input winner rather than its Brownian center. JSE repairs that exact-transport limitation by a joint envelope.

NWC reconstructs compensated first differences from a quadratic contact's full paired curvature and height budget, then pays nearby collision tests with the ACTUAL exterior receivers. Four velocity tests bound fixed-shape carrier compression. VWS permits variable well depth and width: seven paired tests give material/spatial parameter bounds, and along a carrier the product of Jacobian and width is controlled. Pinning width follows compression, subject to the explicit division by well depth. The transport-invariant expanding fan is allowed; its startup and repeated resets are unpaid. HMC's singular extra winner occupation still retains a positive lower Lebesgue component and does not close or refute common coverage.

IWB uses Psi=<x-tv>^M<v>^(-(M-beta))+<v>^beta, with beta=sigma/2 and max(1,sigma)<M<1+beta. Its transport derivative is zero and its full centered collision variation is at most C_H Psi<v>^(-sigma). It removes the earlier NSC polynomial-barrier cancellation. Fixed inward centers give a favorable paired transport derivative and a coercive separation bound R<=C_H A^gamma with gamma<1+sigma. This excludes a high interior/terminal contact on a FIXED forward strip. A fixed common receiving ball proves the anchor spatial distance is bounded below, paying its spatial logarithm. The earliest forward time face remains. No H-uniform barrier constant or free temporal tilt is asserted.

### Preserved signed and observed routes

SCG/NCI/CSL/NBC/YCD retain the exact signed finite-core functional, original native source and row, fixed buffer, true receivers and actual exit values. Positive-time densities are compact at fixed parameters, but the correlated coefficient-curvature Young measure, nonnegative selector covariance and possible initial trace loss remain. BAM supplies critical adjoint regularity only with its strong-forcing premise. NED/NET retain checked extrema/selected-curve budgets without an occupation-coverage theorem.

LCC/RSP/SRF, BOD/BMK and VOF/VCC/GCC remain useful in their specified coupling/observation classes. The horizontal mixed current is retained, not bounded by a merely signed cancellation. HQC blocks a generic small-horizontal-action shortcut while failing the exact native identities. Earlier near-local, small-contrast, factorized and stationary results retain their premises.

### Next actions and exact remaining obligations

NEXT_EXECUTABLE_ACTION: quantify OEG's tail/horizon/diffusive-onset feasibility with its transformed Galilean penalties; in parallel test whether JSE receiving-gap work forces common coverage, and whether the exact IWB source/receiver expression pays its earliest-time face.

EXACT_OPEN_OBLIGATIONS: (1) positive common spatial occupation for the new JSE/OEG laws at a cost compatible with their native budgets, or a paid full-tail-to-diffusion bridge; OR (2) small signed CSL/YCD response including correlated curvature and the singular initial trace; OR (3) a closed native contact argument including the temporal face. Any successful route still needs the final target-normalization and quantifier audit. No fixed-parameter counterexample defeating every positive exponent is available.

REJECTED_OR_PARKED_ROUTES: free variable-inner conditioning; cutoff-dependent finite-clock constants called uniform; weak path closeness used to transfer arbitrary Borel decoders; old-law estimates applied to a new law; a retrospective population assigned an unpaid forward PDE; time occupation mistaken for terminal density; ignored source, receiving-tail, true-exit or earliest-time terms. Calibrations are kept separate from exact target counterexamples.

## Evidence, preservation, and continuation

All new notes and reviews are in research/2026-11-04-window. SOURCE_INDEX.md records frozen Git blob identities and exact scopes. Checked means written independent reconstruction, not formal verification. Initial README, SUMMARY and checkpoint remain preserved. Publication uses the complete upstream base tree and a non-force expected-head update; unrelated source materializations are excluded. See publication_log.md for verified receipts, readback times and preservation counts.

The authoritative target block above is unchanged. The fixed deadline is 2026-11-04 15:46:33 UTC. This is an ACTIVE checkpoint, not an end-of-window report. Continue substantive research while execution permits and time remains.
