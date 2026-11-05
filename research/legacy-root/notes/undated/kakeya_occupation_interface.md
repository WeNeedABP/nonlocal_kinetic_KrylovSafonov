# Kakeya and Nikodym interfaces for projected kinetic occupation

Date: 2026-10-23. Author: `/root/conditional_bridge_audit`, following the
user's suggestion to investigate spatial dimensions d=2,3 first. The
exact target and research procedure were read earlier in this worker;
the summary index was reread before this task. These are auxiliary
derivations and source-interface checks, not a solution of the target.
The deadline remains 15:11:42Z; this note was developed after 14:26Z.

**Main finding:** Ordinary Kakeya/Nikodym theorems do not directly give
the required projected occupation modulus, even in the favorable
low dimensions. The precise missing input is a quantitative statement
about the *probability weights and actual spatial distribution* of
the kinetic trajectories. A sufficient weighted-tube criterion and a
rigorous small-time path approximation are stated below. The latter
does not establish the former.

## KI1 — Dimension and source dictionary

The stopped projected occupation is

\[
 \mu(B)=\mathbb E\int_0^{T\wedge\tau}
           1_B(t,X_t)\,dt,
 \qquad dX_t=V_t\,dt.
\]

Thus its ambient geometric space is R^(d+1), with coordinates (t,x).
Bounded velocities correspond to a fixed cone of directions
`(1,v)/sqrt(1+|v|^2)`. On a bounded velocity ball this direction map
is smooth and has surface measure comparable to Lebesgue measure in v.
Spatial d=2 invokes ambient n=3; spatial d=3 invokes ambient n=4.

The primary sources below were opened and their actual statements
inspected. A separate worker supplied the compact source note
`kakeya_source_interfaces.md`; its final source hash is
`a3fba794044f9531a716d99dd305490d17622d01`.

**Available maximal bound, not claimed optimal:** Yakun Xi,
*On Kakeya-Nikodym type maximal inequalities*,
[arXiv:1505.05426v2](https://arxiv.org/html/1505.05426v2), Theorem 1,
(1.3)–(1.4), provides a primary reproof of Wolff's estimate. If K_delta
takes the supremum of normalized unit-tube averages in a prescribed
direction, and N_delta takes the corresponding supremum through a
prescribed base point, then for every epsilon>0,

\[
 \|K_\delta F\|_{L^q(S^{n-1})},\quad
 \|N_\delta F\|_{L^q(\mathbb R^n)}
 \le C_\varepsilon\delta^{-\gamma-\varepsilon}
        \|F\|_{L^p(\mathbb R^n)},
 \quad
 p=\frac{n+2}{2},\quad
 q=\frac{(n-1)(n+2)}n,\quad
 \gamma=\frac{n-2}{n+2}.
\tag{KI1.1}
\]

| Spatial d | Ambient n | p | q | p' | q' | gamma |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 5/2 | 10/3 | 5/3 | 10/7 | 1/5 |
| 3 | 4 | 3 | 9/2 | 3/2 | 9/7 | 1/3 |

**Three-dimensional full-dimension theorem:** Guth–Wang–Zahl,
*A streamlined proof of the Kakeya set conjecture in R3*,
[arXiv:2601.14411v1](https://arxiv.org/html/2601.14411v1),
Theorem 1.1 and definitions (1)–(5), assumes for unit delta-tubes

\[
 \sup_{K\ {\rm convex}}
       \frac{\sum_{T\subset K}|T|}{|K|}\le\delta^{-\eta},
 \qquad
 \frac{\sum_T|Y(T)|}{\sum_T|T|}\ge\delta^\eta.
\]

For every beta>0 a suitable eta>0 makes its conclusion

\[
 \left|\bigcup_TY(T)\right|
       \ge\delta^\beta\sum_T|T|
\tag{KI1.2}
\]

valid for sufficiently small delta. This is a tube-union theorem with
convex-set packing and shading hypotheses, and a thickness loss. It
is not a statement of uniform integrability of weighted occupation
measures. No current-optimality claim about maximal exponents in
either ambient dimension is needed for the deductions below.

## KI2 — Exact weighted-tube consequence of the maximal theorem

This subsection is an original elementary duality calculation, using
KI1.1 as its only geometric theorem.

Let a positive measure beta index unit delta-tubes T_(theta,a), where
theta is direction and a denotes arbitrary placement parameters.
Assume that its direction marginal has a density b(theta):

\[
 \beta(d\theta,da)=\beta_\theta(da)\,d\theta,
 \qquad b(\theta)=\beta_\theta(\text{all placements}).
\]

Define a volume-distributed tube mixture

\[
 \nu_\delta(z)
   =\int\frac{1_{T_{\theta,a}}(z)}{|T_{\theta,a}|}
            \,\beta(d\theta,da).
\]

For F>=0,

\[
 \int F\nu_\delta
 \le\int b(\theta)K_\delta F(\theta)\,d\theta
 \le C_\varepsilon\delta^{-\gamma-\varepsilon}
        \|b\|_{L^{q'}}\|F\|_{L^p}.
\]

Therefore

\[
 \|\nu_\delta\|_{L^{p'}}
 \le C_\varepsilon\delta^{-\gamma-\varepsilon}
       \|b\|_{L^{q'}}.
\tag{KI2.1}
\]

The supremum in K_delta permits arbitrary correlations between tube
placement and direction. It does *not* remove the requirement that
the probability weights have the stated absolutely continuous
direction marginal. Counting a single tube once and giving it
probability one are different normalizations.

For tubes of length ell and radius delta*ell, isotropic rescaling in
the ambient n variables gives the extra factor `ell^(-n/p)`:

\[
 \|\nu_{\delta,\ell}\|_{L^{p'}}
 \le C_\varepsilon\delta^{-\gamma-\varepsilon}
       \ell^{-n/p}\|b\|_{L^{q'}}.
\tag{KI2.2}
\]

For a sum of length classes, the appropriate coefficient budget is
therefore at most

\[
 \mathcal B_\delta
    =\sum_j\ell_j^{-n/p}\|b_j\|_{L^{q'}}.
\tag{KI2.3}
\]

For example, a partition into 1/h blocks of length h, each carrying
occupation mass h and a uniformly bounded normalized directional
density, has budget of order `h^(-n/p)`, not order one.

The Nikodym theorem yields an analogous calculation with an
L^(q') density of *base points* replacing b. A deterministic starting
point supplies a Dirac mass, not that density. Using the unknown
spacetime marginal itself as the base-point distribution would
assume a substantial part of PO, rather than prove it.

## KI3 — A quantitative additional property that would really imply PO

Here is a precise sufficient interface, stated to expose rather than
conceal the missing stochastic information.

Suppose there are constants kappa>0, a>=0, C uniform in the
kernel, permitted deterministic starting state, and normalized
stopping box such that, for every 0<delta<1, the *actual* projected measure
has a decomposition

\[
 \mu=\mu_{\delta}^{\rm good}+\mu_{\delta}^{\rm bad},
 \qquad \mu_{\delta}^{\rm bad}(\mathbb R^n)\le C\delta^\kappa,
 \qquad
 \mu_{\delta}^{\rm good}\le C\nu_\delta(z)\,dz,
 \qquad
 \mathcal B_\delta\le C\delta^{-a},
\tag{KI3.1}
\]

where both parts of the decomposition are positive measures and
nu_delta is the weighted-tube mixture in KI2. The domination
is an inequality of measures, not merely proximity of sample paths
to tubes or weak convergence of tubular mollifications.

For a measurable set B of volume m, KI2 gives

\[
 \mu(B)\le C\delta^\kappa
        +C_\varepsilon\delta^{-a-\gamma-\varepsilon}m^{1/p}.
\]

Optimizing at
`delta=m^(1/[p(kappa+a+gamma+epsilon)])`, for sufficiently small m,
proves the genuine PO bound

\[
 \mu(B)\le C_\varepsilon
        |B|^{\eta_*},
 \qquad
 \eta_*=
 \frac{\kappa}{p(\kappa+a+\gamma+\varepsilon)}>0.
\tag{KI3.2}
\]

Thus even the classical positive power losses in dimensions three
and four could be tolerated if a *quantitative exceptional-mass
decomposition with actual density domination* were proved. A
uniform critical maximal estimate is not logically necessary for
this particular route. Conversely, a tube approximation alone does
not give KI3.1. Its measure-domination and directional-budget clauses
are new load-bearing obligations, not consequences of Kakeya.

## KI4 — What the actual jump characteristics do give: short-time tubes

Assume the actual pure-jump characteristics of PH2, stop before
leaving a bounded velocity region, and condition on the history at
a deterministic time t_j. On the event `{t_j<tau}`, PH2's same cutoff argument gives

\[
 \mathbb P\!\left(
   \sup_{0\le u\le h\wedge(\tau-t_j)}
       |V_{t_j+u}-V_{t_j}|>a
       \,\middle|\,\mathcal F_{t_j}\right)
 \le C\Lambda h a^{-\sigma}.
\tag{KI4.1}
\]

The bound is uniform in the incoming state and coefficient. It uses
zero drift and continuous covariance, the even annular compensation,
and the stable upper bound. On its complement,

\[
 \left|X_{t_j+u}-X_{t_j}-uV_{t_j}\right|
 \le h a,\qquad 0\le u\le h\wedge(\tau-t_j).
\tag{KI4.2}
\]

Thus that portion of the actual graph lies in a tube of length
comparable to h, radius comparable to ha and slope V_(t_j).
Partition a unit time interval into blocks of length h. Calling an
entire block bad if KI4.1 fails, its expected total bad occupation
is bounded by

\[
 C\Lambda h a^{-\sigma}.
\tag{KI4.3}
\]

Indeed each block contributes at most h and there are order 1/h
blocks. Choosing `h=a^(sigma+kappa)` yields bad expected mass
at most `C a^kappa`. This is an actual quantitative consequence
of the characteristics in every spatial dimension.

However, on a good block the occupation measure is supported on
the curve *inside* the tube. It is not dominated by normalized
Lebesgue measure on that tube. For an arbitrary Borel B,
KI4.2 only lets one replace B by its `O(ha)` neighborhood when
evaluating the affine comparison path. There is no bound for the
volume of that neighborhood in terms of |B| alone: a dense null
set can have a large neighborhood. In particular, a smoothing or
weak-approximation step with constants diverging as ha tends to
zero cannot be optimized in terms of |B| without additional
information. This is precisely the gap between KI4 and KI3.

The directional law at the block starts is another missing input.
Global velocity-slab estimates can at most control appropriate
time-averaged slab masses; they do not give an L^(10/7) density in
two velocity dimensions or an L^(9/7) density in three. Sampling
at deterministic block starts is even less controlled. Randomizing
the partition origin averages the starting laws over time, but
still only recovers the available slab estimate. The Cantor
examples in `averaging_probe.md` demonstrate why that slab
information alone is insufficient, though those examples omit
the lower diffusion bound and do not refute PO.

The infinitely active small-jump part also means the actual paths
are not finite unions of affine segments. Finite-activity
approximations have such segments, but their rate and length
budgets deteriorate with the cutoff. Any passage to the limit
has to track KI2.3 and actual measure domination, not just path
convergence.

## KI5 — Why fresh large jumps do not immediately solve the coefficient problem

Conditionally on the past, a jump drawn from a fixed annulus has
an absolutely continuous increment distribution with a density
comparable to the annular stable density. This supplies genuine
fresh direction randomness at that event. It is absent from the
zero-diffusion counterexamples, so it is reasonable to seek a
route that uses it.

There is nevertheless a quantitative obstacle to the simplest
single-scale use. Jumps larger than r have expected count at most
`C T r^(-sigma)`. The total occupation of windows of length h
immediately following those jumps is at most their total length,
so its expectation is at most

\[
 C T h r^{-\sigma}.
\tag{KI5.1}
\]

To guarantee, using KI4, that the velocity stays within a much
smaller tolerance ar on such a window with high probability, one
chooses `h << (ar)^sigma`. This is a sufficient choice for that
upper-bound argument, not a proved necessary condition for every
possible process. For example `h=a^(sigma+kappa) r^sigma`
gives a bad probability of order a^kappa, but KI5.1 then bounds
the total covered occupation by `C T a^(sigma+kappa)`, which
vanishes as the relative tube width a tends to zero. This does
not rule out overlapping scale hierarchies or a different
decomposition; it shows why “take a fresh random jump and then
a very thin straight tube” does not by itself cover a fixed
fraction of the whole occupation.

Moreover, future acceptance decisions depend on the state and
therefore on the incoming jump mark. The mark cannot be treated
as independent of the later path or its tube placement.
Conditional density of the initial mark alone does not produce
the volume-domination clause in KI3.1.

## KI6 — A sharper geometric warning: full direction density still does not imply UI

This is a counterexample to a *purely geometric replacement* of PO,
not to the actual positive-diffusion problem.

The standard Besicovitch construction gives a compact null set in
R^n containing unit segments in every direction (its existence is
recalled in the primary Xi paper, Introduction). Restrict directions
to a cone with positive time component, bounded away from zero.
Each segment then spans a time interval of length bounded below.
Since the whole set is bounded, a finite collection of fixed short
time intervals can be chosen so that at least one is contained in
the selected segment's time projection. Pigeonholing gives one
common interval I and a positive-measure set of directions A whose
segments all contain I. A measurable segment selection is available
from the compact incidence relation; equivalently one can work in
arbitrarily small open neighborhoods, use finite directional covers,
and obtain the same failure of uniform integrability by a sequence.

Write those segments as `x=a(v)+tv`, for t in I, and take v with
normalized Lebesgue law on the corresponding positive-measure
bounded set of slopes. Its density is bounded. The positive
free-transport kinetic measure

\[
 \mu_t(dx,dv)=\delta_{a(v)+tv}(dx)\,
              \frac{1_A(v)}{|A|}\,dv,
 \qquad t\in I,
\tag{KI6.1}
\]

has mass one at each time, solves the zero-diffusion transport
equation, and has a bounded *full-dimensional* velocity density.
Nevertheless its projected spacetime occupation is supported
on the null Besicovitch set and assigns it mass |I|.

One can avoid the measurable-selection step and obtain an explicit
family refuting *uniform* integrability as follows. For each
epsilon>0 choose, at each slope v0 in a compact cone, one segment
in the compact null set K. After uniformly shortening its time
length, the same center with all sufficiently close slopes gives
segments in the open neighborhood K_epsilon. Compactness gives
a finite directional cover; assign a disjoint Borel partition of
slopes to these finitely many centers. A fixed finite time grid
then supplies an interval I_epsilon contained in the segments
of a slope set A_epsilon whose measure has a positive lower
bound independent of epsilon. Pass to a subsequence for which
I_epsilon is one fixed I. The density
`1_(A_epsilon)/|A_epsilon|` is uniformly bounded, and the
piecewise affine intercept assignment defines exact
free-transport laws of the form KI6.1 supported in K_epsilon
for t in I. Their occupation of K_epsilon is |I|, whereas
`|K_epsilon|` tends to zero. This establishes the same failure
of UI using only finitely many chosen centers at each scale.

This strengthens the logical warning supplied by a Cantor
direction example: even the direction-density input in KI2
does not make a mixture of infinitesimal line measures
absolutely continuous. The Kakeya theorem controls their
thickened averages with losses, not the limiting occupation.
Full Hausdorff or Minkowski dimension of the support is
compatible with this null-set concentration.

There is also a finite-scale elementary version of the
normalization warning. A family consisting of one delta-tube
has the convex packing constant in KI1.2 at most one, but a
single deterministic path may give that tube probability one.
Its geometric volume still tends to zero. A packing hypothesis
on unweighted tube counts cannot be interpreted as a bound on
arbitrary probability weights.

Again, KI6.1 has zero diffusion and is not an admissible
counterexample to the target. Any successful Kakeya-based
argument must use positive jumps to prohibit these
intercept-direction correlations, or to establish a
quantitative decomposition such as KI3.1.

## Status and next precise obligation

**CHECKED by direct calculation in this note:** KI2 duality and
length scaling; KI3 sufficient measure-decomposition criterion;
KI4 conditional tube approximation and expected bad-time bound;
KI5 fresh-window coverage bound. These have not yet received an
independent proof audit. The source note checks cited theorem
statements, not their complete proofs.

**CONDITIONAL / unresolved:** Actual-path measure domination
and directional coefficient control in KI3.1. Neither the
available low-dimensional maximal estimates nor the full
dimension theorem supplies them. Restricting to spatial d=2
or3 changes the available exponents but does not remove this
interface. A useful next task is to exploit the lower jump
bound to obtain a quantitative bound on the part of
occupation with singular conditional tube placement, while
retaining its predictable dependence on the incoming mark.
This is more precise than assuming a generic Kakeya theorem
already yields PO.

No affirmative or negative conclusion about the original
full-class Holder estimate is asserted.
