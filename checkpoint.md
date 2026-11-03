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

## Current mathematical state — fifth new-window milestone (active)

The exact unrestricted target remains UNRESOLVED. No complete proof or admissible target counterexample is claimed. README.md is the concise overview; SUMMARY.md preserves every earlier summary prefix. All exact arguments and independent audits are in the current-window SOURCE_INDEX.md. Earlier milestone conclusions remain supported by those files.

### Actual graph and noisy-observation theorems

BGS gives a quantitative terminal tube bound around any Lipschitz velocity graph under the ACTUAL predictable even full-stable row, in every dimension and order. A backward Burgers graph straightening and A'=A Db reduce to conditional projection concentration. Corrected HPG excludes positive-mass Holder graph pieces for 1/(1+sigma)<gamma<=1 and critical little-Holder pieces; gamma>1 reduces to bounded Lipschitz pieces. SBG extends to a small-jump lower floor with its explicit independent-tail and Holder-range correction. These results require no initial density or Markov assumption. Arbitrary Borel graph time occupation remains open; inherited JFG already disproves a general fixed-terminal exclusion.

NPF proves the natural-scale averaged posterior matrix covariance floor at positive spatial copy scale ell. NPE strengthens it: if E is an output set of mass m and zeta is the posterior minimum covariance eigenvalue, then

    integral_E rho zeta >= c m^(1+p_*) ell^(2/(1+sigma)),
    p_*=2/beta+2/[sigma(1+sigma)].

Finite second moment gives inverse moments q<1/p_* and a density-weighted pointwise matrix floor. The measurable minimum-eigenvector is handled by a pointwise Mahalanobis inequality. WPC proves these statements for ANY bounded nonnegative terminal trajectory weight independent of the copy, using the original law. A rapidly decreasing velocity weight removes the full-row moment assumption. A weight bounded above by C pays its C power; it does not create a uniform source-age bound.

DOC gives a simpler robust anti-decoding statement. At T>=h=ell^(sigma/(1+sigma)), Q=X_T+ell N, a bounded independent noise density with polynomial tail gives, for ANY Borel unit direction e(Q) and scalar decoder g(Q),

    P(|e(Q).V_T-g(Q)|<=r)
        <=C (r/ell^(1/(1+sigma)))^kappa,
    kappa=beta_0 tau/(d+tau), tau=min(sigma, noise-tail exponent).

The estimator may also know the actual history at T-h. The proof integrates out independent noise and applies original-row conditional PTC at each fixed output; it has no relative-score or velocity-moment premise. It gives a bounded-loss floor, selected covariance/inverse moments even for COPY-DEPENDENT bounded weights, and explicit Lp prices for unbounded weights. Its integrated selected-mass exponent is 2/kappa; NPE/WPC retain a different exponent and pointwise conclusion. beta_0 and post-transform beta need not coincide. Every threshold vanishes with ell, so no exact-position graph exclusion follows. Communication and root independently audited DOC.

PWC combines WPC for w(v)=exp(-|v|^2) with the positive spacetime moment tensor and Serre's compensated-integrability theorem. The divergence has bounded ABSOLUTE variation, including initial/terminal faces, without a bounded relative source. For theta=q/[d(q+1)], q<1/p_*,

    integral rho_ell^(1+theta) <=C ell^(-2d theta/(1+sigma)).

The spatial-thickening null-set criterion is useful only above its stated dimension threshold; it is not uniform integrability as ell->0. The precise primary theorem and whole-space cutoff were checked by root and communication.

### Source-current and reset-time results

STT's weak first-tail criterion r Gamma{|W|>r}->0 is extended by NST to NONEVEN finite source marks, while the physical full row remains even. Compensating by the truncated mean pays the first-order translation; both posterior refits remain. DNT proves necessity for universal fixed-copy transfer in EVERY fixed dimension and for EACH fixed stable-dominated source law. Its two translated stable profiles have an all-direction quadratic information debit comparable to min(|z|^2,1), proved by positive definite Fisher matrix, positivity off zero and the limit at infinity. On a failure sequence the truncated mean is negligible relative to the tail debit. Smooth compact initial phase densities are allowed. This actual full-row calibration is not a target counterexample. The independent alternative-mechanism audit found no gap.

RSC computes the state-dependent source-mean correction to the genuine linear-age current, with all four faces and a priced copy diagonal. A completed constant-rate reset cancels physical velocity current on its bounded source region. For sigma>1, the stated tail limit removes that restriction; copy heat remains nonnegative, without a favorable upper current sign. Low-order tail removal is unpaid. Source marks may be noneven because the physical row is unchanged and even; the residual compensating drift is retained.

RTC uses the exact prefix-consistent no-source law and monotone pathwise coarea in a scalar velocity cone. It proves a true next-reset position/POSTvelocity minorant of order h AFTER ERASING reset time. It never differentiates the actual future with respect to a reset mark or time. Independent communication and root audits found no gap.

RCT is an actual SAME constant full-stable-row test: starts separated by c h have erased reset-phase overlap >=c lambda h, while the full (reset time, position, POSTvelocity) common part is at most C lambda h^2. Source compensation provides the extra h. The clock alone has the same law under both colors, but conditional clock information remains order one. This rules out scale-uniform lifting of the erased minorant; it does NOT exclude a smaller positive component at fixed structural h. Alternative and root audits found no gap.

### What the new estimates still do not pay

QTG turns inverse covariance into a fractional Lr spatial-gradient estimate IF the squared kinetic transport residual is paid. Original-profile fidelity controls a signed cross term instead. An exact stable backward classical solution with small-amplitude oscillatory terminal datum has bounded error/bracket but arbitrarily large squared transport residual for its true uniform-ball receiver average. The observed-copy convention and frequency/noise diagonal are explicit. Its Bayes posterior for the immutable constant label is zero: it is NOT a posterior-specific counterexample and lacks normalized sharp two-anchor amplitude. The exact Bayes-posterior interface remains live.

PCW/IRL, OMB, LCF/BVC retain their scalar bounded-jump whole-graph conclusions: small positive inactive work, reverse-clock location of its negative part, small linear-age total inactive work, paid physical variation, and bounded-BV entire-arc potential decay. The subcurrent common-extension convention is mandatory. They do not pay the derivative/source trace preventing rapid birth activation.

PAP/FCW pay short-slab full-tail pressure and profile work, without a macroscopic summation theorem. WRC/LAF distinguish age-weighted TIME fidelity from the inverse-age true POST trace. CSI/AEO refute unrestricted phase uniform integrability and bounded fine phase-age entropy even from fixed smooth initial data. RRO defeats sparse additive-reference refresh; CRB retains an actual/reference discrepancy premise. TFC/MRT/MFR routing calibrations lack the actual stable characteristics. None is promoted to a target counterexample.

Inherited near-local, small-contrast, small additive-reference perturbation, stationary one-active-position, XIH and ASC target theorems remain valid in their proper classes. Their hypotheses are not extended here.

### Computational evidence

Three matched 32x33, sigma=1, 100-iteration time-average searches with contrasts 16,64,256 give explained-variance objectives 0.344763745178, 0.601454436074, 0.784074881924 and snapshot-average conditional risks 0.650642280466, 0.390738371084, 0.202216194005. Accepted objectives are monotone, mass/identity errors are roundoff, and discrete-adjoint central differences agree within 6.45e-13. The extension report records exact data hashes and wall times. These finite local searches use periodic velocity and omit unresolved small marks and the real-velocity tail. They establish neither convergence, exact decoding, nor a continuum obstruction at fixed contrast.

## Exact remaining obligations

1. Favorably bound EWR's ORIGINAL-law covariance/refitting current. Transfer, relative defects, reset cancellation and covariance lower bounds alone do not provide that sign.
2. Alternatively prove structural overlap of actual SAME-field time-position laws, keeping common physical time, original futures, true source POSTvalues and every exit face. RTC's erased clock must be paid.
3. In the whole-graph route, prove the receiving-log/reverse-clock inequality with its leading coefficient or an actual derivative/source trace preventing rapid activation. Bounded-BV potential displacement is insufficient.
4. Remove or bypass WRC's inverse-age POST term using deterministic classical-profile structure, with normalized sharp-family premises and the fixed-age fine-copy limit.
5. Exclude arbitrary Borel velocity graphs in TIME OCCUPATION, or provide the exact Bayes-posterior/current bridge. Positive-noise covariance and scale-dependent integrability do not establish this.
6. The final result must cover every fixed dimension, order and contrast with the exact classical/domain/source conventions. No density, moment, reference, graph or conditioning premise may be inserted.

NEXT_ACTION: Derive and test the exact Bayes-posterior transport identity against DOC/NPE/WPC, rather than a generic smooth receiver. In parallel seek fixed-scale actual reset-time synchronization or a profile-sensitive true POST trace. Root is testing time-frequency restrictions on persistent spatial coding against the inherited focal terminal construction. Continue through 15:40:46 UTC unless a complete candidate is audited earlier or a real execution boundary intervenes.

## Sources, audits and publication

All current-window work is in research/2026-11-03-window/. Its SOURCE_INDEX.md records exact blob versions, model scope and independent audits. Important new root audits are root_audit_centered_age_fan_and_forecasts.md and root_audit_linear_age_fidelity_and_stable_entropy.md. ACE, AEO, GSF, CST, FAN, SAC, LCG, HCE, FRT, RLF and BRC have the separate receipts listed there. CHECKED records mathematical review, not formal verification.

PUBLICATION_STATE: milestones one through four were committed and pushed to main as 044732169070516b405a30c63df3125ca116ee0f (08:30:10 UTC), 28f3938ed1bb0e9b2a5a9c0f4a980e0a58538e98 (09:20:34 UTC), 78ee9cec93161f6aec4a33a12a42bb0f5d43ef2c (10:31:50 UTC), and 3635e19f57c8dda5a968715de10282e1ae8b3bab (11:56:40 UTC). Their publication receipts record frozen blob checks and preservation of every unrelated prior non-tree entry. Current remote main was re-read at 12:37:12 UTC and still equals milestone four; base tree 2429df90b8c4463d0566b27cb267c0c6bc40f754. Milestone five is being prepared, not yet claimed pushed in this snapshot. This is an ACTIVE checkpoint, not an end-of-window report. Fixed deadline: 15:40:46 UTC. Preparation clock: 12:37:12 UTC; elapsed 4h56m26s. Active computation duration is not separately measured.
