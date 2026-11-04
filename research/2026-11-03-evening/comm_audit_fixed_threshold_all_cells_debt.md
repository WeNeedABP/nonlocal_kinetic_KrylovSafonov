# Independent audit of fixed-threshold and all-cell crossing debts

Date: 2026-11-04. Auditor: `/root/communication2`.

Exact sources read in full and audited:

- CTD, `counter_fixed_threshold_variation_debt.md`,
  **`9c07d197c99b88d5134e30452b00a9d706be98d2`**.
- MCD, `counter_all_cells_fixed_amplitude_debt.md`,
  **`46da6108e81f64363a25ed307fab56c3e7a34a2a`**.
- OJD, `root_one_jump_spatial_domination.md`,
  **`1ae2662f9af83a633d39a78b2e6177c4411e6ba3`**.

Verdict: **NO_GAP_FOUND within their explicit auxiliary scope.** The
combination gives the denominator 1+sigma for the unweighted temporal
debt and for complete middle-band crossings. It does not provide their
upper bound or resolve the unrestricted target.

## 1. Supporting inputs and their exact scope

TVD and VPD were read completely during the preceding audit, and the
TVD receipt is `comm_audit_temporal_variation_debt.md`, frozen
`0e6a8cb7215ab5531d661d68faeb5e5241979075`. That receipt reconstructs
the exact OSD source `40a62e217e9118f54d889d1f7dd9528051782d2c` and
the original OLU receiver/count/moment rate from
`dff516979027fa63cb85d0d789f7e5fd17514f06`.

For the present spatial threshold claim I also read the full TFS
source, `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
frozen `4485189182ba4780faeb435e6d169f94bf32ab90`. Its quantitative
input is precisely a tagged phase-ball probability
c exp(-C r^(-gamma)), gamma=2sigma/(2-sigma), uniformly for positive
buffered deterministic times and compact targets. It is not an
endpoint density assertion. CTD retains this stretched-exponential
loss. The already audited selected-skeleton input used in TFS remains
an explicit inherited premise; CTD does not replace it by a new
independence assertion.

AHB3 was reread at exact source
`1f03dfed40ed048469ae409ca9921d6bc36be82c`. Its pointwise two-anchor
range inequality gives an O(alpha) clipping error on each fixed
compact time-space-velocity region. That is the precise uniform
error used in CTD5.

## 2. Threshold counting and robustness

If a cell has oscillation greater than 2 eta, it contains an ordered
pair with value change greater than 2 eta. Concatenating these pairs
from disjoint consecutive cells, and removing duplicate endpoints,
leaves each pair as an increment of one partition. Each contributes
more than eta to TV^eta. Thus the number of such cells is at most
TV^eta/eta. This does not assume finite ordinary variation.

For eta=1/16, choosing more than 16 TV^eta cells supplies a cell of
oscillation at most 1/8. One bit then has deficit at least 1/4
throughout that cell. The spatial TFS argument and the temporal OSD
argument therefore apply exactly as CTD states. Rational evaluations
of the continuous sections give the required measurable cell sets.

The uniform perturbation inequality is also exact. If
||g-h||_infinity<=epsilon, then

\[
 (|\Delta g|-\eta-2\varepsilon)_+
                         \le(|\Delta h|-\eta)_+.
\]

Taking sums and suprema over the same partitions yields CTD7. If
2 epsilon<=eta/2, monotonicity in the truncation threshold gives
TV^(eta/2)(h)>=TV^eta(g). AHB's compact O(alpha) error therefore
permits the claimed transfer from the clipped average to the
unclipped average at a fixed positive threshold.

For any fixed nonnegative smooth compact velocity weight of integral
one, the OLU finite receiver channel has a uniform lower density on
that weight's compact support when the source velocity is bounded.
The same receiver/count/moment proof consequently gives the same
deficit exponent, with constants depending on that fixed weight.
No new weighted physical law is required.

## 3. All-cell multiplicity and its exponent

In MCD's abstract setting write A for the integrated temporal
TV^(1/16). On G={TV^(1/16)<=2A/|B|}, which has measure at least
|B|/2, the number of cells with oscillation greater than 1/8 is
at most 32A/|B|. With N=1+ceil(64A/|B|), this is strictly less
than N/2. Therefore every x in G can be used in at least N/2 cells.

The measurable wrong-tag sets need be disjoint only within a fixed
time cell. Across cells they can and should overlap spatially. Their
summed Lebesgue measure is at least N|G|/2. The corresponding pieces
of the actual deficit are disjoint in time and tag. Hence the
short-interval input mu_i(H x E)>=c_0 |H|^p |E| gives

\[
 e\ge(c_0/4)(|J|/N)^p\sum_{j,i}|E_{j,i}|
       \ge c N^{1-p}\ge c'(1+A)^{-(p-1)}.
\]

This checks the complete one-power improvement. Counting only one
cell per spatial point would incorrectly lose the retained factor N.

The direct full-crossing formulation also checks. In any cell not
containing both levels 1/4 and 3/4, at least one tag has deficit at
least 1/4 throughout. The total bad-cell measure is therefore at most
C e N^p. The good-cell measure is at least N|B|-C e N^p. Each good
cell supplies one ordered complete crossing, and pairs from distinct
cells concatenate. Taking N a sufficiently small fixed multiple of
e^(-1/(p-1)) proves the claimed lower crossing count.

Measurability of that count is valid. Under uniform convergence of
continuous time sections, a fixed finite sequence of crossing pairs
has a subsequence of compact endpoint tuples. The separated endpoint
levels prevent the two endpoints of a pair from coalescing; ordering
between successive pairs is closed. Thus the condition of at least
k crossings is closed in C(J). The jointly Borel, continuous-section
map into C(J) is Borel. The integral of the crossing count is therefore
well defined. The e=0 case follows by letting N increase without bound.

## 4. Independent reconstruction of the one-jump improvement

OJD records original large marks with a sign chosen by the side of
the incoming position containing at least half the tested set's
Lebesgue mass. The cumulative mass function is continuous, so this
sign is Borel. Since X is continuous and adapted, its incoming sign
is predictable. The chosen annular channel has the stated uniform
lower rate c_sel L^(-sigma) at every history.

The probability of one selected large jump during the first half
and no other large jump is bounded below by integrating its selected
intensity, with the pre-jump and post-jump survival probabilities each
bounded through the actual upper hazard. This gives
(c_sel/2)h L^(-sigma) exp(-Qh). It does not reinterpret a future
survival indicator as a predictable intensity.

The compensated small component has conditional failure probability
at most C h eta^(2-sigma)L^(-sigma). Choosing eta first and then
L=C_0/h permits its subtraction from this SINGLE rare-event
probability. All coefficient and filtration assumptions are retained.

With C_0 as in OJD10, the prejump speed is at most L/4 and the
position at the jump has magnitude at most R+C_0/8. After the jump,
the chosen-direction speed lies between L/2 and 3L for at least
h/2. The final point passes the corresponding end of B. That
monotone segment covers at least half the tested Lebesgue mass and
contributes at least |E intersect B|/(6L) to occupation. Multiplying
by the successful-event probability gives the exact exponent

\[
                         h L^{-1-\sigma}=C h^{2+\sigma}.
\]

The witnessing event is allowed to depend on the tested Borel set;
the asserted inequality is separately valid for every such set on
the unchanged original law. No common path event covering all B is
claimed or needed.

The generic sharpness calculation is valid as well. Starting with
zero velocity a fixed positive distance from a tested interval,
entry before h forces sup|V|>=c/h. Splitting the full jumps at
size c/(2h), and paying the remaining martingale by its truncated
second moment, bounds that probability by C h^(1+sigma). Multiplying
by the maximum occupation duration h gives C h^(2+sigma).

Uniform positive moments of the two tagged original populations
give one compact phase event with mass at least p_*/2 at every
deterministic restart. Thus OJD supplies MCD's input with p=2+sigma.

## 5. Audited combined consequence and limitation

Combining these exact sources gives, on every fixed interior rectangle,

\[
 A_{1/16}^{t}\ge c e^{-1/(1+\sigma)}-C,
 \qquad
 \int_B C(m(\cdot,x);J)dx\ge c e^{-1/(1+\sigma)}-C.
\]

For the original OLU deficit bound
e<=C[alpha log(2/alpha)]^theta, theta=beta/(1+sigma+beta), the
two lower bounds consequently have exponent theta/(1+sigma).
The fixed-threshold spatial debt retains its separate logarithmic
power (2-sigma)/(2sigma).

These debts concern full fixed-amplitude changes of the same faithful
proxy. The resonant-tail calibration's arbitrarily small oscillations
do not supply them. Conversely, none of the audited arguments gives
an upper bound on their number or amplitude from the unrestricted
kinetic equation. The central target therefore remains unresolved.
