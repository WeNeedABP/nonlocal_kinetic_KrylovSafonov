# Independent audit of the bounded-density striped genuine-copy prior

Date: 2026-11-10 UTC. Reviewer: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the stated fixed-prior fine-data diagnostic.**

## Exact source

Complete source audited:
`../notes/bounded_density_striped_prior_and_genuine_ballistic_copy.md`,
Git blob `70667c890670371f7e117884ddaa0136e7e90630` (BSP).

I independently reconstructed the block geometry, global spatial modulus,
log-distance integrability, complete tempered-copy convolution bounds,
both risk estimates, all phase-projection densities, and the live-field
comparison. The source's absent physical-history/PDE/current premises remain
absent; this verdict does not promote it to a native counterexample.

## 1. Fixed prior, all boundaries, and fidelity

The consecutive lengths \(\ell_n=C_\kappa n^{-\kappa-1}\) sum to one.
The integer cell count gives
\(c_\kappa e^{-n}\le\delta_n\le e^{-n}\), including the finitely
many indices with \(\ell_ne^n<1\). Each full cell has equal color mass,
so the bit is fair. The Gaussian velocity is independent of the spatial
coordinate and has positive smooth density and every finite moment.

The boundary set contains every half-cell endpoint, both outer endpoints,
and the sole cross-block accumulation point 1. It is closed. On a same-color
pair of points, distance-to-boundary is 1-Lipschitz and its a-th power has
Holder constant one. On an opposite-color pair, a boundary lies between
the points, so \(d(x)+d(y)\le|x-y|\). Concavity gives the stated global
modulus with constant at most one, including the accumulation endpoint
and the exterior extensions.

A half-cell of length h has mean logarithmic inverse distance
\(1+\log(2/h)\). Therefore the total expectation is bounded by
\(C\sum_n\ell_n(1+n)<\infty\), precisely because kappa>1.
The estimate \(1-e^{-a\log(1/d)}\le a\log(1/d)\) then gives
both linear deficits in BSP8. Positive mollification preserves the
global Holder modulus at each fixed alpha; it does not supply a PDE.

## 2. The actual full copy, without a stable replacement

For d=sigma=1 the complete TBC measure has finite second moment:
\[
 \int w^2\nu_{\rm temp}(dw)
   =A_0c_1\int(1+w^2)^{-1}\,dw<\infty .
\]
Its symmetric driver is centered. The L2 stochastic-integral identity
gives \(EW_\tau^2=C\tau^3\), with every mark retained.

The actual noise is \(\tau V+W_\tau\). Convolution with the scaled
Gaussian yields a smooth strictly positive kernel and
\[
 \|K_\tau'\|_1\le \|\eta'\|_1/\tau .
\]
The full first absolute moment is O(tau). Since both noise inputs are
independent of X and I, the resulting tail bound is available conditionally
on the incoming spatial point. This independence justifies the classifier
estimate; an unconditional displacement moment alone would not justify
the same pointwise conditional bound.

No approximation of the genuine tempered kernel is used in BSP14.

## 3. Lower Brier risk and the complete block edges

On each full cell, affine expansion carries either colored half-cell
measure onto half of the full uniform cell measure, with displacement
at most delta_n/2. The masses are preserved. Integrating the kernel
translation estimate against this coupling gives
\[
 \|p_{i,n}-\tfrac12(1_{B_n}dx)*K_\tau\|_1
       \le C\ell_n\delta_n/\tau .
\]
This is a global convolution estimate, so it includes every block edge
and receiving tail.

For n>=ceil(z+k_0), delta_n/tau<=e^(-k_0).
The total colored L1 error is at most C e^(-k_0) times the complete
high-block mass \(m_H\asymp z^{-\kappa}\). The Brier perspective
\(rs/(r+s)\) is coordinatewise increasing and has both partial derivatives
in [0,1]. Thus the actual full risk dominates the high-block risk, and the
latter differs from the equal-color common density's risk \(m_H/4\)
by at most that L1 error. Choosing k_0 once proves BSP17.
There is no discarded boundary layer or unaccounted edge loss.

## 4. Upper Brier risk and every stripe crossing

The literal global stripe classifier is unchanged whenever
\(|\tau V+W_\tau|<d(X)\). All possible crossings, including between
blocks and beyond the accumulation point, are included in this distance.

Integrating \(\min(1,C\tau/d)\) over a half-cell gives the stated
\[
 C\min\{1,(\tau/\delta_n)
                   [1+\log_+(\delta_n/\tau)]\}
\]
bound. For n<=z/2, their total contribution is bounded by
\(C(1+z)e^{-z/2}\). The remaining blocks have total mass at most
\(Cz^{-\kappa}\). Optimal Brier risk is no larger than the squared loss
of this binary classifier. Together with the lower estimate this proves
the full two-sided order in BSP14.

This is an order estimate. It supplies no derivative asymptotic or
signed-current inequality.

## 5. Projection concentration and native-range fine information

If \(a^2+b^2=1\), either |a| or |b| is at least 1/sqrt(2).
Conditioning on the other independent variable bounds the density of
aX+bV by the scaled uniform or Gaussian density. This proves BSP20
uniformly in the coefficients, including zero coefficients and signs.
Independent convolution preserves the density bound; colored
SUBMEASURES inherit it by domination. The corresponding O(r) ball
bound is stronger than merely a positive Frostman exponent.

For the same observation, conditional expectation contracts the
F_alpha-versus-I deficit. The function u(1-u) is 1-Lipschitz on [0,1],
so the live and immutable risks differ by at most C alpha.
The integral of z^(-kappa) is finite; integrating the additional
C alpha over a range of length c*/alpha is bounded. The fixed coarse
risk remains positive as alpha tends to zero. Every prior and every
physical velocity distribution in this calculation is fixed across
the copy scales.

## 6. A direct check of the missing static transport budget

The source correctly states that its static field does not furnish
native physical transport. One can quantify this obstruction.

On a half-cell of length delta_n/2, theta_alpha rises or falls from
1/2 to an extremum and returns. With a=alpha/2, its total variation
on that half-cell is \((\delta_n/4)^a\). Therefore
\[
 {\rm TV}(\theta_\alpha;B_n)
 =2\,4^{-a}\ell_n\delta_n^{a-1}.
 \tag{ABSP1}
\]
For every fixed \(0<\alpha\le1\), a<1 and
\(\delta_n^{a-1}\ge e^{(1-a)n}\). Hence
\[
 \sum_n{\rm TV}(\theta_\alpha;B_n)=\infty .
 \tag{ABSP2}
\]
The derivative exists away from the countable boundaries, and summing
its absolute integral on the half-cells gives the same conclusion.

For the naive static extension \(f_\alpha(x,v)=\theta_\alpha(x)\),
the Gaussian product prior consequently gives
\[
 E|v\,\partial_x\theta_\alpha(X)|
   =E|V|\int_0^1|\theta_\alpha'(x)|\,dx=\infty .
\]
Positive smooth mollifications converge uniformly at fixed alpha, and
lower semicontinuity of total variation implies that their integrated
spatial variation diverges as smoothing is removed. Thus this particular
static extension cannot satisfy the paid native transport estimate.
This observation does not rule out every conceivable time-dependent
extension; it identifies an exact missing obligation in the displayed one.

## Verdict and continuation scope

The source establishes all of its fixed-prior fine-data assertions,
including positive product velocity with all moments, uniform bounded
densities of all phase projections, the complete genuine copy, normalized
spatial modulus, linear fidelity, and integrable logarithmic risk with a
positive coarse face.

It supplies no full stable physical evolution retaining this prior, no
actual source renewal history, no original pointwise kinetic equation on
a fixed future interval, and no actual heterogeneous-current bound.
Those restrictions are mathematically essential, not merely documentary.
The authoritative target remains unresolved.

Written through the functioning GitHub connector during the executor outage.
No numerical verification is claimed.
