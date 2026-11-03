# Independent audit of the critical observed-velocity tail

Date: 3 November 2026. Auditor: `/root/trace_geometry`.
Candidate: `copy_weak_critical_observed_velocity_tail.md`, blob
`2b6adc9b315d7471501112dcbc01dddf03057be1`.
Verdict: **NO_GAP_FOUND** in WCT1--6, with physical time collapsed
before testing and the independent additive-copy restriction retained.

## Checks of the actual endpoint input

I read and reconstructed the complete VCW source
`root_weak_critical_streaming_velocity_tail.md`, blob
`ed5319f3f24534a10b8318dab3a1f6f96c8ef515`. Its stated endpoint input
also has **NO_GAP_FOUND** in this reconstruction. For
`psi_R=R^sigma chi(./R)`, the centered second difference is bounded
by `C min(R^(sigma-2)|w|^2,R^sigma)`. Splitting at R gives an absolute
full generator bound independent of R. The upper-row maximal estimate
pays `E sup|psi_R(V)|` uniformly, because the test is zero on
`|V|<=R/2`; its initial value is zero at the stipulated R threshold.
This is enough for endpoints at genuine localizing stops. In the product
with a bounded primitive F(X), X is continuous finite variation and has
no cross bracket. The nonnegative transport term then gives VCW1 by
Fatou. No velocity first moment is assumed. The extension from smooth
nonnegative spatial tests to positive measures and Borel sets is valid.

Coordinate projection preserves the required even upper row. For the
vector first-moment version, one uses
`|V|1_(|V|>=R)<=C_d sum_j |V_j|1_(|V_j|>=R/sqrt(d))`.
The endpoint argument uses no lower floor or position moment.

## Copy, convolution, and endpoint interpolation

1. I reopened Hou--Zhang's actual Theorem 1.1 in
   [arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2).
   In one dimension its joint density bound is at most
   `C(1+|x|+|v|)^(-2-sigma)`. It applies here solely to the independent
   isotropic additive copy, not to the original adapted row.
   After scaling by `a_h=(Ah)^(1/sigma)` and `r_h=h a_h`, integration
   over `|z|>R` has coefficient
   `a_h^(1+sigma)/r_h=a_h^sigma/h=A`. This proves WCT2 uniformly
   in h, including both the small and large threshold regimes.

2. The actual-velocity part tests the ALREADY time-integrated positive
   coordinate measure against one fixed probability convolution. Its
   test has spatial integral 2Q. The copy-velocity part uses the preceding
   conditional joint tail at each deterministic spatial shift. The
   coordinate union bound proves WCT4. Dependence between the copy's
   position and velocity coordinates is retained. Replacing h by h(t)
   would invalidate the first convolution step and is expressly excluded.
   Low thresholds in the weak norm are correctly paid by total mass T.

3. The rearrangement calculation has exponent `1-1/p` for `1<p<2`
   and exponent 1/2 for p>2. At p=2 the better truncation uses
   `int_(|z|<=M)|z|^2<=C K^2[1+log_+(M sqrt(T)/K)]`
   and `int_(|z|>M)|z|<=C K^2/M`. With `M=K/sqrt(e)`, ordinary
   Cauchy--Schwarz on the lower part proves the claimed
   `C K sqrt(e[1+log(T/e)])`. These bounds require no strong endpoint
   moment and are valid on an unnormalized measure of mass at most T.

4. The HCT substitution needs only a localized high-velocity tail, so
   choosing the integer cap with `m sigma>=1+sigma` is legitimate.
   Balancing `R^sigma/S` and `(1+Q)R^(-1-sigma)` gives exactly
   `beta_*=(1+sigma)/(1+2sigma)` and Q power `1-beta_*`.
   The localized finer-noise comparison remains HCT's existing one.
   In the outgoing wedge the event `|V|<=1/h, |N_a|<=1` gives
   `|X|<=Q+2`, and its complement retains the stated `C h^sigma`
   charge. The two displayed summability margins agree at sigma=1.

The fixed-output additive-copy critical moment still diverges, as in
CVM; this is a weak endpoint theorem. The refinement neither changes
the kinetic spatial score nor creates a signed transport estimate or
an amplitude-band decrement. No moving-set density, extra target
hypothesis, or complete communication conclusion is inferred.
