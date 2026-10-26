# Independent audit of the factorized-kernel clock comparison

Date: 2026-10-26. Reviewer: `/root/quantitative_coupling`.
Verdict: **NO_GAP_FOUND in FKC1--4's stated conditional actual-law scope.**

Frozen candidate read completely:
`factorized_kernel_clock_comparison_20261026.md`, revised Git blob
`af037be25afb11d65dd99258253e04b9f4af4416`.
The initial reviewed version was `86d0988a0b048cf8c32c7e086cf7f3712750c0cf`.
The revision clarifies that the compensator assertion uses each
coordinate's OWN time-changed filtration. No mathematical estimate was
changed by that clarification.

Complete supporting sources read and hashes checked:

- RTO `random_spatial_occupation_translation_20261026.md`,
  `443131e4a8be125956d5538e43d7340b05f17863`.
- WOC `finite_variation_occupation_clock_comparison_20261026.md`,
  `66457ce963eabdf3dc7edf3a3b1ccd8a8001a0f7`.
- VS `velocity_slab.md`, `59ae9843af5ab056e8dc9808e5e761868002d73b`.
- SVB `sublinear_velocity_barrier_20261025.md`,
  `151c350cd656a8dbadee88bc50f1bc9d625b7c50`.

The reviewer was not involved in discovering FKC. During review the
own-filtration clarification and a possible random-measure strengthening
were discussed with the author. This is a separate written reconstruction,
not formal verification or expert certification.

## 1. Arbitrary autonomous velocity/radial reference dependence

RTO uses only the actual predictable jump bounds, zero symmetric drift,
absence of a continuous martingale component, and a velocity-slab budget.
It does not require an additive reference velocity law. VS3 supplies the
slab exponent with constants independent of the velocity localization
radius; SVB may improve that exponent above order one. The reference
kernel may therefore depend arbitrarily on v and w in the stated class.

Stopping at the first exit from |V|<=R gives an exit probability at most
`C S R^(-sigma)`: large jumps are counted directly, and the compensated
small-jump martingale has bracket at most `C S R^(2-sigma)`.
The initial-velocity bound and `R>=2(R_0+1)` give the needed displacement
threshold in Doob's inequality. Exit overshoots are retained. Before
the stop, X lies in an interval of length at most 2SR. Translation of
that interval does not change RTO's constants, so y_* causes no loss.
The omitted occupation costs at most `C S^2 R^(-sigma)`.

With `D=2kappa+kappa/sigma+2+sigma`, the third optimized term has exponent

    1/2-kappa/(2sigma D)-(1+sigma/2)/D = kappa/D.

The first and fourth terms have that same exponent. The second exponent
is `(2kappa+kappa/sigma+1)/D`, strictly larger. Thus FKC1.1 follows
uniformly in all coefficient regularity. The signed primitive bound is
an immediate consequence of the random-measure TV estimate.

## 2. Exact measurable coordinate and time change

The primitive phi is a global increasing bi-Lipschitz bijection because
`c_min<=c<=c_max`. Its inverse and g are Borel, and
`1/c_max<=g<=1/c_min`. Thus each t_i is increasing, absolutely continuous
and bi-Lipschitz, with an adapted inverse operational clock tau_i.
For each coordinate, tau_i(t) is a stopping time for the reference
filtration, as follows from `{tau_i(t)<=s}={t_i(s)>=t}` up to the immaterial
inverse convention at equality.

At points where the coordinate derivatives exist, the three factors in
the spatial chain rule are

    (phi^(-1))'(Y) * V * tau_i'(t)
                         = c(X)^(-1) * V * c(X) = V.

RTO's pathwise spatial occupation absolute continuity removes the fixed
Lebesgue-null exceptional derivative set. Bi-Lipschitz maps preserve
such null sets, and the bounded time-change weights preserve their zero
occupation. Therefore this computation is valid almost everywhere in
physical time for the actual paths. The velocity jump compensator is
multiplied by tau_i'=c(X), giving exactly `c(X) k(W,w)dw dt`.

The autonomy of k is essential: both paths use one reference V started
at the SAME v_*. A general physical-time-dependent reference could not
be evaluated at two different operational clocks using this argument.
No existence or uniqueness for a raw rough martingale problem is
inferred; FKC begins with an existing reference law. The resulting
physical kernels have bounds `c_min*lambda` and `c_max*Lambda`.

One must not put both physical paths in a joint filtration and assert
that both compensators remain unchanged: the faster clock can reveal
reference information from the slower clock's future. The revised
candidate expressly avoids that claim. The occupation estimates are
pathwise comparisons and require no such joint-filtration property.

## 3. Inverse clocks and both interval endpoints

Both inverse clocks up to T lie in the deterministic interval
`[0,c_max*T]`. Since each direct clock has slope at least `1/c_max`,
the pathwise inverse inequality is

    sup_t |tau_1(t)-tau_0(t)|
       <=c_max sup_s |t_1(s)-t_0(s)|.

FKC1.2 with the arbitrary bounded Borel clock speed g therefore proves
FKC3.1. No BV norm or pointwise translation continuity of g is used.

For `b=(beta o phi^(-1))*g`, the physical interval [t_0,t_1] becomes
the random operational interval [tau_i(t_0),tau_i(t_1)]. On common
endpoints, the integrand difference is a difference of TWO cumulative
signed primitives. This costs twice their maximal norm. Replacing the
two random endpoints costs `||b||_infinity` times BOTH inverse-clock
errors. The bound is valid even for t_0=0 and t_1=T; no positive-age
restriction has been inserted. Taking expectations and then the
deterministic bounded-test supremum proves the stated occupation TV
estimate. For a non-unit test beta, the duration-gap consequence carries
its displayed `||beta||_infinity` factor, or that fixed norm is absorbed
in the constant.

## 4. Scope and a valid stronger random-measure consequence

The candidate's TV estimate averages physical time before taking TV.
It gives neither joint time-space TV nor arbitrary time-selector
control. It also does not compare a time-dependent solution label at
the two differing physical clocks. Thus it does not close LCO/OCS.

The same proof in fact also supports the following stronger spatial-only
statement. For the coupled RANDOM physical occupation measures
`zeta_i^I=integral_I delta_(X_t^i)dt`,

    E ||zeta_1^I-zeta_0^I||_TV <=C_T |x_1-x_0|^theta.

Indeed the difference on a common operational interval is a difference
of two cumulative translated measures, bounded by twice RTO's maximal
random-measure TV. Multiplication by g costs `||g||_infinity`, the two
endpoint mass errors are paid by the inverse-clock estimate, and common
pushforward by phi^(-1) contracts TV. This is a direct pathwise measure
argument; it does not exchange an expectation and a supremum using only
FKC3.2. It permits random SPATIAL tests after observing the paths, but
still no arbitrary time-dependent test or time selector.

This strengthening was proposed during review and is distinguished
from the weaker frozen statement being audited above.

## Addendum: revised candidate with the stronger random-measure statement

The complete amended candidate was reread at frozen Git blob
`768c061ff4ba79bef0c1d1d5e7eccad9b08e53f4`. It retains the own-filtration
clarification and now includes FKC3.3a, exactly the random-measure
consequence reconstructed in section 4 above. The common multiplier g,
common coordinate pushforward, two cumulative operational endpoints and
inverse-clock endpoint masses are all explicitly retained.

Verdict for this revised complete candidate: **NO_GAP_FOUND**, including
FKC3.3a. The initial states, autonomous reference-law existence scope,
bounded physical interval, structural constants and exclusion of joint
time-space or arbitrary time-selector control are unchanged. The new
assertion concerns random SPATIAL tests only; it does not enlarge the
permitted joint physical filtration or establish the target estimate.
