# Second complete review of the affine-phase occupation theorem

Review date: 2026-10-24. Complete frozen source reviewed:
`affine_phase_occupation.md`, Git blob
`71593f11664fcca8abe8ee32dc977b33d26ca108`.
The source was not edited during this review.

**Verdict: NO_GAP_FOUND for APO1--APO6 in the exact one-affine-phase,
one-dimensional, custom-cutoff scope stated in the source.** The result
is not uniform occupation for arbitrary dependence on both t and x,
and the source correctly leaves its PDE Holder consequence to a separate
interface.

## APO1: generalized Fourier cancellation and joint density

The reviewer reread complete SHF1--SHF6 and the scalar coupling input,
including SCP1's explicitly allowed deterministic additive excess.
For a common coefficient c below delta, the decomposition into a full
ell-stable baseline, common excess (c-ell) below delta, and the finite
positive remainder above delta is exact. The common excess is coupled
synchronously and changes no difference estimate.

A monotone global bi-Lipschitz b is onto. The two amplitudes solving
b(v0+A_pm)-b(v0)=+/-pi have uniform nonzero lower and upper bounds.
Their two-jump skeletons therefore have uniformly positive steering
probability. Conditioning on all large proposals preserves the centered
small-jump martingale and its uniform squared-maximum bound. The
nonlinear accumulated phase error is at most M times the velocity error.
The subsequent coalescing coupling pays a further phase error at most
M H sup|V-V'|. The equal-mass restriction, complex cancellation and
arbitrary-terminal-function conclusion are exactly the checked SHF
argument. Scaling replaces b by [b(v0+r z)-b(v0)]/r, which retains both
bi-Lipschitz constants without a differentiability or Taylor assumption.
This proves the uniform Fourier operator estimate and projected density.

For joint density, the velocity endpoint is absolutely continuous after
conditioning on the entire finite residual proposal configuration: the
last PROPOSED time, with the stated convention when there are none,
leaves an independent stable-containing additive velocity increment.
Disintegrating (Z,V) over its absolutely continuous V marginal gives
the jointly measurable Fourier density q(xi,v). Its L1(v) norm is the
complex Fourier measure's total variation, bounded by the operator norm.
The integrable exponential bound allows Fourier inversion and Fubini.
Scalar uniqueness on rectangles identifies the resulting density with
the original law, including its positivity. No first moment of V or
uniform joint-density bound is required.

## APO2--APO3: one actual custom process and its exact band clocks

The dyadic formula gives lambda/2<=a0<=lambda at every velocity, and
the declared boundary/zero conventions are Borel. The operational-time
baseline has full stable density nu. The additional proposal intensity
(A-a0)/a0 above delta is nonnegative and bounded by 2Lambda/lambda,
so its recursion has finite activity on every bounded operational
interval. The positive clock has derivative between 1/lambda and
2/lambda. It is continuous, strictly increasing, invertible, and bounded
relative to physical time. Consequently the construction is measurable,
nonexplosive and strong Markov in the augmented state. Substitution in
the operational-time bounded-test Dynkin formula gives exactly the
physical coefficient a0 below delta and A above delta.

This construction is essential: a constant small-jump coefficient in
the original physical time would NOT remain constant after the phase
clock. The source repairs that interface by using its single fixed a0,
and does not assert occupation for the original constant-cutoff family.

On a geometric band the increasing clock has derivative |a+bv|, and
its operational-time derivative is exactly 1/c_J. Thus the band law is
a deterministic linear reparametrization of the already constructed
stable/proposal recursion until exit. The transformed coefficient
depends on q,v,w alone, its coefficient below delta is constant c_J,
and its bounds are those displayed. The transport derivative is
epsilon/(a+bv)^2. Affine continuation from the finite band endpoints
therefore supplies the claimed global monotone bi-Lipschitz extension.
The killed laws agree by their concrete recursions; no rough limiting
martingale-problem uniqueness is invoked. Inverse rotation gives the
positive physical clock and the unit Jacobian exactly.

## APO4--APO5: excursion counting and the uniform modulus

For entrance into I and exit from J, a completed interval without a
jump larger than eta/4 has a small-martingale displacement at least eta.
The intervals are disjoint. Stopped martingale isometry bounds the sum
of their squared increments by the total expected bracket; restricting
to the no-large-jump intervals only decreases this nonnegative sum.
Other intervals are charged to disjoint larger jumps, whose compensator
is bounded by C T eta^(-sigma). The unfinished interval costs at most
one. This proves the stated count and rules out infinitely many counted
intervals. Symmetric annular compensators vanish; no expectation of an
untruncated large-jump absolute size is used.

On each excursion the first h units of band clock cost at most h/d.
Thereafter the conditional z density is at most C_J h^(-Q), while
physical time has weight at most 1/d. The rotated receiving set has
the original area even after the random entrance translation. Its
full q integral is bounded by that area. Summing the conditional costs
therefore costs E N, with no unproved endpoint-density assertion at a
fixed physical time.

TVB explicitly permits any actual law with the bounded-test Dynkin
formula, so it applies to APO2 with the fixed constants lambda/2,Lambda.
The resonance width estimate is uniform in the normalized covector.
Away from resonance only O(1+|log r|) bands meet the bounded comparison
velocity range; their widths and transformed constants have the stated
uniform bounds. Removing eta-neighborhoods of their endpoints costs
at most C N_r eta^kappa. The remaining times are covered by the counted
excursions. The sequential choices r, eta, h, |E| prove a true modulus
for the SAME preselected a0 and every offset. No quantitative power of
that modulus is claimed.

## APO6: joint occupation, source representatives, and class closure

The countable open bands omit only countably many velocity levels,
which have zero occupation by TVB. Exhausting each band by closed inner
intervals and their separated excursions covers every occupied time
except the velocity path's countable discontinuities and interval
endpoints. On each excursion, conditional joint (z,V) density at
positive q, Tonelli, the bounded physical-clock weight and the linear
coordinate change imply zero occupation of every dt dx dv null set.
Countable union proves the needed qualitative joint occupation result.
The b=0 case has a constant physical clock and the ordinary additive
kinetic last-proposal density argument. Thus essential source bounds
can be integrated from every deterministic start.

Evenness and the local C2 velocity bound give the displayed
O(delta^(2-sigma)) operator error on compact comparison bases. The
constant is allowed to depend on the fixed classical test, while all
occupation constants are uniform in delta. The error is sent to zero
after the comparison, not treated as a uniform kernel approximation.

Substitution of a kinetic affine transformation into at+bx gives another
nonzero affine spacetime phase. Its constant and nonzero factor are
absorbed into A. In particular the geometric cutoff family is compatible
with positive multiplication of the transport covector: multiplication
by c>0 shifts log_rho|ell| by log_rho c, which is absorbed into the
offset modulo one; the corresponding integer shift cancels between
numerator and denominator of a0. Absolute values handle sign changes.
This verifies the role of uniformity over all offsets and normalized
covectors without asserting that arbitrary two-variable coefficients
have the one-phase structure.

## Provenance and exact limitations

This reviewer read the whole frozen source and the load-bearing SHF,
SCP and TVB dependencies. Before freezing, the reviewer checked the
nonlinear Fourier mechanism, flagged the constant-small-jump clock
problem, and discussed the author's/root's geometric-clock repair.
The author's child separately checked APO1 and proposed the convenient
disintegration proof of joint density. This report is a separate whole
reconstruction with that shared context, not a blind review or formal
certification. Another worker is providing an independent whole report.

No full-target claim, no arbitrary rough limiting process, and no
cutoff-uniform joint-density bound are included in this verdict.
