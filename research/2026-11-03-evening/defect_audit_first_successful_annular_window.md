# Independent audit of the actual first-success annular experiment

Date: 2026-11-03. Auditor: `/root/defect`.
Candidate: `comm_first_successful_actual_annular_window.md`,
frozen `715c3031a1debbc5c35b9dd35e296d39ec309258`.
This is the version including FSW4's independent random inspection and
paid endpoint receiving energy; the earlier version is superseded.

Verdict: **NO_GAP_FOUND** in the stated original-law clock, stopping,
residual and velocity-copy claims. No spatial-copy trace or cross-color
overlap has been proved by this construction. This is an internal
mathematical reconstruction, not formal verification.

## 1. Potential-clock augmentation and first success

The marks larger than delta R have finite intensity. Marking actual
jumps by an independent uniform coordinate below the current acceptance
boundary, and adding rejected proposals causally above it, produces the
deterministic marked compensator `a_R nu(dw)du dt`, `0<u<Lambda`.
The external proposal randomness is causal and does not reveal future
original data, so it preserves original martingale properties. The
total simple marked point process is Poisson relative to this enlarged
filtration; its future increments are independent of the full incoming
history, not merely of its own recorded past.

The two required marks lie in disjoint time subintervals. Hence their
success probability is the product of the two specified finite rates
times the no-other-mark exponential, without an extra factorial. The
identity `a_R h_R R^(-sigma)=1` makes it independent of R. The lower
u tags guarantee actual accepted jumps, while the absence of all other
potential marks removes every other actual jump larger than delta R.

The first successful BLOCK END is a stopping time. Its selected START
is not generally one. The geometric success probability follows from
the same conditional success probability at each deterministic block
start. Previous failures affect the incoming physical phase; the proof
correctly keeps that phase.

## 2. Original color and the safe anticipatory bound

For the nonnegative wrong color `C=C_0+N+B` in [0,1], optional sampling
at the capped successful end gives `E C_T<=m+s`. The bound is
unconditional and contains no inverse single-window success probability.

Writing B=B^+-B^- makes `C+B^-` a nonnegative submartingale with terminal
expectation at most m+s. Its maximal inequality implies the asserted
pathwise high-probability bound. Integrating that bound over thresholds
in (0,1) gives `D[1+log(1/D)]`, D=m+s, for any anticipatory selected
time. Thus the weaker incoming estimate is justified, and the stronger
stopping-time mean is not used at the selected start.

## 3. Why conditioning on the full successful clock is legitimate

Fix one deterministic block and its incoming history. Conditional
expectations of bounded functions of the whole future potential clock
are bounded martingales whose innovations occur only at potential-clock
jumps. The deterministic marked compensator gives the required
independence of unobserved future clock increments from the full current
filtration.

The compensated physical small-jump martingale has no simultaneous jumps
with this clock. It has no continuous martingale part either. Thus its
product with each bounded clock martingale has zero cross-variation and
is a martingale after the usual square-integrable localization. Apply
the same argument to its compensated square. This proves that initial
enlargement by the complete finite-block clock retains its martingale
and bracket identities. The small row may still depend on all actual
past large marks and small states; no independence of the small path
from that feedback is asserted.

The deterministic upper bracket bound is
`C a_R h_R (delta R)^(2-sigma)=C delta^(2-sigma)R^2`.
Conditional Doob and the exact transport integral give the velocity and
position errors at scales R and h_R R. The previous-failure event H_j
is measurable at the start of block j. Multiplying the conditional
estimate by H_j and the current success event, then summing, yields a
factor equal to the total successful mass. Conditioning on total
success cancels precisely that factor; no inverse p_delta is hidden.

The two ideal marks have their stated conditional densities and
independent separated times. The linear map from the pair of marks to
the ideal endpoint has determinant `|t_2-t_1|^d`, nonzero uniformly in
the scaled time window. This is an ideal-channel density assertion.
It is not a density assertion for the actual endpoint after the
arbitrary feedback in the smaller marks.

An independent nondegenerate Gaussian observation converts the coupled
mean-square discrepancy into colored joint-law total variation using
the Gaussian translation estimate in the scaled coordinates. The label,
selected time, and success subprobability mass are retained. No rough
classifier is tested at the ideal endpoint.

## 4. The random inspection really pays endpoint energy

The inspection variable theta_j is independent of the ENTIRE unchanged
physical path, the potential clock, and previous inspection variables.
It is revealed at the block start but is not read by the physical row.
The first successful inspection is consequently a stopping time in a
filtration that still preserves the original color martingale.

For endpoint energy, first drop the CURRENT success event:

    E[1_success G_T]
       <= sum_j E[H_j G_((j+theta_j)h_R)].

The variable theta_j is independent of both H_j and the physical path.
Uniform averaging on the last eighth of the block therefore gives the
factor `8/h_R`; dropping H_j in the resulting nonnegative integral
proves FSW10. Conditioning on the current success before this averaging
would not be justified, but the displayed proof does not do so.

The independent continuously distributed inspections avoid physical
jump times and any actual dt-null version set for G. Thus the actual
pre-jump energy convention survives selection. The pointwise lower-row
comparison `eta_R(dw)<=C h_R n_t(dw)` follows directly from
`h_R=R^sigma/a_R`. Applying it to the SAME selected subprobability
population and using c at the receiving velocity proves FSW12. The
first squared color error is bounded by its original stopping-time mean.
The Gaussian variant keeps its genuine outside-B_R tail.

## 5. Remaining scope

The selected population has a paid velocity-copy posterior risk and a
separate Gaussian-observed comparison with an ideal two-mark channel.
These two facts do not establish fidelity after the required spatial
blur. Nor do they identify the incoming distributions of two colors
after all failed windows. Both obligations are explicitly retained in
FSW. The construction can start on a deterministic later buffer with
the corresponding original budgets, but simply waiting for first
success near time zero would not create macroscopic cross-color
communication on its own.

Inherited inputs checked: the full original optional/maximal and
renewal conventions in `../2026-10-28/AUDIT.md`, frozen
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`; and the independently
audited MIL prescribed-window experiment. The new first-success and
independent-inspection calculations have been reconstructed above.
