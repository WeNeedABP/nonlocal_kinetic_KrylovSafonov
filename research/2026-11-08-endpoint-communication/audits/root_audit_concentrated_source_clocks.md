# Audit of the concentrated-clock martingale and source estimates

Date: 2026-11-09 UTC. Auditor: `/root`.
Candidate CSM, `../notes/concentrated_source_clock_and_diagonal_martingale_budget.md`,
Git blob `7717f2a3c6eceb558ab9cb944bb9f0fde8661a57`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**. Positive-age
score propagation and the covariance-current upper bound remain open.

The complete candidate and its AHB, CAP, SSR, SLC and LCV inputs were
read at their recorded versions. This audit reconstructs the new
weighted second-moment and small-source calculations; it does not
reclassify the inherited estimates as new theorems.

## 1. Diagonal martingale products and clipped clocks

On a fixed diagonal, W is a true square-integrable martingale with
deterministic upper bracket bound. Since A is continuous, the product
has no jump cross term and

    E int W dA=E[W_T A_T].

The remaining stochastic integral has finite second moment, bounded
by the deterministic bracket allowance times `E A_T^2`. Applying
Cauchy--Schwarz gives CSM4 exactly. The endpoint error uses
`d^2<=d`, not a stronger unproved conditional decoder estimate.

The identity `N_T=Y_T-Y_0+A_T`, the ordinary clipped deficit and the
overshoot bound give the stated second moment of N. The martingale
parts in the two Tanaka formulas have bracket bounded by that of N
because the convex scalar functions are one-Lipschitz. Solving those
formulas for their predictable convexity clocks gives CSM7. Their
continuous local-time terms remain included. Thus H has both the
required first and second moments and the same martingale product
pays the clipped finite variation.

The clipping identity has bounded slope multiplying the raw centred
second difference, plus the two nonnegative convexity remainders.
The lower original stable bound compares their unweighted mark
integrals with the actual predictable convexity clocks. This proves
both versions of CSM10, including the predictable weighted one.

## 2. The source jump in the field square

The product `W d^2` has a genuine simultaneous source-jump term.
Compensation gives exactly the POST-minus-incoming expression in
CSM11. The source weight has no continuous martingale part, so no
additional continuous cross bracket was omitted.

For `h(y)=clip(y)^2`, the decomposition
`h=H_2-2(y-1)^+` is exact. The convex `H_2` has two-Lipschitz
derivative; its two Taylor remainders are bounded by the two squared
increments. The resulting paired inequality is CSM12. The full raw
martingale bracket pays those squares, and the upper clipping
compensator pays the remaining convexity remainders. Therefore
CSM13--14 retain the required source-radius and clock factors.

Using bounded stops first, the terminal `d^2` term is bounded by the
weighted deficit, the variation term by the H product, and the
source term by CSM14. Fatou for the positive bracket then proves
CSM15. No source jump is incorrectly charged at a PREvalue, and no
possible continuous field bracket is discarded.

## 3. Small-mark phase clock and live field

At positive copy time, the relative scores belong to the fixed
additive copy of the actual weighted prior. The coloured ordinary
floor and bounded incoming source mass give the displayed estimate
for `E_mu |I-b| b(1-b)`. Even pairing of the exact perspective
variation is

    (I-b) delta_w^2 b
       -[(Delta_w b)^2+(Delta_(-w)b)^2]/2.

The factor and signs in CSM17 are correct. Integrating the relative
score bounds against the normalized compact channel's second
moment gives CSM18, including the stronger bound with the absolute
value before the paired integral. It does not use Markovity of the
source or propagation of a birth density score.

For a bounded live field, conditional covariance with the copy
scores bounds the first and second derivatives of its posterior
mean by the square root of its conditional variance. Nearby-copy
posterior likelihood ratios are uniformly comparable, which gives
the claimed variance moderation. Expanding the actual incoming
minus receiving squared error then gives CSM19, including the raw
field second difference and the full negative square of the joint
field/predictor increment. Conditional Cauchy--Schwarz pays the
posterior term; ordinary clipped curvature pays the second term.
This proves CSM20--21 with the actual diagonal time and the explicit
regularization denominator.

## 4. Quantitative scope

For a width-h clock, substitution of its L2 and L-infinity norms
gives CSM22. The sufficient relation `R^sigma/h<=c epsilon` indeed
keeps the total budget of order epsilon. A small relative source
radius also makes the normalized copied source cost quadratic in
`R/tau^(1/sigma)`.

These gains are compatible with the stated limitation: high source
count, very young age, and a receiver broader than the copy cannot
all be certified by these estimates. Every bandwise use still
requires its actual selection faces. No bound for the remaining
coefficient covariance is proved by the smaller source clock.
