# Audit of the adapted three-jump full phase estimate

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Result: **NO_GAP_FOUND** in the finite-clock class TJK1, in every d>=1.

Frozen source: `regularization_three_jump_phase_krylov.md` (TJK),
Git blob `bfce06ef4905bb8bc576904d68816798a19d95c0`.
The complete source was read and its gap powers and conditional mass
argument reconstructed independently. BMK is the explicitly inherited
quantitative input. The earlier LCK/APK mechanism has separate receipts
in this directory.

## Conditional law and full phase Jacobian

The deterministic upper mark density and the lower total jump rate
give the displayed joint first-waiting-time/mark domination after any
stopping time. Repeating conditionally after that actual jump gives
the second marked factor, and the third jump-free survival contributes
the final exponential. Since all velocity motion is in these actual
jumps, the test phase is exactly TJK6. No conditioning on an entire
future intensity path is used.

For fixed positive middle gap r and fixed final flight age u, the
two-mark phase map has block matrix

`[ (r+u)I   uI ; I   I ]`.

Its determinant has absolute value `r^d`. Changing the first waiting
time s to total lag ell has determinant one. Integrating u over
`(0,ell-r)` then gives precisely `(ell-r)r^(-d)`, while enlarging the
phase support to the stated rectangle is legitimate for nonnegative
tests. The singularity at small r is retained by the dyadic split.

## Actual birth partition and all epsilon powers

For a target with N_t>=3, the source index is uniquely N_t-2, so the
third flights following sources S_j, j>=1, partition occupation after
S_3. The compensator identity first retains the actual postjump source
state. Only then is the source mark bounded by R epsilon. Its addition
enlarges both phase widths to the stated factor 3R. Campbell costs one
factor epsilon^(-2), with no extra change of the actual source law.

The factors before Gaussian domination are therefore

`epsilon^(-2d-4)` from two continuous marked hazards,

`epsilon^(-2)` from source births, and

`H_I(ell)=int_(I intersect (0,ell)) (ell-r)r^(-d)dr`.

The larger diagonal covariance D_ell dominates the sheared BMK
covariance in positive-semidefinite order after the indicated
normalization. Its square-root determinant is a structural multiple
of `epsilon^(2d)(ell+h0)^d`. Additional Gaussian convolution cannot
increase the BMK Lp norm. Its positive density on the required
rectangle gives the weight in TJK14.

Under `ell=epsilon^2 z`, `r=epsilon^2 b`, the four powers are

`epsilon^(-6) * epsilon^(2d) * epsilon^(4-2d) * epsilon^2=1`.

For a dyadic normalized middle gap of size a, integrating b^(-d)
over `[a/2,a)` costs `C a^(1-d)`; in d=1 it is log 2. For the
large-gap piece the exponential in z makes the b integral finite.
Translation from source time to target time and Minkowski therefore
give exactly the Lp costs in TJK17.

## Short-gap mass uses the correct filtration

After the first future jump, the conditional probability that its
next gap is at most `a epsilon^2` is at most `M0 a`, by the upper
total intensity. At the end of that gap, the short-gap event is now
measurable. Conditioning at this second future jump bounds the mean
length of the ensuing flight by `epsilon^2/lambda0`, regardless of
the retained history. The tower property therefore bounds the
conditional third-flight occupation, given the source past, by
`C a epsilon^2`.

For each source S_j, the event `S_j<=1` is measurable in its stopping
sigma algebra. Summing the conditional estimate on this event costs
only the expected number of actual source births, at most
`M0 epsilon^(-2)`. This proves the O(a) mass estimate without an
independence assumption, length bias mistake, or repeated counting.
Truncation at target time one only lowers the occupation. An
admissible continuation defines any later waiting times if needed.

Interpolating this L1 mass with the dyadic Lp bound gives exponent

`-(1-theta)+theta(d-1)=-(1-d theta)`.

The chosen `theta=1/(2d)` yields the summable factor `2^(-k/2)`.
The large-gap piece has both bounded mass and bounded Lp norm. Their
positive sum is the actual after-third-jump density, proving the
claimed uniform Lq estimate. The initial remainder has expected
duration at most `3epsilon^2/lambda0` by the same stopping-time
waiting estimate.

## Forward equation and exact scope

The regular indicator is the adapted monotone flag `1_{N_t>=3}`.
At its first activation it gives the post-third-jump birth measure
of mass at most one. Later jumps give the exact second-order chord
measure. The first-order term vanishes by evenness. Every matrix
entry of the chord measure has bounded variation controlled by its
nonnegative trace. Thus TJK20 is the literal forward balance with
bounded measure sources, and not a derivative of a future-selected
regular component.

This removes the adaptation obstruction that affects retrospective
good-block decompositions. It permits a separately checked extension
of ASC's measure-source averaging argument to the present class.
It does not allow an uncounted infinite small-mark component: that
component would destroy the affine flights and the full phase
Jacobian used above. No unrestricted stable-target conclusion is
included in this receipt.
