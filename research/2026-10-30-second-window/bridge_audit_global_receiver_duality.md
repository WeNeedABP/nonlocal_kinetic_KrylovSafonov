# Audit of the global receiver value and finite scalar duality

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited corrected file: `geometry_global_receiver_value_and_scalar_duality.md`,
Git blob `47a4b69e4e73565da690647cb5b64b4820355a8b`.
Verdict: **NO GAP FOUND in the bounded-payoff global minimization,
receiver-classification, and exact finite-dimensional duality scope.**
The corrected construction uses full EXISTING actual laws and TRC's
MRP-martingale baseline; it no longer depends on the unsupported classical
ancient-profile premise or a finite small-mark cutoff. It also identifies
the unselected-channel conditional jump covariance for count-dependent
payoffs. Residual interiority/coercivity remains open.

## 1. Actual convex class and the common receiver cost

The class contains full EXISTING actual stable-row laws; it does not
assert existence for every Borel candidate row. Mixing such laws initially
and taking predictable conditional averages of their compensators retains
the structural interval, evenness and initial tagged distribution. The
separately retained J channel has the same deterministic compensator under
this operation. Thus the class
of augmented canonical laws is convex; an external mixture index need
not remain observable. Its uniform moment and path/control tightness
bounds use only the shared stable upper bound and initial moments.

For N=n, the pointwise telescoping identity is

    a_n=sum_(L>n)(a_(L-1)-a_L).

Tonelli therefore proves the displayed cost decomposition. With
`a_n=(n+1)^(-2)`, direct summation gives

    sum_(L>=1)(L+1)(a_(L-1)-a_L)=1+sum_(n>=0)a_n.

The corrected TRC baseline first-L estimate then yields O(alpha) cost,
using its actual field-martingale/source construction. Conversely, a_N>=L^(-2) on N<L gives GVR3
for every actual law, without any stopping or future conditioning.
The count's deterministic intensity gives the uniform Poisson tail
bound even though the physical future may depend on its past count.

The objective is bounded on a nonempty class, so an actual alpha^2
approximate minimizer exists by the definition of its infimum. Comparing
its objective with the actual baseline proves GVR4 with exactly the
2M payoff cost. No fixed-alpha compactness, objective continuity,
attainment, or local-selector optimality is required.

## 2. Receiver cost is sufficient for the spatial classifier

At bounded incoming velocity, the positive receiver density has the
usual compact lower bound. Changing receiving variable to a in B1 and
using GVR3 produces the L² count-cap factor in GVR5. There is no missing receiving ball, since the corrected class uses
full physical marks. The argument does not require a stopping-deficit
estimate under the optimizing law. The nearest-level-set classifier uses only the deterministic
original field's sharp spatial modulus. The discarded velocity and
count tails use the shared phase moment and deterministic count rate.
Taking L of order ell(s) and balancing the velocity radius gives the
stated `[ell(s)^2/s]^theta0` rate. For C_*=0 one may simply replace it
by any fixed positive upper bound when choosing the balancing radius.
All constants remain uniform for a bounded-payoff family of one fixed
amplitude, however its payoff complexity varies with alpha.

The existing full-law actual path/control compactness yields the
limiting structural row directly; no profile-generator or small-cutoff
error is used. OLU's
fixed-positive-noise tagged-density L1 passage then proves spatial
readability. This conclusion does not import the baseline's individual
cap, BV, or curvature estimates into a general optimizer; the note
correctly refrains from doing so.

## 3. Scalar residual payoffs and the flag clarification

For a compact smooth phase-time test, its FULL kinetic generator
includes the time derivative, transport term and symmetric collision
operator. All are bounded. Its actual test-martingale identity proves
GVR9, also with initially measurable tag indicators. Path convergence
at nonjump deterministic endpoints and bounded convergence of the
integrated smooth-test generator give the stated limiting scalar-forward
interpretation if the residuals vanish. The continuous U is not being
tested by a classical generator here.

For the separate finite-annulus identity GVR10, a bounded Doob
martingale on an arbitrary actual reference filtration need not have a
pure marked-point representation. The corrected note uses only its
predictable marked jump COVARIANCE. Disintegration at actual annular
jumps gives a predictable conditional increment xi, bounded by twice
the payoff norm. Continuous or orthogonal martingale parts have zero
predictable covariation with the relevant purely discontinuous
likelihood. Girsanov therefore gives the displayed drift integral.
The finite annulus and bounded increment make it integrable under the
changed law, so the expectation identity follows.

For a general payoff of the augmented count, selected and unselected
increments differ. Keeping the selected J intensity fixed changes only
the unselected intensity, from k-J to q-J. Thus xi is the unselected
conditional increment. The strict remaining lower intensity makes that
finite-annulus likelihood legitimate. A physical-path-only payoff under
a reference that ignores flags permits the simpler physical-mark
increment. No arbitrary full infinite-activity row change is asserted.

## 4. Exact finite duality and its actual limitation

The attainable (cost,residual) set is bounded and convex. Its Euclidean
closure is compact and convex and has the same infima for continuous
linear objectives. Finite-dimensional compact convex minimax therefore
gives exactly GVR11, because the dual of the l1 multiplier ball is
M times the infinity norm of the residual. Concavity, the alpha-Lipschitz
bound and existence of a maximizing multiplier follow immediately.

At an interior maximizing multiplier, zero lies in the superdifferential
of the concave value. This superdifferential is alpha times the convex
projection of the active minimizing face onto residual coordinates.
The face is already convex, so it contains a point with residual zero.
At that point the cost equals the value. Baseline comparison bounds it
by `(C_T+M)alpha`. Approximation of this closure point by actual laws can
simultaneously make its cost error and each residual error at most
alpha², proving the conditional finite-probe statement. This does not
assert actual attainment of the closure point.

Without interiority, the scalar law with zero residual can have only the
unscaled cost bound T q_J. Its comparison yields the stated insufficient
1/(alpha M) estimate. The segment diagnostic is exact: on the segment
between (alpha,1) and (1,0), the penalized objective has slope
`1-alpha(1+M)` toward residual zero, so for alpha<1/(1+M) its minimizer
has residual one. This is an obstruction to the proposed inference,
not to the original kinetic theorem. The two-state cap-sum example
likewise correctly isolates the distinction between a terminal sum
objective and two paid cap compensators.
