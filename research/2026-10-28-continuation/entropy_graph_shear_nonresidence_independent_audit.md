# Independent audit of graph-shear simultaneous nonresidence

Date: 2026-10-28. Auditor: /root/lph_audit.
Source: `entropy_compatibility_graph_shear_nonresidence.md`, Git blob
`fd1bff77b6e4d69a60039a585f734402ff8c0990`.
Supporting EWS source: `entropy_compatibility_dual_weak_sard_countertest.md`,
Git blob `e810b741b1c82de684fdd9c3f306c914c06f399e`.
Verdict: **NO GAP FOUND** in the new graph-shear argument and its interfaces
with EWS. The separately checked Liu--Maly input and the saved EWS/MDI
construction remain imported premises; this audit does not independently
reprove that external construction.

## EGA1. The graph-coordinate Hessian calculation

Write p=grad U, D=1+epsilon p_y, and

    F(t,y)=(t,y+epsilon U(t,y)).

On the fixed compact patch choose epsilon sufficiently small that D is
bounded above and below by positive constants. Since U is C1 with
bounded gradient there, F is locally a C1 biLipschitz map. A smaller
convex ball in its image is sufficient for every asserted local result.

For U'=U composed with F^-1, direct matrix multiplication gives

    DF=[[1,0],[epsilon p_t,D]],
    DF^-T p=p/D,
    D_z(p/D)=D^-1 DF^-T D2U.

Consequently

    D2U'(Fz)=D^-1 DF^-T D2U(z) DF^-1.

This is precisely EGS1.1, including the scalar factor D^-1. The
Sobolev chain/product rules are valid because F and its inverse are
locally Lipschitz, p is bounded and W1,p, and the denominator stays
away from zero. The transformed Hessian remains Lp, positive
semidefinite and of rank at most one almost everywhere. Thus U' is
convex on the smaller convex ball.

The projective gradient map p->p/(1+epsilon p_y) is injective on this
region: its inverse is q->q/(1-epsilon q_y). Strict convexity of the
original differentiable U makes grad U injective; hence grad U' is
injective. For a differentiable convex function, an affine nontrivial
segment would have constant gradient there, so this implies strict
convexity of U'. The same formulas and the locally Lipschitz inverse
F^-1 preserve the specified Holder exponent of its gradient.

If D2U=rho (b,-1) tensor (b,-1), its null direction is (1,b). Applying
DF gives (1,b+epsilon(U_t+bU_y)), proving the claimed b' formula.
The second column of DF^-1 equals (0,D^-1), so rho'(Fz)=rho(z)D^-3.
Finally det DF=D, giving rho' dz'=rho D^-2 dz exactly.

## EGA2. Nonatomic planar measure and all thresholds simultaneously

The finite measure m=(b,U_t+bU_y)_#(rho dz) has no point atoms.
For fixed (b0,f0), its physical preimage lies in

    (1,b0).grad U=f0.

On each line parallel to (1,b0), the restriction of U is differentiable
and strictly convex. Its derivative in that direction is strictly
increasing, so the indicated level set contains at most one point of
each such line. Fubini gives planar Lebesgue measure zero, and hence
zero rho dz mass. This is a proof for each fixed pair and therefore
establishes the assertion that m has no atoms anywhere; it does not
mistakenly take an uncountable union of null sets.

Distinct straight lines intersect in at most one point, which has zero
m mass. Therefore the positive-mass lines form a pairwise disjoint
family modulo m-null sets. A finite measure has only countably many
such positive-mass sets: those with mass at least 1/n form a finite
family, and take the countable union over n. Thus only countably many
line directions can have any positive-mass fiber.

For the projections (b,f)->b+epsilon f, distinct epsilon correspond
to distinct fiber directions. Outside a countable set of epsilon, the
entire projected measure is nonatomic, meaning EVERY real projected
value has zero mass for that same selected epsilon. One may choose
such an epsilon arbitrarily small so that EGA1's diffeomorphism bounds
hold. Multiplication by the bounded positive weight D^-2 preserves
null sets, proving every-threshold nonresidence for rho' dz'.

Restriction to the smaller convex patch cannot create an atom. The
claim is local and uses one fixed larger patch throughout.

## EGA3. Rotation does preserve the simultaneous conclusion

At a nonzero transformed Hessian, rho'>0 almost everywhere, as follows
from rho'=rho/D^3 and the initial generic frame. Thus no Hessian trace
mass lies on the exceptional vertical direction. For any other fixed
direction, its null slope is one fixed finite b'=c, and

    trace D2U'=rho'(1+c^2)

on that direction's level set. Every-threshold nonresidence therefore
says that the trace measure assigns zero mass to every individual
projective direction, including the vertical one.

An orthogonal coordinate rotation preserves the trace density and
Lebesgue area while bijectively permuting projective directions. In
the rotated frame its rho density is bounded by the trace density.
Every new fixed velocity slope therefore still has zero rho mass.
This argument also pays the pole of the equivalent Mobius slope
transformation: that pole is one old direction with zero trace mass.
There is no need to assert that a single finite-coordinate slope chart
contains every possible direction pointwise.

Hence EWS's final generic rotation can be selected for its L2 spatial
Monge--Ampere projection and one-threshold inverse-gap condition without
losing EGS's simultaneous nonresidence property.

## EGA4. Monge--Ampere energy and precise scope

The transformed potential is still strictly convex C1,alpha with
alpha=3/4 and W2,3/2, with ordinary Hessian rank at most one. On a compact
sub-ball its gradient is continuous and injective. Invariance of domain
makes the gradient image of the interior open and nonempty, so the
restricted Monge--Ampere measure has positive mass.

The retained Holder bound gives

    mu(B(z,r))=|grad U'(B(z,r))|<=C r^(2 alpha)

after the usual compact localization. Since 2 alpha>1, the layer-cake
energy calculation gives finite 1-energy. This proves the exact input
needed for EWS's almost-every-direction L2 projection argument directly
for the new potential. No unsupported transformation formula for the
singular Monge--Ampere measure is required.

The final scope is correctly restricted. A nonatomic projected slope
measure need not have any finite negative-power potential: the stated
interval example puts mass comparable to n^-2 at distances exp(-n^2),
so its q-potential at zero diverges for every q>0. EGS supplies no
every-threshold quantitative inverse-gap bound, no finite positive
physical hinge-source identity, and no actual stable martingale law.
The full Airy weak-Sard countertest is stronger after this shear, but
the unrestricted kinetic theorem and actual-law graph exclusion remain
unresolved.
