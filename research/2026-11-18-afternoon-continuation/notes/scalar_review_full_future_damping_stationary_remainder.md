# SC-FTM30-A3 — Independent audit of full-future damping and the stationary canonical-reference test

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the two separately stated auxiliary calibrations.**

The authoritative source reviewed is FTM30 v3, `e19e3c22b8541480a637a54dddcc1d40679eba7f`, `forecast_full_future_damping_and_stationary_remainder.md`. The complete v1 source `b147371532db91d30264a3c4300fd924141b4b9a` was read first; v2 `a362120cbdf643de23f28430965c8c37e08cd99f` adds the explicit Euclidean test passage and GMR comparison, and v3 restricts the lower-growth exponent to the previously fixed valid range 0<kappa<=kappa_0. All those changes were checked. The invariant-law construction and quantitative two-sign refinement were independently reconstructed by this reviewer and supplied to the author before freezing.

## 1. Exact homogeneous whole-future family

The sign in the declared backward convention is correct: differentiating exp[-nu_j(T-t)] gives +nu_j times the mode, while m_0 L_sigma gives -nu_j times it. Thus the complete original equation is homogeneous on the entire strip. The uniform height, velocity derivative and absolute-curvature estimates follow from the three HSX geometric series. Integrating each work term in physical time gives the additional factor nu_j^{-1}, yielding the stated n_j^{-2} summation.

The prescribed selected row retains every stable mark and belongs to the fixed expanded interval. Subtracting the constant original row gives exactly the nonnegative clock Lambda/4 times the integral of delta_w^2 H times its tanh selector. The constants and background do not alter the terminal selected row, so the previously proved terminal feature-complexity statement applies. The original row here remains constant; it is correctly distinguished from HSX's different original comparison row.

## 2. Complete time-integrated radial remainder

At small marks, the elementary function 2(1-cos z)/z^2 lies between zero and one and differs from one by at most C min(z^2,1). Tanh is 1-Lipschitz, giving the displayed sum bound without dropping any mode. For marks larger than one, the coefficient 2(1-cos(n_jw))/n_j^2 is bounded, and the full stable tail is integrable. The large-mark estimate in the source therefore covers the actual remainder there.

Minkowski applies to the finite sum in the joint physical-time/mark L2 space. A small-mark mode has squared radial norm bounded by C n_j^{sigma kappa_0} and squared time norm bounded by C n_j^{-sigma}. Its full norm is therefore at most C c_j n_j^{-sigma(1-kappa_0)/2}. The imposed geometric ratio sums these norms uniformly in the number of modes. The large-mark contribution has the still stronger n_j^{-sigma/2} norm. This verifies the complete bound (13), including both tails and its exact exponent. Monotonicity for smaller kappa follows from the capped small-mark weight.

The time-dependent deterministic-envelope extension of GHR is legitimate: the Gaussian posterior estimate and age integration are at fixed physical time, and only then is physical time integrated. Hence the additive term is the full time integral of the envelope norm, rather than T times a supremum silently assumed finite. The angular feature stays within fixed bounds independently of N, so the small gamma and true-copy cascade constants are uniform. This gives the claimed actual-row occupation estimate with arbitrary initial probability and no moment assumption.

## 3. Small-source whole-future family

For the second family, the exact constant-row source is -D_n(1+cos nv), nonpositive and uniformly small. The selected drift equals that source minus the same nonnegative shape clock. Retaining both as the full clock produces an honest bounded supermartingale height through the entire strip. Positivity is uniform for sufficiently small alpha because D_n is at most a structural multiple of alpha^2 for n>4 and sigma<2. This family is not the homogeneous family from the first part, and the note explicitly keeps the distinction.

## 4. Actual Euclidean law with stationary velocity modulo the period

For each fixed n and eta, constant-lower-row stable motion plus a finite accepted proposal process gives the claimed Feller construction. The proposal rate is finite; its acceptance function is continuous in the current velocity and periodic. Projection to the compact circle is Feller, and Cesaro averages have invariant subsequential limits. No regularity of those invariant measures is required.

Lift each invariant circle measure to one compact Euclidean period before taking eta to zero. Uniform bounded-row jump estimates give compact containment and Aldous-type increment bounds on the real velocity processes. In particular one may split at a displacement threshold R: large-jump probability is at most C T R^{-sigma}, and the centered smaller jumps have the corresponding quadratic bound. Evenness cancels the truncation drift. These bounds are uniform in eta and prevent explosion or loss of probability.

The full generator maps each compact smooth Euclidean test to a bounded continuous function, and the cutoff error is bounded by C ||f''||_infinity eta^{2-sigma}. Thus the actual martingale identities pass to the weak path limit. The same argument applies to compact kinetic tests after adjoining the time integral X; the transport is unchanged. Periodic tests separately preserve the invariant circle marginals. Stochastic continuity handles every deterministic physical time. The argument therefore constructs a genuine full-row Euclidean kinetic law without assuming uniqueness or a Feller property for the limiting martingale problem. Only velocity modulo its period is stationary; the note does not assert stationarity of the full unbounded pair (X,V).

## 5. Uniform sign mass and actual remainder growth

The even-row formulas for cos(nv) and cos(2nv) have the stated B_1 and B_2 coefficients and normalizations. Stationarity gives E[B_1 C]=0 and 2E[B_2 C^2]=E B_2. The ellipticity bounds yield EC^2>=ell/(2U), and the weighted sign balance yields E C_+, E C_- >=ell^2/[2U(ell+U)]. The chosen fixed threshold consequently has a structural positive probability on both signs, uniformly in n and at every time.

On C_0/n<=|w|<=1/2, the actual selector's radial multiplier is at most 4/C_0^2. The canonical angular reference therefore differs with fixed opposite signs on those two positive-probability sets. This gives both the second-moment lower bound and, using an independent copy, the variance lower bound. Deterministic centering cannot remove that variance.

For 0<kappa<=kappa_0, the resulting small-mark integrand is bounded below by a structural multiple of r^{-1-sigma kappa}. Its actual time integral has the growth stated in (22). Both the GMI capped norm and GMR's sharper logarithmic capped norm have this lower bound: on the selected mark band the moment or centered variance is bounded above and below structurally. At the formal zero-kappa endpoint the growth is logarithmic. Version 3's quantifier restriction correctly avoids extending that calculation past the cap's valid exponent range.

## Scope and remaining obligation

The first family proves that genuine future damping can pay a terminal complexity that has no uniform snapshot bound. The second proves that small full-future source, near-bit height and native work do not alone control the chosen canonical angular-reference norm, even on a genuine evolved stable law and after deterministic centering. The one-mode alternative Hilbert factorization remains uniformly available. Neither family has the required two-anchor normalization or complementary two-color information. The calibration therefore does not obstruct every usable feature decomposition, does not contradict the occupation theorems, and does not resolve or refute the unrestricted Holder target.
