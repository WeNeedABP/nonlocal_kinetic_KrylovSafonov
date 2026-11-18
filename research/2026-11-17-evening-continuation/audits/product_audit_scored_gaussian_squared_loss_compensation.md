# Independent audit of scored Gaussian squared-loss compensation

Date: 2026-11-17 UTC. Auditor: `/root/product_current`.
Identifier: **SGS28-A-product**, version 1.
Verdict: **NO_GAP_FOUND in the finite-mark comparison and its stated integrated debt.** The native payment and complete corrected current remain open.

## Frozen source

`notes/root_scored_gaussian_squared_loss_compensation.md`, SGS28 v1, blob `fa1231816ea54067088e3007fc58c480fcb75fef`.

## Reconstructed scalar minimization

For a sender outside its interval, convex distance gives `dist(f+D,J)>=u(1+eD/u)_+`. On the quadratic branch the expression in SGS2 is

    (A+qr)d^2+2q(r-1)d+q(r-1).

Its minimizer is `d=q(1-r)/(A+qr)>-1`, and its value is exactly `q(A+q)(r-1)/(A+qr)`. On d<=-1 the objective is `A d^2-2qd-q`, decreasing up to -1; its constrained minimum is A+q, which is no smaller than the preceding value. This includes r=0 and arbitrary real receiving labels. For a sender inside the interval, the sender loss and derivative vanish and the asserted comparison is immediate.

## Reconstructed Gaussian pair

Writing t=q/A, r_+r_-=exp(-b), and `(r_++r_-)/2=exp(-b/2)cosh(xi)`, the sum of the two rational minima is exactly q times `(1+t)N/D0` with N and D0 as displayed. For A=100Lambda(1+xi^2), both t and t xi^2 are at most 1/100.

The constant part `(1-t)exp(-b/2)-1+t exp(-b)` is at least `-(1+t)b/2`, and its cosh remainder is at least `(1-t)exp(-1/2)(cosh(xi)-1)`. The denominator is at least one and at most `(1+t)^2+2t(cosh(xi)-1)`. Applying these bounds separately to the positive and negative numerator parts is legitimate. Monotonicity of `v/[(1+t)^2+2tv]` and `cosh(xi)-1>=xi^2/2` give the stated denominator 2.0602.

Numerically unnecessary slack remains: `(1-10^(-4))exp(-1/2)/2.0602>1/4` and `(1.01)^2/2<1`. Hence the pair is at least `q(xi^2/4-b)`. Replacing q by lambda in the nonnegative xi^2 term and by Lambda in the negative b term proves a bound slightly stronger than SGS3, since its right side is `lambda xi^2/4-(Lambda+lambda/4)b` times g l. The Gaussian Hessian sign is never discarded.

For b>1 the rational scalar function is increasing in r and its minimum at r=0 is `-q(1+q/A)>=-1.01Lambda`. The looser -2Lambda tail bound is valid and retains all original receiving gains.

## Integrated score debt and live-current scope

At fixed sender and original mark the raw increment D_W is independent of the added observation Gaussian. The exact identity `int g xi^2=b` therefore gives an output-integrated coefficient at most 200Lambda on b<=1 and 100Lambda outside. Even pairing introduces no extra factor: the half-sum of the two true increments integrates to the usual full-mark bracket. Conversion to the actual q-weighted bracket costs only 1/lambda. There is no inverse Gaussian-floor or leverage multiplier in this debt.

At an optimized interval the current active squared loss is a valid first variation in the declared smooth positive-floor envelope scope. The kernel comparison is applied with this same interval before output integration, so its dependence on output does not invalidate the scalar inequality. The covariance coefficient is lambda/2 after using `partial_Gamma[hh^T]g=(1/2)partial_hh g`.

The actual sender drift `l'(W)b_W` is separate. The audit does not spend the quadratic debt a second time, identify it with a favorable fold drift, or claim its ordinary O(alpha) native bound suffices after division by delta^2. The source correctly keeps all of these obligations explicit.

A related application mentioned during research uses f equal to a hinge of W, so D_hinge depends on the current output's interval. In that application one MUST first dominate its square uniformly by a fixed collection of actual hinge-coordinate increments independent of output; the direct factorization of the Gaussian score integral cannot be applied to an output-dependent D_hinge without such domination. This is an additional application condition, not a defect in SGS28's stated raw-W debt.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
