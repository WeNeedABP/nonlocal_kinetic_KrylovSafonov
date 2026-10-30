# Research checkpoint — 30 October 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; active new research window. No complete unrestricted proof or admissible counterexample.

## Repository and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; GIT_SYNC COMMIT_AND_PUSH. Recovered head 6c85a4b9dda71604dbfb8228450fc01abce8de14, complete 3058-entry remote tree. Local selected sources: /workspace/scratch/91f123688e8c/nonlocal_kinetic_KrylovSafonov. No initial local checkout/work; direct clone fails at configured proxy. Authenticated GitHub connector reads and complete-base-tree commits are available. Preserve all unmaterialized upstream entries; use expected-head non-force updates. No AGENTS.md in recovered complete tree.

EXECUTION: AUTO. NEW authorized 8-hour window, orientation included. OBSERVED START 2026-10-30T06:04:40Z; FIXED DEADLINE 2026-10-30T14:04:40Z. The explicit PROJECT_WINDOW_BUDGET governs over legacy four-hour text. Keep this deadline fixed across resumptions. Earlier windows remain closed. See [execution record](execution_window_20261030_8h.md).

## Exact authoritative target

Source: launch_message.txt at recovered main. Complete exact marked block:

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

## Contract and critical interfaces

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, with constants depending only on these, uniformly over every stated measurable increment-even kernel and bounded classical solution. Disproof requires ONE fixed parameter tuple at which every alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. Add no regularity, density, factorization, contrast, moment, or geometric premise. Preserve the inherited classical interface: local C1(t,x), C2(v), compact-continuous derivatives and bounded measurable exterior velocities. A broader conditional-PV convention is not newly certified.

Critical interfaces: actual original classical realizations; same-law estimates; fixed structural constants; anchors and sharp spatial classifier; finite-mark removal; coupled cutoff/alpha limits; exact forward-generator identification; spatial-label retention.

## Recovered state and navigation

The complete previous checkpoint is preserved at [initial_checkpoint.md](research/2026-10-30-window/initial_checkpoint.md). README.md is the established overview; reuse it. The inherited [result map](research/2026-10-29-window/README.md), [source index](research/2026-10-29-window/SOURCE_INDEX.md) and [exact continuation](research/2026-10-29-window/root_final_continuation_obligations.md) govern the current frontier.

Strong established proper classes and obstructions remain at their inherited paths. The unrestricted target is unresolved. TSC constructs an auxiliary actual law with full absolute velocity-curvature O(alpha), both anchors and a corrected field martingale. SPO isolates the unpaid tagged scalar smooth-test forward defect. FAS transfers the sharp classifier for EACH fixed scalarization cutoff but not uniformly as that cutoff vanishes. These claims must be read in their precise sources and audits before reliance.

## Active mathematical routes and workers

- Root: reconstruct scalarization/communication interfaces; seek a rigorous analytic or geometric mechanism excluding immutable spatial labels. Responsible for shared checkpoint, overview, index and upstream persistence.
- fixed_cutoff: actual tag exclusion or communication with scalar jumps above one fixed cutoff and arbitrary uniformly stable even small-mark control.
- scalar_defect: SAME-LAW tagged scalar forward defect on the exact TSC sharp family, retaining absolute curvature, anchors and fixed-scale classifier.
- sharp_current: fresh-cohort coefficient-revelation covariance using the common field and independent populations after the complete live cross is paid.

New sources go under research/2026-10-30-window/. The current result map and exact source/hash index there record frozen proofs and independent audits.

## First checked mathematical milestone — 30 October, active window

- **MPR / DLS:** curvature margin preserves the sharp O(alpha) source and classifier under small even row changes uniformly through all marks. The guaranteed interval width and curvature margin decrease at the same rate, so this operation alone does not improve original contrast. Downward fixed-cutoff scalarization also preserves O_delta(alpha) directly because its finite-rate likelihood is bounded pathwise; its cutoff constant still grows exponentially. Root independently reconstructed both at research/2026-10-30-window/root_row_change_audit.md.
- **LFC / RBF:** a lower-order plane-wave symbol defect is stable under the actual bounded-Fourier-variation characteristic contraction. RCG's reciprocal defect has order sigma/2 and shrinks as ell^(sigma/2). The exact RBF theorem proves local original classical Holder regularity on a compact positive velocity cone for the ENTIRE supplied reciprocal BCS pullback class, with arbitrary Borel mark profiles/clocks and full original final-time geometry. Principal-mark truncation plus BCR scalar-baseline phase AC pays original a.e. PDE exceptions. Fixed smooth tests transfer conditional local L2 in the INNER limit, then OLU excludes the outer tag. LFC and both analytic/original-classical RBF interfaces have separate independent audits. This is a proper class; arbitrary kernels have no supplied Fourier representation.
- **OCA:** a separate classical penalization/approximation proof removes CRH's original upper-time margin for its LOCAL raw Cauchy class. The corrected pointwise Dyson construction, actual residual continuity, both spatial edges, artificial b<1 and uniform nested absorption are independently audited. Its local-cone scope differs from RBF's supplied global class.
- **CCP / ETV:** independently audited actual-law obstructions. Common full stable coefficient, genuine product births and independent populations alone can have divergent normalized positive-age coefficient current; the continuous sharp field remains essential. Scalarization can converge strongly in a natural path metric while terminal spatial total variation stays bounded below. ETV is an endpoint result, not a spacetime-occupation counterexample. Neither is a classical target counterexample.

Proofs, exact scopes and audits: research/2026-10-30-window/README.md and SOURCE_INDEX.md. No unrestricted solution is claimed.

## Second checked mathematical milestone — active window

- **PGF:** all-dimensional projective pullbacks of both sparse-digit and finite-generator Fourier occupation classes now have the original local classical Holder estimate on a compact positive velocity cone, through t<1. The exact map F(v)=(1/v1,v_perp/v1), its quadratic jump defect, angular Hilbert baseline, actual finite-mark Girsanov realizations, receiving hyperplane/outer cutoffs, unit spacetime Jacobian, conditional L2 inner/outer passages and final-time reflection are reconstructed. Independent scalar and root audits find no gap in the supplied global proper class. No unrestricted representation is inferred.
- **CER:** the sharp field admits explicit continuous complementary rows q_i=m-a H(e_i D_w U/(alpha min(1,|w|^2))) under one actual law. The full-mark limit identifies these exact rows and preserves the O(alpha) source, curvature, energy and fixed-scale classifier. The complementary identity is at the SAME base; it cannot cancel two differently occupied populations. Root audit checks this interface.
- **RSG / LSG / CPR:** actual finite-terminal source tests show that a true original martingale, sharp upper modulus and small quadratic energy do not imply uniform O(alpha), or even alpha*o(log L), soft-source total variation. They lack the ancient extension and second spatial anchor. CPR's exact capped-receiver identity instead needs a small maximal SIGNED source primitive and terminal deficit; RSG does not obstruct that route. Neither missing bound is asserted for the full soft sharp family.
- **CGC / SGM:** every existing scalar-above-delta actual law can be compared to the additive law with the SAME initial bit. Strong path coupling first gives a blurred comparison. The sharper scalar Duhamel argument gives tagged spatial Gaussian TV <= C(delta^(1+sigma)/h)^((2-sigma)/(1+sigma)), with horizon-independent analytic constant, and joint-time occupation versions. A positive one-shell example makes the endpoint noise threshold sharp even for downward scalarization. Independent audits check both. The label needs robustness at h_delta/delta^(1+sigma) -> infinity; DLS's exponential-cutoff estimate does not supply it.
- **CPS:** inherited HPS plus finite downward Girsanov gives actual laws scalar above every fixed cutoff whose entire phase occupation remains on one common null carrier. Thus a finite-large-jump phase-density argument is unavailable. This is not an obstruction to spatial communication.
- **Primary-source bridge check:** the separately checked Gaussian matrix-posterior mechanism in Hao--Zhang arXiv:2609.15534v1 is a local second-order argument. Its direct nonlocal replacement still lacks diagonal mark control and has an unpaid order-two subtraction. No unrestricted nonlocal conclusion is imported from it.
- **AHB:** the full ancient sharp geometry gives D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma) for maximal overshoot, TSC curvature/source/deficit/energy, on one actual law over all horizons. It also gives discounted infinite-horizon curvature O(alpha/epsilon) for alpha<=sigma*epsilon/2. Independently audited. Subexponential horizons are available, but dilation pays the same alpha*log R normalization debit; no scalar-forward closure follows.

The exact new proofs and frozen audit hashes are in the current result map and source index. Work continues on signed/ancient source control, spatial communication and the mark-action smoothing route.

## Third checked mathematical milestone — active window

- **CSO / NCF / SSN:** the complete ancient two-anchor sharp family now admits ONE explicit continuous state row, independent of the initial tag. NCF's two narrow caps have a sum bounded below by kappa minus overshoot and initially equal to kappa+O(alpha). This pays BOTH increasing compensators on the same mixed law. Their normalized difference G fixes the exact anchors, has sharp modulus 1+O(alpha), full absolute velocity curvature, global BV source, energy and all-stopping-time deficits O(alpha) at fixed horizons. SSN uses a saturated continuous branch selector to improve the soft threshold from alpha squared to alpha. Independent scalar and root reconstructions find no gap. The full all-horizon AHB budget is retained. The scalar smooth-test forward defect is still not paid.
- **CWR:** a separate common row generated by D[U(1-U)] pays the well's global absolute curvature/source and the ORIGINAL field's jump energy, with optional bit control by a center-hit/large-jump alternative. Root reconstructs the exact old Gamma_k identity under the new law. This does not claim full BV source for U itself; NCF supplies that interface for its repaired field by a different argument.
- **PRF / BPF:** arbitrary rows have a positive finite matrix flux acting on a velocity Riesz potential for sigma>1. In d=1, BPF extends the positive-flux construction to every order with a probability Bessel kernel, exact spacetime projection, explicit finite-source norm and exact spatial-tag commutation. Independent audits check both. The original measure remains in time and transport. Its conjugated commutator has principal kinetic order; positivity of the potential is not phase or spatial regularity of the original measure.
- **SPA / CKD:** scale-selected finite-feature passive action is controlled on one fixed smoothing scale, with a sharper linear color-risk factor. Changing its mark labels still incurs an unpaid C/h boundary cost. Separately, finite Kantorovich duality shows that hard complementary selectors at exact cross-contacts reproduce the worst arbitrary even-row coupling game. The contact data extend to one globally sharp continuous field, but have no ancient PDE realization. Both results have scoped independent audits; neither closes or refutes the target.
- **Cutoff/source checks:** deterministic cutoff scheduling gives an exact Holder-inequality optimization of its available information/error bounds; that certificate alone cannot reconcile exponential likelihood costs with logarithmic label resolution. The Kim--Schleef--Schwab primary-source mechanism yields a restricted uniform-velocity-fibre lower bound, but full phase volume does not provide that fibre hypothesis. These precise limitations are saved rather than promoted to a global impossibility claim.

New source paths, frozen hashes and review scopes are in research/2026-10-30-window/SOURCE_INDEX.md. Root's combined reconstruction is root_common_field_and_bessel_flux_audit.md. The positive-potential transport-current cancellation and any newly arriving stationary or fresh-current refinements must be read in their exact sources before use.

## Conditional results, parked approaches, next action

NEXT_ACTION: use NCF/SSN's one common state row and paid sharp field to control the mixed coefficient current or the exact SPO scalar smooth-test defect. Finite contact geometry alone cannot improve the worst even-row game by CKD; retain ancient time dynamics and integrated field budgets. The success criterion remains an actual scalar/tag contradiction, not small action on one field.

ALTERNATIVE_ACTION: derive spatial communication from the exact positive-potential fractional-mass equation, retaining its critical transport current; or obtain robustness at h_delta much larger than delta^(1+sigma) for SGM. In the geometric route, positive-age normal-current boundary variation is still unpaid. A stationary law or a decoder independent of an averaged environment must not be assumed from ancient time dependence. OCA's local raw-Cauchy final-time interface is closed at its stated scope.

Parked: automatic Dini-to-power interpolation; generic phase-density/trace-AC claims; unproved whole-graph assumptions; universal smooth homogeneous difference-only coupling at high contrast; and cutoff-to-zero scalar weak convergence without uniform information. The previously declined 24 binary archive pieces remain parked. Reopen only with a specific new mechanism.

## Persistence and actual boundary

First active-window milestone COMMITTED AND UPSTREAM-VERIFIED at 5935cad86d224b88697a0549c91c2bcadf4cc2c1, actual tree a4bfca02d4d9832f396057f00e2f7b814f0f1364, with 3080 entries, at 2026-10-30T06:44:41Z. Second milestone COMMITTED AND UPSTREAM-VERIFIED at 6e812bb2af35c3173b30f3c3119fbd6ae3713289, actual tree 59e5cd724705ed4673671212b2f2e46934fa0d7c, with 3097 entries, at 2026-10-30T07:32:35Z. Both complete-tree comparisons found no unrelated upstream blob change and no frozen snapshot mismatch. Newer work is being prepared against the second head. Observed time 08:28:13Z, elapsed 2 hours 23 minutes 33 seconds. This checkpoint marks active work, not an execution boundary; the fixed deadline remains 14:04:40Z.

