# Independent audit of positive-age full-tail short-slab pressure

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`, a separate
worker from the author. This is written mathematical reconstruction, not
formal verification.

CANDIDATE_VERSION: `root_positive_age_full_tail_pressure_decay.md`,
Git blob `a647e4ba5665a03d624542c73d6998209e75d812`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Read the frozen candidate completely;
read PTC, GSL, BCI, GCR and UCR completely at their stated hashes; additionally
read FCR's actual-law nonconcentration proof, rather than assuming that a
terminal density exists. Re-derived the stopping localization, rate balance,
and original-threshold matrix estimates independently.

SCOPE_CHECKED_AND_NOT_CHECKED: Scalar position/velocity; fixed positive
original age; fixed bounded deterministic selected channel; deterministic
common GSL slabs; same actual original and selected laws; unnormalized alive
mixtures; immutable binary fidelity stops with their stated clearance. The
review checks the new pressure mass decay and its same-chart matrix-product
consequences. It does not prove full Holder, arbitrary age-tag estimates,
macroscopic communication, favorable receiving work, or an original-P/EWR
current identification. The inherited actual-law existence and original
profile fidelity construction are retained as explicit source premises.

VERDICT: NO_GAP_FOUND in this stated auxiliary scope.

## APP1. Positive age is paid before the short-slab conditioning

PTC5 is an actual projection theorem for the ORIGINAL law: for terminal
position at elapsed time `u`, the focal clock is
`integral_0^u (u-r)^sigma dr=u^(1+sigma)/(1+sigma)`. Thus elapsed time at
least `t_*>0` supplies a structural positive operational time. Conditioning
on an initial immutable label preserves the predictable row bounds; it is
not future conditioning. PTC1 permits any initial scalar value or law.

GSL9 identifies the selected law at its left edge exactly as the original
label-conditioned law further conditioned on no selected source in `(a,s]`.
The latter event has probability `exp[-lambda_A(s-a)]`, independent of
the initial label. Hence its density is bounded by the fixed number
`exp[lambda_A(b-a)]`. The future first-source weighting, whose total density
is of order `1/h`, has already averaged to a constant at the left edge.
That factor is correctly NOT inserted into the left-edge small-ball bound.

PTC's exponent can be decreased to lie in `(0,min(1,sigma))`. The bound
`sup_y Q_i(|X_s-y|<=r)<=C r^beta` is therefore uniform over every deterministic
selected slab in the fixed interval. No density or absolute continuity of
`X_s` is inferred. FCR2's selected-jump escape proof and PTC3--4's annular
recursion support this conclusion without a Markov assumption.

## APP2. Conditional future potentials really survive a velocity exit

For `F'=g`, `0<=F<=1`, the exact product rule gives streaming term

    g(X-X') (V-V') [arctan(V)-arctan(V')] dt.

It is nonnegative. Both product endpoints are bounded. The original and
residual generators applied to arctan are bounded globally: small marks
use its global second-derivative bound and evenness, while large marks use
its boundedness. The selected pair has at most TWO distinguished jumps;
each actual arctan increment is bounded. Their total event count is used,
not a bound on the forced terminal hazard. Localization followed by Fatou
therefore gives the SAME conditional future bound after any product stopping
time, for arbitrary incoming velocities, positions and retained histories.

For the opposite-color linear clock, GCR2--4 first stop before the next
forced source, use an admissible residual extension solely to bound a
positive count, and restart from the TRUE postsource state. At most three
residual intervals occur. UCR's large-velocity first-change argument makes
that conditional count bound independent of the incoming velocity. The
pathwise area formula then gives the conditional bound for every normalized
nonnegative `g` supported in the fixed clearance tube. If fidelity death
has occurred, the remaining killed clock is zero. Neither law nor its future
is replaced in this count estimate.

Thus both PAP3 and PAP4 are valid at the actual first exit from a velocity
ball, including an immediate exit at the slab's left edge.

## APP3. Reconstructing the load-bearing localization

Fix `R` and the observation width first. Write `H=s+ell h`, and let `S_R`
be the first actual pair velocity exit, capped at H. The event

    E_R={|D_s|<=2R ell h+r_g}

belongs to the LEFT filtration. On its complement, bounded pre-exit
streaming prevents `D` from entering the support of g before `S_R`.
The prelimit clocks are continuous time integrals; the single exit time
adds no jump to either one. With `A_s=0`, pathwise

    A_(S_R) <= 1_(E_R) A_H.

The conditional future bound at s now gives

    E A_(S_R) <= C_A P(E_R).

At the genuine post-exit state, the same conditional bound gives

    E[A_H-A_(S_R)] <= C_A P(S_R<H).

This use of a FIRST exit is essential: merely multiplying a terminal
pressure bound by an ordinary high-velocity probability would not justify
the product estimate. GCR7 pays the displayed exit probability by
`C R^(-sigma)`, retaining the one bounded source mark and original full
tails. No first moment at sigma<=1 is required.

Independence of the two selected experiments at their actual left edge,
followed by either marginal's Frostman bound, gives

    P(E_R) <= C(2R ell h+r_g)^beta.

Alive restrictions are unnormalized submeasures of these products, so
their positivity can only decrease the estimated clocks. There is no
unpaid renormalization by a possibly small surviving mass.

Therefore, uniformly before observation removal,

    E A_H <= C[(Rh+r_g)^beta+R^(-sigma)].

Remove `r_g` first at fixed h, then choose
`R=max(R0,h^(-beta/(beta+sigma)))`. Both terms have order
`h^gamma`, `gamma=beta sigma/(beta+sigma)>0`. The finitely many larger h
are covered by an enlarged structural constant. This verifies the precise
cutoff order and the full-tail rate, not only a fixed-R estimate.

## APP4. Original-threshold binary algebra and observation order

For one observed alive measure, the two-sample covariance identity is exact:

    rho P_psi-j m_psi = (1/2) integral integral
       (v-w)(psi(v)-psi(w)) nu(dv)nu(dw).

The spatial convolution overlap gives the actual same-time pair clock
with `g_e=phi_e*check(phi_e)`. The nonnegative integrand justifies passing
from full populations to their genuine individually alive submeasures.

I also re-derived the ORIGINAL-threshold estimate, rather than silently
using BCI's moving bounded-readout threshold. If `v>w`, then

    |(w,v) intersect [-L,L]|
       <=(1+L^2) integral_w^v (1+z^2)^(-1) dz
       =(1+L^2)[psi(v)-psi(w)].

The average-tag term between the endpoints is therefore bounded after
threshold integration by `C_L (v-w)(psi(v)-psi(w))`; above both endpoints
its first component has the same bound over length at most `2L`. The
difference-tag term is bounded by `C_L |I-J||v-w|`. For a binary immutable
tag the latter is exactly the opposite-color clock to which PAP4 applies.
The same conclusion for the untagged current has no difference-tag term.
This proves PAP13 from PAP9--10 with the SAME law's N matrix.

Multiplication by a receiver profile of absolute value at most B on the
tested compact gives PAP14 by the triangle inequality; it uses no trace
or chain rule. The estimate for U is understood on that tested physical
position/threshold compact. A globally integrated version would require
the corresponding global bound on U; the candidate does not assume one.

At each fixed spatial width, local first transport moments are integrable
and smoothed densities are bounded. The products therefore pass in L1 on
compact base/threshold sets when a COMMON time observation is removed.
Then a diagonal on compact exhaustions is valid. This does not give a
uniform estimate for arbitrary cross-time smoothing or every jointly
smoothed approximation; the candidate expressly uses the lawful order.

The factor `det DS` from chart integration cancels its reciprocal in the
transformed pressure product. Thus this mass estimate pays the N-part of
the forward derivative, without an inferred bound on DS itself.

## APP5. Faces, free buffers and remaining interfaces

The prelimit proof estimates the whole actual slab. A limiting pressure
atom may sit at an edge, but its allocation to a physical trace is not
deduced. True source, death, threshold and restriction faces remain.
A bounded normalized cutoff does not enlarge the pressure mass; its
derivative creates a separate `1/h` term, as the candidate states.

For finitely many free endpoint extensions of length O(h), use their
actual endpoint velocities. On a bounded-velocity event the entire
extended pair remains within `O(Rh)` of its ORIGINAL left-edge separation.
A free relative path is affine and crosses each level at most once; its
monotone pressure is at most `2||psi||_infinity` and its linear crossing
clock at most one. The same left-encounter and exit decomposition applies,
including right buffers without incorrectly assuming a new fixed-density
bound for the selected terminal law.

ISSUES: No material gap found in the stated theorem. Its constants retain
positive age, the fixed source channel and K for the binary clearance.
The bound cannot be summed over O(1/h) slabs as a vanishing macroscopic
quantity, since gamma<1. It does not pay a source-age tag lacking binary
clearance, a new law's matrix product, ordinary/selected current exchange,
or a favorable signed receiving-log term.

MOST_FRAGILE_STEP_RECONSTRUCTED: APP3's left-measurable encounter event
plus conditional restart at the genuine first velocity exit. This is what
turns a bounded clock potential into a vanishing short-slab mass while
retaining all large-velocity tails.

## Exact source hashes

- PTC: `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
- FCR: `../2026-10-28-continuation/counter_bv_focal_rigidity.md`,
  `775a04e4550b65c10e010bb23cd901c08bf592b7`.
- GSL: `../2026-11-02-evening/trace_first_source_good_slab_fidelity.md`,
  `c31c759024c320ff67c7a42f009d2b4d97ddd1c7`.
- BCI: `../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
  `6df7a4e034721f2202fc7cced87ae58b2c8909b8`.
- GCR: `../2026-11-02-evening/copy_good_slab_crossing_restart_and_caps.md`,
  `72799dea76fafcb9f7b5ecb7fc4a7c8cc463beef`.
- UCR: `../2026-11-02-evening/root_uniform_crossing_restart_without_velocity_stop.md`,
  `ef151b6dc274e24aa4acc1c7bd1acc4ced13b291`.

All six source hashes and the candidate hash were recomputed from the
actual local bytes. No result was certified from a summary alone.
