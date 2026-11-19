# Root audit: diagonal endpoint tilt and the fine-floor comparison

Date: 19 November 2026 UTC. Reviewer: `/root`.

Read the complete DTC32 note
`notes/alternative_diagonal_endpoint_tilt_and_osgood_floor.md`, blob
`bf6979c40926628fab74874d5d7a3b9e9b7f30ca`, against the already reviewed
RMO32, NQF/HLS/HLC, CPB, RHI and native fine-floor inputs.

**Verdict: NO_GAP_FOUND in its expressly scoped claims.** No native
optimizer saturation, actual-history obstruction or target refutation
is proved.

The diagonal tilt evaluates each causal phase mark as `R s w_1`.
Changing variables `w=s^(1/sigma)u` therefore gives exactly
`C_diag=(sigma/(1+sigma))*int_0^R F(y)dy/y`. In the endpoint identity,
the two tilted score components combine to
`((1+sigma)/sigma)R(x_1+v_1)`. The factors cancel and yield
`J(z_R)=tF(R)+o(tF(R))`, while the rate is
`I_R=(sigma/(1+sigma))tF(R)+o(tF(R))`. The higher logarithmic derivative
bounds and saddlepoint Fourier bounds justify the radius-1/R balls
with logarithmic probability `-I_R+O(R)`; the corresponding J variation
is negligible. Thus the necessary GENERIC endpoint coefficient is at
least `(1+sigma)/sigma`, with no assertion of its global optimality.

The freely smaller positive CPB selector tolerance is a change to the
actual fixed-stage experiment. The note reconstructs that law and its
source, rather than transferring its occupation. Likewise removing gray
killing means using the full true-box-stopped population; it does not
drop a receipt from an otherwise unchanged killed law. Neither change
removes the other native range/fidelity costs.

For the specified fine-face certificate, the original Holder modulus
requires `R_f<=C h_f^(-1/sigma) exp(-delta/alpha)`. This is a condition
of that certificate, not a necessary bound for every conceivable native
decoder. The radial tail lower bound follows by choosing the diagonal
saddle projection `t C_diag'(R)=2r`; its Euclidean norm exceeds r by a
fixed factor, and its rate is of order `r log r`. Consequently the
discarded-noise probability genuinely has the stated exponential scale.
Even at the least forced scalar coefficient, its logarithmic size is
smaller than `h_f^(-gamma)` by a strict power of h_f. Arbitrarily small
source error, no gray killing and slow corrections to the noise cutoff
do not change that comparison.

The important logical limit is retained: the actual optimized risk need
not be comparable from below to the discarded-noise probability. Better
loss behavior on far outputs or cancellation with the positive physical
reserve remains possible. DTC excludes only the displayed endpoint-only
Osgood plus discarded-noise certificate, not those possibilities.
