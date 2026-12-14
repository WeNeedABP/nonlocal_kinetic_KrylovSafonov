# Independent audit of KHG37, HOC37, HNG37 and corrected HCR37

Date: 23 November 2026 UTC. Auditor: `/root`.
Exact sources read in full:

- KHG37, `notes/repair_knapsack_curvature_headroom_and_exact_raw_gain.md`,
  **81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8**.
- HOC37, `notes/repair_hinge_osgood_core_and_retained_outer_optimizer_gate.md`,
  **cf6aa27d153c094cf6489bedb5f551953ed97780**.
- HNG37, `notes/repair_negative_curvature_raw_credit_from_actual_headroom.md`,
  **1ecc631b6214221593662176d80e586584e7aebe**.
- Corrected HCR37, `notes/repair_hinge_curvature_sign_and_exact_remaining_price.md`,
  **fa4e41515613142b933247f2030582b4a0950e0e**.

## Verdict

**PASS within the finite-stage and exact actual-law scopes stated.** These
notes give new quantitative optimizer resources and a narrower complete-current
gate. The negative-curvature material price and whole removed copy remain
unpaid. The original target is not resolved.

## 1. Headroom and its allocation

The reference perturbation adds kappa_h only on the declared controlled
annulus and reduces the curvature allowance by 2kappa_h. Since the absolute
annular curvature is at most the FULL J, this leaves the pointwise slack
`eta+kappa_h J`. Both box margins are genuine after the declared upper-bound
enlargement. No source inequality for a different actual history is invoked.

Subtracting the reference raw value from the attained scalar dual gives
exactly the sum of the positive and negative branches of `Abar-lambda d`
and lambda times the constraint slack. This proves KHG's L1 gain and its
FULL-curvature multiplier gain. Strict slack gives coercivity of the scalar
dual, so an infinite dual multiplier is unnecessary. All raw quantities are
averaged before optimization.

The completed multiplier is rho=lambda+p, with rho>=p. The material term
p c remains signed. The factor multiplying the extra J in the raw gain is
lambda=rho-p, and it has not been replaced by p or rho. The same-prior
current comparison is exact because the material fields and observer copy
are held fixed while only the instantaneous physical row is changed.

## 2. Osgood core with an unspent constant joint floor

HOC's excess source completion is the same finite-annulus physical current
as the output-translated HCC joint expression. The constant row's linear
decision term cancels by the old Euler equation, so a B_1 is retained.
The Gaussian core radius is proportional to
`[kappa sqrt(1+|score|^2)]^(-1)`. Its quadratic stable integral has exactly
the scale `kappa^sigma(1+|score|^2)^(sigma/2)`.

The old optimized loss is nonnegative and bounded. Its reference Gaussian
noise moment is therefore bounded by `F log^(sigma/2)(C/F)`. Gaussian
covariance addition increases this Bayes risk, while decreasing the inverse
directional covariance. Poisson association followed by concavity preserves
the exponent sigma/2. This uses the observer-independent actual prior and
does not replace it by a covariancewise optimized law. The entire outer
excess and the entire copy remain in the displayed current.

## 3. Raw negative-curvature credit before output and observer averaging

For d<0 and a positive sender hinge, the true two raw receiving hinges have
sum `2p+|d|/L`. Their positive parts have at least that sum. Weighted
Cauchy--Schwarz gives the exact harmonic lower bound, including both
threshold crossings. Thus the RAW negative part is at most
`C K p^2 min(B+A^2,1)` over every mark. At a zero sender hinge all births
are nonnegative. The assumption H>4L ensures the receiving cap identity
where it is used; the wrong-cap births are not replaced by a negative term.

After full stable integration this is the same subcritical Osgood error.
The surplus B_extra uses only box margin beyond the two original kappa_h
margins. On d<0, `Abar-lambda d>=Abar`, which gives the surplus credit in
HNG N7. The exact signed identity
`Abar=E int R_+ - E int R_-` permits the lower bound for `(Abar)_+` in N8.
No inequality comparing the absolute value of an average with the average
absolute value is asserted. The original KHG gain and the extra credit are
disjoint allocations of the same exact value gap.

## 4. Complete positive-curvature bound and the remaining price

For d>=0, S=2p-d/L<=2p. The minimum of
`(h_G/2)(S_+)^2+2p^2-2pS` on that half-line is at S=2p, because
0<h_G<=1. This proves HCR's squared-risk negative-part bound for the
COMPLETE receiving scalar on all positive-curvature marks. For d<0 the
exact completion is the raw receiving scalar minus `(2p/L)|d|`.

Consequently C8 is an identity, not a lower estimate with a missing tail.
The corrected plateau convention assigns all zero-sender incoming births
to P_up and leaves the actual feasibility curvature and J untouched.
On that plateau b_N is interpreted as zero, as its vanishing sender
derivative requires.

The full current C13 retains the original source, a B_1, whole literal
copy, positive completed up-curvature, positive raw down-curvature, amplified
extra raw credit, KHG gain, and exactly one negative first-power price
D_down(r_0). Its Osgood errors are charged once. The source lower coefficient
delta+kappa_h does not automatically dominate Q_0+kappa_h on down marks.
The notes explicitly retain this coefficient gap and the native receiver
matching problem. No complete propagation or singular-face limit is inferred.
