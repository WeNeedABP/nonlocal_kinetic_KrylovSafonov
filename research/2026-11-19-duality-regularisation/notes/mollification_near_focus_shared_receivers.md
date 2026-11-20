# Near-focus contacts: a full shared-receiver ball forces original curvature

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary native geometry and a limitation of the generic
source/contact certificates; independent audit requested.

Exact native input: ZBU32,
`research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
blob `13364903477669cc33c67f721b252a011b191c57`, Sections 1, 2 and 4.
The complete source was read. Use its original nonnegative normalized
fields h_i,j, original full receivers, source-valid growing boxes and
native limit order. The pointwise receiving estimate below does not
require a phase-space density.

## 1. The same-velocity cross-position gap is uniform in the receiver

Write sigma=2s and retain ZBU's exact same-time metric

    d0((x,v),(x',v'))=(|v-v'|^8
                         +|x-x'|^(8/(1+sigma)))^(1/8).

Inside the original approximation box the normalized fields obey

    h_0,j(z)+h_1,j(z)>=[2exp(-c0 alpha)-1]/alpha,
    |h_i,j(z)-h_i,j(z')|
       <=[d0(z,z')^alpha+2delta_j]/alpha+C_B|z-z'|.   (N1)

The nonconstant cutoff vanishes at all comparison points in this
box; its constant part cancels in the second line. The barrier's
Euclidean derivative bound is uniform in velocity, including large
but fixed receiving balls.

Fix rho=exp(-L)<=1. If two original positions satisfy

                    |x_0-x_1|<=rho^(1+sigma),        (N2)

then for EVERY receiver velocity u for which the comparison points
are in the box, (N1) gives

    h_0,j(t,x_0,u)+h_1,j(t,x_1,u)>=Gamma_(alpha,j),
    Gamma_(alpha,j)=
       [2exp(-c0 alpha)-1-exp(-alpha L)-2delta_j]/alpha
                                        -C_B rho^(1+sigma).
                                                               (N3)

The prescribed j-first, alpha-second limit is

    Gamma_(alpha,j) -> L-2c0-C_B rho^(1+sigma).        (N4)

The key point is that the same velocity u occurs on both sides.
No small receiver-velocity ball or receiver-velocity regularity is
needed to transfer the spatial difference in (N3).

## 2. Two low senders force a full-dimensional receiving cost

Suppose two original sender/contact points `(x_i,v_i)` satisfy

    h_i,j(t,x_i,v_i)<=H,        |v_i|<=R,

and (N2), with R>0. For any u in B_R, set `w_i=u-v_i`. The opposite
literal receiver for sender i is `2v_i-u`, at the SAME position x_i.
Its field is nonnegative. Hence

    delta_(w_0)^2 h_0,j(t,x_0,v_0)
     +delta_(w_1)^2 h_1,j(t,x_1,v_1)
        >=Gamma_(alpha,j)-4H.                        (N5)

Choose L so that the limit in (N4) exceeds `4H+2gamma` for some
fixed gamma>0. Then for sufficiently small alpha and subsequently
sufficiently large j at that alpha, the right side of (N5) is at
least gamma. The fields, source region and limits have not changed.

Since each |w_i|<=2R and `|d_0|+|d_1|>=d_0+d_1`, integrate (N5)
over the WHOLE receiver ball B_R to obtain

    sum_(i=0,1) int_(R^d) |delta_w^2 h_i,j(t,x_i,v_i)|nu(dw)
         >=gamma |B_1| 2^(-d-sigma) R^(-sigma).       (N6)

Each individual integral dominates its restriction to u in B_R
after the change w=u-v_i. The density on that restriction is at
least `(2R)^(-d-sigma)`. Its possible singularity at u=v_i does
not invalidate a lower bound; original classical regularity makes
the full small-mark curvature integral legitimate. All opposite
receivers are retained in (N5). Nonnegativity is global, so no
equation at those receiving points is required.

Thus the receiver volume R^d cancels the dimensional part of the
stable tail. There is no factor rho^d/R^d from comparing only a
small ball around one opposite contact velocity. Formula (N6)
uses the complete shared velocity fiber.

For local native approximants, fix R, the spatial gate, and all
other parameters before the j limit. The positions `(x_i,u)` with
u in B_R then lie inside the growing approximation box for large
j, as required by (N1). Their true opposite receiver values remain
globally defined even if not inside that box.

## 3. Forecast contacts meet the spatial premise near a focus

At one physical time let both selected contacts have the same
forecast output y and quadratic output penalty at most H:

    x_i=a_i-c(t)v_i,
    |y-a_i|<=sqrt(2delta H),       |v_i|<=R.

Then

    |x_0-x_1|<=2sqrt(2delta H)+2|c(t)|R.             (N7)

Choose the parameters and observation interval so the right side
is at most rho^(1+sigma). Equations (N3)--(N6) apply even if the
two contact velocities are far apart. This is the precise useful
effect of approaching the focus: spatial matching improves without
silently identifying their hidden velocities.

For output mollification the two contact shifts can differ. If
`|xi_i|<=eta sqrt(2delta)`, the right side of (N7) must be increased
by `2eta sqrt(2delta)`. The original sampled envelope heights must
also be low. A sufficient guarded condition is

    V_i(t,y)<=H/4,       eta<=sqrt(H)/4,

because the square-root estimate gives
`sqrt(U_i(t,y-xi_i))<=sqrt(V_i(t,y))+2eta<=sqrt(H)`.
This explicitly supplies low height for every sampled contact;
the unguarded assertion `V_i<=H` would not do so.

The original-curvature reserve in the signed/bounded-penalty source
notes can pay (N6). To integrate it against two conditional contact
populations, take a coupling of their LOW contact laws at each common
Y fiber. Both marginal expected curvatures then retain exactly their
own original contact/receiver meanings. The mass of this coupling
must come from the same actual forecast history; it is not inferred
from a different row's overlap.

## 4. What the generic source estimates do and do not compare

The one-focus common terminal position mass in the two-focus note
has scale T^(1+sigma). Suppose, for a preliminary certificate test,
one uses a near-focus interval on which |c(t)| is comparable to T,
and a permitted original-position tolerance ell_x. Then (N7) forces
the contact radius to be at most a constant times ell_x/T once the
quadratic offset has been allocated part of the tolerance.

For the fractional penalty, the source-free bound is
`B(T)=C T b^(sigma/p)`. The generic height and contact-gate losses are

    B(T)/h,           B(T)/(b R^p).

Their maximum is minimized at `b=h R^(-p)`, yielding

    C T h^(sigma/p-1) R^(-sigma)
       >=c T^(1+sigma)h^(sigma/p-1)ell_x^(-sigma).    (N8)

This is a lower bound on the displayed optimized UPPER certificate,
not on actual contact failures. It says those generic bounds alone
do not produce an arbitrarily small multiple of the same focus
communication scale at fixed h and ell_x.

For the bounded penalty, a height threshold k_* b gives the generic
loss certificate `C T R^(-sigma)`. The same geometric restriction
again leaves scale `T^(1+sigma)ell_x^(-sigma)`. Shrinking b does not
alter that ratio. Taking an observation interval much closer to the
focus relaxes the radius restriction, but also changes its physical
duration and the receiving curvature factor R^(-sigma) in (N6);
those factors must be retained in the integrated comparison.

The native source adds A0/H in capped normalization, or A0 in the
uncapped normalized fields used in (N1)--(N6). None of these source
terms disappears in (N8). The positive new fact is the full-fiber
curvature lower bound (N6). Closing the same-history upper/lower
comparison still requires an improvement over the generic height/
contact losses or a use of the actual signed source/receiving reserve.
