# Actual doubled spatial contact and the small exponent transport factor

Date: 2026-10-26. Author: `/root/fresh_target_attack`, with the exact
doubled-contact formulation and shifted-profile calculation supplied
independently by `/root` during discussion.

Status: local algebraic and viscosity-contact lemmas, author checked.
These statements do not establish the parabolic comparison needed to
close a spatial/velocity Holder bootstrap.

Write sigma in (0,2). The original equation is

    f_t+v dot grad_x f=L_(t,x,v)f+h,

with the full increment-even stable kernel bounds. The contact statements
use bounded f defined at every velocity needed by the full nonlocal
operator, with the original local classical regularity. They are at
admitted interior classical points where this equation and
the stated pointwise bound |h|<=H hold. No conversion of an a.e. source
bound into an arbitrary exceptional-point contact inequality is claimed.

## AHC1. Exact pair-generator inequality at a maximizing spatial pair

Fix M>0, 0<alpha<1 and a compact spatial-pair set D with

    r/2<=|x-y|<=2r.

For admitted time and velocities define

    F(t,v,u)=max_((x,y) in D)
           [f(t,x,v)-f(t,y,u)-M|x-y|^alpha].

Suppose (x_*,y_*) is a winning pair at (t_*,v_*,u_*), and it lies in
the interior of D and of the original spatial equation region. Then
the two spatial gradients agree:

    grad_x f(t_*,x_*,v_*)=grad_x f(t_*,y_*,u_*)=p,
    p=alpha M |x_*-y_*|^(alpha-2)(x_*-y_*).                 (AHC1.1)

At this contact retain the TWO actual winning kernels, denoted K_x(w)
and K_y(w). Define their pair generator by

    A Phi(v,u)=PV integral [Phi(v+w,u)-Phi(v,u)]K_x(w)dw
                 +PV integral [Phi(v,u+w)-Phi(v,u)]K_y(w)dw.

The exact upper-contact inequality is

    partial_t F <= A F-p dot(v_*-u_*)+h_x-h_y.              (AHC1.2)

Here is its precise nonlocal viscosity meaning. If a C1-in-time,
C2-in-both-velocities function Phi touches F from above locally at
(t_*,v_*,u_*), use Phi for sufficiently small velocity jumps and F for
larger jumps in A. The resulting inequality holds for each sufficiently
small splitting radius. The kernels are frozen at the original winning
prestates; they have not been replaced by a common kernel or differentiated.

Proof. With x_*,y_* held fixed, the classical function

    g(t,v,u)=f(t,x_*,v)-f(t,y_*,u)-M|x_*-y_*|^alpha

lies below F and agrees at the contact. Thus Phi also touches g from
above, and their time derivatives agree. For a jump of the first velocity,
F(v+w,u)-F(v,u) is at least f(x_*,v+w)-f(x_*,v). For a jump of the
second velocity it is at least minus [f(y_*,u+w)-f(y_*,u)]. For small
jumps the corresponding upper-contact second-difference inequalities
hold with Phi. Evenness and the local C2 bounds justify integration.
Subtracting the two actual PDEs and using (AHC1.1) proves (AHC1.2).

The pair generator is a sum of two d-dimensional stable-type generators
on separate coordinate blocks. It is NOT being called an isotropic
2d-dimensional stable kernel.

## AHC2. The exponent factor survives kinetic rescaling

Put rho=r^(1/(1+sigma)) and suppose |v_*-u_*|<=A_0 rho. Then

    rho^sigma |p dot(v_*-u_*)|
                           <=C A_0 alpha M r^alpha.         (AHC2.1)

Indeed |p|<=C alpha M r^(alpha-1), and
rho^(sigma+1)=r. The normalized source cost is 2H rho^sigma.
Thus the local doubled-contact transport error carries an actual alpha
factor. A generic spatial mollifier-gradient estimate need not preserve
this factor.

This estimate is valid only while winning spatial separations remain
comparable with r and the spatial maximizers remain interior. Applying
a parabolic velocity argument to F over a neighborhood must establish
those properties or pay the corresponding boundary terms. The one-point
calculation alone does not do so.

## AHC3. Why the usual kinetic distance fails at a position-dominant pair

In AHC3--4 use the forward relative transport convention Y'=W.
Reversing transport negates these transport formulas and reverses the
closing/outgoing designation. In particular AHC1's upper-contact
operator contains the drift term -p dot W; its use with a pair penalty
requires that sign adjustment. No unproved profile comparison is
being inferred by combining the two orientations.

In d=1, let Y=x-y and W=v-u, and set

    D(Y,W)=(|W|^(2(1+sigma))+Y^2)^(alpha/2).

At Y!=0,W=0, physical transport W partial_Y D is zero. Moreover
W=0 is a global minimum of D(Y,.) for that fixed nonzero Y. Every
velocity jump of ANY coupling therefore changes D by a nonnegative
amount at this state. A strict negative generator inequality for this
time-independent cost cannot hold there. This is a direct cost-specific
obstruction, not an impossibility theorem for coupling or for regularity.

At velocity-dominant pairs a velocity-capture channel can instead lower
the cost, but such a restricted estimate does not cover this state.

## AHC4. Homogeneous profile and the exact outgoing transport obligation

For Y>0 put rho=Y^(1/(1+sigma)), z=W/rho and
beta=(1+sigma)alpha. A more general homogeneous cost has the form

    D(Y,W)=Y^alpha phi(z).

Its transport is exactly

    W partial_Y D
       =rho^(beta-sigma) z[alpha phi(z)-z phi'(z)/(1+sigma)]. (AHC4.1)

A minimum of phi at negative z can have favorable transport, unlike
AHC3's minimum at zero. However a shifted power profile does not solve
the problem. For the collision-tail comparison assume beta<sigma, so
the stable operator on the growing profile is finite. For example, for eta>0
and epsilon>0,

    phi(z)=(epsilon+|z+eta|^(2(1+sigma)))^(alpha/2)

has transport coefficient asymptotic to
`alpha eta |z|^beta` as z tends to either infinity. Its sign is positive.
This is larger in power than a stable collision contribution at scale
|z|, whose natural scale is |z|^(beta-sigma), possibly with logarithmic
capture factors. Merely moving the well to a closing velocity therefore
creates an unacceptable outgoing tail term.

For a precise small-alpha diagnostic, suppose on compact z sets

    phi_alpha(z)=1+alpha psi(z)+o(alpha)

in C1. Dividing the bracket in (AHC4.1) by alpha gives

    T_psi(z)=z[1-z psi'(z)/(1+sigma)].                      (AHC4.2)

For each FIXED alpha, continuity across Y=0 at nonzero W, under the
usual symmetry D(-Y,-W)=D(Y,W), requires matching constants in the
two power tails of phi_alpha, when those tails exist. The compact-z
expansion above alone does NOT transfer that condition to psi: the
alpha->0 and |z|->infinity limits need not commute. For the following
logarithmic-profile diagnostic impose the ADDITIONAL hypothesis

    psi(z)=(1+sigma)log|z|+c_+ +o(1),  z->+infinity,
    psi(z)=(1+sigma)log|z|+c_- +o(1),  z->-infinity,
    c_+=c_-.

If psi is C1 near zero and has these tails, then the following exact
symmetric principal-value balance holds:

    PV integral_R T_psi(z)/z^2 dz
                         =-(c_+-c_-)/(1+sigma)=0.          (AHC4.3)

To verify it, integrate `1/z-psi'(z)/(1+sigma)` on
[-R,-epsilon] union [epsilon,R]. The 1/z integrals cancel. Continuity
of psi cancels the epsilon endpoints and the displayed tails give the
R endpoints. Equivalently, with g=psi-(1+sigma)log|z| away from zero,
T_psi=-z^2 g'/(1+sigma).

Thus favorable closing-region transport must be balanced by an outgoing
transport contribution in this weighted sense. The collision/capture
inequality must pay that contribution. This identity does not prove
that a suitable profile is impossible; no such profile has been
constructed here.

For example, the extra hypothesis cannot be inferred solely from the
compact expansion. Let p=1+sigma, take a nonzero a, and choose a smooth
even compactly supported chi equal to one near zero. Then

    phi_alpha(z)=(1+z^2)^(p alpha/2)
                         exp[alpha a tanh(z) chi(alpha z)]

has matching power-tail constants one for every fixed alpha and the
required compact expansion, but its limiting profile is
`psi(z)=(p/2)log(1+z^2)+a tanh(z)`, whose logarithmic tail constants
are c_+=a and c_-=-a. Its PV balance is the nonzero value displayed
in (AHC4.3) before imposing c_+=c_-. This scope repair was identified
by the complete fresh reviewer `/root/fresh_target_attack/parabolic_fiber`.

## AHC5. The unrestricted envelope can collapse to the spatial diagonal

Fix a time and a spatial set Omega. Suppose M bounds the actual spatial
C^alpha seminorm uniformly in velocity:

    |f(t,x,u)-f(t,y,u)|<=M|x-y|^alpha

for every x,y in Omega and every admitted u. If the spatial supremum
includes ALL pairs, in particular x=y, then its value is exactly

    sup_(x,y in Omega)
       [f(t,x,v)-f(t,y,u)-M|x-y|^alpha]
              =sup_(x in Omega)[f(t,x,v)-f(t,x,u)].          (AHC5.1)

For the upper bound, insert f(t,x,u) and use the stated spatial Holder
inequality on f(t,x,u)-f(t,y,u). For the lower bound, take y=x and
then take the spatial supremum. No attainment or differentiability is
needed for this identity.

Thus when the spatial seminorm is already used as the penalty constant,
the unrestricted envelope contains the ordinary worst spatially located
velocity difference. Its maximizing pairs can always be chosen on the
spatial diagonal when that supremum is attained, and approximating
diagonal pairs suffice otherwise. The separated-pair derivative formula
in AHC1 is then unavailable at those choices. Restricting |x-y| to a
scale annulus prevents this collapse but introduces actual artificial
boundary conditions. AHC5 identifies why that restriction cannot be
silently removed in a velocity-seminorm bootstrap.

## Exact missing comparison

The real local alpha factor in AHC2 would be useful if one could prove
a quantitative velocity comparison at these ACTUAL spatial contacts,
with localization, velocity tails and the two source-dependent kernels
retained. In particular, no estimate of the form

    V_((1+sigma)alpha) <= theta V_((1+sigma)alpha)
                            +C alpha X_alpha+C(data)

has been derived here. AHC1 supplies only an upper pair subsolution;
it does not automatically supply the opposite inequality, the needed
boundary information, or a contraction on a position-dominant contact.
Without those steps, combining it with a spatial-from-velocity estimate
would be an unsupported Holder bootstrap. The full target remains open.
