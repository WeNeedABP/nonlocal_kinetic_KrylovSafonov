# Independent audit: stable amplitude entropy near mass

Date: 2026-11-14 UTC. Auditor: /root/independent_route.

**Verdict: PASS at the stated amplitude-only scope.** Audited exact
SAE v1, `notes/stable_amplitude_entropy_comparison_near_mass.md`,
Git blob `6bd59fc3388162d8ca1bd1ab7f4622e0164e974a`.
The relative stable-kernel bounds were checked against SVS section 4,
in particular SVS9 and SVS12--13. No native occupation or change of
ballistic center is used in this audit.

## 1. Uniformity in the arbitrary finite prior and in the exponent

For every nonzero finite positive prior, the stable convolution is
strictly positive, has its original finite mass, and is bounded at
each positive age. Therefore its gamma power is integrable for every
gamma in (1,2]. The stable two-sided density bounds imply, in both
directions,

    f_a(x+w)/f_a(x) <= C(1+|w|/a^(1/sigma))^(d+sigma).

The relative gradient bound gives the stronger logarithmic estimate
for small shifts. Both estimates survive integration against any
positive prior, with no prior density, moment, or entropy hypothesis.

Writing eta=gamma-1, the elementary integral formula for u^eta gives

    |u^eta-v^eta| <= eta max(u,v)^eta |log(u/v)|.

For small shifts, the separate relative bound on |u-v| supplies a
second small factor. For large shifts it suffices to use
|u-v|<=max(u,v). This proves exactly SAE5 with a constant independent
of eta in (0,1]. In particular the proof does not inadvertently
replace a logarithmic translation ratio by a power whose integrability
would depend on gamma or sigma.

## 2. Differentiation and the full mark identity

One can make the cutoff passage in SAE6 explicit without assuming
finite differential entropy. On every compact positive-age interval,
stable kernel bounds give

    ||partial_a f_a||_1 <= C mu(R^d)/a,
    ||f_a||_infinity < infinity.

The L1 chain rule for the power (whose derivative is bounded on the
relevant range for each gamma>1) therefore gives local absolute
continuity of H_gamma and its usual derivative. The even paired
generator can first be restricted to a finite annulus. Its L1 limit
is the full stable generator: the small-mark second-difference bound
uses the integrable second derivatives of the positive-age kernel,
and the large-mark tail uses its finite mass. Symmetric spatial
translation then produces the factor gamma/2 in SAE6.

Finally SAE5 is a full-mark dominating function after spatial
integration. Its radial integrals are

    integral_0^1 r^(1-sigma) dr < infinity,
    integral_1^infinity (1+log r) r^(-1-sigma) dr < infinity.

Thus no finite second-moment approximation or omitted large-mark
term enters the result. The dissipation is nonnegative, and the
upper bound is C gamma(gamma-1) H_gamma/a as stated. Integration of
the logarithmic derivative has the orientation in SAE2. The point
mass scaling in SAE3 confirms the linear order in gamma-1.

## 3. Scope retained

SAE compares amplitudes of stable convolutions of the SAME prior.
It applies to an arbitrary singular projected prior at a fixed
physical time and fixed ballistic age. It does not compare the
different priors Law(X_s+h V_s) at different h, bound the marked
coefficient numerator in PSK, or supply an occupation density.
There is also no assertion here about a gamma=1 derivative in the
exponent; such an assertion would require handling the prior's
possibly infinite differential entropy separately.

No correction to the audited note is requested.
