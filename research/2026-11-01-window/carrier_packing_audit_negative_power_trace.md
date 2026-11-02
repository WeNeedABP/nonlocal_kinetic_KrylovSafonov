# Independent audit of the negative angular crossing power

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `root_negative_power_buffered_trace.md`, blob
`d07d51a366d181005bfd7698495ecf2fe94aa113`.
Result: **NO_GAP_FOUND** in NPT1--7 at their small fixed contrast and
buffered-source scope.

The negative power is locally integrable for q>-1, and its Gaussian
convolution is smooth. Its cosine-transform coefficient is positive
and asymptotic to -q. Consequently L E_q/q has the SAME limiting
cosine integral as on the positive side. Compact normalized
continuity and the uniform favorable shifted transport tails extend
the Dawson/beta margin through zero. Keeping sigma-q below two pays
the one/two integration-by-parts tail estimates.

NPT3 supplies the extra estimate needed for negative q. A uniform
unweighted O(|q|) absolute-curvature bound alone would not suffice
against a margin decaying like (1+|u|)^q. The inner-mark second
derivative estimate and the outer rescaling in the source prove the
weighted bound. In the latter calculation the q-divided differences
are bounded by logarithms times an integrable negative power. Their
singularities occur at translated unit marks, where the outer mark
weight is bounded. The remaining large-mark logarithm is integrable
against the stable tail. The Gaussian average of the normalized
baseline has a uniform logarithmic negative moment. Thus the stated
factor |q| and weighted decay are both retained. This argument does
not make the invalid absolute Fubini interchange for an unsmoothed
power whose fractional derivative exponent is at most -1.

Choosing M_*/q negative reverses the even sign a second time and
produces the desired positive generator, while |O_q|<=E_q makes the
whole potential nonpositive. Its interface trace in distributions
is legitimate because |Y|^q is locally integrable; the transport
source is 2 delta(D)|Y|^(1+q). The regular D singularity is integrable
for q>-1. After whole-profile D convolution, the bound on the Y
derivative is integrable precisely when q>-sigma. Differentiating
the convolution kernel then gives a Lipschitz Y derivative for its
D derivative. Centered Y smoothing therefore has the claimed
O_delta(epsilon^2) transport commutator. The current actual row is
held fixed throughout; no coefficient translation is involved.

At fixed smoothing parameters the potential is bounded and
nonpositive. Stopped Ito therefore bounds the nonnegative source
using only the negative initial expectation and averaged cutoff
error. Buffered PTC pays |D-c|^(q/(1+sigma)) whenever
-q/(1+sigma)<beta. The all-mark second-difference bound pays every
finite cutoff/projection error uniformly in the velocity coordinate.
Localization can be removed by nonnegative Fatou without any first
velocity moment or positive terminal moment. Removing centered
velocity smoothing first yields the stated tube bound, and the
ordinary outgoing-crossing argument yields the inverse-speed
meeting weight |Y|^q.

The retained regular margin dominates the JOINT potential with
exponent sigma-q. It does not imply the stronger pure spatial
power, as the source explicitly notes. The separate power-hitting
corollary is not needed in this audit. The result does not transfer
ordinary Borel graph identities to actual meeting times.
