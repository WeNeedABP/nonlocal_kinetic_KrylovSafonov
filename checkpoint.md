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

## Current supported state — ninth active milestone

Observed preparation clock: 2026-11-02T01:18:56Z. Elapsed wall time: 6 hours 32 minutes 27 seconds. Fixed deadline remains 2026-11-02T02:46:29Z; 1 hour 27 minutes 33 seconds remain. This is a persistence milestone, NOT an execution boundary. Research continues; active-work duration is not separately measured.

PUBLISHED: main at eighth milestone e5b48264da5b8c13c454d0aa70c7dcc5b781f493, complete tree 7db0d6b2e6cecbb22158dc919f8f13b2860f4b84. All 44 changed entries and all 352 frozen files matched; all unrelated old blobs were preserved. Receipt: research/2026-11-01-window/milestone8_push_receipt.json. Ninth milestone is being prepared; verify the ref update before calling it pushed.

NEW AUDITED RESULTS SINCE THE EIGHTH MILESTONE:
- AAP proves EVERY crossing exponent p>1 for one fixed near-constant even-row class, at every stable order. The relative contrast window can be chosen independent of sigma; only q_0 and estimate constants depend on sigma. The proof uses an exact Dawson ODE comparison, a beta-mixture identity, uniform O(q) absolute curvature, and centered D-then-Y smoothing. Its constants are C/q; logarithmic endpoint weakenings follow. The broad predictable scalar-amplitude interval of ACB is not silently included in this stronger all-p result. Source: carrier_packing_angular_all_p_near_constant.md; lower_activity_angular_all_power_audit.md and the universal-window audit addendum.
- BLT retains and cancels the initial constant M_*/q before sending q to0. Buffered spatial PTC pays the initial negative logarithm and the averaged large-mark cutoff error. It proves the genuine BUFFERED p=1 tube bound, finite expected transverse crossing counts, and E TV(F_t(X_t))<infinity for actual ranks, at ALL stable orders, including local small-mark floors. Neither a first velocity moment nor a uniform bound from the joint origin is assumed. Levels are restricted to a fixed compact set; no p=1 time-Frostman modulus is claimed. Exact source b91e44d... independently audited by lower_activity_buffered_linear_trace_audit.md.
- LPC's stopped logarithmic barrier gives a C/log(1/epsilon) near-origin hitting bound on buffered strips. Thus the pair phase origin is polar. The ordinary annular compensator excludes jumps at a fixed spatial meeting level; hence no tangent meetings or meeting accumulations occur, and BLT counts ALL meetings. Source: lower_activity_logarithmic_pair_polarity.md and carrier_packing_audit_log_pair_polarity.md.
- RLV gives exact rank-current identities and a paid whole-graph quantile-metric commutator. BLT strengthens its earlier all-p>1 variation conclusion to BV. The expected unweighted rank current is now a finite signed measure equal to zero on every bounded Borel test. The velocity-weighted smooth-test current remains the MAP pressure. Substituting an ordinary dt dP-a.e. Borel graph identity on the singular rank-motion measure is still an UNPROVED trace statement; the free Cantor diagnostics prevent treating it as automatic.
- FSC7 additionally pays the Gaussian current from above at O(1/h) with FIXED master clock, using the exact common vertical heat loss and bounded velocity scores; the natural-cutoff SGC estimate is an optional stronger vanishing payment. The remaining sufficient condition is a signed C/h bound for the exact full-phase Student covariance-shear current. Root checked the signs and the distinction from the separate incoming Palm-prior term.
- Resampling the auxiliary observation clock makes the Doob Gaussian cancellation exact and removes that prior-response error. Its exact two-clock chronology still has coefficient one and retains genuine vertical dissipation and bare Palm cost. The legitimate fresh-clock contraction applies only to the bounded future reward; the potentially divergent past spatial ratio is clock-independent. Moving the contraction start into the cohort birth interval reintroduces the endpoint-side-information obstruction. Independent source checks and audits are saved.
- The exact Student positive-generator cone is tr(B)<=(D+1)lambda_min(B). At a thin kinetic covariance, positive scale domination of shear requires both spatial and velocity log-rates of order R/S; purely spatial Student expansion has no Markov sign. A cap-correct static source calibration shows that choosing R_h~h^(1/sigma) can create receiving birth cost log(1/h)/h. These are scoped obstructions, not actual-law counterexamples to the target.
- Direct classical progress includes a cubic contact-energy inequality and a logarithmic velocity-relocation estimate: normalized receiving deficits cost log(polynomial B), while a contact-center penalty costs B. The full initial/spatial meeting face remains unpaid. A midpoint-preserving triple coupling has an independently checked contrast threshold; above it the stable-order receiver defect is nonintegrable at the proposed Holder power. Alternative rational/Student/Gamma-Gaussian observation channels and positive Stein numerators are exact, but their indefinite transport cross block remains.

NEXT EXECUTABLE ACTION: complete or refute the direct logarithmic contact's initial/meeting-face closure; alternatively bound the actual Student shear current on a paid fine observation family, or establish a valid graph-identity trace on the now-finite rank-motion measure. Do not replace any of these by a frozen-prior, unsupported density, or Borel-multiplication shortcut. The exact unrestricted target remains UNRESOLVED.

## Eighth active milestone record

Observed preparation clock: 2026-11-02T00:37:21Z. Elapsed wall time since the fixed observed start: 5 hours 50 minutes 52 seconds. Fixed deadline remains 2026-11-02T02:46:29Z. This is NOT an execution boundary; substantive investigation continues. Active-work duration is not separately measured.

PUBLISHED: main at seventh milestone 27eaf7df62af1273a49ef156ad5ed46ddadd7748, complete tree fb2e9f14fb42e0381471f10117f3905171deb665. All 51 changed entries and all 315 frozen files matched; all unrelated old blobs were preserved. Receipt: research/2026-11-01-window/milestone7_push_receipt.json. Eighth milestone is being prepared; do not describe it as pushed until the actual ref update.

NEW AUDITED RESULTS SINCE THE SEVENTH MILESTONE:
- BPT gives an actual conditional crossing potential and buffered pair-tube estimate at a structural p_0<min(2,1+sigma), for EVERY sigma in (0,2), arbitrary history-dependent even stable rows, and the small-mark lower-floor variant. A homogeneous Bellman barrier and legal whole-D convolution pay the proof; two independent reconstructions and the full carrier audit are saved. BPT7 also retains a joint negative-power occupation estimate with strict slack. This improves earlier trace thresholds but does not dominate mixed graph/complement trace by source occupation.
- GPC sharpens the exponent through an explicit scalar Pucci-power coefficient, using Gaussian test smoothing for sigma>=1 and positive (1+sigma)-stable smoothing for sigma<1. The coefficient divided by q is strictly increasing. For sigma<1 an explicit finite contrast interval admits every bounded-velocity trace p>1; its allowed contrast tends to infinity as sigma decreases to0. Sources: carrier_packing_gaussian_pucci_pair_trace.md; lower_activity_pucci_power_threshold.md; their independent audits.
- ACB, with TWO exact-source independent audits, uses a translated angular Gaussian profile. Favorable transport at both velocity tails pays the critical scalar exponent and, by openness, some p_0<sigma for sigma>1 on a near-scalar even-row class. The whole-D convolution is C2 in velocity even at the origin. This does not assert arbitrary-contrast p<sigma or a source-overlap theorem. Source: root_angular_critical_crossing_barrier.md.
- PSG/PSR give product-Student observation payments without inverse-Gram bounds, including a fixed-clock variant with spatial scale ell^(3/2). PSC pays the exact changing-scale chronology and retains coefficient one. UCF proves uniform fine-face cancellation even for arbitrary varying bounded old coefficients when each coefficient is held fixed on its covariance shell. CCC's signed Cesaro cancellation is valid; the actual physical-current placement and degree-beta normalization remain unpaid.
- FSC is a valid alternative FULL-PHASE Student criterion: weak lower semicontinuity suffices for the desired upper-bound contradiction, so equality with the independent rational diagonal is unnecessary. SGC pays the Gaussian part of its current from above using a noncommuting matrix square completion, bounded velocity scores and natural-scale clock moments. A signed upper bound for the remaining exact Student shear current would close this criterion. The fine shear averaging cost is still 1/ell; choosing a shear interval of length h instead leaves an unproved coarse spatial observation. Both FSC and SGC have independent audits.
- GCO/GSP give actual conditional Galilean TIME-COLLAPSED spatial Krylov bounds, all static-potential moments and exponential moments; explicitly time-dependent tests retain a time-variation cost. They do not give joint space-time density or arbitrary Borel moving-test control. RPM gives exact rational physical moment identities but retains the signed conditional-covariance work. Rational/Student/Gamma observation kernel and Stein-potential refinements are saved with their exact audit status; no indefinite transport cross term is silently absorbed.
- QHI proves weak continuity of conditional quantile velocity and strong continuity at graph times, and identifies the trivial L2 normal cone at a strictly increasing quantile. The actual pressure is only an H^-1-valued measure; promotion to an L2 normal remains unproved. Quantile Holder regularity and the improved pair trace do not by themselves supply that promotion.

NEXT EXECUTABLE ACTION: try to place the exact Student/rational spatial commutator in a signed covariance/physical-time identity with a paid fine face and cost C/h, or derive an actual source-domination consequence of the improved crossing exponents. Continue direct classical Pucci/oscillation alternatives without imposing adjoint density. The unrestricted target remains unresolved.

## Seventh active milestone record

Observed preparation clock: 2026-11-01T23:57:43.228153+00:00. Fixed deadline remains 2026-11-02T02:46:29Z. This is NOT an execution boundary. Active-work duration is not separately measured.

README.md is the established overview. Frozen source hashes and audit navigation are in SOURCE_INDEX.md and SUMMARY.md; historical records remain below.

PUBLISHED: main at sixth milestone d603dfd5c7cb84ee5663d2e79a6430b042de0182, complete tree 1451fc9561547176c166e9798fbe1fccca73c972. All 60 changed entries and all 274 frozen files matched; all unrelated old blobs were preserved. Receipt: research/2026-11-01-window/milestone6_push_receipt.json. Seventh milestone is being prepared; do not describe it as pushed until the actual ref update.

NEW AUDITED RESULTS SINCE THE SIXTH MILESTONE:
- FWC proves the actual finite-band moving-future-label weak chronology, including outgoing label deletion, without a Markov or atom-time continuity assumption. PBC passes finite bands to the full clock at positive spatial blur by conditional-expectation convergence, current uniform integrability, and a temporary velocity Gaussian in the correct order. Good fixed lags are obtained almost everywhere after fixing each cutoff. FCL proves the fixed-h entropy diagonal for future-only labels, including actual bounded Doob remainders; it does not infer a zero-blur current limit. Independent audits are saved for all these interfaces.
- FCC is now a precise conditional closing criterion: any suitable sequence of signed integrated physical-current upper bounds C/h implies bounded unlabelled recent-base entropy. The initial right BV trace is paid and the nonnegative final trace retained. No current convergence is needed. FCC2 itself remains UNPROVED. Source: root_future_clock_critical_current_criterion.md and independent audit.
- FEA/FFL prove that fixed-h caps and the common fine limit remove a separate finite-amplitude comparison from an ALREADY VALID rectangle, even for bounded nonconvex coefficient perspectives. CCF's full positive covariance-cone divergence avoids signed polarization but creates an exact radial/lateral/bulk identity; its singular-covariance lateral face cannot be discarded sharply. OHO constructs bounded old coefficients with arbitrarily large spatial common-heat potential variation, surviving the fixed rational velocity observation. Thus mass-only absolute variation is false; actual signed chronological structure remains necessary.
- HFC derives the exact hidden-clock balance. Full heat dissipation replaces averaged linear heat loss, but the flux correction changes by the same amount; no extra dissipation is created. A static oscillatory diagnostic prevents a pointwise two-direction current absorption. These are scoped identities/obstructions, not target counterexamples.
- RCA proves additive mass-only covariance comparison for rational Student observations, including normalized capped near-log powers. Only the scalar scale flow has a proved Markov sign. Full-phase shear and Gaussian-temperature-label caveats are explicit: a vanishing spatial coordinate correlated with fixed-size velocity noise can retain extra information, so that family is not automatically the physical rational diagonal.
- RACP gives a bounded convex ABSOLUTE-power potential for the exact rational transport numerator, for every finite prior and 1<=gamma<2; it keeps the Cauchy and rational observations distinct. NSP supplies a genuine nonlocal small-channel coefficient-potential identity. Their physical current, moving cutoff and complementary-mark debts remain unpaid. A fixed terminal-shear rational observation can preserve singular phase occupation on a positive time interval, even in an example with smooth spatial density; it is not a substitute for the current vertical observation.
- QHG proves global-tail spatial lower balls P(X_T in B(x,r))>=c r^(d+sigma), hence dimension-one spatial quantiles are locally Holder of exponent1/(1+sigma). The global lower tail is essential. MAP8 extends the convex potential/Monge-Ampere identities to H^p martingales with p>1, allowing combination with QHG on original full-tail laws when sigma>1. Quantile Holder regularity does not control the critical-set force or contact work; no arbitrary-carrier exclusion follows.
- The structured Fourier route now has an all-order time-integrated spatial Fourier gain under the per-mark absolute Fourier budget, and a pointwise gain in its autonomous case. These remain proper-class statements, not assumptions of the target. The current primary literature check found no applicable unrestricted nonlocal theorem among the explicitly checked local papers.

These entries supersede earlier pending status of the fine-edge and positive-blur chronology. The current window remains ACTIVE.

NEW AUDITED RESULTS SINCE THE FIFTH MILESTONE:
- PRV proves the exact fresh B/REST seed reclassification identity on the ORIGINAL ADAPTED law, including nonpredictable terminal functionals. No state-Markov premise is needed. MPE uses ONE L2(source-time)-valued Doob martingale to pay the fixed-moving-lag incoming Palm Bregman term by C T min(ell/h^2,1/h). It also pays the current-velocity Doob state covariance. Sources: lower_activity_palm_reclassification_verification.md; carrier_packing_moving_terminal_palm_energy.md and their independent audits.
- RFS proves bounded positive-remainder stability of Gaussian relative Fisher matrices, flux, and heat loss, with no entropy/cap cost. It pays the actual future-birth Gaussian response by C/h with the stated lag-scaled q cutoff. Infinite Fisher differences are defined by the absolutely integrable difference of their densities, not infinity minus infinity. Sources: lower_activity_bounded_remainder_fisher_stability.md and root/stable audits.
- TSO, independently audited, now pays ALL chronological REST, finite-A and scheduled-B state contributions plus the exact terminal incoming source/death terms. Together with RCI/PRV/RFS it gives P_phys^D=dF_D/ds+F_D/h+E, integral|E|<=C/h for the stated positive-observation, fixed-lag family and cutoff. Entropy endpoints remain explicit. The coefficient is exactly ONE. A strict current estimate and the exact future-only-clock fine-edge passage remain required; no target resolution is claimed. Sources: stable_diagnostic_terminal_state_operator_energy.md and its audit.
- GSV adds a global auxiliary receiver without changing the original divergent cohort. It bounds negative source logarithms by an arbitrarily slow gauge and improves actual Doob/physical entropy comparison. Auxiliary A-seed histories are integrated out in the final observation. DSS proves fixed-h actual incoming-source diagonal stability; receiving corrections are still kept in their exact balance.
- GLA proves a Gaussian covariance-amplitude comparison for LOGARITHMIC relative entropy, for arbitrary priors without moments. CLA strengthens it to D(Sigma1)+c_p k <= kappa^p[D(Sigma2)+c_p k] for every p>1 when Sigma1<=Sigma2<=kappa Sigma1, with the corresponding psi-entropy mass correction. Both have independent audits. This repairs a logarithmic amplitude edge; the saved relative-power counterexample remains valid. A capped p(h)->1 transfer is scoped and does not by itself close a heat rectangle.
- HSG proves all-order C-infinity spatial density away from initial time for superlacunary tied HPS Fourier writes, including bounded-jump truncation. Full spatial support then excludes a deterministic initial color readable from (t,X) in that proper class. CMS gives an all-order positive spatial Fourier power under calibrated marks and subcritical phase geometry in arbitrary dimension, without lacunarity; its exponent need not give density. The target imposes neither class restriction. Grouped HPS phase recurrence yields no low-frequency velocity decoder; its phase carriers have full-dimensional vertical fibers.
- MAP identifies the one-dimensional quadratic pair trace with the Alexandrov Monge-Ampere measure of the convex kinetic potential. A free-flow example shows this trace need not be singular relative to graph occupation; mass-coordinate derivatives remain unpaid. FCE proves a strict c/(1+c) entropy contraction for fresh-clock posteriors of invariant terminal functionals, with a matching coefficient. Conditioning on endpoints or using a clock-built observation is outside its scope, so it does not insert a strict coefficient into RDG.

These entries supersede older statements below that the actual Palm/state response was wholly unpaid or required a Markov limit. The older results remain a supporting record with their exact source scopes.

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
The unrestricted target is still open. The actual retained-clock terminal-Doob identity now has paid state, source, bare Palm and bounded Gaussian-response terms. Its signed PHYSICAL spatial current still returns entropy with coefficient exactly one. Obtain a uniform C_R/h signed integrated current bound, or a valid strict coefficient in the SAME entropy gate. The future-only-clock entropy fine edge, initial trace, and positive-blur weak chronology are now paid. FCC identifies a sufficient sequence-level signed current bound; its premise remains unpaid and no zero-blur current convergence is asserted. Logarithmic Gaussian amplitude comparison is now available, but the full kinetic heat rectangle and its old/numerator coefficient faces are not paid. Finite-cutoff Markovization and fresh-clock posterior contraction do not replace these obligations.

ACTIVE_ROUTES_AND_NEXT_ACTION:
1. Obtain a signed actual-evolution bound on the remaining transport/heat combination for physical cohorts, retaining receiving sources and the exact rational or explicitly justified alternative observation. Success is a C_R/h physical-current bound or a genuine coefficient below one in the same entropy gate.
2. Prove SOURCE-TIME AVERAGED spatial overlap/entropy control for TGI's lower-active conditional remainder after two selected Gaussian marks. Conditional power concentration is proved; JFG/CIS refute a pointwise-terminal cap and make positive-time source structure indispensable. Alternatively extend chronological graph exclusion to the actual arbitrary partial carrier, not a static or separately factorized substitute.
3. In the Fourier representation, retain compatibility of one coefficient field through all interaction orders to improve the factorial positive majorant or exploit genuine cancellations. Every fixed order is paid, but generic analytic positivity is not a summation argument. Even a full closure of that structured class would need a connection to the unrestricted target.

REJECTED_OR_PARKED:
No phase-density shortcut (HPS/TIP), no upper-only or finite-activity target counterexample, no fresh independent-Gaussian identification for arbitrary adapted endpoint rows, no coordinate-change removal of the spatial score, no extra favorable Bregman term after cancellation, no source-only repair of coefficient one, no countable closure from fixed-family scalarization, no pointwise-terminal raw-information transfer from noisy observations (now refuted by an actual common-field full-lower-bound example), and no Neumann L2 summation from characteristic sup-norm contraction alone. Temporal topological cluster conditions depend on the chosen graph representative; dense null-time changes can make them vacuous unless the representative hypothesis is retained.

ARTIFACTS_AND_ACTUAL_WORKER_STATE:
All new proofs, scoped countertests, code, numerical noncertificates and audits are under research/2026-11-01-window/. Root owns summaries and publication; stable-diagnostic, lower-activity, direct-route and carrier-packing workers continue concrete research. No complete unrestricted proof or admissible counterexample exists at this milestone. The window remains ACTIVE; continue substantive work until resolution or a real execution boundary.
