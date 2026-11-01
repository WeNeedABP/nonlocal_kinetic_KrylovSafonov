# Research checkpoint — 1 November 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; recovered head 1fdcb0814fed5887c27e7a7e84e37d566928c9f9; complete base tree 79f05d5a2cb0a71de8f432731026c5d47a6aa2ab (3493 recursive entries, not truncated). No local checkout or pre-existing files were present. Selected-source workspace: /workspace/scratch/9c1c5a2cc881/nonlocal_kinetic_KrylovSafonov. GitHub connector reads and complete-base-tree commits preserve every unmaterialized entry. Use expected-head non-force updates. No AGENTS.md occurs in the complete tree. GIT_SYNC: COMMIT_AND_PUSH.

EXECUTION_MODE: AUTO. OBSERVED START: 2026-11-01T18:46:29Z. FIXED DEADLINE: 2026-11-02T02:46:29Z. PROJECT_WINDOW_BUDGET: 8 hours including orientation, explicitly renewed by the user. Zurich times: 1 November 19:46:29 CET to 2 November 03:46:29 CET. Do not reset on resumption. Legacy four-hour wording is superseded by the explicit new eight-hour authorization. Actual active-work duration is not separately measured.

## Exact authoritative target

Source: launch_message.txt at recovered main; exact marked block follows.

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

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly over every stated measurable increment-even stable-comparable kernel and bounded classical solution. Negation requires one fixed parameter tuple for which every alpha in (0,1) and finite C fails. Do not add coefficient continuity, factorization, source-receiver symmetry, contrast, density, moment or geometry premises. Preserve the inherited classical interface and distinguish it from the merely continuous ancient sharp profile. Critical interfaces: actual original law; uniform structural constants; exact sources and both anchors; cutoff/alpha order; physical time and position; no frozen-prior substitution.

## Current supported state — fifth active milestone

Observed preparation clock: 2026-11-01T22:27:03.288635+00:00. Fixed deadline remains 2026-11-02T02:46:29Z. This is NOT an execution boundary. Wall-clock elapsed is measured from 18:46:29Z; active-work duration is not separately measured.

README.md is the established overview. Initial checkpoint/readme and complete remote tree are preserved in research/2026-11-01-window/. Current source hashes and audit navigation are in SOURCE_INDEX.md and SUMMARY.md. Historical summary headings retain their original dates.

PUBLISHED: main at fourth milestone ec52b3c5bcf4ca79033e5853f732555412fc1c80, complete tree bb036a5a93fdf5eb0691d8db2f95367492618a81. All 39 changed frozen entries matched; all unrelated old blobs were preserved. Receipt: research/2026-11-01-window/milestone4_push_receipt.json. Fifth milestone is being prepared; do not describe it as pushed until the actual ref update.

NEW AUDITED RESULTS SINCE THE FOURTH MILESTONE:
- RTA proves uniform polynomial L2-time spatial Fourier decay for actual arbitrary predictable increment-even stable-comparable kinetic laws, with arbitrary temporal phases. RPO retains the Ito martingale and proves the pathwise L2 estimate and its fixed future/path-label operator dual. It does not provide an infinite-label Hilbert-Schmidt bound. Sources: root_temporal_resolvent_fourier_averaging.md and root_pathwise_resolvent_oscillation.md, with independent audits.
- CFA/MSF retains the full selected clock and moving-source histories in a scaled conditional Fourier estimate. FWF averages a fixed-width terminal-age strip without the rare-clock normalization loss. The gain occurs below the remainder's natural spatial width, so it is not the required raw/noisy information bridge. FIC gives a precise nonkinetic Fourier-decaying information countercalibration.
- RSG pays the receiving-source logarithm conditional on a fresh retained lower subclock, including infinite activity via symmetric compensation. This replaces an unpaid premise on that NEW clock convention; it does not prove the old full-complementary-clock claim. Root audited RSG and its compensated translation interface.
- GHC and RCI prove that the Gaussian physical-flux correction is EXACTLY the tilted-minus-vertical moving-clock heat difference. After cancellation, the physical current balance retains the death coefficient one. The independent-prior infinite clock is justified at fixed positive spatial blur. For terminal Doob priors, RCI isolates the additional actual-prior response by a finite-shift identity; bounded remainder size does not pay its signed variation. The inherited DBP/LTC old exponential-moment and logarithmic-flux bounds were recovered and remain the stronger available physical-flux input.
- CPT improves actual independent-pair crossing traces to the critical quadratic power for every stable order. Conditioning at the first right-moving visit gives a buffered time Frostman exponent beta for every p>=2; when sigma<1, p>1+sigma is also available. Independent audit is in direct_critical_pair_trace_audit.md. Ordinary-source occupation domination remains unpaid. The new fixed-age receiver estimate loses an explicit negative age power; a free Cantor-flow diagnostic shows why upper activity and marginal concentration alone cannot close that limit.
- Additional scoped carrier exclusions cover regulated partial carriers, thin spatial boundaries, temporal cluster cases and smooth/fractional hypersurfaces. JFG terminal laws can have full Hausdorff dimension and a decoder with no positive-mass Holder restriction, while their phase occupation and entropy are still regular away from the single focal time. CIS information persists on small open source intervals; arbitrary unbounded integrable source weights do not suffice, so bounded actual occupation weighting is essential.
- The structured Fourier route now has all-order spatial-reset gains under bounded writes or write moments, and an explicit near-focus occupation bound for one focal Fourier subspace. The inherited full Borel single-focal Holder theorem is stronger in coefficient scope and is not claimed as new. Two focal subspaces already compile the compatible full-series Sobolev-loss example. None resolves the unrestricted target.

The earlier milestone results and exact scopes are retained below as a supporting record; the new entries above supersede any earlier statement that the retained-subclock source premise or conditional Fourier gain was still wholly unavailable.

CHECKED_RESULTS (exact source scopes govern):
- LRC/SRG quantitative retained-source inverse moments and arbitrarily slow source logarithms; TCP adds a second channel without changing the first divergent cohort. Root independently reconstructed SRG and now fully audited TCP. All are ordinary-law/all-mark auxiliary statements; complete old non-A-clock conditioning is not supplied.
- SDE/STE/HCG actual Palm entropy bounds in their exact additive/conditionally Gaussian proper classes; APG actual endpoint information gate. SN/LSN calibrate full-path thinning cost, not endpoint entropy.
- ODG strict full-stable heat gain for arbitrary finite priors on one-dimensional/rank-one fibers, with two independent audits. OFE verifies fixed-observation energy domain. REG regularizes the entropy without losing the RDG gate and pays the logarithmic full-q tail by O(1/h). DGC actual directional clock and DGI inverse Gram moments retain actual endpoint tilts and labels.
- MFC/TTH/PWT exact moving-clock and physical-weight two-time identities. Static Bregman gain cancels against its part of linear heat deletion; coefficient one remains. FGR/FSH/OFH pay bounded future-source/old-flag heat changes. FCO sharpens actual collision cost to C_R mass(n), independent of ratio cap, on the reduced law. GRF improves Gaussian relative Fisher cost to mass times relative entropy and has an independent audit.
- AOE bounds actual unrestricted adapted-row physical-cohort entropy at future lag ell by C+C h^2 ell^(-2-1/alpha); ell=h^(2alpha/(2alpha+1)) gives bounded entropy. Its initial-layer scale has a matching additive lower-bound calibration. This does not give a positive-time critical diagonal bound.
- CPK/OCK rapid carrier-plane variation and PCR fixed-carrier Palm return. TGI isolates a hidden scalar Gaussian innovation from two actual marks while fixing their leading spatial sum; root audited the corrected measurable decoder and conditional compensator. Exact information must diverge under a carrier, while added Cauchy observation has a quantitative vanishing-information bound. Static/common-field and upper-only coding diagnostics show why these facts alone do not close raw observation.
- CSA proves conditional spatial endpoint non-atomicity, including after retaining the full finite selected skeleton and arbitrary actual row response; root audit finds no gap. It does not exclude mutually singular singular-continuous conditional laws.
- ABG excludes autonomous arbitrary-Borel scalar whole graphs using actual time traces; SFG excludes continuous separate factorizations of arbitrary Borel time/space factors. Independent audits are recorded. Temporal cluster/regulated-section and separately factorized partial-carrier extensions are being checked in their separate files; they do not cover an arbitrary partial Borel carrier.
- SOD proves the second dense Fourier interaction has uniform L2_t H^beta_x control for beta<1/[2(1+sigma)], independently audited by root. FOP extends this to every fixed order under the same absolute per-mark Fourier budget. POG bounds the available squared norms by C^r(r+1)^A(r-1)! q^r epsilon^r, insufficient for a Neumann sum. Matching second-order logarithmic sharpness and general analytic-summation countertests remain scoped to their exact statements.

NEW AUDITED RESULTS SINCE THE THIRD MILESTONE:
- CPC strengthens conditional antiatoms to power small-ball concentration for every focal linear projection after full selected-clock/source conditioning, with only a small-mark lower floor. Root independently checked the inherited recursion and new conditional/cutoff inputs.
- SHE proves zero occupation on C^k velocity-transverse hypersurfaces, on arbitrary Borel carrier subsets, for k=1 when sigma>=1 and k sigma>=1 when sigma<1. Its proof uses vanishing transport jets and disjoint actual excursions; no smooth approximation of arbitrary Borel fields follows. SFG/TGC/SCG supply further precisely scoped whole-graph exclusions.
- STC constructs a scalar stable-like law with singular terminal position after a kinetic focal lift. JFG strengthens this to ONE actual deterministic common phase field K with fixed full stable bounds and exp(i V_T)=b(X_T) at one selected T. Its joint Riesz-product stages, positive coefficient, schedule, real SDE accumulation, and finite-stage directional Sobolev duality are independently audited. Sources: root_common_field_terminal_velocity_graph.md; carrier_packing_audit_joint_focal_terminal_graph.md; stable_diagnostic_joint_terminal_stage_audit.md. Rank-one smooth-test duality is separately written in stable_diagnostic_rank_one_smooth_duality.md.
- CIS, independently audited in carrier_packing_audit_pointwise_information_separation.md, uses this SAME law and actual two-Gaussian thinning to realize I(B_j;X_T|L_j)->infinity while the Cauchy-observed information tends to zero. It retains full source history and the original future row. Therefore a universal POINTWISE-IN-TERMINAL raw/noisy stability cap is FALSE even with common-state-field dependence and the stable lower floor. The occupied-source TGI experiment averages source time over positive measure; CIS endpoints all equal one T and do not refute that remaining gate.
- FSL proves genuine loss of part of the fixed-order Sobolev exponent in a compatible positive full Fourier series, without proving failure of L2 or Holder regularity. PPM identifies an actual positive-law majorant. PRC pays same-clock nearby-frequency coupling up to tube exit; an actual writing-packet example shows that near-zero resets have nonvanishing exit probability, so integrated reset counting remains necessary.

CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS:
The unrestricted target is still open. The actual two-time balance leaves the signed terminal tilted heat loss minus current vertical heat loss, or equivalently the observed hidden-velocity transport commutator. Future covariance alone has sharp O(1/lag) cost for arbitrary priors. Source/weight payments and bounded far endpoints do not improve the entropy coefficient one. Infinite-clock/spatial-blur/strip limiting order must remain exact. A history-free common phase Markov propagator is available at finite microscopic cutoff, but qualitative density/Markov contraction there is not a uniform limit estimate.

ACTIVE_ROUTES_AND_NEXT_ACTION:
1. Obtain a signed actual-evolution bound on the remaining transport/heat combination for physical cohorts, retaining receiving sources and the exact rational or explicitly justified alternative observation. Success is a C_R/h physical-current bound or a genuine coefficient below one in the same entropy gate.
2. Prove SOURCE-TIME AVERAGED spatial overlap/entropy control for TGI's lower-active conditional remainder after two selected Gaussian marks. Conditional power concentration is proved; JFG/CIS refute a pointwise-terminal cap and make positive-time source structure indispensable. Alternatively extend chronological graph exclusion to the actual arbitrary partial carrier, not a static or separately factorized substitute.
3. In the Fourier representation, retain compatibility of one coefficient field through all interaction orders to improve the factorial positive majorant or exploit genuine cancellations. Every fixed order is paid, but generic analytic positivity is not a summation argument. Even a full closure of that structured class would need a connection to the unrestricted target.

REJECTED_OR_PARKED:
No phase-density shortcut (HPS/TIP), no upper-only or finite-activity target counterexample, no fresh independent-Gaussian identification for arbitrary adapted endpoint rows, no coordinate-change removal of the spatial score, no extra favorable Bregman term after cancellation, no source-only repair of coefficient one, no countable closure from fixed-family scalarization, no pointwise-terminal raw-information transfer from noisy observations (now refuted by an actual common-field full-lower-bound example), and no Neumann L2 summation from characteristic sup-norm contraction alone. Temporal topological cluster conditions depend on the chosen graph representative; dense null-time changes can make them vacuous unless the representative hypothesis is retained.

ARTIFACTS_AND_ACTUAL_WORKER_STATE:
All new proofs, scoped countertests, code, numerical noncertificates and audits are under research/2026-11-01-window/. Root owns summaries and publication; stable-diagnostic, lower-activity, direct-route and carrier-packing workers continue concrete research. No complete unrestricted proof or admissible counterexample exists at this milestone. The window remains ACTIVE; continue substantive work until resolution or a real execution boundary.
