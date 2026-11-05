# Reconstruction of the common-reference moving-boundary theorem

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.

CANDIDATE_VERSION: `common_reference_receiver_boundary_20261026b.md`,
Git blob hash `482cf8a28e1b21b32db8350eedbc4e08a5d545f5`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete source reconstruction by a
separate live agent. The reviewer proposed the common-reference extension
and an alternative grazing argument; the author supplied the simpler
thin-strip first-hit lemma actually used. This is coauthor-aware scrutiny,
not a fresh-context audit, formal verification, or expert certification.
VERDICT: NO_GAP_FOUND in the stated finite-cutoff and classical-test scope.

## Density argument reconstructed

For `K=c(r,x)a(u)k0(u'-u)` with even k0, the measure
`m=dx du/a(u)` makes each cutoff jump kernel reversible. Transport
`-u partial_x` is skew relative to this measure because the weight is
independent of x and r. Thus the forward density relative to m obeys
`q_r=u q_x+L_r^epsilon q`. The backward transport characteristic ending
at (r,x,u) is `x+u(r-s)`, matching the candidate's mild formula.
Its finite-rate gain is positive and its loss rate equals the gain on
the constant function one. Positive mild iteration therefore preserves
the interval `[0,M]`. The actual forward probability density is p=q/a,
so `p<=M/a` uniformly in epsilon. Killing only decreases the sublaw.
No source derivative of a or c is used, and no infinite-activity rough
process is needed for this finite-rate argument.

The same proof applies to CRB6's general common bounded weight m(u):
the assumed detailed balance is preserved by the symmetric radial
cutoff, and q=p/m has the same positive dual evolution. The initial
bound is `M=||H||infinity/(l inf m)`, so the exit density becomes
`M m(u)` times the relative outward speed. This additional premise is
not inferred from increment evenness.

## First-hit boundary argument reconstructed

Let d be continuous, absolutely continuous, positive before its first
zero tau, and let phi be nonnegative and continuous at tau. For s<tau
sufficiently close and 0<h<d(s), the Lipschitz chain rule gives

`integral_s^tau 1_(0<d<h)(-d')dr=h`.

Replacing -d' by its positive part and phi by its local lower bound
`phi(tau)-eta` proves CRB3.1. This remains true at a tangential first
contact; a nonzero derivative at tau is unnecessary. Extra earlier
visits to the strip can only increase the nonnegative integral.

For the finite-rate receiver, a first zero of the continuous adapted
spatial distance is predictable. Its jump compensator is continuous
in time, hence the receiving velocity has no jump at that stopping time.
Consequently `Phi(r,U_r)` is continuous at a spatial exit for continuous
Phi. Source boundary velocities need only determine their absolutely
continuous positions; their possible velocity jumps do not affect
continuity of the distance. The right-distance derivative is
`d'=U-V1`, giving the outward factor `(V1-U)+`; the left factor is
`(U-V0)+`.

Pathwise first-hit inequality, Fatou, and the joint density bound give

`integral Phi dnu_R <= liminf_h E I_h
 <= M integral Phi(r,u)(V1(r)-u)+/a(u) dr du`.

The final upper bound is independent of h because the spatial strip has
length h. This is the correct Fatou direction. Compact continuous tests
then determine domination of the finite Borel exit measures. The set
u=Vi(r) has zero dominating measure, so the result itself rules out
grazing-exit mass without assuming that conclusion beforehand.
Velocity exits remain a separate channel with their overshoots retained.

## Classical interface and source-record scope

Before exit, the finite-cutoff receiver applied to the original classical
f has drift `-h+(L^epsilon-L)f`. Increment evenness cancels the linear
Taylor term, and the remaining integral of `w^2 |w|^(-1-sigma)` below
epsilon is `C epsilon^(2-sigma)`. Hence CRB4.1 follows with the individual
compact second derivative of f. The domination constant is independent
of this derivative and of epsilon. The order of limits fixes l and f
first; no uniform curvature estimate or full rough-law convergence is
claimed. Absolute continuity of the alive joint law legitimates the
essential source norm. Exterior exit values are retained rather than
silently replaced.

Conditioning on a complete independent boundary record leaves the
receiver coefficients and driving law unchanged. It proves domination
on that full record, but cannot establish optional source inequalities
after revealing the source future. The candidate explicitly requires
those source estimates in their original filtration and genuine receiver
stopping/generator conditions for Dynkin's formula.

SCOPE_CHECKED_AND_NOT_CHECKED: the auxiliary boundary-law theorem and
its displayed classical consistency estimate were checked. A low-gap
initial uniform interior receiver, a desired exit-channel lower bound,
compatibility with the exact original observation clock, and a common
bounded reference for arbitrary target kernels were not proved. No
target Holder theorem or counterexample follows from this audit.

ISSUES: no material gap found.
NEXT OBLIGATION: connect an initial small-gap receiver law to this
boundary comparison, or replace the common-reference premise by a
uniform forward-density/exit-law bound valid for the full target class.
