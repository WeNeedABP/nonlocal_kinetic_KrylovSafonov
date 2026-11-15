# Independent audit of the adaptive full Cauchy support implementation

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

Audited code: `../code/lag_cauchy_local_support_certificate.py`,
blob `38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`.
Mathematical interface: SCM v1, blob
`0adbb77f8c0710be778bb1c5fb348eadb143bc0d`, independently checked in
`alternate_audit_full_cauchy_support_minorants_and_fejer_norm.md`
(`87c5d59784d13cf695b90508f3f87bafea7426ec`).

Verdict: **CHECKED / NO_GAP_FOUND in this frozen implementation**,
using its already audited FRC/IRC directed-integer backends. This is
an ordinary written code/mathematical audit, not formal verification.
The auditor did not author the implementation.

The entire program was read. Its self-test and complete mixed-profile
certificate were rerun independently and agree exactly with the saved
JSON after deleting only elapsed-time metadata. No long root optimizer
or pending large refinement was treated as certified by this audit.

## 1. Sign cells and complete physical mark supports

Mark cells use rational theta/pi coordinates on [0,1]. The value range
is a directed enclosure of the entire real cosine polynomial on each
cell. The integral uses exact antiderivatives with directed sine/pi
enclosures. On certified positive/negative cells the integral sign is
known. On unresolved cells, the absolute value of the enclosed signed
integral is a valid LOWER bound for the absolute integral, while cell
length times the full value supremum is a valid UPPER bound.

The signs +1,-1,0 define a full fixed support even when the requested
mark tolerance is missed. Every split replaces a cell by its two exact
halves; the adjacency/end assertions verify a complete partition. The
radius conversion in `band_symbol` uses a=R theta/pi, so the support
multiplier is exactly minus the sum of full physical Cauchy band
symbols. The small-mark cell and folded endpoint cell are retained.

The center absolute-integral enclosure is used only for pointwise
source bounds and stopping information. The source UPPER bound on a
phase box uses the fixed support itself, hence does not require center
sign convergence. Directed division by R and multiplication by d_0
retain every rounding error.

## 2. Derivatives, physical transport and outward arithmetic

Time derivatives are exact Bernstein derivative arrays. The program
prepares enough arrays through order p+2 and Fourier derivative factors
through order p+1 for its total-order-p expansion. Center evaluations
use rational Bernstein weights and directed complex phases. Exact
conjugate symmetry was enforced by the audited profile reader, so
taking the real component encloses the actual real profile.

The center derivative of B=f_t+v f_x-cL_0f contains all three terms
and the additional beta_v partial^(beta-e_v) f_x. The support derivative
uses the same fixed multipliers. The plus/minus branches are exactly
B-d_0 ell and -B-d_0 ell.

For the highest derivative remainder the code uses a coarser uniform
bound than SCM permits: each branch's full band collision multiplier
has absolute value at most Lambda_0 pi |m|/R, because its band
coefficients are in the positive interval [lambda_0,Lambda_0] and
all full Cauchy band symbols are nonpositive. Thus `derivative_bound`
is valid independently of the chosen support. The transport remainder
uses |v|<=1 and includes beta_v times the lower derivative of f_x.
Cancellation is retained in the lower-order center derivatives; the
global last-order bound need not retain it for validity.

For each Taylor monomial, all-even exponents give the exact sign range
[0,r^alpha/alpha!]; otherwise the symmetric range is used. This is a
valid refinement of SCM's absolute center-derivative estimate. The
zeroth term keeps its sign. The remainder sums the directed nonnegative
K_beta r^beta/beta! terms. `upper_times` and `rat_upper` round upward
using integer ceiling division, and all coefficient intervals come
from the previously audited outward backend. Floating point appears
only in timing/progress metadata.

## 3. Complete adaptive cover and both source directions

The initial rational tensor grid covers [0,1]x[0,1]x[-1,1]. At each
step one active leaf is removed from both its heap and map and replaced
by two exact children. No stale or discarded leaf can remove a region
from the final upper bound. Scores choose only which axis to split;
they do not enter validity. A maximum-depth or leaf-budget stop returns
the maximum over the complete current cover. The exact volume check is
consistent with, but not substituted for, this partition construction.

Center lower bounds use (lower |B|-d_0 upper A)_+; center upper bounds
use the opposite enclosure directions. The historical maximum of all
center lower bounds remains valid after its former leaf is refined.
The code enforces 0<L<=2, so every phase center has a target-chart
representative or endpoint limit. This pays the corrected IRC lower
bound interface. Source continuity makes the essential-supremum claim
valid. The full period is always a valid upper cover.

The final metadata distinguishes tolerance success from a budget stop
and records the unresolved mark cells, complete leaves, both branches,
Taylor polynomials and remainders. It does not label a missed tolerance
as attained.

## 4. Global norm, exact points and reproducible checks

The optional norm path evaluates every real Bernstein control on the
full phase grids. It uses the exact rational factor
N_u/(N_u-2K) times N_v/(N_v-2M_v), with one for zero degree, as proved
by SCM's discrete Fejer reproduction. Its minimum with the independent
profile-reader bound remains an upper bound. There is no floating DFT,
time grid, or omitted receiving-velocity interval in that norm.

The two oscillation points are explicitly checked inside the requested
interior. The lower absolute difference and upper Euclidean distance
use outward arithmetic. Dividing the lower oscillation by the sum of
the upper solution and source bounds gives the reported lower normalized
oscillation for one actual admissible classical example.

Recomputed exact artifacts:

- Self-test: `../results/lag_local_support_certificate_self_test.json`,
  `450bd151420060a89b33aafc6ab8489b11ae9ac7`.
- Mixed input: `../results/lag_local_support_mixed_profile_input.json`,
  `a49b135a87204afcef88baedafea7b7ead5eb321`.
- Mixed certificate: `../results/lag_local_support_mixed_profile_certificate.json`,
  `64d24a10e084703c1882661fe48389753cdef1b0`.

The self-test separately exercises zero/full-cover behavior, nonzero
physical v f_x transport, the complete all-tail mark symbol, and the
rational Fejer norm path. The mixed field is t sin(2pi x)+cos(pi v/4).
Its exact optimal source maximum is
sqrt(1+4pi^2)+pi/(4sqrt(2)); the saved certificate encloses it between
5.43418581193671599168163 and 7.46511795887660703463563 using 30 leaves.
The wide lower bound is honestly a center-sampling lower bound. All
certificate data apart from elapsed time reproduced byte-for-byte as
JSON values. These checks support the implementation; no asymptotic
countersequence or new target conclusion is inferred.
