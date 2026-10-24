# Independent audit of the finite-activity overlap reduction

**CANDIDATE_VERSION:** Complete FA1–FA4 in `finite_activity_overlap.md`,
Git blob `c18dc2b5c0dbafc5797d6e0d145cb578fa65863a`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate spawned LLM reviewer, not
the author of FA1–FA4. The reviewer had already read the project summary,
exact target, checkpoint, and complete research procedure while reviewing
the separate temporal-profile result. For this audit the reviewer read the
entire finite-activity candidate and the full relevant RV1–RV4 statements and
proofs in `relative_variance.md`, current blob
`854be8fe588980b148089e34f8250469fbaabb62`. Prior status headers in those
files were visible but were not mathematical evidence. The chain rule,
cutoff estimate, and posterior identities below were reconstructed directly.
This is written LLM scrutiny, not formal verification or expert certification.

The initial candidate was blob
`45beafb9483418e3d81616f8ee4acac9a03e2519`. The reviewer flagged the phrase
“the original two full phase-space laws” in FA3 because it could assert an
unjustified passage to limiting full-rate or point-start laws. The author
replaced it with “the corresponding finite-cutoff two full phase-space laws”
and explicitly retained convergence to a specified limiting pair as an
additional requirement. Reversing just that replacement reproduces the
initial blob hash. The revised version was then reread in full.

**SCOPE_CHECKED_AND_NOT_CHECKED:** FA1–FA4 for fixed positive cutoff,
arbitrary finite dimension, `0 < sigma < 2`, and fixed positive ellipticity
bounds, with a Borel increment-even coefficient on whole phase space.
FA1 and FA3 use two strictly positive almost-everywhere initial probability
densities. FA2 permits an arbitrary probability measure, including singular
velocity fibers, and a specified Borel label on all phase space. FA4 concerns
each fixed classical test with compact velocity Hessian control.

No spatial-overlap lower bound, full-rate law, convergence of approximations,
local exit comparison, point-start estimate, or full target Holder theorem
is established or certified here.

**VERDICT: NO_GAP_FOUND** in the revised frozen FA1–FA4.

**ISSUES:** The scope ambiguity in the initial FA3 conclusion was repaired
as described above. No remaining material mathematical gap was located.

## FA1: actual evolution and exact finite-rate chain rule

The proposed jump measure has total rate
`q_delta = Lambda |S^(d-1)| delta^(-sigma)/sigma`. A finite number of
proposals occur on every finite time interval. Each has a finite mark almost
surely, even when its first or second moment is infinite. Between proposals,
the free transport solution is explicit. The measurable acceptance rule
therefore gives a global nonexplosive process by recursion. For a
time-dependent coefficient, the strong Markov assertion is understood in
the time-inhomogeneous sense, or after adjoining time to the state. It follows
from the independent future proposals and the same measurable recursion.

For a signed density `f`, the incoming and outgoing parts of the forward
jump operator each have `L1` norm at most `q_delta ||f||_1`. This follows
by integrating in the destination and using the outgoing rate bound; pair
symmetry is not needed. Pullback by the shear `(x,v) -> (x+tv,v)` preserves
Lebesgue measure and removes transport. The resulting time-dependent bounded
`L1` operator admits its usual convergent integral-equation iteration on
finite time intervals, yielding an absolutely continuous `L1` evolution.
The finite-proposal construction gives the same integral equation. Neither
this argument nor free transport requires velocity moments of the initial
density or of the marks.

The event of no proposals alone supplies

\[
p_t(x,v)\ge e^{-q_\delta t}p_0(x-tv,v)
\quad\hbox{almost everywhere}.
\]

Thus strict initial positivity is enough; no spatially uniform positive
lower bound is claimed. To justify the perspective chain rule more explicitly,
write the characteristic pullbacks as `bar p(t,z)` and `bar Q(t,z)`.
Their integral equations have Bochner-integrable `L1` time derivatives.
Fubini therefore gives pointwise absolutely continuous representatives for
almost every `z`, with time derivatives integrable over
`[0,T] times phase space`. Positivity and continuity in time yield
`bar p(t,z) >= e^(-q_delta T) p_0(z) > 0` on the entire interval for almost
every `z`. On the cone `0 <= Q <= p`, the derivatives of `F(p,Q)=Q^2/p` obey

\[
|\partial_pF|=(Q/p)^2\le1,
\qquad |\partial_QF|=2Q/p\le2.
\]

The pointwise chain rule is consequently dominated by
`|partial_t bar p| + 2 |partial_t bar Q|`, an integrable function.
Integration in state and time is legitimate without a uniform lower bound
on `p`. Returning through the measure-preserving shear gives

\[
R'_t=\int 2b_tL_t^*Q_t-b_t^2L_t^*p_t.
\]

All adjoint pairings against `b_t` and `b_t^2` are absolutely integrable:
the tests are bounded and the jump rate is bounded for fixed cutoff. Using
`Q_t=p_tb_t`, their combined integrand is exactly

\[
p_t(v)K_\delta(v,v')
\left[2b_t(v)(b_t(v')-b_t(v))
      -(b_t(v')^2-b_t(v)^2)\right]
=-p_t(v)K_\delta(v,v')|b_t(v')-b_t(v)|^2.
\]

This verifies the sign, absence of a spurious factor `1/2`, and exact identity
`D_T = integral_0^T E_delta(t) dt`. Positivity almost everywhere also removes
the posterior-version ambiguity for these density laws: arbitrary changes
on a Lebesgue null set do not affect the displayed jump pairings.

## FA2: reconstructing the cutoff error for singular fibers

Use `u` for receiving velocity to distinguish it from the increment.
Jensen bounds the left side of FA2.1 by

\[
\frac1{|B_R|}\int\eta(dx)\int_{B_R}\pi_x(dv)
 \int_{B_R}|b(x,v)-b(x,u)|^2\,du.
\]

For receiving points with `|u-v| > delta`, both velocities lie in `B_R`,
so the density of the cutoff transition measure is at least
`lambda (2R)^(-d-sigma)`. The corresponding contribution is bounded by

\[
\frac{(2R)^{d+\sigma}}{\lambda|B_R|}\,
\mathcal E_\delta(P,b)
=\frac{2^{d+\sigma}}{\lambda|B_1|}R^\sigma
\mathcal E_\delta(P,b).
\]

For every fixed base velocity `v`, the omitted receiving set is
`B_R intersect B_delta(v)`, whose Lebesgue volume is at most `|B_delta|`.
The squared label difference is at most one. After normalization its
contribution is at most `(delta/R)^d pi_x(B_R)` on a fiber, and hence at most
`(delta/R)^d` after integration. This uses the volume of the receiving set,
not the mass that the possibly singular base law puts near `v`. No density
or small-ball bound on `pi_x` has been introduced.

For FA2.2 let `m=pi_x(B_R)`. If `0<m<1`, the fiber variance splits exactly as

\[
\operatorname{Var}_{\pi_x}b
=m\operatorname{Var}_{\pi_x(\cdot\mid B_R)}b
 +(1-m)\operatorname{Var}_{\pi_x(\cdot\mid B_R^c)}b
 +m(1-m)|\bar b_{\rm in}-\bar b_{\rm out}|^2.
\]

The weighted inside mean minimizes its squared error, so the first term is
bounded by the left side of FA2.1 on that fiber. Each remaining term is at
most `1-m`, since the label range has length one. Cases `m=0` and `m=1`
satisfy the same bound directly. Integration gives the stated `2 epsilon`
tail error. That constant is not sharp, but the claimed inequality is valid.

## FA3: initial-overlap defect and final common part

For the equal mixture, `integral b_t dP_t = 1/2`. Consequently
`1/4 <= R_t <= 1/2`, `D_t >= 0`, and `A_0 = 1/2-R_0 >= 0`.
Writing `beta_t=E[b_t|x]`, variance decomposition yields

\[
V(P_t,b_t)=R_t-\int\beta_t^2\,d\eta_t,
\qquad
A_0+D_t+V(P_t,b_t)
=\int\beta_t(1-\beta_t)\,d\eta_t.
\]

The two projected densities relative to `eta_t` are `2 beta_t` and
`2(1-beta_t)`, so their common mass is
`O_t=2 integral min(beta_t,1-beta_t) d eta_t`. The pointwise inequality
`beta(1-beta) >= min(beta,1-beta)/2` proves the factor `O_t/4`.
Combining with FA2.2 and integrating on an arbitrary measurable
`I subset [0,T]` gives FA3 because

\[
\int_I D_t\,dt\le |I|D_T,
\qquad \int_I\mathcal E_\delta(t)\,dt\le D_T.
\]

The `-|I|A_0` term has the correct sign and is essential: strictly positive
overlapping initial densities generally have `R_0 < 1/2`. Their projected
overlap can already be positive without any evolution. It cannot all be
counted as newly acquired dissipation.

For each of the corresponding finite-cutoff pairs, the full phase-space
total variation satisfies, by direct Cauchy–Schwarz,

\[
\|\mu_T^1-\mu_T^0\|_{\rm TV}
=\int|2b_T-1|\,dP_T
\le\sqrt{4R_T-1}
=\sqrt{1-4(A_0+D_T)}.
\]

A positive lower bound in FA3 therefore yields a strict common part for
those laws, with a uniform bound when the remaining stated parameters are
fixed. No identification of a limiting pair follows just from this algebra;
the revised candidate explicitly retains that limitation.

## FA4, sources, and remaining interfaces

Evenness gives the omitted operator as one half of the integral of the
velocity second difference over `|w| <= delta`. On a compact comparison
region, a slightly larger compact set controls this difference by
`||D_v^2 G|| |w|^2`. Radial integration gives the stated
`C(d,sigma) Lambda ||D_v^2G|| delta^(2-sigma)` bound. It concerns each fixed
test and does not assert uniform derivative control for a varying family.

A point-start law retains an atom along its free-flight trajectory on the
positive-probability no-proposal event. Such laws can charge null sets;
neither the density chain rule nor the removal of essential-source exceptional
sets for global density laws transfers automatically to those starts.
Density initial data remain densities by the construction above, which
does remove this null-set obstruction for the global FA1 laws. The candidate
correctly leaves local exits, all-start comparisons, and full-rate convergence
as separate obligations.

The only cited project dependencies used are the definitions and elementary
identities of RV1–RV2, reconstructed here. No external kinetic regularity,
uniform-overlap, or density theorem is invoked. The cutoff-uniform overlap
premise remains unproved, and the full target remains unresolved.
