# Audit of the initial-layer off-diagonal entropy lower bound

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_offdiagonal_scale_lower_bound.md`.
Verdict: NO_GAP_FOUND in its stated initial-layer calibration scope.

The non-A Gaussian-mixture density is bounded above by the full stable
density and below by a structural stable density at sufficiently small
increments. Integrating the velocity Lévy measure against the
deterministic lever arm gives both position jump-tail and truncated
second-moment estimates with factor t^(1+sigma). Splitting at r/2,
using the large-jump Poisson probability, and applying Chebyshev to
the centered remaining sum proves OSL3. The same argument applies to
the independently averaged future Gaussian observation. Its joint
velocity correlation is immaterial for the spatial event E_h.

On the exactly-one-A-event event used in OSL3, the discounted birth
weight is at least e^(-1)/(2h), and its probability is at least c h.
The ballistic displacement lies in [h/2,2h]; the noise tolerance h/4
places it inside the asserted E_h. Old mass in E_h is bounded by
twice the sum of the O(h) probability of any A event and the noise
tail. All signs and mass normalizations in the log-sum bound are
correct. The function x log(x/y) is increasing in x once y is
sufficiently small relative to the fixed recent-mass lower bound,
which justifies a fixed c_0 coefficient in the final logarithm.

The clock-labeled bound follows by common-label data processing and
does not need conditional small-noise events. Base spatial variance
h^4 contributes O(h^2) to the tail, absorbed into O(h).

One can realize the pre-cutoff additive kernel as the full stable
kernel plus kappa gamma_1. It remains increment-even and uniformly
comparable to the stable kernel, since gamma_1(w)|w|^(1+sigma) is
bounded. Keeping the finite Gaussian A channel and truncating the
base stable Gaussian clock gives exactly the stated admitted
upper-q-cutoff calibration. The conclusion is expressly about that
calibration, not a constructed counterexample to the original PDE.

At ell=o(h^(sigma/(1+sigma))) the denominator delta tends to zero,
so the entropy diverges. This precisely rules out improving AOE's
uniform-in-s lag scale by this type of pointwise bound. The example
uses s=h and therefore does not contradict an estimate on a fixed
positive-time band or a spacetime-integrated estimate: a time layer
of width h carrying log(1/h) entropy can have vanishing integral.
