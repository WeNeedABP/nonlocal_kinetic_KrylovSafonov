# Independent audit of GHR30

**18 November 2026. Source audited:** \`7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2\`,
\`notes/root_gaussian_hellinger_radial_remainder_occupation.md\`.

**Verdict: NO_GAP_FOUND in the stated additional-envelope
\(L^\gamma\) occupation theorem.** The time range \(0<T\le1\),
the slightly stronger radial square norm, and the actual pointwise
label envelope are essential parts of the statement. The theorem
does not resolve the unrestricted target or claim new qualitative
Hölder scope beyond the recovered AWH result.

## 1. Exact joint Hellinger identity

The joint measures have the same latent prior and Gaussian observation
means differing by the fixed output displacement. Disintegration of
their Hellinger affinity gives exactly
\[
 H^2(J,J_\delta)
 =H^2(p,p_\delta)+
       \int\sqrt{pp_\delta}\,H^2(\pi_y,\pi_{\delta,y})\,dy.
\]
With the stated convention,
\({\rm TV}^2\le H^2\), and a label bounded in absolute value by epsilon
has expectation difference at most \(2\epsilon{\rm TV}\).
The factor four in the bound is therefore correct. The inequality
\(\min(p,p_\delta)\le\sqrt{pp_\delta}\) has the required direction.

For covariance \(2Q\), the Gaussian affinity is
\(\exp[-\delta^\mathsf TQ^{-1}\delta/16]\).
The latent mean cancels from this expression before integration.
Consequently singular priors and labels correlated arbitrarily with
their observation centers cause no exception.

Multiplication by \(\|p\|_\infty^{\gamma-1}\) gives the claimed
gamma-weighted estimate, because translation leaves that supremum
unchanged. The proof uses a POINTWISE label envelope. It does not
replace it with a conditional or unconditional second moment.

## 2. Exact full-row splitting

At fixed physical time and physical mark, the effective coefficient
is the posterior of the actual full row. Its decomposition into
deterministic baseline, bounded Hilbert feature, and mark-specific
error is exact. The deterministic baseline has zero endpoint
difference. Cauchy–Schwarz and the scalar two-term square inequality
give (8).

HAO's endpoint entropy inequality is applied before this split, so
the coercive term uses the original full row's lower ellipticity.
HBP pays the feature part using its unchanged actual vector measure.
The error label may differ at every mark, but the Hellinger estimate
is applied separately to each such actual label; no fixed-error-
feature telescope is asserted.

The leverage
\(D_r^\mathsf T\Gamma_r^{-1}D_r=2(1+2/\sigma)r^{-2/\sigma}I\)
and the Gaussian maximum give precisely
\[
 \theta^{-d(\gamma-1)}r^{-\kappa}
       \min(1,|w|^2/[\theta r^{2/\sigma}]).
\]
There is no missing phase dimension or age power in (9).

## 3. Complete age integral and the envelope norm

With \(a=2/\sigma\) and
\(r_w=\theta^{-\sigma/2}|w|^\sigma\), direct splitting gives
\[
 \int_0^T r^{-\kappa}\min(1,(r_w/r)^a)dr
 \le
 \left[\frac1{1-\kappa}+\frac1{a+\kappa-1}\right]
                   \min(T^{1-\kappa},r_w^{1-\kappa}),
\]
up to an inessential structural factor covering the two cases.
The denominators stay positive for \(0<\kappa\le1/2\),
uniformly as kappa tends to zero at fixed sigma less than two.

For \(T\le1\) and \(\theta\le1\),
\[
 \min(T^{1-\kappa},r_w^{1-\kappa})
 \le\theta^{-\sigma(1-\kappa)/2}
                    \min(1,|w|^{\sigma(1-\kappa)}).
\]
On small marks, \(\kappa\le\kappa_0\) increases the power of \(|w|\),
so \(\mathcal R_\kappa\le\mathcal R_{\kappa_0}\).
The unit cap is identical on large marks. All inequality directions
in (10)–(11) are correct, and Tonelli retains every radius.

The resulting amplitude exponent is
\(d(\gamma-1)+\sigma(1-\kappa)/2\), exactly as stated.
Its weighted cascade sum is finite by the HAO super-exponential
weights.

## 4. Actual-law rectangle and density limit

The feature contribution is absorbed into the identical fine-face
entropy after choosing gamma structurally close to one. That choice
does not depend on the numerical size of the remainder norm.

The error contribution is additive. Its age integral is bounded
at each fixed physical time by (11), and the remaining physical-time
integral has length at most \(T\). This produces
\(C T\mathcal R_{\kappa_0}\), not an independently copied-law error.
The initial probability-law face remains \(C T^{1-\kappa}\).
HAO v2's weak chain rule and cascade limit apply to the bounded FULL
row, so no derivative or moment of the error label is required.

The approximate-identity limit consequently gives the stated
\(L^\gamma\) occupation density for arbitrary initial probability
laws, including those without moments. For \(T\le1\), the final
simplification \(T\le T^{1-\kappa}\) has the correct direction.

## 5. Positive radial powers and scope

For the envelope \(L|w|^\beta\) on small marks, the polar integral is
\[
 |\mathbb S^{d-1}|L^2
           \int_0^1 r^{2\beta-\sigma\kappa_0-1}dr
 =\frac{|\mathbb S^{d-1}|L^2}
                  {2\beta-\sigma\kappa_0}.
\]
It is finite for the displayed range of kappa-zero, for every
positive beta. The large-mark contribution is finite under the
bounded ellipticity/reference envelope.

The full Lévy square action can diverge when \(2\beta\le\sigma\);
thus the result is not merely a finite-action change of law.
The separate older AWH theorem already supplies qualitative
Hölder regularity under the weaker logarithmic-square condition.
The supported improvement here is the quantitative, moment-free
\(L^\gamma\) occupation conclusion. A bounded error with no small-
radius decay still fails the new norm, as the source explicitly
records.
