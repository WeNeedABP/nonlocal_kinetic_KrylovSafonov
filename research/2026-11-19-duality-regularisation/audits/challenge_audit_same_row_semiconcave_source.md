# Independent audit: same-row semiconcave source passage

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read in full: `../notes/duality_same_row_semiconcave_source_passage.md`, blob `1a8d2f565af07108adc231acdea6e15f523a0f61`.

The full one-sided selector source `../notes/root_one_sided_semiconcave_selector.md`, blob `dc05113153b9880f6b186273d927c896046d660e`, was also read. The global guarded source `8640beed086a04e7a13c4191372426f749e8aa2b` and underlying focusing source `c4d19502b439f8e5c936203ae15d5316093458c6` were reconstructed in the earlier independent audits identified by the candidate.

**Verdict: NO_GAP_FOUND in D1--D11 under the declared fixed-stage/preterminal hypotheses.** This pays the same-law source interface for the one-sided selected row. It does not pay an outer native-exponent terminal limit or the final quantitative colour-retention gate.

## 1. Fixed row and occupation absolute continuity

The upper reference minus the selected row is dominated, on each fixed preterminal interval, by one deterministic integrable even envelope comparable to `min(|w|^2,1)`. The logarithmic likelihood jump sum is absolutely summable because the ratios stay uniformly positive and `|log(q/u)|<=C(u-q)`. Its exponential is bounded above by the deterministic integrated envelope. Finite-annulus likelihoods therefore converge as true positive martingales; their characteristics agree with the unique finite-interlacing law. This is a construction for this selected row, not an assumption about arbitrary measurable original rows.

The pathwise upper likelihood bound gives domination of every positive-age marginal by the additive kinetic stable reference from the same entrance. That reference has a full phase density for every positive elapsed time, including in the forecast coordinates used here. Thus the actual occupation is absolutely continuous in phase-time. No initial density or uniform density bound down to age zero has been inserted.

## 2. Constant-row convolution and the exceptional set

The fixed full-phase convolution commutes with the time-dependent but spatially translation-invariant upper operator: its jump direction may depend on time, but both operators are translations at each fixed time. It also commutes with the distributional time derivative. Subtracting the finite perturbation at the original, unchanged q gives exactly D5.

The perturbation applied to F is globally uniformly continuous on the fixed preterminal interval. On finite mark annuli this follows from the global phase/time Lipschitz bound, the positive denominator and continuity of the selector parameters; the common integrable mark envelope pays both omitted tails. The bound

`|B_q(P_delta F-F)|<=2 A_* ||P_delta F-F||_infinity`

and the usual convolution modulus then prove D6. No derivative of q, reselection of q, or nonlinear convolution inequality is used.

Spatial convolution makes the bounded weak time derivative continuous in phase for almost every time. The locally integrable nonnegative reserve and the other convolved terms are likewise continuous in phase for almost every time. A countable dense phase set, or Fubini followed by continuity, therefore gives one null set of times outside which the inequality holds at every phase point. This is the needed distinction from an arbitrary spatial exceptional set.

## 3. Time-AC Dynkin is justified

For fixed delta, all phase derivatives of F_delta are bounded and continuous in time. Its time derivative is bounded and has a uniform spatial modulus on compact sets, because it is the convolution of a bounded weak derivative with a fixed smooth compact kernel. A finite phase grid therefore upgrades the scalar L1-in-time approximation of this derivative to L1-in-time uniform approximation on each compact phase set. The generator terms converge uniformly under temporal smoothing by the bounded second derivatives and the full stable core/tail bound. Localization, tightness of the actual path range and the global bounded derivative estimates remove the phase compact. These facts justify the time-AC Dynkin formula used in D7 without adding a persistent time-regularisation source.

All stopping observations are on the already fixed actual law and use the literal receiving value. In particular, the passage does not change an exit overshoot to a boundary value.

## 4. The nonnegative reserve and logarithmic conditional estimate

The spatial approximate identity converges to R at phase-time Lebesgue almost every point. Actual occupation absolute continuity makes that convergence valid at almost every actual path-time point. Uniform convergence of F_delta and nonnegative Fatou then give D8 directly from the original entrance. A point entrance causes no problem: the possible age-zero singularity has zero time measure and no bound on the occupation density near that age is required.

For the conditional logarithmic estimate, the smooth positive approximants have the same uniform preterminal floor. Their jump chain rule contains the exact nonnegative remainder `q[r-1-log r]`. Conditional Dynkin at any bounded stopping restart, followed by conditional Fatou (or testing against bounded nonnegative past-measurable variables), proves D10. The denominator converges uniformly and stays above m_*, so the ratio reserve passes correctly. This derivation does not assume an unsmoothed Ito formula for either F or log F.

## 5. Terminal scope and limiting order

At fixed original classical stage, the full inverse-Gramian focusing envelope converges locally uniformly to the literal capped guarded terminal union field. The actual preterminal laws are consistent and have the stipulated cadlag terminal extension. Each path has bounded range on the compact time interval, so bounded endpoint convergence and integrability of the deterministic reaction justify the terminal passage; nonnegative costs pass by Fatou or monotone convergence on the increasing time intervals. The same argument applies to honest stopped observations by first truncating the stopping time below T.

The source law throughout is the one selected from the unsmoothed F. The convolution is removed only in the proof and contributes a vanishing commutator. Later classical-index/contact-mark or native-exponent limits retain their own obligations; this audit does not exchange those limits or infer a terminal trace for a different limiting row.
