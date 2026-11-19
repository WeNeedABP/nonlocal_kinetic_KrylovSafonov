# Independent audit of the all-direction frozen forecast obstruction

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: MFO32,
`../notes/root_all_forecast_directions_frozen_source_obstruction.md`,
Git blob `09e03e8d9c3289c9ac1c93b1edfcf12c4cbe6496`.

ACTUAL REVIEW: read the complete candidate and independently derived
the uniform Gaussian projection estimate, the fourth-moment count,
the original material jet, the full stable hinge action, the uniform
conditional-defect lower bound and all stated smallness/calibration
claims. Read complete RTO32 at its cited frozen version as well.

VERDICT: **NO_GAP_FOUND** in the frozen one-color calibration. It does
not construct a native sharp pair or an actual source history and does
not disprove FCF18. The reviewed conclusion is precisely that selecting
a scalar forecast direction from these static data cannot give a
pointwise source-defect bound.

## 1. All directions and the finite phase family

For xi_l=(2^l,1), if two perpendicular distances to the same line were
below 1/4, the determinant bound would give
|det(xi_l,xi_k)|<(|xi_l|+|xi_k|)/4. For l>k, the left side is
2^l-2^k>=2^(l-1), while |xi_j|<=(sqrt(5)/2)2^j and k<=l-1 give
the strictly smaller upper bound (3sqrt(5)/16)2^l. Hence at most
one phase can be nearly parallel. Conditional Gaussian projection
then bounds the absolute conditional mean uniformly by
1+(L-1)exp(-n^2/32), including directions depending on n.

In the fourth-moment expansion a vanishing signed sum of four xi's
has two plus and two minus signs because all second coordinates equal
one. Equality 2^i+2^j=2^k+2^l determines the unordered pairs, including
the repeated-index case. There are only O(L^2) zero-frequency terms.
All other Gaussian frequencies tend to zero for fixed L, validating
the stated sufficiently-large-n fourth-moment bound. The second
moment is at least L/2 already, so the weaker L/3 bound is valid.
The L1/L2/L4 interpolation gives exactly the displayed c0 sqrt(L).

## 2. One actual jet and all receiving values

Every phase has the same velocity frequency n. Therefore the full
even stable action of W is -epsilon c_sigma n^sigma k_* S_n, with
no omitted marks. The prescribed material derivative makes b_*W=a
and simultaneously b_*(1-W)=-a. The displayed time extension has
the asserted material derivative at zero because its transported
S_n(x-tv,v) cancels the free transport term there. Its value remains
bounded and positive on a sufficiently short interval. No uniform
source inequality at later times is claimed or required by the
static calibration.

The global range h+epsilon S_n stays in the exact linear part of
EVERY threshold hinge in the whole band, including at every physical
velocity receiver. Thus H_d=1-W/D_d globally, the second hinge is
zero, and the original convex hinge reserve is exactly zero. This
uses a single W jet, not independently chosen source derivatives.

## 3. Source defect, including the signs and its full-mark scope

Substitution of the material jet and full stable increment formula
gives MFO6. The common forecast row multiplies only the conditional
mean E[S_n|Y], so its entire first term is bounded by
U c_sigma n^sigma[1+(L-1)exp(-n^2/32)]. The original row rectifies
S_n: s p(s)>=|s|-1 and nonnegative Gaussian cosine means give the
lower bound r(c0 sqrt(L)-1) for E[k_*S_n]. Choosing the fixed L
and then n as stated yields the exact -2U c_sigma epsilon n^sigma/D_d
upper bound, simultaneously for every projection and allowed row.

The first conditional source violation alone bounds the full FCF
defect from below after integration: the positive part dominates the
negative mean. Restricting the admissible row to an annulus with fixed
exterior can only increase the minimum violation. Threshold averaging
cannot help because the lower bound holds for every threshold and
even for separate allowed rows for those thresholds.

## 4. Remaining calibrations and exact limitation

With the displayed native-looking scaling, the low field, hinge
deficit and reservoir tend to zero. The full squared-jump estimate
uses finite-sum Cauchy--Schwarz and the full stable cosine bracket;
it is O_L(alpha^(3/2)), while the instantaneous defect remains order
one. The material derivative is O_L(sqrt(alpha)) and the positive
floor only O(alpha), so this does not establish persistence over a
uniform time strip.

For the Gaussian population, direct conditional covariance gives
Var(X/tau|bX+tau V)=1/(b^2+tau^2). After |b|+|tau|=1 this is at
least one. The complex Fourier-in-A measure retaining Y consequently
has total variation at most exp(-zeta^2/2), exactly as claimed, for
every nonfocus chart. This is a static measure calculation, not an
asserted actual NDF history.

The source's final limitation is essential and correct: there is no
two-color sharp pair, no zero birth, no sustained original source
strip, and no own-history construction. A genuine temporal payment
of creation or persistence of these oscillations remains possible.
