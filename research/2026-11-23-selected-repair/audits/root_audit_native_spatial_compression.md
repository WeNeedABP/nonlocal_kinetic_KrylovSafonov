# Independent audit of native spatial compression on the actual posterior

Date: 23 November 2026. Auditor: `/root`.
Audited note: `../notes/challenge_native_spatial_compression_curvature.md`.
Exact Git blob: `3c25002c75675c48ebf4cf181153d97e07787417`.
Identifier: **NSC37 audit**.
Outcome: **NO_GAP_FOUND in the stated receiving and posterior estimates.**
The note explicitly leaves complete selected-current domination open.

## Inputs checked

I read the complete note and the complete NCF35 argument at
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, including its opposite-active
pair restriction and native cap constants. The actual-law distinction,
full paired curvature, fixed terminal, and capped covariance convention
agree with the already-read DCC/PGC/RTO/CFC sources cited by NSC37.

## Pointwise estimates

At a common receiving velocity, NCF supplies the logarithmic spatial
barrier whenever both caps are active; an inactive cap equals H and pays
the clipped barrier directly. Thus the assertion includes all receivers,
not only a local approximation box. The definition at zero separation
agrees with exact cap complementarity.

For the pair-centered Student density, reflection changes the radial
argument by |v1-v0|. Its logarithmic gradient bound gives the displayed
`1+tanh(...)` comparison, and the chosen radius makes this at most
`1+epsilon`. Symmetrization about each source then converts the receiving
average into its source height plus the full absolute paired curvature.
The coefficient epsilon^(-sigma) follows from the radius to power sigma.
The W=0 limit is legitimate by continuity at this fixed classical stage.

For the observation-centered receiver, nonnegativity permits adding the
reflected height. The resulting identity has source coefficient 2 and
exactly one sender's standardized noise in its curvature coefficient.
The density bound follows from the elementary inequality
`|b| <= (1+|a|)(1+|a+b|)`. No receiver row, reverse detailed balance, or
bound on a first-increment square is used.

## Posterior integration

The ordered posterior pair measure has mass equal to the kernel mass.
Its one-slot marginal is exactly `mu(dz,di) k(y-z)dy`; integrating over a
smaller packet can only lower a nonnegative curvature integrand. This
justifies the one-source action bound without replacing the posterior
pair by an independent physical pair. The Gaussian domination k<=K is
sufficient even when k is not normalized.

The clipped logarithmic barrier is Lipschitz as a function of log radius,
so its subtraction of the logarithmic noise factor remains valid at both
clipping thresholds. Cauchy--Schwarz on the pair measure, followed by the
exact marginals, gives the exponential squared-noise moment with constant
`(1-4c)^(-d)` in dimension 2d. It does not require independent posterior
noises. Conditioning on a packet and applying Jensen twice yields the
claimed mass times log-log penalty, including the zero-mass convention.

For the actual revealed capped observer, the physical covariance block
scales as `r_v^2=V_N` and `r_x^2<=tau^2 V_N`. CFC's positive exponential
moments of `Q_N=tau^(-2/sigma)V_N` control the additional logarithmic
noise loss. The action coefficient factors as `tau E Q_N^(sigma/2)`
only because the actual law was selected before revealing the observer;
the note states and uses this requirement. The resulting logarithmic
coefficient is `c_phi/(2 sigma log 2)`, as claimed.

## Scope

The estimate prices a specified posterior packet by original source
heights and curvature. Its positive part may vanish at the native aspect
ratio. The note does not assume the hard current has bounded density
with respect to that packet, and does not transfer a covariance-dependent
action multiplier without proof. Its final absorption threshold and
actual-independent-pair occupation statement are correctly distinguished
from the posterior estimate. Consequently this audit supports the new
auxiliary theorem, not a closure of the kinetic regularity target.
