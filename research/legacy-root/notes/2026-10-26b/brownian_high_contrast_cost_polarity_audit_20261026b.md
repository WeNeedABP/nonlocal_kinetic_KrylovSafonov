# Independent audit of the Brownian high-contrast polarity diagnostic

Date: 2026-10-26. Auditor: `/root/clock_hessian/general_prior_passive`.
Source read completely: `brownian_high_contrast_cost_polarity_20261026b.md`, frozen Git object `c84aa4689a90b9a46fbc0cd85a5e345d3dc3c80d` (BCP).
Provenance: before the source was written, the auditor independently derived the explicit Gaussian, small/large-time potential derivative arguments, homogeneity, and adapted-variance polarity estimate. The complete written candidate, including its smooth-policy contradiction, was then checked against that derivation. This is independent written scrutiny, not formal verification.

Verdict: **NO_GAP_FOUND in the stated Brownian analog scope.** The conclusion is not a nonlocal target counterexample or a stable-jump cost obstruction.

## A1. Relative variance and the Gaussian normalization

The two Brownian marginal brackets are 2a and 2A, so the relative generator coefficient is `a+A-2sqrt(aA)c` for correlation c in [-1,1]. Scaling both coordinates by sqrt(A) retains Y'=W and gives the displayed interval `(1+-sqrt(a/A))^2`. Its distance from one is at most `2r+r^2`.

For L0, direct Brownian covariance integration gives `Var(dW)=2t`, `Cov(dY,dW)=t^2`, and `Var(dY)=2t^3/3`. The determinant is t^4/3. Completing the quadratic form gives exactly the density in BCP3, including its prefactor and both exponent constants.

Source derivatives obey the useful Gaussian bounds

    |partial_Y^a partial_W^b p_t|
       <=C t^(-2-(3a+b)/2) times a slightly wider Gaussian.

The W source derivative includes the shear (t,1), so each such derivative costs t^(-1/2), not t^(-3/2). This is consistent with both the explicit kernel and kinetic scaling.

## A2. Potential finiteness and differentiability

For the displayed rho, the scalar kinetic ball actually has volume r^4: integrate the Y interval of length `2(r-|W|)^3` over |W|<r. The weight phi is comparable to `rho^(-p-2)`. Thus its local integral is finite exactly for p<2. Outside a fixed neighborhood it is bounded. At time one, convolution of this locally integrable singular compact part and the bounded exterior part with every differentiated Gaussian gives finite uniformly bounded derivatives. This justifies all stated properties of F=P1 phi.

At large times, scaling yields the integrable powers `(p+2)/2`, `(p+5)/2`, and `(p+4)/2` for the value, Y derivative, and second W derivative. The first requires p>0, which is explicitly assumed. No moment of the singular initial weight is silently used.

For small times on a compact set away from zero, choose a smooth cutoff supported in a sufficiently small neighborhood of the singularity. Its complement times phi has globally bounded derivatives of all needed orders. Differentiating its expectation uses the source shear and is uniformly bounded as t decreases. The singular compact part is separated from the Gaussian mean for all sufficiently small t; differentiated Gaussian estimates then give `C t^(-N)exp(-c/t)` times its finite L1 norm. This proves uniform local integrability in time of the derivatives. It also gives the pointwise approximate-identity limit P_t phi ->phi off zero.

These arguments justify C1_Y/C2_W regularity of P, passage of L0 under the integral, and integration of the heat equation to obtain L0P=-phi. Positivity, scaling degree -p, and compactness of rho=1 give the two-sided comparison. Differentiating the homogeneity makes P_WW have the same degree as phi; its continuous ratio to positive phi on that compact sphere is bounded. Thus BCP8 is valid with a finite constant, without a numerical contrast claim.

## A3. Polarity for arbitrary predictable controls

With `|q-1|<=1/(2C_p)`, the error `(q-1)P_WW` is at most phi/2, so the stopped generator of P is nonpositive. Ito's formula is valid on each positive compact annulus for the stated C1_Y/C2_W regularity; the Y coordinate has finite variation and only W has a Brownian bracket. Boundedness of q and the localized derivatives makes the stopped martingale integrable.

At an inner hit continuity gives radius exactly epsilon, so the nonnegative terminal potential yields the stated uniform `C(epsilon/rho0)^p` probability bound. The argument does not require q to be Markov. Every finite origin-hit path is bounded on the preceding finite interval, so exhaustion by integer R and T after epsilon decreases proves polarity. The bound is uniform over all these predictable controls, a fact essential for the next step's epsilon-dependent processes.

## A4. Smooth annulus policies and the coercive-cost contradiction

Write I=[q_-,q_+] with midpoint q_m and halfwidth d. At D=G_WW the approximate minimizer is `q_m-d tanh(nD)`. Its excess over the true affine minimum is

    d |D|[1-tanh(n|D|)]<=C d/n.

This is uniform even when D changes sign or vanishes. On the compact epsilon/R annulus choose n to spend one quarter of `c_G R^(beta-2)`. The continuous coefficient can be multiplied by a cutoff equal to one on that annulus and set to the interval midpoint outside a larger annulus. Convolution then approximates it uniformly there while preserving the interval. The additional objective error is bounded by the uniform coefficient error times the finite supremum of |G_WW|. Thus the second quarter allowance proves BCP12. The smoothed coefficient is constant outside a compact set and stays above a fixed positive number; its square root is globally Lipschitz. The ordinary strong SDE is therefore justified without invoking a rough measurable kinetic diffusion theorem.

The stopped G inequality gives `E tau<=2G(z0)R^(2-beta)/c_G` because beta<2. The terminal lower comparison pays the outer hit by `G(z0)/(a_G R^beta)`, with no exit value deleted. Choose R so this is at most 1/4, then T so the time-budget event is at most 1/4. Every remaining path hits the inner boundary before these failures, giving the uniform probability at least 1/2. Simultaneous time hits are correctly charged as failures. BCP10 applies to EACH smooth epsilon-policy with the SAME constants, contradicting this lower bound as epsilon decreases. No convergence of the policies or their processes is needed, and homogeneity of G is not needed beyond the explicitly assumed coercive bounds.

## A5. Scope checked

The high-contrast Brownian interval is bounded away from zero, unlike matching-noise reflection/synchronous couplings. The diagnostic thus does not conflict with those successful matching-marginal constructions. It also does not disprove Brownian PDE regularity: it excludes one stronger all-state coercive coadapted-cost premise.

The nonlocal warning is substantive. A legal finite joint capture channel can have a difference atom landing at W'=0 while Y=0, so the singular potential can have an infinite receiving value even with absolutely continuous individual increment marginals. The local Brownian estimate uses only P_WW and gives no upper bound on those jump landings. Consequently neither a formal sigma-to-two limit nor this audit supplies a stable-jump no-go theorem. The original nonlocal target remains open.
