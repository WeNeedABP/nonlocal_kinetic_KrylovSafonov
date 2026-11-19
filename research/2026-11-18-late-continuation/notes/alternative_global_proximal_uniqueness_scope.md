# Global uniqueness of a full quadratic proximal map is already semiconvexity

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **GPU31**, version 2.
Status: complete elementary scope lemma; independent audit requested.
This is not a regularity theorem for the original kinetic equation.

Full spatial and velocity Moreau regularization has a useful exact
material identity at a true winner. However, assuming a globally
smooth UNIQUE full-phase winner at fixed penalty parameters is not
a routine consequence of smoothing the field. The global uniqueness
itself imposes a Hessian bound. For a complementary pair at the
native normalization, that bound already rules out the unit gap.

## 1. An elementary global proximal uniqueness lemma

Let h be finite, continuous and nonnegative on R^N, and let G be a
fixed positive definite symmetric matrix. Put

    Q(z)=(1/2) z^T G z,
    F(z)=h(z)+Q(z).

Assume that for EVERY center a in R^N the global minimizer of

    h(z)+(1/2)(z-a)^T G(z-a)                            (GPU1)

is unique. Then F is convex; indeed it is strictly convex. If h
is C2, in particular

                         D2 h+G>=0.                     (GPU2)

Here is a proof retaining all coercivity details. Since G is
invertible, the center a is equivalent to an arbitrary linear
tilt p=Ga. The function F(z)-p dot z is coercive because h>=0 and
G is positive definite. Its unique minimizer z(p) exists. On each
compact set of p, comparison with z=0 and the quadratic lower bound
put all minimizers in a common compact. Continuity of h and
uniqueness then imply continuity of z(p): every convergent
subsequence of minimizers must minimize the limiting objective.

Define the finite convex conjugate

    F*(p)=sup_z [p dot z-F(z)].

The two maximizing comparisons give exactly

    q dot z(p)<=F*(p+q)-F*(p)<=q dot z(p+q).

Continuity of z(p) shows that F* is differentiable everywhere and
`grad F*(p)=z(p)`. This conclusion uses the unique ACTUAL maximizer
of F, not a silently convexified replacement.

Moreover F* is superlinear. For any R>0, let
`M_R=max_(|z|=R) F(z)<infinity`. For p nonzero, testing the point
`z=R p/|p|` gives

    F*(p)>=R|p|-M_R.                                    (GPU3)

As R is arbitrary, `F*(p)/|p|` tends to infinity. Consequently,
for any fixed z_bar, the continuous function
`F*(p)-p dot z_bar` is coercive and has a minimizer p_bar. Its
first-order condition gives

    z(p_bar)=grad F*(p_bar)=z_bar.

Thus EVERY point z_bar is a true minimizing point of one tilt
of F, and therefore has a global supporting affine function:

    F(z)>=F(z_bar)+p_bar dot (z-z_bar)   for every z.     (GPU4)

F is the supremum of these supporting affine functions, with
equality at each one's base point, so F is convex. If it had a
nontrivial affine segment, a supporting plane at an interior point
would also touch both endpoints. The corresponding tilt would
have two minimizers, contradicting uniqueness. This proves the
strict-convexity statement and hence GPU2 in the smooth case.

The EVERY-center quantifier is essential. Uniqueness at selected
centers or at almost every center does not supply this conclusion.
The lemma does not assert that an arbitrary native Moreau map is
single valued everywhere.

## 2. What two complementary full-phase maps would imply

At a fixed physical time, let the two nonnegative deficits be

    h_0(z)=[W(z)+B_0(z)]/alpha,
    h_1(z)=[1-W(z)+B_1(z)]/alpha,                       (GPU5)

where the fields are C2. Suppose BOTH full quadratic proximal maps
are globally unique at the SAME fixed positive penalty matrix G.
Applying GPU2 separately gives the exact matrix inequalities

    -alpha G-D2 B_0 <= D2 W <= alpha G+D2 B_1.          (GPU6)

For the spatial/velocity penalty in the proposed full Moreau route,

    G=diag(delta^(-1) I_d, 2b I_d),

with delta,b positive and fixed during the native limit. If the
deterministic barriers have `||D2 B_i||<=C_K alpha` on a fixed
phase compact K, then GPU6 gives

                         ||D2 W||<=C_(K,G) alpha.        (GPU7)

This is already a strong spatial AND velocity regularity premise.
The earlier velocity-only unique-selector assumption yields only
its velocity analogue; adding the spatial proximal minimization
changes its force materially.

To make the normalized-gap implication explicit, suppose K is
convex and contains a fixed ball `B(z_0,rho)` and a fixed second
anchor z_1. Assume, with constants independent of alpha,

    W(z_0)<=C alpha,
    W>=-C alpha on B(z_0,rho),
    W(z_1)>=1-C alpha.                                  (GPU8)

Taylor's formula with GPU7 at `z_0+-rho e`, for every unit e,
gives `|grad W(z_0)|<=C_(K,G,rho) alpha`. Taylor's formula along
the segment from z_0 to z_1 then gives

    |W(z_1)-W(z_0)|<=C_(K,G,rho,|z_1-z_0|) alpha,        (GPU9)

contradicting GPU8 for small alpha. This is a conditional
consequence of the precise displayed range and barrier hypotheses;
no unspecified global normalization is imported.

In the particularly simple case `0<=W<=1` globally and B_i=0,
GPU6 gives `-alpha G<=D2 W<=alpha G`. Optimizing the upper Taylor
bound along each direction also gives a global Lipschitz bound of
order sqrt(alpha). Thus a unit difference at a fixed phase distance
is impossible even without the more precise near-minimum estimate.

## 3. Consequence for the actual research route

BRF31, blob `4fd0b42c08b10d3ecfb0f668307007a94e0646b6`, explicitly
assumes a smooth unique actual proximal branch for its response
theorem. The proposed full spatial Moreau construction likewise
has valid exact smooth-envelope identities, such as

    U_t+V dot U_x=Th(t,Y,V),
    |U_x|^2<=2U/delta,

at its genuine winning phase (Y,V). GPU31 does not dispute those
identities or any correctly scoped proper-class current estimate.
It shows why their global unique-selector hypothesis cannot simply
be obtained from smooth native fields with fixed delta and b.

For example the bounded complementary SHC birth fields of
`root_periodic_shannon_frozen_selector_obstruction.md`, v1 blob
`9d5559e84f37fd9e54437872f622801bd219b6d2`, have a fixed spatial
unit gap and errors of order alpha squared at their anchors. Their
two full-phase maps cannot both have this global uniqueness for
fixed penalty parameters as alpha tends to zero.

A construction using rough or nonunique contact maps, a completed
graph, parameters depending on the native scale, or a smooth
surrogate instead of a true minimizer must prove its own exact
source, receiver, and response passage. In particular a completed
image current cannot be silently identified with actual winning
occupation. The earlier BPF/FRC response-weight obstruction explains
why that distinction can matter even for globally smooth finite
fields in a weaker one-field setting.

The lemma identifies a concrete extra premise in the full Moreau
repair. It neither proves that the original native fields have
GPU7 nor resolves the unrestricted kinetic Hölder target.

## 4. The explicit receiving gap at a nonunique spatial contact

The following additional diagnosis was pointed out by `/root`.
At a fixed time and center velocity, write the sequential spatial
Moreau envelope as

    U(x)=inf_y [D(y)+(x-y)^2/(2delta)],                  (GPU10)

where D is the true velocity-only proximal height. Suppose a center
x_* has two minimizing spatial contacts `y_-<y_+`. Then for EVERY y,

    D(y)>=U(x_*)-(x_*-y)^2/(2delta)=:P_*(y),

with equality at y_- and y_+. Thus on the interval filled by the
completed contact map the missing quantity is the nonnegative gap

    Delta_*(y)=D(y)-P_*(y)>=0.                          (GPU11)

An identity controlling the completed graph's parabolic envelope
value controls `P_*(y)+(x_*-y)^2/(2delta)=U(x_*)` there. It does
not thereby control the true receiving height
`D(y)+(x_*-y)^2/(2delta)=U(x_*)+Delta_*(y)` or its receiving
curvature. Equality at the two real contacts does not supply equality
at the inserted intermediate spatial points.

This defect can be arbitrarily large in the envelope geometry alone,
even with a nonnegative smooth D. For fixed delta>0 set

    U_*=1+1/(2delta),
    D_A(y)=U_*-y^2/(2delta)+A(y^2-1)^2,
    A>=1/(16delta^2).

The maximum of `u/(2delta)-A(u-1)^2` over u>=0 is
`1/(2delta)+1/(16A delta^2)`, so `D_A>=0`. At x_*=0,

    D_A(y)+y^2/(2delta)=U_*+A(y^2-1)^2

has exactly the two global minimizers y=+-1 and envelope value U_*.
The completed interval has defect `A(y^2-1)^2`, which at zero is A.
Neither the contacts nor the envelope value changes as A grows.
This is an envelope calculation only. It has NOT been supplied with
a uniform kinetic source inequality or complementary native history.

The general completed-image warning is inherited from FRC31 v2,
blob `0160af071617e7290ebbe6492c7bc359d8d25603`, and its explicit
SDO/BPF ancestry. GPU10--11 identify the exact additional spatial
Moreau receiving defect. Any rough cofactor/current passage must
pay or eliminate that defect using the actual source structure;
an area formula for the completed image alone does not do so.

Version record: v1, blob
`0829972601c7e1292d588af8426c30fe534c3315`, is preserved in
`../versions/alternative_global_proximal_uniqueness_scope_v1.md`.
Version 2 adds only this exact nonunique-contact diagnosis.
