# Independent audit of the passive-tail feedback construction

Date: 20 November 2026. Reviewer: `/root`.
Candidate: PTS34,
`../notes/mollification_passive_tail_drift_preserving_selector.md`,
frozen Git blob **1f42952965916a45d0d37cd245a8e80580bb04c9**.

**Verdict: NO_GAP_FOUND in the exact finite-stage objective and dual,
the actual positive-renewal law, and the stated native-budget
reconstruction. The parallel-curvature positivity criterion remains
unproved.**

I read the complete candidate and the exact complete ODP32 source
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and audit
**4d77393a6e47ee354cca60ccb995266238744f68** at this use point.
The complete TQB, TNF, QFF and full native source-provenance argument
were also checked in this run. I independently reconstructed the new
passive-posterior stability and positive mild equation below.

## Objective and constrained optimization

For a common deterministic row, backprojecting the quadratic
receiving-minus-sending tests gives exactly the original source
conditional probabilities r_i=dM_i/dM, not the observed pi_h.
Evenness then gives the paired second difference and factor one
half in P6. The reserved baseline lambda_b is a fixed coefficient,
so optimizing q-k_* changes the objective by precisely the ODP
linear functional. The source constraint is pointwise in (t,z).

The original k_* is strictly inside the enlarged structural interval.
Its two margins prove coercivity of the scalar dual when a is
nonzero, and the tie-set interpolation makes the constraint exact.
This proves P8--10 on the same candidate marginal. If c is parallel
to a, its control gain really is zero. The remaining original-row
term is not assigned a sign. The projection in the fixed weighted
Hilbert space has the stated Lipschitz and penalty estimates; its
feasible convex set is independent of the candidate posterior.

## The nonlinear rate map is genuinely Lipschitz in total variation

On positive densities m,n, expanding n m_i/m-n_i gives P13. On
the zero set of m, its right side dominates n for either fixed
probability-vector choice. There is no lower bound on the raw
source density in this calculation.

At fixed e>0, compact output support and positive padding, the
observed tests are uniformly Lipschitz in the input total variation.
Thus each D_i is uniformly bounded, and its change is bounded
linearly by the total variation distance. Pointwise in z,

    c_M-c_N=sum_i r_i^M(D_i^M-D_i^N)
                      +sum_i(r_i^M-r_i^N)D_i^N.

The L2 mark estimate for the projection followed by mark-space
Cauchy--Schwarz therefore bounds the integral of the row difference
by a fixed constant times the output distance plus the POINTWISE
posterior difference. Integrating with N and using P13 proves P15
linearly, rather than with an unwanted square root.

Splitting each rate measure as in P16 then controls its gain and
loss pushforwards. Thus the proposal operator is Lipschitz on
bounded nonnegative L1 density pairs, with a finite constant at
these fixed regularizations. Its time and state dependence is Borel
by the original scalar projection construction and the measurable
density ratios. At t=0 the row may be defined arbitrarily on the
initial atoms; a single time has no proposal or drift mass.

## Positivity, original cohorts and the actual common row

The accepted excess q-ell is between zero and Lambda on the finite
annulus. Uniformization at L0=Lambda nu(A) makes N(M)+L0 M
componentwise nonnegative. The displayed mild map preserves
the fixed cohort masses, and Picard contraction on short intervals
followed by iteration supplies a nonnegative solution. L1 flows on
positive times suffice; no strong TV continuity of an atomic initial
measure is assumed. The nonzero baseline term has a strictly
positive phase density at every positive time.

After freezing the resulting deterministic flow, the bounded
annular excess is realized by ordinary finite-rate interlacing with
the full constant-ell kinetic baseline. The same mild equation and
its uniqueness identify the constructed law's actual entrance
cohorts with that flow. The immutable label is not an extra random
input to acceptance. This is an actual new law, not a change of
an old law's coefficient inside an already computed estimate.

## Native source, exits and removal of finite regularizations

The equality constraint cancels the original W drift on the
annulus. Its exterior discrepancy is exactly the fixed-stage
classical small-mark second-derivative bound plus the full bounded
large-mark receiving bound. The barrier inequalities hold for the
entire enlarged structural row interval. Hence the own-height
source, genuine stop, literal exit, and native fine-face inputs
are re-established on this law. The normalized structural barrier
source A remains present; P19 does not assert that it vanishes.

The finite tail integral is uniformly dominated at fixed positive
ages, so expanding the control annulus removes its objective
debt. The source-box debt is bounded by the separately paid exit
probability. For the output cutoff, uniform upper-row tightness,
fixed-age observer tightness and the finite tail receiver measure
give uniform tightness of both gain and loss measures. Bounded
quadratic tests then pay the removed output mass.

On each remaining output compact, every actual cohort has a fixed
fraction of its mass in a common source compact, uniformly over
these laws. The positive continuous K_h, h in [e,H], therefore
gives a lower bound for each unpadded observed density. Padding
can be removed uniformly even while its own constructed law
changes. This is stronger than, and does not rely on, a
fixed-law dominated-convergence argument. All finite constants
are allowed to diverge after the classical stage; the original
j-first parameter order is retained.

The candidate uses the fixed age interval [e,H] at each physical
time, matching the rectangular TQB/TNF objective. A shrinking-wedge
application must instead declare its time-dependent upper age H_t
in P5 before constructing the law. The same finite-stage argument
is available, but optimizing the fixed rectangle alone must not be
claimed to optimize a different wedge for free.

The construction and exact criterion are valid. They leave the
stated native parallel-curvature payment as a mathematical
obligation and do not complete the target theorem.
