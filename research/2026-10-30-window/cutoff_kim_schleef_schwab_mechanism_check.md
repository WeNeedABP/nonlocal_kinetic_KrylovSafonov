# A cutoff measure-to-point mechanism: the exact kinetic fibre gap

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: primary proof inspected; complete restricted kinetic lemma below;
no resolution of the original communication/tag problem.

## KSF1. Primary source and the two operative steps

Primary source: Minhyun Kim, Luke Schleef and Russell W. Schwab,
*Partial Hölder regularity for fully nonlinear nonlocal parabolic
equations with integrable kernels*, arXiv:2601.15096v1 (2026-01-21),
https://arxiv.org/html/2601.15096v1 .

The relevant source statements are its kernel assumptions (1.7)--(1.9),
Theorems 2.1--2.2, and their proof at (2.8), (2.12)--(2.19).
The lower bound is capped at the cutoff, while the annular upper bound
still permits singular small marks. Thus arbitrary stable small-mark
feedback is compatible with these assumptions in the variables that
actually jump.

The proof uses a scalar time-dependent amplitude, driven by the full
spatial positive mass. At a contact, direct ellipticity bounds the jump
gain below by exactly that mass. A separate boundary-collar argument
uses positive jump access from every boundary point into the bump
interior. Both steps use direct ellipticity in all spatial variables.
Its partial Hölder iteration then stops at the cutoff scale.

The calculations below reconstruct the kinetic interface independently.
In particular, failure of this proof interface is not a counterexample
to a kinetic Hölder theorem.

## KSF2. What the kinetic contact inequality really supplies

Write sigma in (0,2), nu(dw)=|w|^(-d-sigma)dw and

    D = partial_t + v.grad_x,
    L_k u(t,x,v) = (1/2) integral Delta_w^2 u(t,x,v) k(t,x,v,w) nu(dw),

where k is increment-even and lambda<=k<=Lambda. This includes every
scalar-large-mark row under consideration, with arbitrary measurable
small-mark feedback. The following is a pointwise calculation for a
bounded classical supersolution; it does not require a stochastic law.

Suppose u>=phi at every phase point at time t0 and at all preceding
times, with equality at (t0,x0,v0), and

    D u - L_k u >= -a.

The first crossing derivative and spatial contact derivatives give

    D phi - L_k phi
      - integral [u(t0,x0,v0+w)-phi(t0,x0,v0+w)]
                    k(t0,x0,v0,w)nu(dw) >= -a.          (KSF2.1)

For smooth contact, the added integrand vanishes quadratically at zero.
Equivalently one may first truncate it and then use monotone convergence.
If phi<=theta on that entire receiving velocity fibre and |v0|<R, then

    integral [u-phi](t0,x0,v0+w) k nu(dw)

       >= lambda integral (u(t0,x0,v')-theta)_+
                                  (R+|v'|)^(-d-sigma)dv'. (KSF2.2)

The same conclusion follows from a capped lower bound
lambda min(|w|^(-d-sigma),delta^(-d-sigma)) whenever R>delta.
It is a mass integral on the ONE fibre x=x0.

There is no algebraic lower bound here by positive mass integrated over
all x. To see this, take a nonzero smooth nonnegative product

    g(x,v)=b(x)zeta(v),

with b identically zero near x0 and positive elsewhere. Then every jump
increment of g at (x0,v0), and hence the nonnegative gain in (KSF2.1),
is zero, while the integral of g over a suitable full phase region is
positive. This test is only an obstruction to replacing the fibre
integral by full phase mass at a contact; it is not a supersolution
counterexample to a time-delayed kinetic estimate.

## KSF3. A complete kinetic result under a uniform fibre premise

Here is the part of the mechanism that does transfer without an
unproved communication input. Put

    I_R=(-R^sigma,0],
    I_R^early=(-R^sigma,-(R/2)^sigma],
    I_R^late=(-(R/2)^sigma,0].

Assume u is bounded, classical, globally nonnegative on
I_R times T^d_x times R^d_v, periodic in x, and

    D u - L_k u >= -a R^(-sigma)

for all x and |v|<R, where a>=0. Assume the even stable bounds above
throughout. Define

    A = integral_(I_R^early)
           inf_(x in T^d) integral_(R^d)
                    u(t,x,v) (R+|v|)^(-d-sigma)dv dt.  (KSF3.1)

Then there is c>0 depending only on d,sigma,lambda,Lambda such that

    inf_(t in I_R^late, x in T^d, |v|<R/2) u(t,x,v)
                                      >= c A - a.     (KSF3.2)

The torus simply avoids a spatial boundary/contact-at-infinity issue.
The result holds at every R>0 for the full stable lower bound. With
the capped lower bound and the same stable upper bound, the identical
proof works at R>delta, with constants independent of delta and R.
No smoothness of k in any variable is used.

### Proof

There is nothing to show if A=0. Divide u and a by A, so A=1.
Let

    W_R(v)=(R+|v|)^(-d-sigma),
    C_W=R^sigma integral W_R(v)dv,

where C_W is finite and independent of R. Choose theta>0 small enough
that theta C_W<=1/2. Define

    F(t)=inf_x integral (u(t,x,v)-theta)_+ W_R(v)dv.

Boundedness, classical continuity, compactness of the spatial torus,
and the uniformly integrable tail of W_R imply continuity of F.
Moreover,

    integral_(I_R^early) F(t)dt >= 1/2,
    integral_(I_R^early) F(t)dt <= 1.                  (KSF3.3)

The first inequality uses (u-theta)_+>=u-theta before taking the
spatial infimum; the second uses (u-theta)_+<=u.

Choose a smooth radial eta(v)=beta(|v|/R), with eta=1 on B_(R/2),
eta>0 on B_R, eta=0 outside B_R and 0<=eta<=1.
All its derivatives through order three have their usual scaled bounds.
For the extremal velocity operator M^- over the relevant even rows,
there are constants K,kappa>0, independent of R and of the cutoff, with

    M^- eta(v) + K R^(-sigma) eta(v) >= kappa R^(-sigma)
                                           for |v|<R. (KSF3.4)

Here are direct details for this barrier assertion. The centered
second-difference bound gives |M^-eta|<=C R^(-sigma). At |v|=R,
eta(v)=0 and every increment contributes nonnegatively, while the
integral into B_R gives

    M^-eta(v)
       >= lambda (2R)^(-d-sigma) integral_(B_R)eta(v')dv'
       >= kappa_0 R^(-sigma).

This remains valid for the capped lower bound when R>delta. Uniform
continuity follows quantitatively from the third-derivative estimate:

    |Delta_w^2 eta(v)-Delta_w^2 eta(v')|
       <= C |v-v'| min(R^(-1), |w|^2 R^(-3)).

Integration against the stable upper bound gives

    |M^-eta(v)-M^-eta(v')|
                       <= C R^(-sigma-1)|v-v'|.

Thus M^-eta is uniformly positive in a fixed relative collar of
the velocity boundary. In the complementary compact inner ball eta
has a fixed positive lower bound; choosing K sufficiently large
proves (KSF3.4).

Let m solve

    m'=c0 F-K R^(-sigma)m on I_R^early,
    m'=-K R^(-sigma)m    on I_R^late,
    m(-R^sigma)=0,

with 0<c0<=min(theta,lambda). Then 0<=m<=c0<=theta, by (KSF3.3),
and m(t)>=(c0/2)exp(-K) on I_R^late.

Consider the comparison field

    phi(t,x,v)=m(t)eta(v)-a R^(-sigma)(t+R^sigma)-epsilon.

It is independent of x, so its kinetic transport term is exactly
m'eta-aR^(-sigma). It starts below u and is below u outside B_R.
If it first reaches u, compactness supplies a contact with m>0.
The actual contact fibre mass in (KSF2.2) is at least F(t0).
Consequently (KSF2.1), after canceling the source term, implies during
the early interval

    0 <= (c0 eta-lambda) F
                 -m [K R^(-sigma)eta + L_k eta] < 0,

because c0 eta<=lambda and L_k eta>=M^-eta. In the late interval
the source term c0 F is absent, so the same strict contradiction holds.
Therefore u>=phi. Let epsilon decrease to zero; eta=1 on B_(R/2)
and the lower bound on m prove (KSF3.2), with
c=(c0/2)exp(-K). Rescaling the amplitude restores A. QED.

This lemma displays the exact extra premise needed by a scalar
amplitude argument: positive mass after taking the infimum over x.
A positive full phase measure does not provide (KSF3.1)>0.

## KSF4. Why the obvious spatial repair is an unpaid step

Trying an amplitude m(t,x) instead of m(t) makes the source local in x,
but the contact test m(t,x)eta(v) has the additional term

    eta(v) v.grad_x m(t,x).                            (KSF4.1)

An ODE forced by the measurable fibre mass gives no control of this
term. Transporting m at a fixed velocity v_bar only changes it to
eta(v)(v-v_bar).grad_x m; it does not remove the need for a spatial
estimate.

A compact phase bump also loses the uniform boundary-collar property
used in (KSF3.4). If x_* lies on the outer boundary of its spatial
projection, nonnegativity and smoothness imply

    eta(x_*,v)=0 for every v,
    L_k eta(x_*,v)=0 for every v,
    grad_x eta(x_*,v)=0 for every v.

There is no positive velocity-jump gain at this spatial boundary,
regardless of the large-mark scalar coefficient. The claim is about
this uniform collar construction, not about all possible inflow,
outflow or time-dependent kinetic barriers.

Removing transport by y=x-tv does not fix the contact-mass issue.
At fixed t a velocity jump sends

    (y,v) -> (y-tw,v+w).

The receiving set remains a d-dimensional affine plane in the
2d-dimensional phase space. A nonnegative smooth receiver function
supported away from that plane has positive phase mass and zero
instantaneous jump gain. This is an exact rank obstruction.

## KSF5. The possible replacement really needs time-distributed control

For scalar free flights, two jumps at distinct times do generate full
phase rank. Their terminal mark map is

    V_T=v0+w1+w2,
    X_T=x0+T v0+(T-t1)w1+(T-t2)w2,

whose absolute Jacobian in (w1,w2) is |t2-t1|^d. This suggests a
time-distributed communication mechanism, rather than the instantaneous
mass gain in the source proof.

In the present class, arbitrary small-mark feedback after a prescribed
large jump depends on its receiving state. Thus the actual terminal map
is not this affine map. No conditional density or lower bound follows
from its free Jacobian alone. This limitation is substantive: CPS,

    cutoff_phase_singularity_scalar_large_marks.md,

constructs existing scalar-large-mark laws with a common purely
singular phase-occupation carrier at every fixed cutoff. Such laws
exclude a universal full-phase Doeblin minorization, even though they
do not settle the spatial-tag question.

Accordingly, the useful extracted mechanism is (KSF3), together with
the exact missing bridge: turn full space-time phase mass into
uniform positive velocity-fibre mass, or replace that premise by a
time-distributed SPATIAL communication estimate that tolerates the
small-mark feedback. The source paper supplies neither bridge.

## KSF6. Scope relative to the original project

- The small-mark singularity is permitted by the source kernel class;
  it is not a reason to discard that paper.
- Its scalar-amplitude contact argument does not directly apply to
  kinetic full phase mass or to the retained spatial bit.
- The restricted uniform-fibre estimate above is proved, but neither
  the sharp profiles nor the fixed-cutoff tagged laws have been shown
  to satisfy its extra premise.
- No unrestricted Hölder result, fixed-cutoff tag exclusion, or
  counterexample to the original classical problem follows here.
