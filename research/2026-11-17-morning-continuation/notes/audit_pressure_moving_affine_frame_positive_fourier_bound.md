# Positive Fourier coefficients in a moving affine kinetic frame

Date: 2026-11-17 UTC. Author: /root/audit_pressure.
Identifier: **MAF27**, version 1.
Status: complete auxiliary candidate; independent audit requested.

This extends PFM27's positive Fourier-velocity-measure test to a moving
affine spatial frame. It charges the frame acceleration B'+B^2 and
requires the Fourier coefficient to be positive in the ACTUAL relative
velocity W=V-BX. That positivity is a substantial additional premise.
It is not inferred from a spatial Fourier coefficient, from the native
bit graph, or from a covariance floor. The unrestricted target remains
unresolved.

## 1. Actual law, moving frame, and exact extra premise

Let (X_t,V_t), t in J=[t0,t1], be an actual conservative natural
martingale law in R^D x R^D with X'=V and

    L_q^g F(v)=PV int [F(v+w)-F(v)]
                      q(t,X,v,w)g(v+w)/g(v) nu_D(dw),
    g(v)=c<v>^(-D-sigma),     0<sigma<2,
    q(w)=q(-w),              lambda<=q<=Lambda.

The canonical natural drift and all physical marks are included.
No Markov uniqueness or phase density is assumed. NRS27 supplies
such an actual realization when starting from its forward-law inputs.

Let B:J->R^(D x D) be C1 with bounded B and B', and put

    C(t)=B'(t)+B(t)^2,        W_t=V_t-B(t)X_t.

For the general matrix statement assume

    sup_(t in J) E|X_t|^2<=M_X2<infinity,
    sup_(t in J) E|V_t|<infinity.                         (MAF1)

The velocity first moment is needed only to justify an intermediate
zero sine average. The final bounds below do not charge its size.
Section 5 gives a useful moment-free scalar-dilation case.

Let a nonzero C1 frequency vector satisfy

    xi'(t)=-B(t)^T xi(t),
    N(t)=|xi(t)|,       e(t)=xi(t)/N(t),
    theta(t,x)=xi(t).x-phi(t),       phi in C1(J).         (MAF2)

Equivalently, if M'=BM, M(t0)=Id, then xi(t)=M(t)^(-T)xi(t0).
The matrix norm ||B|| controls relative dilation/rotation, independently
of the absolute frequency size. Define c(t)=phi'(t)/N(t).

The exact additional hypothesis is equality of finite complex measures
in the FULL relative velocity W:

    E[exp(-i xi(t).X_t) 1_(W_t in dw)]
                          =exp(-i phi(t)) alpha_t(dw),
    alpha_t is POSITIVE,       alpha_t>=delta_t Law(W_t),
    delta_t>=0,                                        (MAF3)

for almost every t. Positivity itself also implies alpha_t<=Law(W_t).
In particular every real integrable function F of W satisfies

    E[sin(theta)F(W_t)]=0,
    E[cos(theta)F(W_t)]=int F(w)alpha_t(dw).             (MAF4)

An unbounded F is allowed here only when integrability has first been
checked; use bounded truncations and alpha_t<=Law(W_t).

## 2. A uniform positive-age relative-velocity spread

PFM27 proves, using the full row, that for
h(u)=u^2/(1+u^2) and any fixed unit direction e and center d,

    L_q^g h(e.v-d)>=A-B0 h(e.v-d),       A,B0>0.          (MAF5)

The same proof is uniform over directions ell whose lengths lie in a
fixed compact interval 0<l_-<=|ell|<=l_+<infinity. Indeed at zero
departure value restrict to a fixed bounded mark region where
1<=|ell.w|<=2. Its stable mass and the ground-ratio lower bound are
uniform in that compact direction range. Away from zero use the
uniform Cb2 bound. Denote the resulting constants by A_L,B_L.

Fix a terminal time t, a unit vector e, and a real number d. On
[t0,t] solve the backwards specified linear equation

    ell'(s)=B(s)^T ell(s),        ell(t)=e.

Its norm lies between exp(-||B|| |J|) and exp(||B|| |J|). Along the
deterministic kinetic transport the scalar

    u_s=ell(s).(V_s-B(s)X_s)-d

has derivative exactly -ell(s).C(s)X_s: the linear W terms cancel.
The jump in u is ell(s).w, and MAF5 therefore applies with A_L,B_L.
Writing R(s)=E h(u_s), using |h'|<=2 sqrt(h), and using Cauchy--Schwarz
in the ACTUAL law gives

    R'(s)>=A_L-B_L R(s)
             -2 L ||C|| sqrt(M_X2) sqrt(R(s))
          >=A_L/2-K R(s),
    L=exp(||B|| |J|),
    K=B_L+2 L^2 ||C||^2 M_X2/A_L.                       (MAF6)

The center d disappears from the constants. Thus, for every age a>0,
every t>=t0+a, every unit e, and every real d,

    E h(e.W_t-d)>=kappa_a,
    kappa_a=(A_L/(2K))(1-exp(-Ka))>0.                   (MAF7)

The weaker A_L/2 was chosen uniformly for convenient notation. If
C=0, the transport term in this calculation is zero and no spatial
moment is needed for MAF7; use K=B_L. This is a marginal spread
estimate for W. It is not a conditional spread estimate at exact X.

The bounded test and the integrability in MAF1 justify the weak
derivative in MAF6 by localization. For any fixed terminal parameters,
the combined transport/generator is integrable. Boundedness of h and
the integrable drift remove the localization. Selecting a new terminal
e,d for each application does not differentiate those terminal values.
Continuity in the parameters gives one common version where needed.

## 3. The moving-frame sine identity and its only surviving debit

Let f(u)=u/(1+u^2), so u f(u)=h(u). For an arbitrary FIXED scalar d0,
test the actual martingale identity against

    psi(t,x,v)=zeta(t) sin(theta(t,x))
                         f(e(t).(v-B(t)x)-d0),
    zeta in C_c^1((t0,t1)).

The phase derivative along transport is

    (partial_t+v.grad_x)theta=N(t)[e(t).W-c(t)].

The other combined transport derivative is

    (partial_t+v.grad_x) f(e.W-d0)
       =f'(e.W-d0){[e'-B^T e].W-e.CX}.                (MAF8)

The zeta' term has zero expectation by MAF4. The term containing
[e'-B^T e].W also has zero sine expectation, since it is a real
function of W and is integrable by MAF1. Its vanishing is an exact
consequence of MAF3; it is not an omitted rotation or Coriolis term.
The full velocity generator is evaluated at its actual sender x,v,
with x held fixed during each physical jump.

For each fixed d0 the resulting weak time identity therefore is

    int zeta(t) {
       N(t) int [e.w-c(t)]f(e.w-d0) alpha_t(dw)
       + E[sin(theta) L_q^g f(e.V-e.BX-d0)]
       - E[sin(theta) (e.CX) f'(e.W-d0)] }dt=0.         (MAF9)

Use a countable dense set of d0 and then continuity in d0, as in PFM.
The uniform Cb2 Lipschitz bound pays the generator term; the geometric
term is dominated by |C||X|. At almost every t one may consequently
choose d0=c(t), without differentiating c or requiring phi''.
The exact same-time balance is

    N(t) int h(e.w-c(t)) alpha_t(dw)
      =-E[sin(theta) L_q^g f(e.V-e.BX-c(t))]
        +E[sin(theta) (e.CX) f'(e.W-c(t))].             (MAF10)

PFM's full-row bounded-test estimate is uniform over the translation
e.BX+c(t), so the absolute value of its first right-hand term is at
most the same structural C_f. Since ||f'||_infinity<=1, MAF10 gives

    N(t) int h(e.w-c(t)) alpha_t(dw)
                  <= C_f+||C(t)|| E|X_t|.              (MAF11)

This is the complete signed physical current plus the explicit frame
acceleration debit. There is no raw |xi'| or phase-speed loss.

## 4. Quantitative frequency bound in a smoothly moving code frame

Combining the actual positive-age spread MAF7 with the LOWER measure
comparison in MAF3 gives, for almost every t>=t0+a,

    N(t) delta_t kappa_a
          <=C_f+||C(t)|| E|X_t|
          <=C_f+||C|| sqrt(M_X2).                     (MAF12)

For a structural positive delta, high frequency is therefore impossible
within this precise aligned Fourier architecture, even while the
frequency vector rotates or dilates and visits a dense collection of
spatial frequencies. Bounds on B and C, together with the declared
spatial moment, control that motion independently of N(t).

For example, if xi(t)=K M(t)^(-T)xi_0 with fixed nonzero xi_0 and
fixed invertible C2 matrix M(t), then B=M'M^(-1) and

    C=M''M^(-1).

The constants in MAF12 depend on this fixed frame and the moments,
not on K. If a literal paired product in this relative frame supplies
delta comparable to the square of its last digit amplitude, the
corresponding necessary condition is amplitude^2 times K<=C.
That application is conditional on the exact positive measure
comparison, not just a positive scalar spatial coefficient.

## 5. Moment-free affine-in-time scalar dilation

Take B(t)=b(t) Id, xi(t)=k(t)e with one fixed unit e, and let
b=-k'/k. Then C=(b'+b^2)Id. If k(t)=K/a(t), where a(t)>0 is affine
in physical time, then b=a'/a and C=0.

In this case the intermediate term in MAF8 is

    -b(t)(e.W) f'(e.W-d0),

which is bounded for each fixed d0. The complete combined derivative
of the sine test is bounded on each compact time interval, because
the apparent x terms cancel before any limit. Thus neither MAF1
moment assumption is needed: localize the actual finite cadlag paths,
use the bounded combined drift and collision integrals, and remove
the stopping. The spread calculation also has C=0 and needs no moment.

Consequently the moment-free bound in this case is

    k(t) delta_t kappa_a <= C_f,                       (MAF13)

with constants depending on the fixed positive dilation interval and
the structural row, but not on K or on phi'(t). This explicitly rules
out the aligned slow-dilation escape from a fixed sparse-frequency
library. A freely transported generic code need not have MAF3 in this
relative frame, and is not ruled out by MAF13.

## 6. Native use, provenance, and the remaining gate

The general spatial second-moment premise is not automatic for the
ungated original source: CND only needed a small positive spatial
moment. A fixed predictable compact-position gate on a genuine NRS
reset birth, followed by its complete future with finite velocity
moments, is one legal way to obtain the displayed moment on a finite
strip. Such a selection must retain its actual color masses and may
not be silently substituted for another source. The moment-free case
in Section 5 needs no such gate.

Even after such a gate, MAF3 remains an OPEN extra premise for a
general native law. A label I=theta(t,PX), small affine risk, or a
positive scalar Fourier coefficient does not supply a positive Fourier
measure in W. Velocity-dependent complex phases and cancellation are
explicit escape possibilities. No common-output Fourier block,
spatial density, no-segregation theorem, or target resolution follows.

Complete source read: PFM27 v1,
`joint_current_positive_fourier_velocity_measure_kinetic_bound.md`,
9fcdd85a97f805e670c945fbc02c61395c7ac308. The positive bounded-test
subsolution and the fixed-center sine argument are its inputs, and
are credited rather than claimed anew. NRS27 v1,
583ed9a90d7b500a2c45f8335e213ff59512fdad, was independently audited
before invoking actual paths. NFT27 v1,
eba4f32ad60b65acebe548f480efabd357f5a9a5, motivates the remaining
dense moving-library question but is not a premise of this proof.

Root suggested testing relative dilation rather than paying raw
frequency derivatives. The full matrix calculation above retains
the exact acceleration B'+B^2; joint_current emphasized that the
positive measure must be in the moved relative variable, not imported
from a different Fourier coefficient.
