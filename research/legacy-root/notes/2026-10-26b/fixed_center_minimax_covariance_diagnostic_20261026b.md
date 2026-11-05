# Fixed-center envelopes: an exact matching identity and its covariance gap

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary algebra and local closure diagnostic; author checked,
independent audit requested. This is NOT a counterexample to the global
velocity-flatness lemma or to the kinetic Holder target.

Inputs inspected: complete `all_dimension_flatness_20261026.md` and
`supergeometric_flatness_20261026b_flatness.md`. The parent proposed
examining the exact fixed-center gradient coupling. The transverse
minimization below was proposed by this author; the parent independently
identified the transport-gradient covariance issue while this author
was deriving it. The local normal form makes that issue explicit.

## FCM1. Exact center-gradient equations

For a fixed structural kappa>0, set

    U(t,x,c)=sup_v [f(t,x,v)-kappa|v-c|^2],
    L(t,x,c)=inf_v [f(t,x,v)+kappa|v-c|^2].

The velocity extrema are taken over the admitted compact interior
velocity ball. Uniform fiber oscillation <=epsilon implies that every
optimizer is within sqrt(epsilon/kappa) of its center, and both
envelopes differ from g(t,x)=f(t,x,0) by at most epsilon.
At a differentiability/contact point,

    v=c+D_c U/(2kappa),  w=c-D_c L/(2kappa).

The original velocity-contact inequalities give

    U_t+c dot U_x+(D_c U dot U_x)/(2kappa)<=C,
    L_t+c dot L_x-(D_c L dot L_x)/(2kappa)>=-C.        (FCM1.1)

Here C is structural when f and the source are bounded by one and
the velocity contact neighborhoods are fixed. At nonsmooth points
the velocity optimizer must be retained; averaging a center subgradient
does not automatically average the transport term in (FCM1.1).

Also U+kappa|c|^2 is convex in c and L-kappa|c|^2 is concave. These
are exact envelope facts, not additional assumptions on f.

## FCM2. Transverse minimization matches average velocities

Fix a direction e and a>0. Put c=a e+b, d=-c, with b perpendicular
to e, and consider

    V(t,x,y)=inf_(b perpendicular e)
       [U(t,x,a e+b)-L(t,y,-a e-b)+2kappa|b|^2].     (FCM2.1)

Use a compact b ball whose boundary is outside the optimizer set.
Fiber flatness confines a minimizer to |b|<=C sqrt(epsilon/kappa).
The quantity being minimized is convex in b. At a differentiable
minimum,

    P_(e-perp)(D_c U+D_d L)+4kappa b=0.

Consequently the two contact velocities satisfy

    P_(e-perp)(v-w)=0.                               (FCM2.2)

At a kink the same statement holds for convex averages of active
contacts, rather than for each individual pair. The exact expansion is

    U_c-L_(-c)+2kappa|b|^2
      =sup_(v,w) [f(t,x,v)-f(t,y,w)
         -kappa|v-ae|^2-kappa|w+ae|^2
         +2kappa b dot P_(e-perp)(v-w)].             (FCM2.3)

Thus convex duality imposes E P_(e-perp)(v-w)=0 on a contact measure.
This is a genuine geometric cancellation. It does not yet supply a
closed first-order inequality for V.

## FCM3. The exact unclosed transport term

At a maximum of V minus a smooth spatial/time test, active dual
contact measures determine only averaged spatial gradients. If their
averaged gradients are p_x and p_y, the averaged transport term is

    E[v dot D_x f(t,x,v)-w dot D_y f(t,y,w)]
      =(E v) dot p_x-(E w) dot p_y + COV,

    COV=E[(v-Ev) dot (D_x f(t,x,v)-p_x)]
          -E[(w-Ew) dot (D_y f(t,y,w)-p_y)].         (FCM3.1)

The flatness assumption bounds values and optimizer displacement, not
the mixed spatial gradients in COV. A smooth outer value V does not
force COV to vanish. The following local model demonstrates this at
an actual smooth upper contact of V.

## FCM4. Local normal form with arbitrarily large adverse covariance

Work in two spatial and velocity dimensions and take e=e_1. Fix
kappa,a,delta>0, L_v>0 and L_u>2kappa. Let K>0 be arbitrary and set

    A=2aK/delta,   G(t,z)=aK t+K z_1.

In one spatial patch, build a smooth small-amplitude velocity profile
with two upper quadratic contacts at v_2=+delta and -delta. Near these
contacts, require the two upper-envelope branches to be

    U(t,x,(a,b))=G(t,x)+C_0
       +|-A x_2+2kappa delta b|
       +(-kappa+2kappa^2/L_u)b^2.                   (FCM4.1)

For example, near v_2=s delta, s in {-1,1}, take

    f_+(t,x,v)=G(t,x)+F_0-s A x_2
       +2kappa s delta(v_2-s delta)
       +(kappa-L_u/2)(v_2-s delta)^2,

independent of v_1 there. Maximizing over this quadratic branch gives
(FCM4.1), with C_0=F_0-kappa delta^2. Keep the sign-dependent x term
constant on each small velocity contact neighborhood. Smoothly join
the two neighborhoods below their maximizing levels; for sufficiently
small |x_2| and |b| the displayed branches remain the global maxima.
The entire velocity profile can have oscillation C kappa delta^2 by
using neighborhoods of size O(delta), flattening it outside them, and
restricting |A x_2|<=c kappa delta^2. This is a local construction.

In the other spatial patch, take a smooth lower well equal near w_2=0
to

    f_-(t,y,w)=G(t,y)+(L_v/2)w_2^2.

It can likewise be flattened outside a small neighborhood while
remaining above its minimum. Locally its lower envelope is exactly

    L(t,y,(-a,-b))=G(t,y)+[kappa L_v/(L_v+2kappa)]b^2.

Hence the expression minimized in (FCM2.1) is

    G(t,x)-G(t,y)+C_0
       +|-A x_2+2kappa delta b|+beta b^2,

    beta=2kappa^2[1/L_u+1/(L_v+2kappa)]>0.

For |x_2| sufficiently small its unique minimizer is the kink
b=A x_2/(2kappa delta). Therefore its value is SMOOTH:

    V(t,x,y)=C_0+K(x_1-y_1)
                   +beta A^2 x_2^2/(4kappa^2 delta^2). (FCM4.2)

At a point with x_2=0 the minimizer is b=0. The two upper contacts
have equal dual weights, and the lower contact is unique. They are

    v_+=(a,delta),  v_-=(a,-delta),  w=(-a,0).

Their mean transverse velocities match. The averaged spatial gradients
are p_x=p_y=K e_1, and the common-time derivative of their difference
is zero. A smooth test given by (FCM4.2) plus a positive quadratic
localization has a strict upper contact at this point.

Nevertheless, the individual contact data are

    f_(+,t)=aK,   D_x f_+(v_+)=(K,-A),
                   D_x f_+(v_-)=(K,A),
    f_(-,t)=aK,   D_y f_-(w)=(K,0).

Thus both upper transports are

    f_(+,t)+v_+ dot D_x f_+(v_+)
       =f_(+,t)+v_- dot D_x f_+(v_-)=2aK-delta A=0,

and the lower transport is aK-aK=0. These local upper/lower transport
contact inequalities have structural right sides. Yet substituting
only the averaged velocities and gradients would give the false
transport difference 2aK. The exact retained covariance is

    COV=-delta A=-2aK.                               (FCM4.3)

The discrepancy is arbitrarily large, while the velocity oscillation
can be made O(delta^2). The example uses ordinary smooth velocity
contacts, not an assumption that a soft maximum is a true maximum.

The parent pointed out a further strengthening. Subtract the SAME
velocity-independent quadratic

    [beta A^2/(4kappa^2 delta^2)]x_2^2

from both active upper branches (and from their smooth velocity
extension). This does not change velocity oscillation or any contact
gradient at x_2=0. It cancels the transverse quadratic in (FCM4.2)
exactly, so the minimized outer value becomes affine. A test equal to
that affine value plus a positive fourth-order localization has a
strict upper contact and ZERO transverse Hessian there. The covariance
(FCM4.3) is unchanged. Thus it cannot be controlled merely by the
outer test's transverse Hessian in this local argument. The permitted
spatial neighborhood may be decreased to keep all values bounded.

## FCM5. Exact scope of this negative diagnostic

The model is LOCAL: its spatial/time neighborhoods may shrink as K
grows, and it is not asserted to solve the kinetic PDE or all envelope
inequalities on a fixed domain for every center. It therefore does
not refute the desired derivative-free all-dimensional flatness
statement, nor does it provide an admissible target counterexample.

What it does refute is the proposed local closure step

    mean transverse velocity matching + smooth outer minimax value
                  implies no adverse transport-gradient covariance.

Even the exact center-gradient identities do not make that implication
valid. A successful use of the fixed-center system must exploit
additional global compatibility across centers, time, or contacts,
or estimate (FCM3.1) by information not present in this local argument.
The existing logarithmic/double-logarithmic derivative losses are not
removed by (FCM2.1) alone.

## FCM6. A formal partial Legendre transform has the same kink issue

Define

    Psi=U+kappa|c|^2,   Chi=kappa|c|^2-L.

Both are convex in c. At differentiability/contact points the two
inequalities in (FCM1.1) become the same exact form

    Psi_t+(D_c Psi dot D_x Psi)/(2kappa)<=C,
    Chi_t+(D_c Chi dot D_x Chi)/(2kappa)<=C.           (FCM6.1)

For a genuinely smooth strictly convex Psi, its partial Legendre
transform Phi(t,x,p)=sup_c[p dot c-Psi(t,x,c)] satisfies
D_t Phi=-D_t Psi and D_x Phi=-D_x Psi at the dual point, where
p=D_c Psi. Formally (FCM6.1) then gives

    Phi_t+[p/(2kappa)] dot Phi_x>=-C.                 (FCM6.2)

There is no justification here for applying (FCM6.2) across a convex
center kink. At such a kink, the upper viscosity inequality for Psi
may have no smooth upper test. Its Legendre transform fills the whole
subgradient interval by mixtures of contact velocities. The derivative
in x of that mixture need not transport at the mean contact velocity;
the exact missing term is again (FCM3.1). FCM4 gives a local instance
with arbitrary adverse size. Thus the partial-Legendre calculation is
an exact smooth identity, not a valid regularization or closure of the
full envelope system without an additional argument at center kinks.
