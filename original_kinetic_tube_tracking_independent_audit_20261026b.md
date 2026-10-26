# Separate-agent audit of original-law kinetic tube tracking

CANDIDATE_VERSION: `original_kinetic_tube_tracking_20261026b.md`, Git blob
`fc8cdb3b88e3de1a34f841b07911b495e26d59a6`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete mathematical reconstruction by
`/root/alternative_analysis/flatness_independent`, a separate child agent.
The reviewer authored the related velocity-only block-reset tube lemma
`block_reset_tube_tracking_20261026b_flatness.md`; therefore this is not a
blind or method-independent review. The exact new three-jump phase reset
and its receiving-observation application were reconstructed separately.
This is LLM scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: KTT1--KTT4 in every finite dimension, for
the full additive lambda-stable baseline plus finite residual actual laws,
increment-even measurable coefficients within the stated ellipticity
bounds, and the specified compact geometry. The local SCI source at
`764547c3adad09528467d3acd4cd30ac93844a29` was inspected earlier in this
reviewer's work and its essential-norm/stopped-formula interface was
reconstructed. No limiting rough martingale problem is imported. No
same-record spatial comparison, receiving-flux closure, unrestricted
Hölder theorem, or target counterexample is verified.

VERDICT: NO_GAP_FOUND in the frozen source's stated scope.

ISSUES: No unresolved mathematical issue found. The final version explicitly
states the common physical start time needed by KTT4; the actual formulas
and comparison already use that common clock.

## Most fragile step reconstructed: exact phase reset

For a block of length h with r^sigma/2<=h<=r^sigma, the initial bounds
give |Y_0|/h<=2r and |W_0|<=r. With w_1=100r e_1, the other prescribed
vectors have the bounds

    189r <= |w_2| <=211r,
     90r <= |w_3| <=110r.

Thus every control is bounded above and away from zero after division by
r. In particular no control degenerates to a zero jump when the initial
error is already zero.

Adding the three vectors in KTT1.3 gives -W_0. Adding their integrated
position responses at times h/4,h/2,3h/4 gives exactly

    hW_0+(3h/4)w_1+(h/2)w_2+(h/4)w_3=Y_0.

Therefore both terminal errors are zero for the nominal error skeleton.
The sign is consistent with the backward transport Y'=-W. The calculation
holds component by component in arbitrary dimension.

Mark perturbations of norm at most theta r produce terminal velocity
error at most 3theta r. Time perturbations do not affect the terminal
velocity sum. Their position contribution is bounded by the sum of jump
sizes times their time errors, O(100 theta h r). The mark perturbations
have the same or smaller order in position. Choosing a fixed sufficiently
small theta makes the stated r/16 and r^(1+sigma)/16 terminal bounds hold.
During the jump windows the velocity error may be O(r), which is allowed
by the outer A r tube. The proof correctly avoids a false O(theta r)
uniform velocity comparison across shifted jump times.

## Original event probability and both conditioning steps

The macroscopic proposal record is independent of the driver below b_0.
Requiring all its acceptance marks in the guaranteed lambda channel makes
its jumps independent of the microscopic acceptance history. The reference
uses their actual times and actual marks, so they cancel exactly from the
error dynamics. Deterministic error-control blocks may therefore cross
any number of macroscopic jumps.

At a block start, all three mark centers in KTT1.3 are measurable functions
of the already known Y_0,W_0. They do not use future actual marks. On the
core initial set their norms lie in the fixed r-annuli above. Each required
time/mark rectangle has intensity at least

    c(theta h)(theta r)^d(300r)^(-d-sigma)>=c_theta>0.

The total intensity of all medium proposals alpha r<|w|<=b_0 times h is
at most C alpha^-sigma. Ordered disjoint windows thus have a structural
positive configuration probability, including exclusion of every other
medium proposal. No factorial is missing and no likelihood change is used.

Condition on the complete medium PROPOSAL configuration. The remaining
small driver is independent. Its coefficient can depend on the evolving
state and the known future medium/macro calendar, but is still predictable
and increment-even in that enlarged filtration. Consequently its accepted
compensated sum has zero drift and quadratic-variation expectation at most
`C h(alpha r)^(2-sigma)<=C alpha^(2-sigma)r^2`. Doob's L2 bound makes its
supremum at most r/32 with conditional probability at least one half when
alpha is small. Its position contribution is at most h times that bound.

Adding the realized medium-skeleton errors gives terminal errors strictly
inside the quarter-size core and outer errors bounded by the fixed A.
This proves KTT1 with a probability p>0 independent of r, zeta, kernel
oscillations and core initial error. The full baseline retains admitted
small marks even below the individual PDE consistency cutoff.

## Repetition and fixed-window geometry

For T>=r^sigma, m=ceil(T/r^sigma) equal blocks have lengths in the required
range. The quarter-size terminal core fits the next block's initial set.
Successive conditional lower bounds multiply to p^m, yielding
`exp[-C(1+T r^-sigma)]`. Both position and velocity errors are reset each
time; there is no accumulation of position error over the horizon. The
short-total-horizon case is also consistent: no medium proposals and a
small-martingale event confine the initial core in a fixed larger tube,
with no demand for a new endpoint reset.

In KTT3 the three fixed initial steering jumps use the same exact algebra,
with block length T_0. The smallness assumptions |v_i|,|x_i|/T_0<=u/100
ensure their magnitudes stay between u/2 and 3u. Taking u sufficiently
small keeps the entire reference skeleton in a strict interior rectangle.
Its nominal state is exactly (0,0) at T_0 and thereafter.

The three macro proposal windows of radius eta have probability at least
`c eta^(3(d+1))`; their actual skeleton differs globally in position by
O(eta), and after the last window in velocity by O(eta). During a window
the discrepancy is bounded, which is enough for the fixed confinement
rectangle because there are only three bounded jumps. Thus the actual
macro skeleton stays within O(eta) of (0,0) on the observation window.

Use eta=c_0 r^(1+sigma) and apply KTT2 conditionally to the remaining
driver. On success the window positions have size O(r^(1+sigma)) and
velocities size O(r). The polynomial macro probability can be absorbed
into exp(-C r^-sigma). Applying this independently to the two original
paths and setting r=(ell/(2C_0))^(1/(1+sigma)) gives exactly

    P(E_ell)>=c exp[-C ell^(-sigma/(1+sigma))],
    |X^0-X^1|<=ell on the whole fixed window.

The complete paths stay within the original comparison compact when r_0
and the fixed starting cylinder are sufficiently small. The event and
constants do not depend on the individual solution's Hessian or on zeta.

## Same-original-law receiving deficit budget

The final source has a common physical start time t for the two paths.
For a high-start path put G=1-f, and for a low-start path put G=f. In both
cases 0<=G<=1, the initial value is at most delta, and the absolute stopped
drift is at most delta. Dynkin gives E G_(u wedge tau)<=C delta and hence
E G_(u wedge tau)^2<=C delta. The exact jump square identity gives the
integrated original Gamma budget O(delta). These estimates retain exterior
exit values and include the individual consistency allowance through SCI.

At a successful source |V|<1/4, lower ellipticity on the fixed receiving
ball B_(1/2) and the bounded density H give

    int H(U)|f(U)-f(V)|^2 dU <= C Gamma(f).

The successful event keeps both paths alive through the window. Restrict
the NONNEGATIVE original expectation bounds to this event only afterwards,
integrate over the common deterministic time interval and common fresh U,
and use the elementary square triangle inequality. The resulting two
complete receiving deficits have unnormalized total at most C delta.
The observation mass is exactly T_1 P(E_ell), and so obeys the stated
exponential lower bound. No conditioned compensator is used to pay this
energy, and no source law is modified.

For ell=(log(1/delta))^-a with a sigma/(1+sigma)<1, the negative logarithm
of the mass is o(log(1/delta)). Hence normalization costs only a subpower
factor in delta and the error is delta^(1-o(1)). Every fixed polynomial
factor in 1/ell is affordable. This improves the earlier logarithmic-width
range in every dimension, while remaining weaker in d=1 than the separately
available linear-mass instantaneous near-meeting observation.

## Conclusion

The actual-law block probability, fixed-window kinetic proximity, and
same-clock receiving deficit statements survive the reconstruction.
Their remaining signed spatial comparison is still unproved. A small
position separation and paid source deficits do not by themselves bound
the original receiving collision flux or resolve the target.
