# An escaping-color floor needs a quantitative physical-time argument

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: exact geometric calibration, not an original PDE example.

The preceding tail-escape note, blob
`e9c7ad1b73455a390e1e577287a97788fc3a06bc`, proves that an escaping
low tag1 contact sequence forces a global same-time floor for the raw
native profile, and confines the opposite tag0 low set. A natural next
question is whether that floor and the sharp anchor geometry already
force a positive receiving cost on one fixed velocity annulus at the
low anchor. They do not, as the following explicit computation shows.
Any useful surplus has to invoke the original physical-time equation.

## 1. Exact sharp profiles with an arbitrarily distant receiving onset

Fix d>=1, 0<alpha<min(1,sigma), k=1+sigma, a unit spatial vector e,
and R>1. Put

    P(x)=min(|x|^(alpha/k),1),
    Q_R(v)=(|v|-R)_+^alpha,
    U_R(x,v)=max(P(x),Q_R(v)).                         (E1)

The map v to (|v|-R)_+ is one-Lipschitz and nonnegative; concavity of
the alpha power therefore makes Q_R alpha-Holder with coefficient one.
The truncated spatial power P has coefficient one in the alpha/k
spatial modulus. Each branch separately has coefficient at most one
in ZBU's exact metric

    d0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/k))^(1/8).

The maximum of two functions with the same modulus again has that
modulus. Consequently

    |U_R(z)-U_R(z')|<=d0(z,z')^alpha,
    U_R>=0,
    U_R(0,0)=0,            U_R(e,0)=1.                (E2)

These are the exact unit sharp anchor values and the global floor,
for every R. At t=0 take precisely the ZBU barriers at those anchors.
The fields

    h_0=(U_R+B_1-1)/alpha,
    h_1=(B_0-U_R)/alpha                               (E3)

are globally nonnegative by (E2) and B_i>=d0(z-z_i)^alpha.

For every fixed x, as |v| tends to infinity,

    B_0(x,v)-U_R(x,v)
       =|v|^alpha-(|v|-R)^alpha+o(1)->0.              (E4)

The o(1) term is the same gauge expansion as in the tail-escape note;
for fixed x it only requires the inherited small-alpha ceiling.
Thus h_1 has a zero-level escaping sequence, while h_0 has the
opposite-color confinement supplied by that note.

## 2. The actual original receiving curvature at the low anchor

At (x,v)=(0,0), every receiver satisfies

    U_R(0,w)=Q_R(w),
    delta_w^2 U_R(0,0)=2(|w|-R)_+^alpha.              (E5)

In particular the complete paired curvature is ZERO on every mark
with |w|<=R. No fixed annulus can have a uniform positive raw-field
receiving surplus in this geometric class.

For the unit symmetric stable generator, all outer receivers remain
in the exact calculation:

    L0 U_R(0,0)
       =|S^(d-1)| integral_R^infinity
                         (r-R)^alpha r^(-1-sigma)dr
       =|S^(d-1)| R^(alpha-sigma)
                                  Beta(alpha+1,sigma-alpha). (E6)

The beta integral is finite because alpha<sigma. Its value tends to
zero as R tends to infinity at each fixed alpha. Thus even the full
positive stable receiving action has no structural lower floor based
on (E2)--(E4) alone.

## 3. Exact scope and continuation point

U_R is not asserted to solve the original kinetic equation, to have
the required classical source regularity, or to possess a native
positive-time martingale history. In fact those additional requirements
are precisely what a successful argument must use. This calculation
does not refute such an argument.

An escape implication at one physical time must also not be extended
to an entire interval without proof. A qualitative strong minimum
principle supplies no quantitative fixed-annulus floor in (E6).
The remaining task is to propagate the spatially separated high
anchor through the ACTUAL original equation over a fixed source-valid
time interval, with an integrated receiving surplus exceeding the
already retained alpha-scaled range/source allowance. The current
geometric escape lemma alone does not perform that propagation.
