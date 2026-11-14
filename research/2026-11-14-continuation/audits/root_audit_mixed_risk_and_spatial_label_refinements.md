# Root audit: mixed risk and spatial-label refinements

Date: 2026-11-14 UTC. Reviewer: /root.
Verdict: PASS at the precise auxiliary scopes below. These are written
mathematical reconstructions, not formal verification or a solution of
the authoritative target.

## Frozen versions

- RQB, `row_weighted_bit_risk_identity_and_mixed_amplitude_gap.md`,
  `cca0809e068ad19cc8c37c98636bd783d3a1f98a`.
- DSF v2, `density_cross_uses_the_same_risk_weighted_kernel_score.md`,
  `00d40e38cb1534fef2fff3cb541ab753c6ab2b76`.
- SGL, `fixed_spread_prior_has_large_spatial_label_amplitude_budgets.md`,
  `c414a368e1c51bd1165e8812ff0e9fffbb79ea84`.
- CGQ, `commensurate_graph_spread_improves_to_one_quarter.md`,
  `1f2875cbaf4cd879c420408c72ca0fb10ae799b9`.

The source files are in the adjacent `notes` directory. Their independent
audits are respectively `f4e0e09769a6a04b62c7432b094aa57ed39856e7`,
`7cb4421be4ec10423cf8bca680b85f087f96797f`,
`e8d528d733b500b9da32dcbcde3f748bc42d667f`, and
`247fe1c3f6bad94b80e1bed21c42ed2bd28882fa`.

## RQB: current, sign and common-input requirement

Write `J=int[(1-2u)w+u^2 v]` and `m=w-uv`. Differentiating all four
moments under the SAME symmetric translation semigroup gives

    J'=-2 int m u_a-2 int m Lu+int v Gamma u,
    u_a=Lu+Gamma(p,u)/p.

With the complete reverse physical current
`C=2 int m Lu-int v Gamma u`, this is exactly

    J'=-2C-int v Gamma u-2 int (m/p)Gamma(p,u).

Thus the physical negative form is retained with the displayed sign.
The comparison `lambda R<=J<=Lambda R` uses the original unweighted
posterior and needs no independence of the coefficient and bit.

For nested observations on ONE latent probability space, the difference
`A=T0* T0-T1* T1` is positive because `T1=S T0` with S a contraction;
also `A<=Id`. Cauchy--Schwarz for its square root proves the mixed gap.
The two integrated estimates then use respectively `int 1 dz` and
`int z^-2 dz`. A finite horizon average carries its actual total measure.

This reviewer supplied that common-input Hilbert-space argument during
the derivation; this part of the review is not independent provenance.
The current identity was reconstructed separately. Each coefficient
q_w needs its own L_w derivative. Summing infinitely many bounded
potentials without a compensated mark weight would be invalid. No
such summation or actual IRA identification is claimed in RQB.

## DSF: retaining the correlated bit loss

The exact conditional covariance is
`m/p=u(1-u)(q1-q0)`. Factoring the density difference through its square
root and applying Cauchy--Schwarz leaves
`int rho^2 Gamma sqrt(p)` in the first factor. The other factor is at
most `4 int p Gamma u<=4D/lambda`, by translation symmetry. This
checks the displayed Young coefficient and the complete-mark cutoff
passage when the nonnegative forms are finite.

For each mark, the reverse triangle inequality in L2 of the latent
measure gives `Gamma sqrt(p)<=int Gamma sqrt(K_z) dmu(z)`. For EACH
bit value, `rho^2<=|I-u|^2`. Multiplying these inequalities therefore
preserves the same loss-score correlation; it does not replace it by a
product of posterior averages. This is the essential safe step.

The scalar contraction also checks algebraically:

    c^2/(b s)=rho(q1-q0)^2/[q0 q1+rho(q1-q0)^2]
             <=[(q1-q0)/(q1+q0)]^2.

Its constants are not automatically the constants of a two-endpoint
jump estimate. In particular the actual likelihood, physical shift,
terminal factor, and derivative channel must match before using RHP.
DSF explicitly keeps this unresolved requirement.

## SGL: one prior, varying smooth spatial labels

The binary grid label is selected once per N, before all ages and
amplitudes. The chosen bands lie between approximately N/2 and N in
the same fixed commensurate graph. Replacing it by a parent-midpoint
label is only a band comparison, with the full numerator L1 error
paid. Distinct grid cells have expected disagreement 1/2; the local
two-color potential uses their squared label difference and the SAME
uncolored denominator. The full GLB comparison controls the signed
outside terms before summation. Geometric parent and wrap errors have
a bounded total. Hence a single realization has order-N loss.

The balanced-label exceptional event has probability O(m^-N), while
the whole prefix is O(N), so its removal preserves a positive expected
lower bound for large N. Smoothing ONCE after fixing N costs O(N e_N)
and makes the prescribed near-bit error arbitrarily small. The prior,
likelihood-spread constants and bounded velocity support do not change.

For the transport lower bound, projection optimality allows the trial
predictor H(Y). On the event that the Cauchy displacement is at most h,
its squared error is bounded by the local BV oscillation over radius
Ch. Its integral is at most Ch TV; the full complementary tail has
probability O(h). This proves `Delta_H(h)<=Ch(TV+1)`. All selected
bands are below `h_A` comparable to m^(-N/2), so their order-N lower
bound forces `TV>=c N m^(N/2)` after adjusting constants. Finally

    |a+V0 b|+|a+V1 b|>=(V1-V0)|b|

holds for EVERY choice of the temporal derivative a. The vanishing
velocity jump square therefore does not imply small kinetic work.

The fixed measurable-label corollary uses one joint noise probability
space and a single L2 target space over all logarithmic ages. Conditional
expectation and the Markov relation give the squared mixed posterior
difference as the amplitude gap. Uniform boundedness supplies a fixed
L-infinity label with divergent prefixes. Nonnegativity makes the
divergence monotone. SPL still makes those prefixes sublinear. No fixed
smooth label with an infinite budget is asserted.

This reviewer contributed to the underlying CGL construction and to
discussion of the transport test. The independent SGL audit listed
above supplies a separate exact-file review.

## CGQ: exponent one quarter

If `|b|>=epsilon^(1/4)`, the proved conditional estimate
`C sqrt(epsilon)/|b|` is at most `C epsilon^(1/4)`.
If `|b|<epsilon^(1/4)`, bounded Y and the FULL uniform U marginal
put U in an interval of length `C(epsilon+|b|)`. No independence of U
and Y is needed. The all-age affine normalization, parent likelihood
ratios and convolution argument from the exact CGL source then apply
without change. The stronger exponent has no implication of actual
kinetic realizability.

## Target boundary

These refinements sharpen the geometric obstruction and the exact
mixed-risk interface. They supply neither the full marked amplitude
telescope nor the original signed terminal reaction RKR10/PCC6.
SGL specifically exposes large full transport work, so its smooth
spatial-label family is not a native small-work counterexample.
The authoritative classical Holder problem remains unresolved.
