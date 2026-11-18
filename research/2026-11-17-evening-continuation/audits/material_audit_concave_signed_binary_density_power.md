# Independent audit of CSP28: exact concavity and its density correction

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Verdict: **NO_GAP_FOUND** in the declared finite-floor algebraic scope.

Audited source: `notes/product_concave_signed_binary_power_and_small_density_correction.md`, **CSP28 version 2**, blob `63c7990674ab58bf8a66cecf64aeb09c3c618a56`.
I read the complete source and RQP28's exact smoother/bounded-gradient interface. No variable-row binary-current theorem is inferred.

## 1. Global concavity and the signed axes

The second derivative prefactor is exactly r because r-1=delta cancels the normalization delta. Weighted Cauchy--Schwarz followed by concavity of t^(1-delta) proves the displayed nonpositive Hessian. At balanced colors and equal variations both inequalities are equalities, which verifies the sharp factor 2^(-delta). The N-color statement follows by the same weighted inequality with N^delta.

The polarization identity is exact. The bound by p^r times binary Shannon entropy follows from 1-t^delta<=-delta log t. Jensen gives the stated upper bound c_delta p, and positivity of the polarization gives its lower bound. The pure-axis value c_delta(p-p^r) is retained, including its possible negative sign. The limiting cancellation produces ordinary Shannon overlap.

## 2. Integrated correction and the two faces

Splitting p above and below one proves CSP7 with its actual M^delta factor. The negative entropy estimate from a positive moment follows by applying relative entropy to the subdensity p 1_{p<=1} at its own mass; the bounded -m log m term is necessary and is included.

RQP's second oblique stable family gives a uniform supremum bound with exponent Q=d(1+2/sigma), independently of the shrinking first leg. Its probability normalization and finite positive moment are the precise hypotheses used here. Thus delta log M, not delta alone, is the relevant small parameter on the declared observation interval.

The Brier-to-Shannon interpolation and Holder inequality give CSP9 with m^(1-tau). The signed fine face follows only together with the density-correction bound. At a fixed coarse convolution the same bounds justify dominated convergence to positive Shannon overlap. No zero-axis assertion or future mass renormalization enters either face.

## 3. Literal derivatives and the exact Euler defect

Differentiating CSP1 gives CSP11 and the stated bounded absolute first variation on p<=M. The source cost still has a genuine factor 1/delta. There is no hidden additional delta gain.

The Euler calculation is

    sum pi partial_i H_delta
       =r H_delta-(1-2^(-delta))p,

so the nonnegative defect is exactly sum pi^r-2^(-delta)p^r. In particular the balanced ray has degree-one behavior and does not acquire a small-delta clock from this identity.

For the monotone repair, the least derivative is bounded below by

    c_delta[1-r p^delta].

Adding a_(delta,M)=c_delta(r M^delta-1) therefore makes both derivatives nonnegative on the declared cone. The origin value is zero, so monotonicity gives nonnegativity there. Concavity is unchanged. The coefficient is nonnegative and bounded by C delta(1+log M) exp(delta log M). Its Euler defect is unchanged because the added term is linear.

The maximum M must stay fixed during the physical and auxiliary differentiation; the source explicitly retains that convention and any nonconservative linear mass current.

## 4. Finite convolution and remaining scope

The probability-convolution Jensen inequality has the correct direction for a concave signed functional. Its integrated form is legal under the stated mass and density bounds. This applies to a common translation convolution, not to a latent sender-dependent physical row.

Separate upper power estimates cannot be subtracted into a signed binary estimate. CSP explicitly retains the coefficient potentials, the density correction's derivative, auxiliary boundaries and the normalized source certificate. These are still required for any use toward the target.

Fixed deadline: 2026-11-18 04:39:15 UTC.
