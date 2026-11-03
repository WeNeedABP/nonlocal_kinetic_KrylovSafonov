# Research checkpoint — 3 November 2026 new window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-03 07:40:46 UTC.
FIXED_DEADLINE_UTC: 2026-11-03 15:40:46 UTC.
PROJECT_WINDOW_BUDGET: 8 hours including orientation. The explicit new-window budget governs over the launch's legacy four-hour wording. Preserve this new deadline across resumptions. Zurich: 3 November 08:40:46–16:40:46 CET. Active computation duration is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; starting head 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325. Remote main is the publication target; GIT_SYNC: COMMIT_AND_PUSH. No pre-existing local checkout or unrelated workspace changes were present. Local selective materialization: /workspace/scratch/748fb7318738/nonlocal_kinetic_KrylovSafonov. It is NOT a complete Git checkout. GitHub connector access works; preserve all unmaterialized blobs with a complete base tree and a non-force expected-head ref update. Initial recursive tree: 4550 entries, not truncated. No AGENTS.md or OVERVIEW.md occurs; README.md is the established overview.

PROCEDURE: mathematical_research_goal.md read completely. Prior checkpoint and README retained verbatim in research/2026-11-03-window/initial_checkpoint.md and initial_README.md. SUMMARY.md retains its historical index. No earlier proof is removed.

## Exact authoritative target

Source: launch_message.txt at main 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325. The following block is retained verbatim.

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

Prove the displayed Euclidean interior Holder estimate for every fixed d,s,lambda,Lambda and every admissible measurable increment-even stable-comparable row and bounded classical solution. A refutation needs a fixed tuple for which every alpha in (0,1) and finite C fails. Increment evenness is NOT source-receiver symmetry. No continuity, factorization, density, weight, contrast restriction, moment or whole-graph premise may be added. Auxiliary conclusions retain all extra premises. Actual laws, common physical time, original profile traces, source POSTvalues, true exit faces, cutoff order and structural uniformity are critical interfaces.

## Current mathematical state — eighth new-window milestone (active)

The exact unrestricted target remains UNRESOLVED. No complete proof or admissible target counterexample is claimed. README.md remains the concise overview; SUMMARY.md preserves all earlier summaries. Complete exact statements and independent audits are indexed in research/2026-11-03-window/SOURCE_INDEX.md. Earlier conclusions remain supported by their original files.

### Sharp reference-class Holder theorems and actual endpoint counterfamilies

The concise complete theorem interface is research/2026-11-03-window/root_reference_class_holder_synthesis.md (RHT). Let sigma=2s and alpha*=sigma/(1+sigma). Under a uniform per-base quadratic discrepancy budget B to ONE additive reference, or a uniform-in-start LINEAR reference-Kato bound B h, EHT proves the ENDPOINT alpha*, and SBC's exact Galilean scaling gives C[(1+B)M+H]. Under a power-Kato bound B h^theta with ANY theta>0, KIB proves every alpha<alpha*, with scaled bound C[(1+B^[alpha(1+sigma)/(sigma theta)])M+H]. All dimensions and orders are covered. These retain QHT/KQH's classical stopped-test and essential-data scope; no derivative norm enters the bound. The additional reference/action condition is NOT inferred from the unrestricted target.

The proof builds on the exact full-row likelihood and occupation AC of QHT/KQH, local QHD smoothing, VBA/KVB's payoff-variance bootstrap across velocity exponent sigma/2, and KIB's bounded-contrast mark interpolation. Once beta=delta sigma>sigma/2, the actual generator error is bounded by A b^(1-delta); its reference potential improves delta to delta+theta(1-delta). Only finitely many fixed buffers are used for each subendpoint. EHT's direct weak-sigma tails for all additive kernel derivatives pay the local exterior error at order h, yielding the endpoint for the linear-budget classes without a divergent critical moment.

The endpoint distinctions are now PROVED, not just left open. ASX's explicit fixed additive row family f_r=r^sigma chi(v/r) cos(x_1/r^(1+sigma)) has bounded actual forcing and excludes EVERY alpha>alpha*. PKE gives a d>=2 power-Kato endpoint counterfamily with a smooth quadrupole background. RKE extends this to EVERY d>=1 using a smooth radial logarithmic oscillation. For any fixed strict ellipticity contrast and any theta<1, RKE keeps one fixed Kato budget and bounded actual f,h but has endpoint quotient growing like log(e/r). Its even finite-annulus correction uses the FULL original profile response and retains all departure terms. Independent complete audits found no gap. These counterfamilies do NOT refute the exact target, which asks only for some positive exponent.

### Unrestricted-row positive-observation, stopping and chart results

MSD/PSD/HBC give the previously recorded robust posterior floor at scale Psi_sigma(ell): ell for sigma<1, ell log(1/ell) at sigma=1, and ell^(2/(1+sigma)) for sigma>1. WPD now proves the weighted covariance floor in EVERY dimension with w(v)=(1+|v|^2)^(-1), without initial moments. Its actual far-arrival redistribution and ratio barrier retain the full row at every mark. The positive moment tensor has trace equal to the ordinary observed density and finite absolute divergence, including both true time faces; Serre gives integral rho_w,ell^(1+1/d)<=C/Psi_sigma(ell). This still loses a copy-scale power and is not a zero-copy density theorem.

RDP preserves the weighted posterior floor after ANY genuine stop on most weighted spacetime outputs. Restart at t-h(r) from the actually alive history, continue the ORIGINAL future, and delete only deaths in that window. Their integrated mass is at most h(r)Pdeath. Layer cake gives selected loss >=c Psi*alive mass-C ell Pdeath; the covariance-bad weighted output mass is at most C(ell/Psi)Pdeath. SMP extends this to the SAME genuinely stopped BCM mixture by positive decomposition, with exceptional mass C[(ell/Psi)Pdeath+eta T], separately for either immutable color. It does not apply WPD directly to a future age selection. Both results have independent audits.

RFC randomizes the fidelity threshold independently at the initial history. The true positive-time death measure is atomless, so one common finite continuous clock works for the ordinary and all stopped BCM laws, at each FIXED original profile. At a source-caused death the newborn cancels: the negative face uses W_eta(tau-) at the TRUE POSTphase. These death measures converge in total variation, and surviving age-death converges weakly to surviving POSTarrival. Original monotone/opposite-color clocks and actual Poisson-count moments pay both colored normal currents. The actual own-chart limit is canonical. Original-U work transfer remains distributional, without an automatic total-variation bound.

RVC adds independently randomized genuine velocity stops. Fixed-gap bounded-velocity algebra makes both colored CDF potentials Lipschitz in the SAME uncolored chart and transfers the WHOLE mixed work div(c_i T_j)-c_i div T_j, with its actual cumulative color-source term. KCT separately transfers the FULL copied-information current to the original current, uniformly in every positive lower copy face, with error O(Pdeath)+o_eta at fixed profile/stop. Its spatial source includes the missing birth C_kill and the PREweighted true POSTdeath; the time-integrated post-death age ledger removes the inverse-age loss. All four physical/copy faces remain.

CIG WITH its REQUIRED CIS companion identifies exactly why these transfers do not close the theorem: physical information work pairs the source-corrected CDF determinant with 2b_y/p, and EWR adds the nonnegative stable copy heat. An ACTUAL bounded-alive-velocity short-duration example has whole CDF work variation tending to zero while physical information work stays positive. CIS uses only conservative ENDPOINT ENERGY, then the bounded alive law, and retains a fixed output cutoff face; no infinite conservative velocity moment is assumed. PIG separately shows that even at FIXED positive age, excellent weighted covariance and fixed clearance leave the inverse-density multiplier: local corrected work is order ell squared and its information pairing order ell. Both vanish, so this does not exclude a sharper scale-integrated estimate.

DMP gives a concrete CONDITIONAL payment: on a compact, absolute physical information work is at most C ell^(-1) times the square root of the actual source-corrected work variation. Bounded latent positions pay the far-output score tail. A scale bound Delta_ell<=epsilon squared ell^(2q), q>1/(1+sigma), would pay the fine-copy integral. The required copy-range companion retains ell(H0)<=1 or a correspondingly larger output cutoff. Existing normality and covariance bounds do not supply that quantitative rate, and the positive copy heat remains separate.

MCT/MCP, BDC and MSC retain their earlier exact scopes and source cancellations. Both broad-arrival and recent-age death have the SAME limiting source face. Ordinary pressure and the signed original generator defect remain. No favorable source sign is obtained by deleting one of them.

### Actual-law concentration and quadratic-action comparison

BGS/corrected HPG exclude spatial Holder velocity-graph pieces above 1/(1+sigma), and critical little-Holder pieces. HPT extends this to scalar velocity hyperplanes in every dimension, with variable normal/offset on the stated regular pieces. Its quantitative bound pays transverse velocity errors through the predictable straightening matrix. It does not regularize arbitrary Borel conditional hyperplanes.

DOC gives arbitrary-Borel noisy-decoder concentration without velocity moments. NPE/WPC give selected inverse covariance, density-weighted pointwise floors and bounded terminal-weight extensions. PWC's compensated-integrability consequence loses a negative power of observation scale. These positive-noise statements do not exclude exact-position Borel graph time occupation. Inherited JFG permits an actual terminal graph, and its particular shrinking-stage construction has absolutely continuous occupation; it is not a general occupation counterexample.

QAC proves that the finite quadratic-action component of an actual predictable even full-row law is absolutely continuous, after physical pushforward, with respect to an additive reference path law. Expected action bounds path relative entropy and gives a logarithmic phase/occupation uniform-integrability modulus. Deterministic stopped action yields all fixed-order likelihood moments. If the action uses extra history, its finite-action event is first retained on that augmented space. No Markov uniqueness is assumed.

QGS/QAR prove full-phase overlap at one COMMON physical terminal time under a deterministic pathwise quadratic discrepancy budget B. References may depend arbitrarily on time and marks and on the incoming history, but their entire future profile must already be known at that history. The bound is at least one half the squared common additive-component mass times exp(-B/lambda). A finite Gaussian-mark component supplies a uniform additive compact minorant. Expected action alone is not substituted for this deterministic budget; the target supplies neither automatically.

### Full current transfer and the surviving heat

STT/NST/DNT retain the necessary-and-sufficient weak first-tail criterion for universal fixed-copy source-age transfer, including noneven source marks while the unchanged full physical row remains even. Both posterior refits and all four faces are paid.

ACT proves full linear-age current transfer for fixed broad sources by an integrated copy-horizon estimate and a sharp-family lower-face risk bound, in its stated order of limits. HRA gives uniform transfer when the genuine source rate grows sufficiently rapidly: nu eta cubed tends to infinity. Its tiny-mark realization is lawful but no longer a broad birth connector. OAL proves componentwise relative observed-age density estimates for compact periodic observations at all orders and for a real scalar heavy observation when sigma>1; both refits become original-risk-weighted errors. Its changed observation family cannot inherit EWR derivatives without checking them.

BCM uses the SAME original law with weight W_mix=1-eta+eta Z_eta, where Z_eta is normalized genuine broad-source age. It dominates (1-eta) times the ordinary population, differs in joint phase/color/history variation by at most 2eta, and has an exactly finite phase source A-D_eta. A is the true POSTarrival measure of mass T; D_eta=dt q_eta is the true age-death measure of the same mass. Weighted local flux and actual original-profile source fidelity are uniform in eta. At fixed copy amplitude, its complete own-current differs from the original current by O(eta^(sigma/(1+sigma))) uniformly over every positive lower-copy cutoff. For each fixed original law, D_eta converges weakly to A by POST right continuity. They need not approach in total variation. Neither source sign is disposable.

LCA computes the full large-amplitude limit of EWR's exact stable copy. Its signed physical-time part is O(A^(-1/(1+sigma))), uniformly in the lower-copy cutoff. In the fine-copy-then-large-amplitude limit, the remaining positive heat is the physical-time integral of Var(E[I|X_t]). For an exactly spatially readable label this is m(1-m)(1-exp(-aT))/a. A normalized sharp family has the same positive limit in the stated sharp-first order. BHR extends this to every finite continuous convex binary entropy that is C2 near m: the limiting quantity is its endpoint-chord gap. A fixed entropy combination or fixed boundary-vanishing weight cancels the heat only by cancelling the same lower quantity. This is an explicit obstruction to treating relative current transfer as a vanishing absolute upper bound.

### What the original profile can and cannot control

PIR/PFR construct actual additive and finite-annular Borel state-feedback rows preserving a fixed nonconstant classical Fourier profile, its pointwise jump energy and first two actual martingale moments. The feedback calibration forces arbitrarily large expected action against every single initial additive forecast. It is one-color and is not a target counterexample.

PPL is a conditional invariance theorem for ANY SUPPLIED original continuous sharp profile and actual martingale realization. At each receiver a Borel three-shell nullspace annihilates the perturbation on U and U squared. A finite-annulus Girsanov change preserves the exact profile martingale, every initial label and the pointwise jump-energy integrand. Direct actual-law moments and the unchanged near-range bounds reprove O(alpha) fidelity and bracket uniformly in annulus cutoff. No large-likelihood transfer is used. Discrepancy from a PREASSIGNED reference can grow like 2^(N sigma). The ellipticity interval may be enlarged once; a sharp family is not asserted to exist, and a different reference chosen afterwards is not excluded.

PGC gives an exact signed generator-defect criterion against an additive backward continuation u of a common terminal payoff f. Original near-segregation forces

    m_ref <= E_0 f + E_1(1-f) + d_1(f)-d_0(f),
    d_i(f)=E_i integral (L_actual-L_reference)u.

Finite focal-mode cancellation makes the defect vanish even in PFR's high-action feedback examples. General control of this signed defect by the original profile bracket is UNPROVED. Its optional jump-only composition identity requires classical U; the explicit composition companion adds the continuous bracket for continuous MRP. The main signed Dynkin criterion is unaffected by that scope correction.

### True source traces and existing chart limitations

CPR replaces an earlier history-only diagnostic by a deterministic bounded classical stable backward profile. At a fresh physical horizon T=h its time fidelity is order h squared while a genuine capped receiving POST trace is order h, realizing the inverse-age loss. Its h-dependent derivatives, fresh point start and lack of normalized balanced two-anchor amplitude are retained; it does not refute a positive-age sharp-family interface.

RTC's actual reset position/POSTvelocity minorant erases time. RCT shows a same-row order-h versus order-h-squared overlap loss when restoring the clock. RAF proves conditional arrival-clock Frostman bounds using pathwise coarea and ORIGINAL-law prefix concentration; Frostman regularity gives neither a time density nor common clock mass.

PCW/IRL/BVC retain their actual owned-chart source/critical-clock statements. PAP/FCW pay full-tail pressure and original-profile work on short first-event-selected slabs, with no macroscopic summation or identification with the linear-age copied current. QTG separates classical-profile fidelity from the squared transport residual needed by a direct covariance-gradient argument. CSI/AEO obstruct unrestricted full-phase uniform integrability. Every auxiliary restriction remains visible.

### Computational evidence retained

The matched contrast16/64/256, 32x33, sigma1, 100-iteration time-average searches and their exact data/checks were published in milestone five. Their explained-variance objectives are 0.344763745178, 0.601454436074 and 0.784074881924; corresponding snapshot-average risks are 0.650642280466, 0.390738371084 and 0.202216194005. They remain finite periodic local optimizations with no continuum or fixed-contrast counterexample conclusion. No additional numerical run is active.

## Exact remaining obligations

1. Prove a favorable absolute bound for EWR's ORIGINAL-law current while retaining its now-explicit positive copy heat, or replace that reduction with a different paid signed term. Relative transfer alone cannot close it.
2. Alternatively bound PGC's signed defect for normalized sharp two-anchor data, with actual source POSTvalues, common physical time, original futures and all local exit faces. Original receiving energy is not the curvature of its additive backward test.
3. The genuine fidelity/velocity-death and immutable-color chart interfaces are now paid by RFC/RVC, and the full copied-current interface by KCT. The remaining bridge is CIG's density-sensitive posterior multiplier/source product and the quantitative work rate in DMP; both true birth/death signs and positive copy heat remain. Transfer and covariance alone do not give that rate.
4. In the whole-graph route, pay the exact derivative/source trace or receiving-log/reverse-clock inequality preventing immediate birth activation. Bounded potential displacement and weak birth/death cancellation are insufficient.
5. Exclude arbitrary Borel velocity graphs in TIME OCCUPATION, or provide the exact Bayes-posterior/current bridge. Positive-noise concentration and scale-dependent density bounds do not establish this.
6. Any final proof/refutation must satisfy every exact target quantifier and classical/domain/source convention. No action, graph, density, moment, reference or contrast premise may be inserted.

NEXT_ACTION: Seek an original-law estimate for DMP's source-corrected determinant work at the joint physical/copy scales, retaining the positive heat and actual sources, or bound PGC's signed defect. Audit the finite-variation extension of recent-death posterior forcing and the stronger radial endpoint-modulus calibration now being derived. The fixed deadline remains 15:40:46 UTC; no additional reference hypothesis resolves the unrestricted target.


## Sources, audits and publication

All current-window work is in research/2026-11-03-window/. Its SOURCE_INDEX.md records exact blob versions, model scope and independent audits. Important new root audits are root_audit_centered_age_fan_and_forecasts.md and root_audit_linear_age_fidelity_and_stable_entropy.md. ACE, AEO, GSF, CST, FAN, SAC, LCG, HCE, FRT, RLF and BRC have the separate receipts listed there. CHECKED records mathematical review, not formal verification.

PUBLICATION_STATE: milestones one through five are COMMITTED AND PUSHED to main: 044732169070516b405a30c63df3125ca116ee0f (08:30:10 UTC), 28f3938ed1bb0e9b2a5a9c0f4a980e0a58538e98 (09:20:34 UTC), 78ee9cec93161f6aec4a33a12a42bb0f5d43ef2c (10:31:50 UTC), 3635e19f57c8dda5a968715de10282e1ae8b3bab (11:56:40 UTC), and 4befe2e8745aac723fb02ab0252b67d8bbf69b45 (12:41:43 UTC). Fifth complete tree: 778746910cb4773dc4a1aa43f7204a7ad670c1dc. Its 32 frozen blobs and all 4642 unrelated previous non-tree entries were independently verified, with 4706 recursive entries and no truncation. Publication receipts preserve exact verification evidence. Milestone six is COMMITTED AND PUSHED as 95392b4f415c879d8cd2ccd90bbc7c600d4577f0, verified 13:41:20 UTC (elapsed 6h00m34s). Complete tree 49c3e85287401729abaeea165b6f6db9c56133ef has 4739 entries, not truncated; all 37 frozen blobs and all 4670 unrelated prior non-tree entries were verified. Milestone seven is COMMITTED AND PUSHED as 505bdf5f1dcb64adbf8b9a51cd45a251c915a599, verified 14:20:17 UTC (elapsed 6h39m31s). Complete tree 882199e2b797c5e300a2289d3c1a7ead3e27e9fa has 4765 entries, not truncated; all 30 frozen blobs and all 4703 unrelated prior non-tree entries were verified. The eighth-milestone audited bootstrap, endpoint/counterfamily, weighted-barrier and randomized-stop work is now prepared locally; additional refinements remain in progress. This is an ACTIVE checkpoint, not an end-of-window report. Latest verified publication clock: 14:20:17 UTC; elapsed 6h39m31s. This post-publication checkpoint/receipt is pending milestone eight. Active computation duration is not separately measured. Fixed deadline remains 15:40:46 UTC.
