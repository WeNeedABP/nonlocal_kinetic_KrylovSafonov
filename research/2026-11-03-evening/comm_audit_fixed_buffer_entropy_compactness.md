# Independent audit of the fixed-buffer entropy compactness statement

Date: 2026-11-04. Auditor: `/root/communication2`.
Candidate read in full:
`defect_fixed_buffer_entropy_compactness.md`, frozen
`d00f06f46bc77dae85b522c740aabb43f8b7561b` (FBC).

Verdict: **NO_GAP_FOUND** in the actual-law compactness passage and its
finite-response approximation, with the population limitation retained.
This is mathematical reconstruction, not formal verification. The
limiting earlier signed entropy excess is still a positive obstruction,
not a contradiction or a bound supplied by original-profile curvature.

## 1. The moving terminal posterior has the required strong convergence

The stable moment estimate uses beta strictly below both one and sigma.
For the continuous position coordinate,
`|X_t-X_s|<=|t-s| sup|V|` pathwise. Gaussian derivatives are bounded and
Lipschitz, so their expectation increments are bounded by
`C |t-s|^beta E sup|V|^beta`. Thus FBC5 does not invoke a first velocity
moment. Tagged position laws converge at every deterministic time, and
the equicontinuity gives local uniform convergence in time and in every
displayed spatial derivative.

The limiting total Gaussian density is strictly positive. On compact
time/space sets its positive minimum pays passage through the posterior
quotient. The ratio's GLOBAL derivative bound is not needed: smoothing
the bounded posterior by g_(ell_0) bounds every derivative of F_n by the
L1 norm of the corresponding Gaussian derivative. Local convergence,
Gaussian tail truncation, and tau_n->tau then give FBC9. The tagged
density masses converge; Scheffe gives L1 convergence at the moving
terminal times, and the Lipschitz perspective H passes the risk exactly.
No zero-error claim is made at the one fixed observation width.

## 2. Weak reference controls produce strong smooth test functions

The moving-horizon characteristic exponent in FBC11 is a legitimate
weak-star test after division by `1 wedge |w|^2`. On a fixed frequency
it is dominated in L1(dt m) and its dependence on tau_n converges in
that norm. The resulting additive noise laws converge weakly, including
their full stable tails. Local convergence of F_n and its derivatives,
global derivative bounds, and uniform reference-noise tightness give
pointwise convergence of all phase derivatives of u_n.

The material equation supplies local temporal equicontinuity even for
merely measurable reference coefficients. When commuting v derivatives,
the extra x derivatives from transport are among the already bounded
derivatives of F_n; they create no coefficient derivative. Thus the
claimed local time-uniform phase C^m convergence on the fixed buffered
strip is justified.

## 3. The reference pairing is strong times weak, not weak times weak

Under the joint Skorokhod realization, phase paths converge at almost
every time and the discrete labels converge. For each fixed mark w,
the integrands defining A_n therefore converge almost everywhere.
Their common centered majorant is `C min(|w|^2,1)`, integrable against
the entire stable measure. Dominated convergence over probability,
time, and marks proves the strong L1(dt nu) statement FBC17.

Consequently bounded a_n pays A_n-A, while the fixed normalized
response `A/(1 wedge |w|^2)` is the L1(dt m) test for a_n's weak-star
limit. The moving upper endpoint costs at most a fixed constant times
`|tau_n-tau|`. This proves FBC18 without a product of weak limits.
The pre-color-to-immutable-label replacement is also valid at this
fixed buffer: the logarithm's relevant derivative is Lipschitz in the
color with a fixed delta-dependent constant, and the centered response
has the same integrable majorant.

## 4. The actual controlled response retains its own population

For fixed limiting u, the normalized centered response of phi_i(u) is
continuous in (t,z) as an L1(m) function. To check the n-dependent
version uniformly on a compact source set, first truncate large marks;
all receiving phases then lie in a larger compact set. Local C^2
convergence controls the small-mark second differences by their w^2
factor. The omitted large-mark tail is uniformly integrable by the
global bound on the logarithm. This proves the locally uniform response
convergence required to pair with the retained relaxed controls.

The response is uniformly bounded after integrating marks. Actual
compact containment therefore removes source localization. The
standard MRP joint-control passage applies, and linearity identifies
the actual barycenter compensator. Combined with the strong reference
weight, this proves FBC21 for the FULL signed excess, including heat.

For the entropy selector, local comparison rows b can be substituted
on arbitrary measurable time/mark sets. Passing the minimization
inequality and using these local substitutions gives precisely the
stated sign rule for the limit a. Where A=0 no value is forced. The
same argument works for a finite additional label index.

## 5. The finite-cell statement is correctly limited

On each even annular cell, subtract a representative response before
using cancellation of the row average. The global mark Lipschitz
bound gives `C mesh nu(annulus)<=C mesh r^(-sigma)`. The centered
small-mark and bounded large-mark estimates give the other two terms
`C r^(2-sigma)` and `C R^(-sigma)`. Thus FBC24 is a valid approximation
of the one smooth response on the SAME actual occupation.

That approximation does not change the actual compensator. The note
correctly prevents invoking HHC/PEA on the old population with the
new finite-factor row. A newly constructed law would need its own
phase occupation and its own tag/profile-fidelity payment. The
original-to-new population issue survives even though the fixed
smooth observable itself has a finite-response approximation.
