# Independent audit of the actual-law Hadamard obstruction

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_actual_law_hadamard_obstruction.md`, blob
`6feda55220e1e56fe0c65e2bfe8a53c0cb861296`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written reconstruction
of DHO1--DHO6, with the complete local TBI construction and balanced-Hadamard
argument read. This is an analytic audit, without a formal proof assistant or
numerical test. The final source explicitly states joint measurability of the
angular and deterministic fields and strong measurability of Hilbert factors.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The construction of a sequence of actual
kinetic laws, fixed smooth initial density, positive-time absolute continuity,
uniform moments, conditional short-time row probabilities, and lower bound
against every stated angular/deterministic/bounded-Hilbert decomposition. The
conclusion is a uniform approximation obstruction at fixed factor norm. No
classical solution or sharp-failure law is constructed; the original Holder
target and any theorem about that special failure-law class remain outside
this result.

**VERDICT: NO_GAP_FOUND** within this scope.

## Exact law and initial data

One can first fix a small positive `a`, for example `1/(16 sqrt(d))`, and a
smooth product bump supported in `[-2a,2a]^d`, positive on `[-a,a]^d`.
Its first marginal has a fixed positive lower bound `q_*` on `[-a,a]`.
A separate smooth velocity bump supported in `B_(1/8)` gives the same
initial product density for every matrix order and logarithmic window.
No derivative or density bound depending on `N` has been introduced.

For each finite `L_N`, `delta_N=exp(-L_N)>0`. The multiplier equals the
fixed value `lambda` below this cutoff and is Borel and increment-even
everywhere, with values in `[lambda,Lambda]`. TBI therefore applies
literally: use additive truncated `lambda`-stable noise below `delta_N`
and an independent Poisson proposal measure of intensity `Lambda nu`
above it. The proposal count is finite on bounded time intervals for
each `N,L_N`; its rate need not be bounded along the sequence.

Acceptance is a Borel function of the preproposal state and the uniform
mark. The position is continuous, and the coefficient has no velocity
dependence, so its displayed current-row value agrees with the predictable
compensator value up to the irrelevant jump-time convention. Evenness
cancels all finite-annulus first moments. The resulting law is conservative,
has no continuous velocity martingale, and has zero symmetric-truncation
velocity drift.

For completeness, the TBI endpoint-density argument conditions on the finite
proposal skeleton, including proposed increments and uniform marks, rather
than separately conditioning on accept/reject outcomes. This skeleton is
independent of the additive baseline. Its last time before a fixed `t>0`
is almost surely strictly before `t`. The remaining baseline increment
has positive age and the truncated kinetic Fourier bound gives a smooth
phase density, conditional on every past state. Thus each law has phase
absolute continuity at every deterministic positive time. Neither a uniform
density norm nor a rough-coefficient Markov uniqueness result is needed.

## Most fragile dynamic step: a conditional estimate uniform in the cutoff

Fix a threshold `r>0` independent of `N,L_N`, for instance `r=1/2`.
The compensator bound `k<=Lambda` gives, conditionally on `F_0`,

    E[number of jumps with |Delta V|>r before tau | F_0]
       <= Lambda tau integral_(|w|>r) nu(dw) <= C tau.

The compensated jumps of size at most `r` form an `L2` martingale `M` with

    E[|M_tau|^2 | F_0]
       <= Lambda tau integral_(|w|<=r)|w|^2 nu(dw) <= C tau.

Conditional Doob follows either from its ordinary proof under the
conditional law or by applying the maximal inequality after multiplying
the martingale by indicators in `F_0`. No independence of future accepted
jumps from the initial state is used. On the event of no jump larger than
`r`, evenness and zero drift identify `V-V_0` with `M`. A union bound
therefore proves DHO4.1 with one structural constant `C_0`.

The same argument at thresholds `u>=1`, splitting jumps at `u/2`, gives
a uniform `C u^(-sigma)` tail for `sup_(t<=1)|V_t-V_0|`. Integrating that
tail yields the stated maximal beta moment for `beta<min(1,sigma)`.
The position bound follows from `X_t=X_0+integral_0^t V_s ds` and the
fixed compact initial data. These constants depend on the full stable
upper bound, not on the microscopic cutoff or the proposal rate.

Every central half row interval has initial mass at least `p_*/m`, where
`p_*=q_*a`. Its distance to the row boundary is `ell_N/4`. On the good
event `sup_(t<=tau_N)|V_t-V_0|<=1`, the velocity is less than `2`, so
the position displacement is at most `2 tau_N`. With
`tau_N=theta ell_N` and `theta<=1/16`, this is at most `ell_N/8`.
The second restriction `C_0 theta(2a)<=1/4` makes the conditional good
probability at least `3/4`, uniformly over all initial points. Integrating
this conditional statement on each central-half initial event yields

    P_N(X_t^1 in I_i) >= (3p_*/4)/m = beta0/m

for every deterministic `0<=t<=tau_N`. The event retains its original
row throughout that whole interval. This proves a bound for the actual
current-row distribution, not just its initial approximation.

## Actual-row averaging and the exact error normalization

Fix one allowed decomposition and a deterministic time at which its
measurable fields are defined. The row probabilities are positive. Strong
measurability, separability and the uniform norm bounds give Bochner
conditional means

    b_i=E[b_t | X_t^1 in I_i],  ||b_i||<=M_b.

With `W=omega L_N`, let `C_j` be the normalized average of the deterministic
increment factor over radial cell `j` and the full sphere. Then
`||C_j||<=M_C`. The product average of the Hilbert pairing is exactly
`<b_i,C_j>`: deterministic dependence of `C(t,w)` on time and increment
is essential here. Entire-past dependence of `b_t` causes no difficulty.

The angular field averages to a row constant because it has no radial
variable. The deterministic field averages to a column constant. The
kernel on this row and cell equals `a0+c S_ij` exactly. Thus DHO5.1 is
an exact matrix identity with both reference terms uncharged.

If `D_t` is the actual expected squared remainder integrated over the
full logarithmic window, Jensen with the row probability `w_i` gives

    |E_ij|^2 <= m/(w_i W)
       E[1_(row i) integral_(cell j)|e_t(w)|^2 dmu_log(w)].

Since `w_i>=beta0/m`, summing over disjoint selected row events and
all radial cells yields

    ||E||_F^2 <= m^2 D_t/(beta0 W).

The selected rows need not cover the entire phase law: their contribution
is bounded by the total nonnegative error, in the correct direction.
This is the precise origin of the factor `beta0` in the lower bound.

## Matrix duality and integrated divergence

For `m=2N`, the balanced Hadamard matrix has zero row and column sums,
`||S||_F=m`, and `||S||_op=2 sqrt(N)`. If
`Q_ij=<b_i,C_j>`, the two finite-row Hilbert--Schmidt operators give

    ||Q||_* <= (sum_i||b_i||^2)^(1/2)
               (sum_j||C_j||^2)^(1/2) <= mR.

This estimate is independent of the Hilbert-space dimension. Pairing
the exact matrix identity with `S` cancels the constant and both free
reference terms. Hence

    c m^2 <= 2 sqrt(N)mR + m||E||_F,
    c <= R/sqrt(N) + sqrt(D_t/(beta0 omega L_N)).

The positive-part square gives DHO1.1. The exceptional deterministic-time
set may depend on the candidate decomposition; the conclusion quantifies
over each such decomposition and does not require a single universal
null set. Tonelli and integration on `[0,tau_N]` give DHO1.3 since the
full small-increment error dominates this one radial window.

The choice `L_N=tau_N^(-2)` is made for the coefficient sequence
independently of any subsequently fixed finite `R`. For all sufficiently
large powers of two `N`, `R/sqrt(N)<=c/2`, so the lower bound is at least

    (beta0 omega c^2/4) tau_N L_N
      = (beta0 omega c^2/4)/tau_N -> infinity.

Every cutoff is positive for every finite `N`, even though the resulting
finite proposal rate grows rapidly. This growth does not invalidate
existence, the row estimate, or the uniform moments.

## Scope and remaining hypotheses

The proof requires `lambda<Lambda` to have a positive obstruction
amplitude, a deterministic shared increment factor, bounded factor norms,
and the explicit measurability conventions. It permits arbitrary bounded
angular and deterministic reference fields, arbitrary separable Hilbert
spaces, and time-, window-, and history-dependent physical factors.

The conclusion is about a sequence of coefficients and actual laws. It
does not claim a single fixed coefficient with the same dynamic divergence.
It also does not rule out a factor norm increasing with `N`, or membership
in a sufficient regularity class at an unknown existential threshold.

Most importantly, these laws have not been shown to have LSP's continuous
near-binary color, sharp anchors, small full color energy/source, or
nontrivial conserved-tag package. The obstruction establishes that the
listed generic probabilistic properties alone cannot supply a uniform
square-Dini approximation budget at fixed factor complexity. It is not a
coefficient-based counterexample to the classical Holder estimate, and
it supplies no bounded classical solution violating that estimate.

No material gap or required mathematical repair was found in DHO1--DHO6.
The final explicit measurability assumptions remove the only statement
precision issue identified during review.
