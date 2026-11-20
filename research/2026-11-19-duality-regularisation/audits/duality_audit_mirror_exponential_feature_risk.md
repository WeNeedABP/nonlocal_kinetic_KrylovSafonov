# Audit: mirror-clock risk of the native exponential features

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

Candidate: `../notes/mollification_mirror_clock_exponential_feature_risk.md`, blob `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd`.

Scope: M1–M14, with special attention to the original carrier, the feature-weighted classifier, and the permitted finite-floor order. Result: **NO_GAP_FOUND in the declared auxiliary scope**. This is not a strict parameter-gain or target-resolution audit.

## Inputs read and normalization

The complete candidate was read. Its full-phase predecessor `f6fc988984a0e66f1d371c4c5d73feb1272dadf9` and the complete BGR27 v2 source `bd492bf2be595774ac9e6634a668012f8a67462c` were read and reconstructed in this window; the former has this reviewer's audit `a67f9f83fe594b66b73292082f88104d3235cbad`. The full current source `1d61449623eb0ddcda9c8e98b248b13a41f45d9d` and the positive-principal source `9f6b30714c5459e2fba91c0d312930702b77895d` were also read.

The candidate now states the covariance factor two correctly. Its mirror carrier is twice the literal `q kappa_s` of the positive-principal source. This is an explicit upper carrier, not a change in the original Gaussian law.

## Complete carrier and noise calculation

With `ell_b=L/(b r^(2/sigma))`, substituting `u=qL/r^(2/sigma)` gives precisely

    nu(dq) k_mirror(q,s) ds
      =c_a b^(-1)r^(-1)L^a u^(-a)/[1+(1-s)u] du ds.

The fraction integral is `u^(-1-a)log(1+u)` and its total mass is `pi/[a sin(pi a)]`. Every positive u-moment below order a is finite. Both fraction endpoints and both mark tails are retained. The normalized future-clock/mark carrier is independent of b and r; the actual source row remains evaluated at the original q represented by u. Its bounded dependence is not frozen as a radial coefficient label.

The scaled current, remaining-current, and future Gaussian variances in M7 are respectively of orders `us/L`, `bu(1-s)/L`, and `b widehatSigma`. All required weighted inverse and positive clock moments are finite by the two-interval argument. The position component uses the smaller moment exponent divided by `1+sigma`. Therefore the intrinsic noise moment is uniformly bounded by `C r^(p/sigma)` for `0<b<=1` and fixed `p<sigma`. No incoming phase moment is used.

## Exponential-feature classifier

M10 is an explicit pointwise assumption on two features on their original source histories. It is stronger than generic source fidelity and is not silently inferred for arbitrary bounded features. In the native ZDH application, its verification follows from the stated lower bounds on the opposite-anchor barriers and nonnegativity of the common cutoff; clipping the common scalar field to [0,1] preserves the indicated upper estimates using `g_i<=1`.

On `alpha z<=c_f`, the sharp same-time modulus separates the original low and high level sets by at least `exp(-gamma z)`. Their intersection with the original source box is retained. The mass of feature i outside its own set is bounded pointwise by `exp(c_floor tau-b_0 tau z)` times its original unweighted population. No Markov bound or `O(alpha)` fidelity floor is inserted here.

The common nearest-set classifier is correct inside its own set when the actual added noise is less than half that separation. Its remaining error is paid by M7. The empty-set cases are valid because the feature mass missing from its own set is already covered by the first term. This gives M11 for the genuine homogeneous observed populations, including their own bounded mark tilts.

The choice `z_0>=2c_floor/b_0` absorbs the feature prefactor uniformly in tau. With `kappa=min(b_0 tau/2,d_p)`, both terms are then bounded by a structural multiple of `exp(-kappa z)`. This proves M12 without an additive native fidelity error.

## Risk logarithm and finite-floor order

The perspective `R log(eM/R)` is concave and homogeneous in (M,R). Applying it to the exact finite normalized carrier, with the original pre-feature reference mass, is legitimate: replacing weighted mass by the larger original mass only increases the logarithm. The trivial `R<=M/4` bound handles small `kappa z`. For larger `kappa z`, the exponential risk bound gives

    averaged R log(eM/R)<=C M_bar (1+kappa z)exp(-kappa z)

with a structural constant independent of tau and kappa. Direct integration gives a bound proportional to

    (2+kappa z_0)exp(-kappa z_0)/kappa,

and hence the stated weaker `C(1+kappa^(-1))` bound. Multiplication by the exact mirror prefactor gives M14.

The upper restriction `Z<=c_f/alpha` is essential and is explicitly retained. The theorem does not assert integrability to r=0 at fixed alpha. Indeed the two fixed-alpha exponential populations may share a tiny positive floor; extending the exponential-in-z estimate indefinitely would be false. The actual order is finite alpha, scale window, amplitude and source boxes first; classical errors vanish at that alpha; only then is the native limit taken. This is sufficient for the finite-window assertion.

## What this does and does not pay

The new estimate removes the logarithmic-width growth of the PRE-current exponential-feature history debit. Coherent terminal squares require a separate replacement on this same mirror carrier. The source-only mirror theorem `6b85d200869d86f5cbca269169c408f7b0778c4c` supplies that stated interface under its own original source/reverse-capacity assumptions, including the true pre/post-current jump.

A width-independent upper bound is not yet a strict gain against the coarse face. In particular `kappa` is capped by the noise exponent `d_p`, the source/bracket budget generally grows with the exponential testing parameter tau, and the mirror constant contains the fixed factor `1/b`. Those costs have not disappeared in M14. Any target deduction still needs an explicit inequality comparing their sum with the actual same-observer coarse face and retaining the positive physical principal term.
