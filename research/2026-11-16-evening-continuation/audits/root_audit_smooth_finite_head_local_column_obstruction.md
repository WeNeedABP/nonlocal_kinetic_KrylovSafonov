# Root audit of smooth finite-head local column blowup

Date: 2026-11-16 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND at FSA26 v1's stated approximation scope.**
This is a separate written mathematical reconstruction, not formal
verification. The reviewer authored the underlying LPF and SBO notes;
their separate Fourier-worker audits are retained. The new finite-head
approximation and density argument were written by the Fourier worker.

Frozen candidate:
`notes/fourier_finite_head_smooth_approximations_preserve_local_column_blowup.md`,
`379ca34fa288ec0fe5920cc63a57d2788fab049b`.

## 1. The finite heads preserve every actual stable jump

The small-mark cutoff multiplies only the oscillatory perturbation.
Thus q_m=1 on the small core, rather than zero there. The large tail
is retained completely. For a fixed m the finitely many included
burst scales have finite M_j, the focal age on the perturbation
support is at least h_m, and |w| is at least delta_m. The rounding
estimate gives

    |M_j J_c(M_j a w)|<=c/(a|w|)+C M_j.

Multiplying by a gives the second phase-frequency component. Both
are bounded by one finite B_m. Disjoint burst intervals and cutoffs
in [0,1] keep the total cosine-mixture mass at most one.

On a fixed smooth test, evenness converts the small-mark error
to its paired second difference. The omitted weighted mark mass
is O(delta_m^(2-sigma)). Omitted complete bursts cost their total
time length; omitted focal ends cost at most C L_m h_m. All these
estimates are uniform over the phase point. The explicit example
L_m=m, delta_m=2^(-m), h_m=2^(-m)/m pays every term.

## 2. Positive time mollification and actual generator convergence

The mollifier is nonnegative and has mass one. It therefore preserves
the positive subprobability cosine representation, original evenness
and the same strict ellipticity interval. For each m, phase
derivatives are bounded by powers of B_m, and time derivatives
fall on the smooth mollifier. This gives finite global bounds
at every fixed derivative order. No mark smoothness is asserted.

For a fixed physical mark on the finite head and a fixed finite
phase grid, ordinary L1 translation continuity in time applies
to the bounded measurable coefficient. Its common B_m Lipschitz
bound extends this convergence to a compact phase supremum.
The head's finite Levy mass permits dominated integration in w.
Choosing the mollifier radius on successively larger compacts
therefore gives exactly the integrated local generator convergence
claimed in FSA3. Rounding discontinuities in time cause no gap.

Uniform stable upper bounds and evenness give path tightness and
one uniform p moment. At any subsequential Skorokhod limit, the
state path converges at almost every physical time. The limiting
test generator is continuous in state at each fixed time, by
dominated small/large mark splitting. Its time parameter is not
shifted in this argument. Localization and the integrated error
then pass the martingale problem, and the stated FMP uniqueness
identifies the limit with the one SBO law. Thus convergence of
the whole sequence, not merely one chosen subsequence, follows.

The spatial paths are continuous. Their characteristic functions
converge at every deterministic time, and the actual uniform
velocity p moment gives the same time-Hölder modulus on each
fixed frequency. Uniform convergence in time on a finite grid
is consequently legitimate. The grid is fixed before the
approximation index is chosen.

## 3. Exact positivity at the approximating stages

Each q_m is still a negative cosine mixture with positive weights.
The initial full phase transform is nonnegative everywhere. The
actual FMP equation and its norm-convergent positive series thus
give all-real-frequency nonnegativity for every approximant, not
only in the limiting law. This permits the same positive-definite
compact-cutoff argument if a quantitative finite-grid lower bound
is desired. FSA's qualitative divergence does not depend on a
uniform rate for that finite-grid convergence.

## 4. Finite-proposal density domination is valid despite feedback

The raw additive small-core driver has coefficient one and is
independent of a Poisson proposal process on |w|>delta_m of rate
Lambda I_m. One may take each proposal's auxiliary uniform mark
in [0,Lambda] and accept when it lies below q_m at the actual
pre-jump state. The head count K is Poisson with this deterministic
rate. This constructs the actual finite-head law recursively.

Condition on the initial point and all head proposal data. For
each of the at most 2^K acceptance patterns, the endpoint X_t
is the free integrated small-core endpoint plus the deterministic
accepted-jump displacement sum (t-s)w and initial ballistic shift.
The event on which this is the actual pattern is a measurable
subset of the raw core path space, so its endpoint sublaw is
dominated by that translated free law. No conditional independence
of the accepted pattern and the core is asserted or needed.

The truncated core exponent differs from the full stable exponent
by at most 2 I_m at each physical time. Its integrated spatial
characteristic function is therefore bounded by

    exp(2t I_m) exp[-t^(1+sigma)|k|^sigma/(1+sigma)].

This is integrable in k and gives the displayed free density bound.
After summing patterns, E 2^K=exp(Lambda I_m t) gives FSA5.
Heavy-tailed proposal marks only translate the free density and
do not affect its supremum estimate. Averaging over the same
fixed random source is likewise harmless.

Each positive-age spatial law therefore has a bounded density.
Mass one turns its L-infinity bound into a squared L2 bound,
finite after integration on every compact interval away from
time zero. Constants may diverge with I_m; this is stated and
is essential to consistency with the limiting obstruction.

## 5. Local lower semicontinuity gives divergence of finite norms

For a finite positive measure on an open space-time set D, the
supremum over compact smooth tests of

    2 int phi dmu - int_D phi^2

equals the squared L2 density norm when that norm is finite.
If the supremum were finite for any other measure, optimization
over scalar multiples would define a bounded L2 functional;
Riesz representation and agreement on smooth tests would supply
an L2 density. Hence the extended value is infinite otherwise.

Every fixed test functional passes through the actual occupation
convergence. The supremum is therefore lower semicontinuous.
SBO's infinite local norm at every neighborhood of (3/4,0) forces
liminf of the approximating squared norms to be infinite. Each
is individually finite by Section 4, so these are finite norms
diverging along the one deterministic approximation sequence.
The sequence and source do not depend on the later choice of
the fixed spatial ball or time neighborhood.

## 6. Scope after review

The obstruction survives uniformly bounded ellipticity and one
fixed smooth product source, even along rows smooth in all base
variables and time with finite perturbed mark activity at each
stage. Derivative and activity bounds are not uniform in the
sequence. The conclusion concerns actual adjoint spatial
occupation, not backward classical Holder estimates, a native
near-bit population, or a mass-zero difference of initial laws.
No target resolution is claimed.
