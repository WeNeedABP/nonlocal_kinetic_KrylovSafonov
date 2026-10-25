# Audit of the canonical Legendre contact budget

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
CANDIDATE: `causal_legendre_measure_20261025.md`, whole CLM1–CLM5.
CANDIDATE_HASH: `5b702ce666c262b0d5c1540ae499447bf34a2727`.
DEPENDENCIES_RECONSTRUCTED: finite-tree CCE1–CCE2 at
`a8e05967a60e1445c4d611c3e30fcb98b4a2068f`; the central-tail and
convex supporting-gap mechanisms CNC2–CNC3 at
`ced858db1684c7b93219abd050586c2ef9523382`.
VERDICT: **NO_GAP_FOUND for the exact CLM construction, contact support,
and full-class projected source bound.** No geometric height estimate,
finite-exponent estimate, or full-target Holder conclusion is included.

## CLM1 and finite-tree semiconvexity

The stationary cone M(R-|v|)/(R-r) is nonnegative, velocity-concave,
causal, and at least M on B_r. It therefore majorizes the obstacle.
The least-majorant property bounds Gamma by that cone. Maximizing its
linear comparison proves F=R|p| for |p|>=M/(R-r), with the appropriate
velocity boundary point attaining equality. This gives the stated
bounded slope region for the budget.

The zero extension to negative times has a finite lower Hessian bound
in (t,x). On the positive-time side this follows from the smooth compact
obstacle. At t=0 its spatial derivatives vanish, while u_t(0+,x,v)>=0.
The jump of the gradient is therefore a nonnegative normal Hessian
measure, with no adverse mixed jump. Equivalently, the directional
first derivative has a nonnegative jump on every line crossing that
hyperplane. A common obstacle-dependent semiconvexity constant works
uniformly in v on the compact velocity range.

Allowing a waiting branch to pass below time zero creates only zero
subsequent rewards, because future waiting is still backward in time.
Stopping such a branch at its first crossing of time zero gives the
same zero reward. Thus the unrestricted finite control set has the
same supremum and is independent of the root (t,x), for fixed root v.
Each fixed tree is a convex combination of translations of u in (t,x),
with total weight one. Its lower Hessian bound is the same common
constant, independently of the number of leaves and waiting lengths.
Taking the supremum preserves semiconvexity. Finally each fixed-v
expression Gamma+C|(t,x)|^2/2-p dot v is jointly convex in (t,x,p),
so their supremum proves CLM2.1 exactly.

Local Lipschitz continuity and almost-everywhere Alexandrov expansion
follow for this finite-valued semiconvex function. At differentiability
points all velocity maximizers coincide with -F_p. Keeping that same
velocity in the causal waiting inequality gives F_t-F_p dot F_x>=0.
No twice differentiability of Gamma is used here.

## The off-contact patch reconstructed in detail

At an Alexandrov point, the quadratic Taylor polynomial of F plus
eta times the full squared distance lies above F on a sufficiently
small neighborhood. Convexity in p makes the p-Hessian of the Taylor
polynomial nonnegative; the added term makes it strictly positive.
The local partial Legendre minimizer is therefore smooth and remains
interior to the chosen p-neighborhood near the contact.

For every such p, Gamma<=F+p dot v<=P+p dot v. Taking the local
infimum proves that the partial Legendre transform phi is an upper
test for Gamma, with equality at v0=-F_p. Differentiating the smooth
partial transform gives phi_vv=-(P_pp)^(-1)<0 and
T phi=F_t+v0 dot F_x=A at the contact.

If Gamma>u and A>0, continuity gives a positive obstacle gap nearby.
A further sufficiently small positive full quadratic term makes the
upper contact strict without destroying strict velocity concavity or
positive T phi. On a small product neighborhood its gap above Gamma
is bounded below on the neighborhood boundary. Subtracting a still
smaller constant therefore yields a lowered upper test which remains
above u and lies above Gamma on a collar of that boundary, but below
Gamma at the center.

Patching by the minimum preserves the constraints. For every fixed
(t,x), the minimum of two concave functions on the local velocity
slice is concave; agreement on a collar with the unchanged Gamma
then gives global velocity concavity by local-to-global concavity on
the convex ball. Along each free characteristic, the local minimum
of two nondecreasing functions is nondecreasing; the unchanged collar
again joins the local pieces without a jump. The modified function is
still bounded, nonnegative, has the same traces, and is a strict
lowering of the least majorant. This is the required contradiction.

Boundary maximizing velocities have F=R|p|; differentiability and the
lower bound F>=R|p| force the (t,x) derivatives to vanish there.
For a zero-height interior maximizer, p!=0 is impossible because a
boundary point has positive linear reward; at p=0 the nonnegative
function F(t,x,0) has a zero minimum and its (t,x) derivatives vanish.
These cases verify the entire contact-support assertion CLM3.3.

## Actual source contact and nonlocal estimate

At a positive obstacle contact, every concave supergradient of Gamma
is D_vu: compare the smooth lower obstacle with the affine upper
support in both signs of each velocity direction. The smooth upper
test phi also touches u, so its (t,x) derivatives equal those of u.
Thus the asserted p=D_vu and A=Tu identities are justified.

The nonlocal gap is finite at such a contact. Locally, concavity makes
its centered differences nonpositive; domination of the smooth lower
obstacle bounds their negative parts by C|w|^2. The remaining tail is
bounded and integrable. The central-tail absorption from CNC2 requires
only a concave supporting plane and the zero exterior extension, so
it applies without a smooth envelope. It yields
A+(lambda/4)N_Gamma<=g on the chosen full-measure spacetime fibers.

Those fibers can indeed be chosen independently of the contact slope.
The extremal operator of the stipulated smooth compact-velocity u is
continuous in v by dominated convergence, using a local uniform
second-difference bound and its bounded tail. Fubini therefore extends
the source inequality from almost every v to every v on almost every
(t,x) fiber. A second Fubini step gives almost every Alexandrov slope
on those same fibers. No evaluation of an arbitrary essential source
representative on a newly selected exceptional spacetime point occurs.

The supporting-plane gap W is convex and nonnegative. Its weighted
integral on B_(4a)(v0), a=kappa R, bounds its unweighted integral by
C a^(d+sigma)N_Gamma. Jensen's inequality on the balls B_a(y) then
bounds W on B_(3a)(v0). Comparing with y+/-a e bounds every subgradient
on B_(2a)(v0), so every supergradient of Gamma on B_r lies in the
stated ball of radius C a^(sigma-1)g around one positive contact
slope. All slopes with A>0 belong to that ball. Since A<=g there,
integration in p proves J_L<=C R^(d(sigma-1))g^(d+1).
If the positive-A slope set has zero measure, J_L=0 directly. No
determinant formula for a rough envelope is needed in either case.

## Exact scope and provenance

The moving-corner illustration is correct: for Gamma=min(t,1-|v|),
F=t+(1-t)|p| on |p|<=1, so J_L=1 although the ordinary a.e. Hessian
product vanishes. This confirms the relevance of the canonical
Legendre definition; it does not establish a height bound from J_L.

The reviewer shares the project's earlier Moreau and Monge–Ampere
context and had read the causal-envelope construction and nonlocal
contact interface before this review. The finite-tree semiconvexity,
partial-Legendre patch, and nonsmooth source estimate were reconstructed
independently from the frozen source. No theorem about a finite Lp
geometric norm is inferred. In particular, later rounded-tent or other
geometric obstructions can coexist with a completely valid CLM source
interface; they concern an additional statement not proved here.
