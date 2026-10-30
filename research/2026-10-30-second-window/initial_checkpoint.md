# Research checkpoint — 30 October 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; authorized research window CLOSED at its fixed deadline. No complete unrestricted proof or admissible counterexample.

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

## Mathematical routes and workers during the completed window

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

## Fourth checked mathematical milestone — active window

- **SOA / QSP / QST / UTM / SST:** arbitrary actual one-dimensional stable kinetic laws admit quantitative time-erased spatial minorization. Every existing stationary kinetic OU law has spatial density at every stable order, with a weak Lp upper bound, positive local lower bound and quantitative L1 translation modulus. No Markov property, joint path stationarity or initial moment was silently added. SST needs only stationarity of the untagged spatial marginal to exclude a readable bit. Each theorem has an independent scope audit. These results do not produce the missing stationarity of the time-dependent target law. Inherited stationary PDE Holder theorems already exist and are not relabeled as new.
- **GRS / GJL:** mark the literal receiver q h(v)r(v') and weight its count by W=2^(-N). Summable optional deficits pay the receiving field with O(alpha) error. The positive population beta=rho-rho^W has zero initial data and a positive fresh source under the SAME deterministic prelimit row. Pathwise birth weights sum to 1-W<=1, so all future nonnegative budgets have no count loss. GJL combines STE's 1+O(alpha) joint modulus with an explicit partial-coupling lifting argument to obtain an all-couplings JOINT spacetime logarithmic budget on the limiting weighted receiver prior. LPD gives exact-time/full-copy Dini risk by data processing. Read the precise versions and audits before using later GRS addenda.
- **CMD / SPR:** on an appropriately paid stopped classical approximation, the repaired field's material and collision derivatives each have small total variation against the actual occupation. Their product formula still retains I L_q phi; this is not free-flight invariance. For every bounded positive row, the SIGNED passive current obeys T_k<=C R(h)/h. This pays finite unnormalized positive current from a fixed-prior Dini budget, but after normalization it gives only C/h. The fresh-source uncertainty edge remains.
- **Quantile and stationarization checks:** the quantile rank would exclude the bit if its actual paths had absolutely continuous local variation with integrable expected variation; this premise is not established. A stationary environment extension yields conditional cocycle evolution, not conditional stationarity. A concrete periodic scalar OU example and a periodic affine normalization rigidity calculation verify the lost interface. Neither averaging nor a change of clock automatically preserves the required decoder.
- **Method countertests and provenance:** raw canonical-selector features can contain arbitrarily large paired Hadamard matrices despite sharp contact data and small field curvature; no ancient PDE realization is claimed. Bounded all-coupling log costs need not have uniformly vanishing microscopic Dini tails. LPD explicitly credits the inherited LDB/LDN matching and Dini mechanism; BDC/BSD already paid fixed-law binary information currents. The new joint-time/source interface does not replace their unresolved communication obligation.

Exact frozen proof and audit versions are listed in the current SOURCE_INDEX.md. Independent audits are mathematical reconstructions, not formal verification. No complete unrestricted proof or admissible counterexample has been obtained.

## Fifth checked mathematical milestone — active window

- **CEG / LCG / OGE:** actual stable kinetic laws charge no scalar terminal velocity graph with increasing concave spatial modulus omega and divergent integral dr/omega(r)^(1+sigma). This reaches the critical exponent 1/(1+sigma), every finite constant, and iterated logarithmic endpoints, with arbitrary Borel time dependence. Original-law rare jumps, adapted conditional probabilities and the precise scale boundary term are paid. Independent audits are preserved. The PSH singular graph is only Borel, so this does not yet eliminate it.
- **PBO:** a global actual law has original terminal phase-box probability at least c*r^Q, Q=3[sigma(d+sigma+1)+d+1]. Three impulses in a final interval of length eta*r^sigma yield the polynomial likelihood. High velocities O(r^(-sigma)) remain essential; no local-cylinder or arbitrary-set minorization follows.
- **EBS / STG / OBS:** the born Gaussian-source population is equivalent to the original path law after every positive prefix. Its effective source rate has a 1/t entrance singularity. Retaining an old cohort gives a genuine bounded new self-source coefficient 0<a_n<=n, common to both colors within one retained population, with vanishing mass error and time-erased Besov control. Nonzero initial data and possible different conditional rows at different n remain explicit. This pays an exact reduction, not Borel uniqueness or communication.
- **SFO:** time-averaged opposite-color overlap m, discarded mass b<m and all-partial-coupling log cost K force total spatial flux A>=(m-b)*exp[-K/(m-b)]. The proof synchronizes gluing at the same physical time. An actual small-flux reduction and any needed localization remain unproved.
- **TVA quantitative interface:** classical approximation has polynomial C3 dependence on smoothed coefficient norms, but sharp-family choices produce log jet cost O(alpha^(-1)*log(1/alpha)). The available angular-remainder entropy certificate therefore does not close the target.
- **Geometric obstruction:** NHC has all bounded velocity-test normal currents but no positive Holder graph piece. NDO's elementary Diophantine grid refinement excludes every OGE-compatible concave modulus piece for all sigma<1. It is free transport without stable noise or positive receiving source, so it only rules out a normal-current-only shortcut. GBC similarly separates time-erased Besov estimates and finite cross clocks from crossing-time absolute continuity. Exact sources, hashes and independent reconstruction scopes are indexed in the current result map.

## Sixth checked mathematical milestone — active window

- **CHP/RFT/STB:** actual predictable stable laws in every dimension/order obey critical power hyperplane tube bounds, exponential decay in the continuous Osgood trial budget, and exponential decay in arbitrary sparse trial sums. Fixed finite receiving resets and partial carriers are paid. Applying these to PSH's Borel conditional normal fields still requires an unproved regular selection/cover premise.
- **NGB/NBD:** arbitrary Borel hyperplanes after Gaussian position observation have the exact kinetic scale epsilon^(1/(1+sigma)). Complete stopped-current/PWI estimates give blurred Lq norms with loss epsilon^(-2d(q-1)/(1+sigma)). For sigma>1 this yields spatial Hausdorff dimension at least d(sigma-1)/(sigma+1) at almost every time and joint dimension at least one more. No unsmoothed density or overlap follows.
- **CVR:** OBS's exact birth kernel has a convergent Volterra expansion and equivalent finite-reset spine. This is not arbitrary Borel PDE uniqueness. The pre-mark/source trace cannot be replaced by the post-mark right-germ conditional law.
- **CGS/CGB:** a critical free Cantor grid refutes all-order normal-current-only sparse-Holder/Osgood cover arguments. It lacks the stable lower noise/source, and it provably fails NGB's exact noisy-observation scaling. Earlier NHC has sparse good scales, so it did not refute the stronger sparse gate.
- **SAC:** a one-active-shell actual endpoint cascade has arbitrarily small global row-square budget yet a pure terminal spatial carrier. Its strict preterminal occupation remains absolutely continuous; it supplies neither the readable physical-time label nor a classical target counterexample.

Exact sources and independent scoped audits are indexed in research/2026-10-30-window/SOURCE_INDEX.md. Root reconstructed the new graph/noise/source interfaces and the primary projection-theorem source. No complete unrestricted proof or admissible counterexample has been obtained.

## Seventh checked mathematical milestone — active window

- **RCD:** the exact source-to-observed-moment estimate retains inverse birth-age domination and age/observation-scale error. Its covariance lower bound and NGB's stronger bound in the upper-order range both vanish. An actual Gaussian-born additive stable example rules out age-uniform conditional newborn spread. The root audit reconstructs the complete calculation; no source trace is closed.
- **DKB/HDE:** an explicit smooth joint kinetic barrier works for every dimension/order and every predictable even stable row. It yields a uniform high-density-degree exclusion for stationary controlled adjoint measures with joint phase/mark homogeneity and absolute full-generator pairing. Those premises are not known for arbitrary target-failure tangents. Generic box-power occupation estimates were already inherited from VS/SVB; no numerical improvement is claimed.
- **NAE/NBB/RAE:** the positive-flux angular exclusion above order one, its controlled compactness/separation argument, and a renormalized signed finite-measure angular exclusion at lower orders are independently checked. The local primary source is credited only for its degree-gap/separation architecture; all nonlocal tail/origin passages are proved separately.
- **Inheritance correction:** ACH64810fd2 with audit90429042 already proves the exact autonomous d=1 theorem for all orders, including zero velocity. The retained-velocity position clock is not a new method or missing proper-class result. The unrestricted problem requires genuinely time-and-position-dependent communication.

Precise frozen sources and audit scopes are in the current SOURCE_INDEX.md. No complete unrestricted proof or admissible counterexample has been obtained.

## Eighth checked mathematical milestone — active window

- **GQA/SQA/FAT:** exact scalar-reference change of measure plus temporal Gram decay controls full predictable finite-action Fourier response. Stopped actual action gives mean/tail variants. The structured focal theorem keeps its distinct all-Lp envelope. Full unweighted action remains an additional premise.
- **SJO/CWA/PER:** a finite-action small shell has a vanishing joint time-position occupation response; horizon-weighted action pays phase occupation entropy despite terminal action divergence. Incoming phase entropy/UI can replace a scalar past. The arbitrary non-scalar background and infinite small-mark action are not removed. RWL already proves Holder for one-active-annulus rows; these are quantitative interface results.
- **RSE:** a positive-source singular hyperplane component forces normalized recent-BASE entropy relative to the SAME original occupation to diverge, with fixed-small-set concentration. There is no quantitative divergence rate. Eliminating this component is an intermediate source-trace obligation, not alone a full communication theorem.
- **NPE/RUD:** arbitrary actual stable rows have a finite noisy-position KL comparison C h^(1+sigma) epsilon^(-sigma), including retained tags and actual birth kernels. It does not remove the Gaussian noise or compare to original tau. An exact measure diagnostic shows even the correct denominator plus summable blurred entropies cannot by themselves give raw UI.
- **ASD/SRA:** large-horizon absolute scalarization has a scale-invariant softness/source cost and separately loses classifier normalization. Finite source and mean-reference quadratic action require exact low-f 2/3 integrability; at nonzero classical Hessian this fails for sigma>=4/3. These are method obstructions, not original-law counterexamples. AHE's arbitrary bounded angular reference remains available; its radial remainder is unpaid.
- **AFS:** finite signed-source angular exclusion is checked under its stated source-moment condition. No such angular reduction is asserted for the actual CVR system.

All displayed mathematical conclusions have separate scoped audits or are explicitly identified as reconstructed corollaries. Exact sources are indexed in the current SOURCE_INDEX.md. No complete unrestricted proof or admissible counterexample has been obtained.

## Final checked handoff and actual research boundary

TARGET_STATUS: UNRESOLVED. No complete unrestricted proof or admissible counterexample.

BOUNDARY_REASON: the newly authorized fixed eight-hour research window expired. FIXED_DEADLINE remained 2026-10-30T14:04:40Z throughout. ACTUAL_STOP_OBSERVED: 2026-10-30T14:08:39Z. MEASURED_ELAPSED_FROM_START: 8 hours 3 minutes 59 seconds. Mathematical research stopped at this boundary; final repository preservation followed. No background continuation is running or promised.

- **RTE:** the exact recent-base perspective-entropy identity is now proved, retaining the transport commutator, signed age-endpoint source, both time traces and spatial boundary flux. The sufficient positive LINEAR common spatial evolution bridge is conditional. Current cohorts can retain different hidden histories/conditional rows; no common phase entropy semigroup is inferred from the original row alone.
- **RAI/AWD:** the available recent-age/noisy-position certificate has optimal size (R^(1+sigma)/epsilon^sigma)^(1/(3+sigma)), requiring same-prior power information not supplied by Dini control. All deterministic normalized age weights, including unbounded ones, retain this worst-case rate restriction. This is a method certificate, not an actual-risk lower bound.
- **BSR:** balanced radial canonical-selector patterns retain a Hilbert/remainder cost even after AHE's arbitrary bounded angular and deterministic references are allowed. No occupied bad patches or homogeneous ancient PDE realization is claimed.
- **LFX/RCV:** local absolute spatial flux is paid for the concrete finite-source system at all orders without global velocity moments. A separate common-Gaussian covariance/Fisher identity exposes the exact conditional-variance divided-by-age debit in a global monokinetic finite-second-moment subsystem; that extra moment/localization and the remaining source terms are not paid by LFX.
- **RAD/AID:** exact age differentiation converts the bounded self-source term into favorable truncated-entropy damping and pays the weighted age-boundary trace. The raw entropy/transport commutator is not thereby controlled. AID preserves exact positive age integration in the measure-level blur counterdiagnostic; it contains no actual kinetic phase dynamics.
- **Final synthesis:** research/2026-10-30-window/root_final_continuation_obligations.md gives the exact next calculation and two alternative success criteria. Its scope was separately checked after adding the deterministic-action, scalar-history and d=1 restart qualifications. All late proof/audit hashes are in SOURCE_INDEX.md; unaudited higher-dimensional restart variants remain expressly parked.

## Conditional results, parked approaches, next action

NEXT_ACTION: estimate the transport-flux commutator in RAD4.1 on the actual Gaussian-born source system, retaining its exact age damping, paid weighted age trace, physical-time traces and spatial boundary flux, uniformly through removal of common smoothing/background and recent age. RTE gives the original identity; RAD reorganizes the bounded self-source into an age derivative and damping. Use full homogeneous ancient dynamics, not a formal cancellation on a Borel singular carrier. A same-cohort positive linear spatial evolution remains an alternative unproved bridge. See root_final_continuation_obligations.md for exact sources and scope.

ALTERNATIVE_ACTION: derive spatial communication from the exact positive-potential fractional-mass equation, retaining its critical transport current; or obtain robustness at h_delta much larger than delta^(1+sigma) for SGM. In the geometric route, positive-age normal-current boundary variation is still unpaid. A stationary law or a decoder independent of an averaged environment must not be assumed from ancient time dependence. OCA's local raw-Cauchy final-time interface is closed at its stated scope.

Parked: automatic Dini-to-power interpolation; generic phase-density/trace-AC claims; unproved whole-graph assumptions; universal smooth homogeneous difference-only coupling at high contrast; and cutoff-to-zero scalar weak convergence without uniform information. The previously declined 24 binary archive pieces remain parked. Reopen only with a specific new mechanism.

## Persistence and actual boundary

First active-window milestone COMMITTED AND UPSTREAM-VERIFIED at 5935cad86d224b88697a0549c91c2bcadf4cc2c1 (06:44:41 UTC), tree a4bfca02d4d9832f396057f00e2f7b814f0f1364, 3080 entries. Second milestone verified at 6e812bb2af35c3173b30f3c3119fbd6ae3713289 (07:32:35 UTC), tree 59e5cd724705ed4673671212b2f2e46934fa0d7c, 3097 entries. Third milestone verified at 74ecbf46f245fd90eb21fb4aae42900c85cf80cb (08:39:47 UTC), tree 4dd868e408dc1414710a92373e8fb835f15c7fc6, 3119 entries, 29 changed files and 63 frozen files. Every complete-tree comparison found no unrelated upstream blob change or frozen snapshot mismatch.

The fourth milestone was verified at 5c99fee6ec1f13324b720dc696c7408bd9f2dbd1 (10:01:28 UTC), tree 90674a025dbc353bf3873b251e29f85ca1aa8d3e, 3157 entries. The fifth was verified at 207b5359649e565aece48a5c248fb7681f804e31 (11:24:45 UTC), tree 86c28d829046b4b3e1c1057e105b76082c481b00, 3186 entries, 37 changed files and 129 frozen snapshot files. The sixth was verified at c6d63eb21b0d14274228dde48b8a8d416ea9b2a3 (12:27:46 UTC), tree 79d75386e869cc7a9031e6a254ec00caf0ec4adf, 3215 entries, 37 changed files and 158 frozen snapshot files. The seventh was verified at c582cbe3d78a9c152b717e13351a68c831b3d79c (12:56:00 UTC), tree 902ab08cce0b30f92b098253d6a198d799123bd6, 3227 entries, 19 changed files and 170 frozen snapshot files. The eighth milestone was verified at ed624648da74865ff0df185f21a65c0d3a307d94 (13:44:43 UTC), tree 003a53d64ac72b5af2e0dcaae986b0e352654ca4, 3254 entries, 34 changed files and 197 matching frozen files. The final closing snapshot is prepared against that verified head. Its exact target block is again checked byte-for-byte against launch_message.txt. Research stopped at 2026-10-30T14:08:39Z, elapsed 8 hours 3 minutes 59 seconds, due to expiry of the fixed 14:04:40 deadline. Final publication uses complete-tree comparison and an expected-head non-force update. This snapshot records the state before its own commit is assigned; the final report records the subsequently verified commit and push receipt.

