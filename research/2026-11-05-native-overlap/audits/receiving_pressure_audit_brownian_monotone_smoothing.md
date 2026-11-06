# Independent audit of autonomous Brownian monotone smoothing

Date: 2026-11-05. Reviewer: `/root/receiving_pressure`.

CANDIDATE_VERSION: `../notes/native_overlap_brownian_autonomous_monotone_smoothing.md`,
Git blob `a46cc32bdc86c506a71cfe4744d9428e736b17a9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete written reconstruction by a
separate agent. The Gaussian-coordinate, occupation-kernel, monotone
change-of-variables, and proximal plateau arguments were independently
checked. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the scalar autonomous theorem, its
qualitative common-component consequence, and the stable-curvature
criterion excluding flat center intervals for `sigma>=1` were checked.
No result for an `x`-dependent native feedback graph, no uniform family
overlap estimate, and no exact-target conclusion is included.

VERDICT: **NO_GAP_FOUND in that stated proper-class scope.**

## 1. Gaussian decomposition and residual semimartingale

For `h_s=min(s/a,1)`, the covariance computation
`Cov(B_s-h_s B_a,B_a)=min(s,a)-a h_s=0` is exact. Finite-dimensional
Gaussian independence, extended to the residual continuous-path sigma
field, makes `Z=B_a` independent of the whole residual path `R`.
Before `a`, `R` is a zero-to-zero bridge; after `a` it is Brownian
motion independent of the bridge. The concatenation is continuous.

The bridge drift `-R_s/(a-s)` has almost surely finite total variation
up to its endpoint. Its expected absolute integral is finite because
`Var(R_s)=s(a-s)/a`, giving an integrable bound proportional to
`sqrt(s)/(sqrt(a)*sqrt(a-s))`. Thus the residual is a continuous
semimartingale through `a`, with quadratic variation `ds`; there is
no discarded endpoint drift or quadratic-variation defect.

The candidate's external source was inspected: Pitman--Yor,
*A guide to Brownian motion and related stochastic processes*,
[author-hosted PDF](https://www.stat.berkeley.edu/~aldous/205B/pitman_yor_guide_bm.pdf),
Sections 3.4 and 5.6.2, including the bridge formula on page 34;
Section 6.2, equation (74), and Section 6.2.1, equation (78), for
Brownian local time. The standard continuous-semimartingale
occupation formula is used with the actual quadratic variation
calculated in the next paragraph, not with an assumed Brownian law
for the transformed process.

## 2. Most fragile step: pathwise absolute continuity before mixing

Fix a level `y` of the Stieltjes measure `mu=dg`, and first restrict
to `[epsilon,T]`. The process

    Y_s^y=(y-c_0-R_s)/h_s

is a continuous semimartingale. Its deterministic coefficients are
bounded and of finite variation there, and its quadratic variation
is `h_s^(-2)ds`. Its occupation measure with respect to this quadratic
variation has a local-time density. Since `h_s>0` on that interval,
the ordinary-time occupation measure is absolutely continuous as
well. A countable sequence of positive `epsilon` proves the claim
on `(0,T]`; the single time zero contributes no ordinary time.

The exceptional event can be chosen so that the entire occupation
measure is absolutely continuous, rather than chosen separately for
each null set. One way to formalize the parameter Fubini step is to
view `(R,y)` as a measurable kernel into finite Borel measures on a
compact level interval. Absolute continuity is a measurable property
of that measure kernel; localization and a countable exhaustion then
allow Fubini against the fixed Radon measure `mu`. This gives, for
almost every residual path, absolute continuity for `mu`-almost
every `y` simultaneously. No averaged-density inference is used.

The Stieltjes identity

    A_R(v)-A_R(u)
      =int mu(dy) int_0^T 1_{u<Y_s^y<=v} ds

has the correct endpoints for right-continuous `g`. On a compact
center interval only bounded `y` can contribute, after localization
of `sup|R|`, so the mixture is locally finite. A mixture of these
pathwise absolutely continuous measures is absolutely continuous.
Right continuity of `A_R` follows directly by dominated convergence
from right continuity and local boundedness of `g`. Therefore this
Stieltjes calculation proves local absolute continuity of `A_R`
itself, including when `dg` is singular or has atoms.

## 3. Strict derivative and equivalence to Lebesgue measure

For the tail interval `[a,T]`, the residual is Brownian motion from
zero. Its continuous local time `L` gives the derivative

    F_R'(z)=int L(y-c_0-z) mu(dy).

On compact center sets the integration is over a common compact
`y` set. Uniform continuity of the compactly supported local time
and local finiteness of `mu` make this derivative continuous. Thus
the expression is a genuine continuous derivative of the tail
functional, not only a distributional derivative with an omitted
singular component.

Brownian local time at zero is strictly positive at a deterministic
positive time almost surely, by the inspected Levy identity and
the non-atomic positive running-extremum law. Continuity supplies
a random interval around zero where it is bounded below. Strict
increase of `g` means that `mu` charges every nonempty open interval.
It follows that the tail derivative is positive for every real `z`
on that same residual-path event. The nondecreasing prefix has an
almost-everywhere nonnegative derivative. Hence `A_R'>0` almost
everywhere, with finite derivative there by local absolute continuity.

The tail interval also proves surjectivity using the two unbounded
limits of `g`; its prefix cannot cancel those limits because it is
nondecreasing. Thus `A_R` is an increasing locally absolutely
continuous homeomorphism. The one-dimensional area formula and
`A_R'>0` almost everywhere give the null-set property for its inverse.
The direct map has the null-set property by its own absolute
continuity. Pushing forward the everywhere positive Gaussian density
therefore gives equivalence to Lebesgue measure conditionally on
almost every residual path, and then unconditionally.

The time-position occupation conclusion follows by ordinary Fubini
from the theorem at each fixed positive time. For two laws the
pointwise minimum of their positive-almost-everywhere densities has
strictly positive total mass. None of this gives a uniform lower
bound over varying monotone graphs.

## 4. Proximal plateaus and the exact order threshold

For a nonnegative lower semicontinuous profile finite almost
everywhere, the quadratic objectives are coercive and attain finite
minima. Adding the two minimizing inequalities at centers
`c_-<c_+` and velocities `v_0+q,v_0-q` gives

    delta_q^2 psi(v_0)+2b q^2 >=2b(c_+-c_-)q, q>0.

The corrected receiving gap is nonnegative at every quadratic
minimum. Its small-mark integral dominates a positive multiple
of `int_0^r q^(-sigma)dq`, which diverges exactly for `sigma>=1`.
The added quadratic term itself is locally integrable for `sigma<2`,
so the obstruction also follows from the stated finite receiving
curvature premises. No remote tail or whole-space operator passage
is needed for this part.

A flat interval of an autonomous selected proximal graph would
place the same `v_0` at this infinite receiving gap whenever the
Brownian center lies in the interval. Its positive Gaussian density
at every positive time makes the expected integrated budget
infinite by Tonelli. Therefore the finite budget excludes all such
intervals, and a monotone selection is strictly increasing.

Center ambiguities occur at at most countably many center values:
the disjoint interiors of their nontrivial minimizing-velocity
intervals can be assigned distinct rational numbers. A right-continuous
choice may alter a selection only on such a set, which Brownian
ordinary-time occupation does not charge. Finally, comparison with
one finite-profile velocity beyond any fixed `M` rules out bounded
minimizers at arbitrarily large centers; the nonnegative profile
gives the exact growing quadratic difference used in the candidate.
Both unbounded graph limits are therefore valid.

## 5. Scope distinctions verified

The historical PSM construction and its matching audit distinguish
a frozen-center pushforward from a Brownian-center time integral.
The historical HQC process uses conditional-mean velocities fixed
between grid times, and is not the autonomous instantaneous graph
in this theorem. The candidate correctly keeps both distinctions.

The unsupported next step would be replacing `g(c_0+R+h z)` by
`g(t,X^z,c_0+R+h z)` while treating the resulting `X^z` as independent
of the perturbation parameter. That feedback changes the whole
conditional map. The present proof does not make this substitution.
The native source/receiving mechanism must pay that additional
feedback, and any family limit also needs uniform overlap control.

ISSUES: no material mathematical gap found in the reviewed scope.
The audit does not upgrade the original target or the `x`-dependent
native overlap obligation.
