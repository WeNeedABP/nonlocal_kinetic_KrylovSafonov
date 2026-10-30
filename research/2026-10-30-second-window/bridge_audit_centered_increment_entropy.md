# Audit of the centered increment entropy current

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `clock_centered_increment_entropy_current.md`, Git blob
`8559feb0e9ae4eb2651b2b6d3c0988cb68d5887a`.
Verdict: **NO GAP FOUND in the posterior-mean exponential bound,
actual-mixture entropy cost and correctly signed one-bridge Fisher
identity.** The critical physical-lag sum and chronological traces remain
open. Finite incoming masses are explicit in this corrected version.

## 1. The posterior-mean gain retains its matrix geometry

For a fixed incoming history, the full Gaussian observation has the
stated sufficient statistic T=Y+N_B, where
`B=(L_0^T S^(-1)L_0)^(-1)`. Completing the Gaussian square shows that
the conditional Y law is a bounded tilt of a Gaussian with covariance
`H_*=(a_*^(-1)I+B^(-1))^(-1)`. Centering at its Gaussian conditional
mean and then minimizing over constants gives
`Cov(Y|T)<= (b/a) H_*`, independently of T.

Differentiating the Gaussian likelihood is justified despite Borel f:
the relevant Gaussian moments are finite and the normalizing factor is
bounded above and below. It gives `D_T F=Cov(Y|T) B^(-1)`. Write the
covariance as `H_*^(1/2)D H_*^(1/2)` with bounded positive D. In the
standardized coordinate the derivative factors as

    H_*^(1/2) D [H_*^(1/2)B^(-1)(a_*I+B)^(1/2)].

The first factor has norm at most sqrt(a_*), and the bracket has squared
norm a_* ell by the exact commuting-matrix identity in ICE2. Thus the
Lipschitz constant is C a_* sqrt(ell), even though D need not commute
with those matrices. This proves the required small-observation gain.

The standardized T density is between the same a and b times a standard
Gaussian. Its logarithmic Sobolev comparison gives the usual centered
Lipschitz sub-Gaussian bound. Evenness makes E F=E Y=0. Applying the
scalar bound to each linear combination and integrating an independent
standard Gaussian coefficient gives the exponential-square bound with
scale a_*² ell. Independently, conditional Jensen gives its scale a_*
bound from the original Gaussian tilt. Splitting at a_* ell=1 proves
ICE4. Uniform Q/q comparison gives the common zeta scale for every
incoming history.

Posterior mixing of the component means, followed by convexity of
exp(|.|²), proves ICE6. The observation centers may be arbitrary and
need not have moments for this centered estimate. The same argument
applies to the recent mixture. No derivative of a frozen row or
regularity of the history distribution is used.

## 2. Relative entropy, rather than a cap, pays the relative current

The probabilities n/N and m/M have relative entropy H/N. The entropy
variational inequality applied to the nonnegative square test gives
ICE7 from ICE6; a bounded truncation of that test justifies the passage
if necessary. The elementary inequality

    |D_n-rD_m|²/n <=2|D_n|²/n+2n|D_m/m|²

then proves ICE8. Data processing from the two weighted incoming-history
laws gives H(u)<=H_hist, since both populations use the SAME conditional
observation channel for each history. This is not an estimate that
replaces the incoming history by a fresh prior.

The cap B<=A/h gives H_hist<=N log(M/(hN)); hence ICE9. For DBP, M<=2
and the predictable finite birth-channel rate bounds the unconditional
expected recent mass at each physical time. Concavity, or the elementary
bound `-x log x<=1/euler`, gives O(1+log(1/h)) after averaging. This
improvement alone does not pay a divergent physical-lag integral.

## 3. Exact derivative, positive Fisher sign, and endpoint passage

The one-time dilation density satisfies
`partial_u P=-(2u)^(-1)div(Y P)` distributionally, even for Borel f.
Differentiating the decreasing Gaussian covariance adds ANTI-HEAT,
`-(theta q/2)Delta_v`, to both observed equations. Relative logarithmic
entropy therefore has exactly the two terms in ICE12: the centered
current pairing and a POSITIVE `(theta q/2)F_v`. This sign is correct.
Young's inequality pays half that Fisher term and leaves the multiplier
`zeta/(q u²)=min(1,q u ell)/u`, proving ICE13.

At a bounded ratio and fixed positive S_*, the ordinary Gaussian Fisher
bounds make the relative Fisher finite on the whole fraction interval.
The centered-current estimate controls its 1/u pairing at u=0, while
u near one has no singular coefficient. The entropy edges are the same
incoming mixture convolved with the limiting positive Gaussian channels;
L1 convergence of these densities and the capped continuous perspective
r log r give their entropy convergence. This supplies the required
absolute-continuity/endpoint interpretation of the integrated identity.
For finite H_hist without a bounded ratio, truncate B by min(B,k A).
The resulting r_k increases pointwise to r under each common channel;
its positive entropy parts converge monotonically after crossing one,
its negative parts are dominated by m/euler, and the canonical mass
normalizations converge. Fatou pays the nonnegative Fisher. Thus the
bounded-ratio approximation indicated in the note is legitimate.

## 4. Woodbury and all fractions of one bridge

If E=L_0^T S_*^(-1)L_0, Woodbury gives
`L_0^T S(u)^(-1)L_0=E(I+theta q(1-u)E)^(-1)`. The scalar function
r/(1+c r) is increasing, so taking its largest eigenvalue proves
ICE14 exactly. When z=q ell_*<=1, the fraction integrand is at most z.
When z>1, it is bounded by
`min(1/u,1/[theta(1-u)])`. Splitting at theta/(1+theta) gives precisely
the finite constant in ICE15. There is no omitted endpoint logarithm.

Integrating ICE13 then proves ICE16 with the genuine entropy difference
H(1)-H(0). Both endpoints belong to the SAME actual incoming law and
future covariance. Neither may be replaced by a different physical-time
prior to create a telescope. Integrating the small-q gain against the
stable clock still gives a constant times ell_*^alpha, whose matched
lag scale is critical. The note correctly retains that limitation and
the additional source, d tau, and terminal-trace obligations.
