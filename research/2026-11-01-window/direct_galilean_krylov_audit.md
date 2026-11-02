# Audit of the quantitative Galilean occupation and potential estimates

Date: 2026-11-02. Auditor: `/root/direct_route`.
Sources read in full:

* `direct_galilean_collapsed_occupation.md`, GCO,
  `b692a41d14d5a87192345bbba0ab9a31dbc10e64`;
* `direct_galilean_static_potential_moments.md`, GSP,
  `aad7f4e17142b794e7ea29c76d56e61d477a8ade`.

Verdict: PASS, including the scaled-test improvement and the sigma<1
range, with the stated distinction from joint spacetime regularity.

The bounded odd monotone test Y=psi(V-c) has bounded generator and
bracket rate uniformly in c, by splitting stable marks at unit size.
Its product with the bounded spatial primitive F(D) has a nonnegative
transport term. Localization and Fatou give the weighted occupation
bound without assuming any first moment of V. The small-velocity PTC
split and total mass h give the exact weak endpoint and strong q-norm
scaling. In particular the h in ||r_I||_q^q<=C h is retained, rather
than lost in an arbitrary finite-measure estimate.

For a delayed conditional window, scaling the test by
b=ell^(1/sigma) gives generator cost C/ell, exterior weight b z^2,
and probability of the excluded velocity strip at most C z^beta.
Thus the coefficient of |E| is (1+h/ell)/b. Optimizing and interpolating
with total mass h gives GCO10 exactly. For sigma<1, scale the test by
b z instead; its exterior weight becomes b z and its generator cost
C ell^(-1)z^(-sigma). This yields the improved endpoint
1+beta/(1+sigma) while leaving the same q-norm scale. The smaller
endpoint restriction makes every dyadic no-delay sum convergent.

The stopping-time step is not a Markov assumption: shift the actual
filtration by S, subtract its initially measurable slope, and condition
on an arbitrary initial event. The original compensated martingale
identities and stable bounds persist. Uniform PTC for arbitrary initial
laws then implies the asserted conditional concentration. The fixed
horizon restriction is correctly stated, and no jump at S is counted
twice. Countable spatial tests give one conditional density version.

Writing theta=1-(1+1/sigma)/q', the dyadic window norm is C ell^theta,
so GCO gives the conditional static-spatial Krylov estimate with the
natural integrated-stable scaling. Rational velocity convolution is
applied only AFTER time has been erased, and fiberwise Young correctly
pays its phase norm. It is not a claim about the original current-time
phase density.

For GSP2, the tower argument applies at the actual restart S+u and
retains the known frame translation. The mean occupation cumulative
function F(v)<=K v^theta need not have a pointwise derivative bound;
the source correctly uses integration by parts against a decreasing
weight. The beta integral then supplies the exact denominator
Gamma(1+n theta). Conditional monotone truncation pays unbounded static
potentials, and the resulting Mittag-Leffler series has all positive
exponential moments. No future-selected weight or independence of
visits is used.

The time-dependent test estimate pays the actual time derivative of
the test, or the variation of its spatial primitive. A zero equivalence
class in Lq' at every time is not thereby an admissible Borel test on a
possibly singular joint occupation. The FCS example correctly separates
the unconditional collapsed estimates from joint density. The parabola
diagnostic matches only the no-delay Krylov conclusions when sigma<=1;
its tangent delayed windows violate the h-linear delayed norm bound.
Both exclusions are explicit, and neither is called a lower-active
counterexample.

Consequently these are genuine actual-law quantitative results. Their
remaining obligation is a control of current-time Borel sources, or of
the conditional time kernels after the Galilean projection. The audit
does not infer that missing implication.
