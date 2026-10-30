# Audit of the enriched global curvature/source value

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `geometry_global_raw_curvature_value.md`, Git blob
`2af01da0698f0d405546c9bdc257bca86d396ebb`.
Verdict: **NO GAP FOUND in the explicitly ENRICHED actual-law value,
its low-cost budgets, bounded finite-annulus stability and finite dual.**
The merely continuous ancient profile is not differentiated. Enriched
class membership and scalar residual coercivity remain distinct issues.

## 1. The enriched class and actual affine cost

The class explicitly retains an existing decomposition U(t,Z)=U(0,Z0)+M+S,
with a true L2 martingale M and continuous predictable BV source S in a
filtration containing the initial tag. It does not infer that decomposition
from the physical row. M may have a continuous martingale part. The
corrected TRC construction supplies a member with O(alpha) expected raw
curvature, its square, source variation, and its square.

Initial randomization between two enriched laws preserves their physical
initial tagged distribution and all row bounds. Retaining the initial
coin and component decomposition keeps the martingale and predictable
source identities valid. The class is therefore convex. K and TV(S)
are measurable retained-path functionals; total variation of a continuous
path is the supremum over a countable dense collection of finite
partitions. Squaring these functionals BEFORE taking expectation
preserves affinity in the enriched law. There is no mistaken convexity
claim about a coefficient or a marginally inferred source.

The cost is nonnegative and may be infinite. A finite baseline competitor
and a bounded payoff make the infimum finite, so an actual alpha²
approximate minimizer exists by definition. Baseline comparison gives
GCV4, uniformly in payoff complexity. Only its fixed amplitude matters.

## 2. Low source cost gives stopping deficits and actual energy

The own-law stable moments and deterministic ancient range bound give
E O_T²=O(alpha²) under every physical law in the class. In the actual
decomposition, initial-tag optional sampling gives the clipped deficit
bound from the initial deficit, E TV(S), and E O_T. This is valid at all
bounded stopping times because the martingale is supplied in the class.
If it was initially supplied only locally, the pathwise bound by the
maximal field range and TV(S) gives E sup|M|²<infinity and promotes it
to a true L2 martingale. It does not manufacture a decomposition on an
arbitrary actual law.

The scalar inequality comparing |U-I|² with the clipped deficit and
squared overshoot gives O(alpha) terminal and initial second moments
about I. Subtracting S_T and using its paid squared variation yields
E|M_T|²=O(alpha). Since S is continuous, the jumps of M are exactly
the field increments at physical velocity jumps. The physical phase
has no other jumps and U is continuous, but a continuous martingale
part of M can still exist. Consequently the original compensated
square-jump integral is bounded by E[M]_T=E|M_T|², as stated; equality
with the jump integral is neither needed nor asserted. Doob's inequality
then gives the maximal O(alpha) tag-proximity bound.

The same stopping deficit at each selected finite-channel arrival,
followed by compensation, gives GCV10. The added independent mark coins
preserve the old martingale filtration by progressive independent
marking. OLU's classifier therefore applies with the original ell(s)
rate. Only the actual controls and tag are needed in the final
physical-law compactness; no limiting nonlinear optimizer or source
process is assumed.

## 3. The bounded finite-annulus perturbation lemma

On a finite even annulus, a positive likelihood stopped at fixed lower
and upper barriers remains bounded above after its possible final
one-jump overshoot, because the row ratio is structurally bounded.
It is a true martingale with conditional initial mean one. The changed
physical law thus retains the initial tagged distribution.

For the EXISTING field semimartingale, the likelihood's continuous
covariation with M is zero because the likelihood is purely
discontinuous. Its compensated jump covariation is the finite-annulus
integral of Delta U times the even row difference, hence precisely
one half the paired difference. This proves the displayed S_new
formula. The added source is continuous, with variation bounded by
C K. Thus

    TV(S_new)<=TV(S)+C K

and its square is bounded by a structural multiple of TV(S)²+K².
The bounded density Z<=B transfers their expectations with at most the
factor B. The own-law range bound and the new finite source second
moment promote the new local martingale as above. This establishes
membership and the cost bound for these explicit perturbations.
It does not identify every stable-row law with an enriched member.

## 4. Extended-cost minimax and the exact remaining limitation

For ||c||_1<=M, the baseline objective is at most (C_T+M)alpha. A law
with cost above (C_T+2M+1)alpha has objective strictly above that
competitor even after the worst negative payoff alpha c.R. Such laws
may be removed uniformly for the entire multiplier ball. They also
cannot improve the right-hand penalized infimum, since its additional
penalty is nonnegative. The remaining low-cost class is convex and has
a bounded cost/residual image. Its compact convex Euclidean closure
therefore supports the same exact finite minimax argument as GVR.
This proves GCV12 despite the original extended cost and without
fixed-alpha compactness of actual laws.

At an interior maximizing multiplier, the active residual face contains
zero by the superdifferential condition for a finite concave value.
Its zero-residual closure point has cost at most (C_T+M)alpha, and
actual approximants can make both cost excess and residual error at
most alpha². This proves the conditional finite-probe statement.
Interiority has not been established. The physical scalar law need not
carry the supplied continuous-profile decomposition, and even such
membership would not imply finite, let alone O(alpha), raw/source cost.
The corrected note keeps these limitations explicit.
