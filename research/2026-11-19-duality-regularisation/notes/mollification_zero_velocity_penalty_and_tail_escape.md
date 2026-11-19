# Removing the velocity penalty: what native growth does and does not confine

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: exact geometric diagnostics and a tail-escape implication.
Independent audit requested. No native PDE counterexample is asserted.

Input: the complete exact ZBU32 native fields, source blob
`13364903477669cc33c67f721b252a011b191c57`, and its globally unit sharp
same-time metric. This addresses the proposal to set B=0 in the
actual-velocity centered envelope and rely on the native barrier itself
to bound every low contact.

## 1. The unpenalized formal source comparison is favorable

At fixed c(t)=T_*-t and Q>0 consider

    U_i(t,Y)=inf_(a,v) [h_i(t,a-cv,v)+Q|Y-a|^2].       (Z1)

At an attained true contact, changing Y by cw and the contact by
`(a,v)->(a+cw,v+w)` preserves the penalty and the original spatial
position. Thus the output second difference is at most the original
velocity second difference, and the whole paired receiving gap is
nonnegative. The widened source algebra has no positive penalty
defect. Output semiconcavity is `delta_(cw)^2 U_i<=2Qc^2|w|^2`.

These statements by themselves do not establish attainment, original
source validity at a selected approximate minimizer, or compactness
of the original receiver velocities. Those are separate obligations
when no velocity penalty is present.

## 2. Individual native fields need not be coercive from geometry alone

At a fixed time, write the exact fields without the approximation
correction as

    h_0=[U+B_1-1+C_*alpha t]/alpha,
    h_1=[B_0-U+C_*alpha t]/alpha,                    (Z2)

where `B_i=B_alpha(z-zbar_i(t))`, `B_alpha>=d0^alpha`, and B_alpha
equals d0^alpha outside its fixed inner smoothing region.
The raw profile has coefficient ONE in its global d0^alpha modulus.
The positive growth of B_i alone does not imply positive growth of
h_i: the U contribution has the opposite sign for one color.

Here is an explicit geometric calibration at t=0. Take any unit
metric-separated anchors z0,z1 and set

    U(z)=1-d0(z-z1)^alpha.                            (Z3)

For 0<alpha<=1, the metric and concavity imply that U has the exact
unit d0^alpha modulus and the exact anchor values U(z0)=0, U(z1)=1.
The two fields in (Z2) at t=0 are globally nonnegative:

    alpha h_0=B_1-d0(z-z1)^alpha>=0,
    alpha h_1=d0(z-z1)^alpha+B_0-1>=0.

The second inequality follows from
`d0(z-z1)^alpha+d0(z-z0)^alpha>=d0(z1-z0)^alpha=1`.
Nevertheless h_0 is exactly zero outside the inner smoothing region
of B_1. At any fixed Y and c, take a=Y and |v| tending to infinity.
These are zero-height competitors for (Z1), with unbounded original
velocities and no quadratic output cost.

This calibration is NOT asserted to satisfy the original kinetic PDE
or its native source history. It proves the narrower point required
here: the saved sharp modulus, barriers, exact anchors and global
nonnegativity do not supply an individual coercive low-contact bound.
An additional use of the equation would be necessary.

For a fixed finite j, bounded W_j plus the exterior correction E_j
eventually restores growth of h_(i,j). Its contact compact can depend
on j. A contact at velocity comparable to the growing R_j can remain
inside the region where W_j approximates the cancelling native profile.
Consequently finite-stage attainment alone does not provide a radius
R(H) uniform through the j-first limit, nor the all-contact buffer
previously furnished by a positive velocity penalty.

## 3. A genuine restriction on escaping contacts

There is, however, a useful paired implication. Fix one physical time,
a bounded forecast Y region, and finite c,Q,H. Suppose

    z_n=(a_n-cv_n,v_n),
    |a_n| bounded,       |v_n|->infinity,
    h_1(t,z_n)<=H.                                     (Z4)

Take the native exponent below
`min(1,8sigma/(1+sigma))`, as its inherited ceilings already ensure.
For every fixed phase point z and either ballistic anchor one has

    B_i(t,z_n)-d0(z_n,z)^alpha ->0.                    (Z5)

To check this without a hidden spatial bound, put r_n=|v_n|. Since
`|x_n|=O(r_n)`, the eighth-power gauge gives, uniformly for each fixed
reference point,

    d0(z_n,z)^alpha
       =r_n^alpha+O(r_n^(alpha-1))
                       +O(r_n^(alpha-8sigma/(1+sigma))).

Both errors vanish under the displayed exponent ceiling. The same
expansion applies to B_i once its radius is outside the inner smoothing
region. This proves (Z5) even when c is nonzero.

From (Z2), (Z4), and the global unit modulus,

    U(t,z)>=U(t,z_n)-d0(z_n,z)^alpha
           >=B_0(t,z_n)-d0(z_n,z)^alpha
                                     +alpha(C_*t-H).

Let n tend to infinity. Therefore

    U(t,z)>=alpha(C_*t-H)        for EVERY phase point z.  (Z6)

The symmetric statement is

    h_0(t,z_n)<=H along such an escaping sequence
       implies U(t,z)<=1+alpha(H-C_*t) globally.          (Z7)

These are exact one-sided range consequences at that same physical
time; no future-time consequence is inferred from them.

## 4. One escaping color confines the other color's low set

If (Z6) holds, then for every phase point

    h_0(t,z)>=[B_1(t,z)-1]/alpha+2C_*t-H.

Hence `h_0(t,z)<=H0` implies

    d0(z,zbar_1(t))^alpha<=1+alpha(H0+H-2C_*t),
    d0(z,zbar_1(t))<=exp(H0+H).                       (Z8)

If the first right side is nonpositive the low set is empty. Otherwise
the second line follows from `log(1+u)<=u`, and remains uniform as
alpha decreases. Interchanging the two colors gives the corresponding
bound centered at zbar_0 after (Z7).

Thus both colors cannot have escaping sequences at finite fixed low
levels in a bounded forecast region. This is a PAIR restriction; it
does not make the escaping color's own low set compact. Nor does it
identify its original receiving velocity with that of the bounded
color. The full shared-receiver estimate still needs a finite radius
for both relevant contact populations or a replacement that prices
the unbounded population.

## 5. Consequence for the proposed source-free envelope

Setting B=0 removes the explicit penalty source and the B contribution
to the conditional Jensen bound. It also removes the present individual
contact-confinement proof. Formula (Z8) is a real additional restriction,
but it leaves one possible escaping population and does not by itself
justify passing a source inequality through contacts at infinity.

A usable next lemma would either rule out (Z4) by the ORIGINAL native
source history at a quantified cost, or retain its one-sided global
range consequence (Z6) in the same actual source/receiving budget.
It would be incorrect to replace that missing lemma by the assertion
that each original G_i already makes h_i coercive.
