# Independent audit of the all-order Gaussian observed-risk floor

Date: 2026-11-04. Auditor: `/root/defect`.
Verdict: **NO_GAP_FOUND** in the stated actual-law and deterministic-endpoint scope.

Exact candidate read in full:
`comm_all_order_gaussian_observed_risk_floor.md`,
Git blob `f2cb93bad8aac21efbdf8b1d05e486398b2fe3fd`.

I independently derived the Gaussian ratio, conditional bounded-mark
Poisson tail and critical-power optimization before receiving the
candidate, then checked its full frozen text and all stated scopes.
SOC, OAI, ORF and TCO are retained with their already audited exact
actual-law interfaces.

## 1. Gaussian good-shift comparison

For |z|<=a, completing the square gives exactly

\[
 \frac{g_a(y-z)}{g_{\sqrt2a}(y)}
 =2^{d/2}\exp\left\{-\frac{|y-2z|^2}{4a^2}
                            +\frac{|z|^2}{2a^2}\right\}
 \le2^{d/2}e^{1/2}.
\]

Choose the ORIGINAL Bayes classifier at width sqrt(2)a and smooth it
at the narrower width a. Convolution of the density inequality with
that classifier, or with its complement according to the immutable
bit, bounds the completed good-event loss by the original wide-noise
loss. Binary linearity is essential and is used correctly. The bad
event costs only its actual probability. Thus HGR4 has the stated
population and no hidden endpoint-density assertion.

## 2. Conditional moments and Bernstein tail

Conditional on the complete original history, SOC's independently
added core noise has deterministic even Poisson intensity bounded
above by Lambda nu. The outgoing difference is the centered integral
with deterministic weight T-t+h. Its jumps have size at most C r
and its variance is at most `C r^(2-sigma)`. Conditioning this way
does not change the actual adapted construction; it is only the
calculation of its extra independent randomness.

For an even m, each centered Poisson moment partition has at most
m/2 blocks, all of size at least two. Its product of cumulants has
power at least `m-(m/2)sigma`. This verifies HGR5, including the
case sigma<1. The original stable velocity's high moments are not
assumed.

The compensated Poisson logarithmic moment generating function and
the displayed power-series bound give
`theta^2 v/[2(1-theta b/3)]`. Chernoff optimization and a union over
signed coordinates yield HGR8 with denominator
`r^(2-sigma)+ra`. All exponential moments of the bounded added
marks exist despite their infinite small-jump activity, because the
compensated second moment is finite.

## 3. The potentially delicate all-order scale

With `L=log(e/a)` and `r=(kappa a^2/L)^(1/(2-sigma))`,

\[
 \frac{ra}{r^{2-\sigma}}
 =\kappa^{(\sigma-1)/(2-\sigma)}
    a^{\sigma/(2-\sigma)}L^{(1-\sigma)/(2-\sigma)}
 \longrightarrow0
\]

for EVERY fixed sigma in (0,2). In particular the positive logarithm
power when sigma<1 cannot defeat the strictly positive power of a.
The tail is bounded by `C exp(-cL/kappa)`. Fixing kappa sufficiently
small makes its a exponent larger than `2p/(2-sigma)+1`, so the tail
is little-o of

\[
 r^p=\kappa^{p/(2-\sigma)}a^{2p/(2-\sigma)}
                         L^{-p/(2-\sigma)}.
\]

The actual finite-core communication component therefore gives the
claimed critical power with logarithmic loss. Rescaling sqrt(2)a to
a changes only fixed constants. The all-moment alternative has
exponent `pm/(m(1-sigma/2)-p)`, tending to the same threshold from
above, exactly as stated.

## 4. Final scope

The complete actual-law characteristics are explicit: X'=V, no
continuous velocity martingale, zero symmetric-truncation drift,
and the bounded even predictable jump multiplier. The original tag
is retained, with compact initial support. Tagwise finite-rate mimics
are used only for deterministic endpoints, so no arbitrary stopping
law is transferred through them.

Both spatial p=sigma(1+sigma) and fixed-positive outgoing-age p=sigma
floors hold for every stable order in (0,2). Their constants retain
the stated structural and outgoing-age dependencies. Gaussian data
processing justifies extension from sufficiently small a to a<=1.
The result remains compatible with the inherited logarithmic upper
trace estimates and establishes neither unobserved overlap nor the
unrestricted Holder theorem.
