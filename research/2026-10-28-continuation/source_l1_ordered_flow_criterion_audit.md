# Independent audit of the L1 ordered-marginal criterion

Date: 2026-10-28. Reviewer: `/root/source_geometry`.
Reviewed source: source_l1_ordered_flow_criterion.md, frozen Git blob
`4dd8583d6b18e719702aaf0ba8de8ea893569570`.
Verdict: **NO_GAP_FOUND in the stated scoped theorem.**

This is a reconstruction by a different author from LOF. The reviewer
suggested the marginal-only strengthening before this frozen version;
the argument below checks that strengthening without assuming the actual
reference paths follow the deterministic coordinate map.

## LA1. Null-set pullback and the observed density

The map T and its inverse are jointly locally Lipschitz homeomorphisms
between open subsets of the two-dimensional spacetime plane. A null set
E in coordinate space has null image T(E); this elementary Lipschitz
null-set property follows by compact localization and square coverings.
Therefore an absolutely continuous observed occupation pulls back to an
absolutely continuous beta_0 dt da. The direction of the map here matters:
the forward map T, not its inverse, gives this implication.

Conversely the reference pushforward is absolutely continuous because
T^(-1) takes physical null sets to coordinate null sets. The independent
requirement that Psi be locally Lipschitz is also what makes the observed
coordinate path Z_t=Psi(t,X_t) absolutely continuous.

No density lower bound, upper bound, or Jacobian formula is needed.

## LA2. Segregation survives marginal domination

A family nu_t<=mu_1(t) inherits chi=1 for dt nu_t-almost every point.
Pullback is exactly rho(a)dt da by its specified marginal form. The
observed pullback inherits chi=0. Thus beta_0 rho=0 almost everywhere,
which gives rho(Z_t)=0 for dt times P on the observed tag. This follows
by integrating the bounded indicator 1_{rho>0} against beta_0; there is
no integrability assumption on the product beyond its a.e. zero value.

The argument uses no kinetic equation for nu, no path-subpopulation
realization of nu, and no restriction of an evolution equation to U.
The general marginal-only and local dominated-family versions are valid.

## LA3. Direct geometric lemma

If z is absolutely continuous then it maps time-null sets to spatial-null
sets. If rho(z)=0 a.e. and z connects points a<b with integral_a^b rho>0,
continuity forces every point of {rho>0} intersect (a,b) into z(E), where
E={t:rho(z_t)>0} is null. That image cannot have the required positive
measure. This proves rank constancy and, under full support, coordinate
constancy. The reasoning does not require that F composed with z be
absolutely continuous, and does not assume an a.e. derivative chain rule
along the observed path.

This is the substantive distinction from the direct CDF mollifier proof:
it uses a regular spatial coordinate path and a stationary L1 density
in that coordinate rather than a product of two physical densities.

## LA4. Global time versions and local components

The global marginal identity at a.e. time extends to every deterministic
time by testing bounded continuous functions and continuity of both
marginal families. The displayed CDF identity follows as equality of
measures, without choosing a common exceptional set for all x.

For the local theorem, each observed path's residence-time set in U is
open. Any two times in one connected component can be covered by a
compact subinterval contained in that component. Applying the geometric
lemma there establishes constancy throughout the component. Fubini first
fixes one full-probability set where the occupation property holds, so no
uncountable union of exceptional probability sets is used. Fixed staying
events are permissible restrictions of the already absolutely continuous
observed occupation; they are not changes of martingale law.

## LA5. Essential scope

LOF does not infer jointly bi-Lipschitz coordinates from two arbitrary L1
occupation densities. Nor does an absolutely continuous measure component
supply a fixed set of trajectories with absolutely continuous occupation.
The moving atomic observed line supplied in LOF5 correctly shows why
observed occupation absolute continuity is indispensable.

The theorem is therefore a valid positive L1 criterion with an additional
ordered-marginal geometric hypothesis. It is not by itself a resolution
of the unrestricted kinetic stable problem. The separate LFS note adds
the actual stable no-coincidence argument to this criterion.
