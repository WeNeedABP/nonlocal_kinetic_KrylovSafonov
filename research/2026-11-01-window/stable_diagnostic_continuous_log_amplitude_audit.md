# Independent audit of the continuous logarithmic amplitude comparison

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_continuous_log_amplitude.md`, Git blob
`8ee80404144360daa68318c6d524c3f791b28f81`.
Supporting source independently reconstructed:
`root_gaussian_logarithmic_amplitude_comparison.md`, blob
`3962815a15a7b1a3b345b02273eb0acc0ad8e261`.

**Verdict: NO_GAP_FOUND for CLA1--3 and the stated finite-output-entropy
scope.** This is a comparison of the same pair of priors under Gaussian
covariances of a common range. It is not a kinetic entropy contraction,
an observation-removal result, or a comparison of amplitude-dependent
priors.

## A. Finiteness and the posterior estimate

GLA's two-experiment construction is valid for arbitrary probability
priors. The coarse old-posterior lift has entropy D2; its normalized
noise second moment is at most 4D2+2k log2. Coupling it conditionally on
the coarse output to the new posterior gives the new prior and a tilted
old prior, not the original old prior. The latter tilt costs at most D2.
The fine Gaussian experiment therefore gives
D1 <= (1+4 kappa)D2+kappa k(1+2log2). In particular a finite coarse
entropy does imply finite finer entropy. No circular use of CLA is
needed.

For covariance t Sigma1, the old-posterior lift Q has entropy D(t)
relative to the old joint experiment. Applying the entropy variational
inequality to lambda times the squared whitened old noise gives

    E_Q |U_old|^2 <= [D(t)-(k/2)log(1-2lambda)]/lambda.

The new joint experiment still has E|U_new|^2=k. The score difference
is t^(-1/2) Sigma1^(-1/2) times the difference of the two conditional
noise means. Conditional Jensen followed by the weighted square
inequality gives CLA4, with the coefficient 1+epsilon on the new
noise and 1+1/epsilon on the lifted old noise. No moments of either
latent prior separately are used.

For lambda=(p+1)/(4p) and epsilon=2/(p-1), both parameters are in the
required range exactly when p>1. Direct substitution gives the D
coefficient 2p and dimension coefficient
(p+1)/(p-1)-p log((p-1)/(2p))=2p c_p. Thus CLA5 has the stated
normalization and factor of t.

## B. De Bruijn identity at finite output entropy

For L>1 the prescribed second derivative defines a convex C1 function
with locally Lipschitz derivative. Both phi_L' and
phi_L-r phi_L' are globally bounded on [0,infinity). The perspective
m phi_L(n/m) is therefore globally Lipschitz on the nonnegative
two-dimensional cone, with bounded partial derivatives in its interior.
The positive heat densities have L1 time derivatives and gradients on
every compact positive-time interval. This justifies time
differentiation of the integrated truncated perspective.

The spatial divergence identity has the correct sign and factor 1/2.
It can be used directly in the weak chain rule for the C1 piecewise-C2
function. Equivalently one may approximate its second derivative by
bounded smooth nonnegative functions, first at fixed L and then remove
that approximation; no monotonicity of this auxiliary smoothing is
required. Spatial cutoffs with gradient O(1/R) have vanishing boundary
flux because the two scalar coefficients are bounded and both heat
gradients are L1. This proves the integrated identity for fixed L.

The intervals (1/L,L) increase, so phi_L and
phi_L'' increase pointwise (the former follows by integrating from 1,
also on r<1). Both endpoint entropies converge to finite D(a),D(b),
and the dissipation converges monotonically. Passing to the limit
therefore gives

    D(a)-D(b)=(1/2) integral_a^b J_Sigma1(t) dt.

There is no infinity-minus-infinity passage. CLA5 and data processing
also give an integrable uniform bound on the Fisher integrand on the
interval. Hence the resulting D is absolutely continuous and the
differential inequality may be integrated as written.

## C. Matrix comparison, masses, and scope

The inequality D' >= -p(D+c_p k)/t implies monotonicity of
t^p(D+c_p k); its direction in CLA1 is correct. For general Sigma2,
Sigma2<=kappa Sigma1 gives D(kappa Sigma1)<=D(Sigma2), exactly the
needed data-processing direction. Whitening preserves the contracted
Fisher normalization used above.

For finite positive masses M,N, set P=M+N and use the augmented
numerator m+n. The regularized perspective satisfies

    F_psi=P D_aug+A,
    A=P log(P/M)-N>=0.

Multiplying CLA1 by P leaves a correction
-(kappa^p-1)A, which is favorable. This verifies CLA3 without assuming
a lower bound on M or a bound on N/M. Zero N is immediate; M=0 is not
part of the finite-relative-entropy statement.

Finally the separate fixed-exponent-four constant is consistent with
the earlier sharper GRF estimate
J <= [8D+(2+4log2)k]/t. It need not equal the less optimized c_p
obtained by substituting p=4 in CLA2.

The constants tend to the identity comparison as kappa decreases to
one for fixed p. They diverge as the covariance ratio tends to
infinity. The theorem therefore does not justify a zero-temperature
limit, a strict signed current estimate, or any change in retained
labels or latent priors across the two observations.

## D. Audit of the subsequently appended CLA4 sharpness test

Extended source receipt: Git blob
`ae12d2c6e808de12248d559989bc4ae8af108055`.

For mu=delta_0 and nu=N(0,S), convolution gives old variance t and
new variance t+S. The elementary Gaussian relative entropy is
D_t=[S/t-log(1+S/t)]/2. Thus

    D_1-kappa D_kappa
       =[kappa log(1+S/kappa)-log(1+S)]/2
       =[(kappa-1)log S-kappa log kappa]/2+o(1).

For every fixed kappa>1 it diverges. Therefore exponent one cannot
have a finite prior-independent additive constant, even in dimension
one. The endpoint is not rescued by letting the additive constant
depend on fixed kappa. Conversely applying CLA1 with each fixed p>1
to a divergent-D2 sequence and then decreasing p to one gives
limsup D1/D2<=kappa. The order of these two limits is explicit and
legitimate; this ratio consequence does not imply a bounded additive
error. The appended CLA4 is correct.
