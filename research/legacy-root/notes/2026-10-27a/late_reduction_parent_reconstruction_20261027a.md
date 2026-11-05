# Parent reconstruction of the late actual-law reductions

Date: 2026-10-27. Reviewer: `/root`.
Status: NO_GAP_FOUND within the stated scopes below. This is a mathematical
reconstruction of specified interfaces, not formal verification. The author
histories and previous independent reports were available to this reviewer.
The unrestricted target is unresolved.

## Frozen sources read completely

- `sharp_profile_relaxed_martingale_realization_20261027a.md`: `24bf43568433987c8b6f000bae1ca60d227d8b25`.
- `sharp_profile_testing_channel_removal_20261027a.md`: `ccecb74f87b8266b7c765b329549250ba84bb4ab`.
- `limiting_spatial_label_partition_20261027a.md`: `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`.
- `standard_unrevealed_future_copy_balance_20261027a.md`: `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- `finite_scale_mixed_current_reduction_20261027a.md`: `4ac0802eb21c33818c6fdd9ceff8503a959f1e82`.
- `actual_gaussian_reset_posterior_balance_20261027a.md`: `e48e34b03faec30c4023f6fcdde7e6d3950a34ed`.
- `projected_weighted_compensated_integrability_20261027a.md`: `1d762b3b0f152ea96e8d4ef8a0125599f144223c`.
- `stable_copy_interval_score_source_check_20261027a.md`: `b9622a2d549f9a27696336b54724d206522d3da1`.

## 1. Actual sharp-profile realization

MRP preserves the actual sharp continuous field by first fixing alpha,
letting its approximation cylinder grow, and only then taking a law limit.
Its stopped overshoot is the original overshoot value. The uniform beta
moment and4alpha<beta pay square uniform integrability; no global Holder
bound is assigned to the classical approximants. The clipped tail source
tends to zero because alpha<sigma.

The normalized control space is the weak-star compact bounded subset of
L-infinity of the FINITE measure (1 wedge |w|²)|w|^(-d-sigma)dw. Separability
of its L1 predual gives metrizability. For a compact smooth test, the
centered second difference divided by (1 wedge |w|²) varies continuously
in L1 of that measure. This establishes joint continuity of the controlled
generator in the phase point and relaxed control. Its boundedness and the
Lebesgue time marginal justify the integrated path/control passage.
Tests of past control restrictions have no deterministic-time atom.

The small-jump second-moment bound C epsilon^(2-sigma) rules out creation
of a Brownian velocity covariance. It does not rule out a continuous
martingale part of the merely continuous profile evaluated on the path;
MRP correctly retains that possibility. Its Tanaka clipping compensators
are continuous because the path jump compensator has a time density and
the remaining local-time contributions are continuous. The source total
variation is paid by the near-[0,1] range. No false pure-jump composition
principle or unproved common Markov selection is used.

## 2. Finite-channel removal and spatial information in the limit

TCR's selected-jump likelihood exp(qT)1_{no selected jump} is a bounded
mean-one martingale density. It keeps the initial tagged law unchanged.
The selected channel can be globally positive and finite, as in LSP,
without requiring a first stable moment at infinity. Its even truncated
first moment is zero. Removal keeps residual lower ellipticity lambda/2.
The binary identity |b-I|=I+(1-2I)b and its nonnegative terminal deficit
pay the receiving error at FIRST order O(alpha). Replacing this by a
square-root bracket bound would lose useful information and is not done.

LSP uses ONE such globally positive channel, one receiver average on B1,
and one residual law for every velocity cutoff. At |V|<=R, the channel
lower density pays the receiver error by C(1+R)^(d+sigma)alpha. Actual
velocity beta moments pay the complement. Sharp spatial modulus separates
the epsilon-level sets by exp(-C-C epsilon/alpha). At Gaussian observation
scale r=exp(-s), choose epsilon=alpha s/(16(1+sigma)), then optimize R.
The resulting C s^(-beta/(d+sigma+beta)) risk bound has constants independent
of the sharp exponent on the explicitly stated range alpha s<=1+sigma.

The information-retention passage is valid. Tagged cadlag path convergence
makes the integrated velocity positions converge uniformly in the
Skorokhod realization, because the limiting position is continuous.
For a FIXED positive noise scale, the two smoothed tagged spatial densities
converge pointwise in time and space and their total masses converge.
Scheffe gives L1 convergence with physical time retained. The binary Bayes
risk ab/(a+b) is Lipschitz on the nonnegative quadrant, so its limit follows.
Taking the sharp exponent limit FIRST and the observation noise limit
SECOND yields I=chi(t,X_t), almost everywhere in actual time occupation.
No unsupported weak-to-information convergence is used.

Once this spatial visibility is established, conditional averaging of the
predictable jump multiplier gives the same Borel forward coefficient for
both tagged marginals. Before visibility that conclusion would be invalid.
The result still concerns weak one-time equations and a predictable law;
it does not assert Markov uniqueness. Excluding all such limiting
partitions is a sufficient target-closing statement, not a proved converse.

## 3. Directed-copy balance and the exact remaining current

For the standard reflected free kinetic copy,
N_h=A integral_0^h (D_(-r))_#nu dr. Its distributional kinetic derivative
has two oblique boundary contributions minus the vertical boundary.
This gives (partial_t-partial_h)E=T_(K-A nu)+2cross+2source exactly.
The original jump energy pays the cross term on finite rectangles and
the finite-variation source pays its own term. All four boundary edges
remain. Thus the earlier SCP reference-sign obstruction is superseded
for this copy; it must not remain the current checkpoint bottleneck.

FMC's finite-bin approximation is an approximation of a CURRENT FUNCTIONAL
on the original actual law. Its centered small-mark Hessian estimate,
large-mark boundedness estimate, and stable-weighted bin-mean cancellation
are correct at a fixed positive copied horizon. It neither approximates
the actual law nor permits applying a finite-factor theorem to that law.

GRB's Gaussian reset contribution is exactly q(Ehat-E-Dhat), where
Dhat is the receiving-weighted squared mismatch of the two posteriors.
The displayed sign follows by completing the square in the first
variation. A frozen receiving bound therefore cannot simply replace the
evolved residual current. The remaining macroscopic mixed reveal and
cohort evolution are substantive obligations.

## 4. Independent primary-source spot checks

The reviewer opened [Hou--Zhang2410.18614v2](https://arxiv.org/html/2410.18614v2)
and checked assumption1.4, Theorem1.1 and Remark1.3. The additive isotropic
specialization supplies the common two-sided profile and derivative upper
profile used in ISS. Their ratio gives the relative derivative bounds.
A slope interval is a shear/dilation of that additive copy, and positive
convolution preserves its pointwise inequalities. No theorem for arbitrary
state-dependent coefficients is being imported from that source.

The reviewer also opened [Serre1803.02641v3](https://arxiv.org/pdf/1803.02641),
including the determinant-measure definition and Theorem2.2's explicit
positive-matrix-measure extension on printed pages5--6. For M=A mu,
the determinant-root measure is (det A)^(1/(d+1))mu. Its integrability
therefore gives exactly PWI's rho^(1+1/d)(det A)^(1/d) bound and the
vanishing determinant on singular projected mass. Whole-space cutoffs
remove boundary trace at cost C||M||/R. Conditional covariance degeneracy
remains an unproved additional estimate, not a consequence of this theorem.

Finally [Imbert--Silvestre1608.07571v3](https://arxiv.org/pdf/1608.07571),
Corollary10.2 and Lemma10.9, were reopened for the geometric input cited
in the separate full HHC closure audit. The source is used for its
slanted-cylinder covering statement, not as a direct theorem for the
unrestricted increment-even kernel class.

These checks support the stated reductions and proper-class theorem.
They do not supply positive common occupation mass or exclude an
arbitrary measurable moving spatial label under the full target class.
