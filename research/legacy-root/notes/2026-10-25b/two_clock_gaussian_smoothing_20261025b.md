# Gaussian smoothing on a graph-completed kinetic clock

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: auxiliary identities and clock estimates, author checked; separate
review requested. The clock-lift representation is being developed by
`/root/rank_spread`; this note treats the deterministic smoothing calculus
and the precise remaining weighted entropy comparison.

No ordinary physical-time ellipticity is assumed for the completed clock.
No projected occupation or Holder theorem is inferred here.

## TCG1. Deterministic two-clock equation and its exact triangular smoother

Work in one spatial and velocity dimension. Let physical time t(u) and
operational noise time s(u) be absolutely continuous, nondecreasing, with

    b(u)=t'(u)>=0, a(u)=s'(u)>=0, a+b=1.

For the graph completion of a pure-jump subordinator, a and b are indicators
of disjoint sets up to null sets. Suppose an existing forward law satisfies

    partial_u mu+b(u)v partial_x mu
                              =a(u)partial_vv(A_u mu),
    0<lambda_0<=A_u<=Lambda_0.                       (TCG1.1)

A_u may be the source-conditioned scalar coefficient after projection from
an enlarged state. This equation is assumed for the present calculation;
constructing the law and justifying its projection are separate obligations.
We absorb any conventional factor 1/2 into A_u.

Fix 0<c<=lambda_0/2. Put l_r=(-r,1),
r(u,z)=t(u+z)-t(u), and define the Gaussian exponent

    Phi_(u,h)(xi,eta)
       =c integral_0^h (1-z/h)|eta-r(u,z)xi|^2 a(u+z)dz. (TCG1.2)

The exponent may be degenerate. It still defines a Gaussian convolution
probability measure S_(u,h). Density/entropy uses require a separate positive
covariance regularizer or a verified nondegenerate interval.

Write D_r=(-r partial_x+partial_v)^2 and

    M_(u,h)=(c/h) integral_0^h D_(r(u,z)) a(u+z)dz,
    B_(u,h)=(c/h^2) integral_0^h z D_(r(u,z)) a(u+z)dz.

These are positive semidefinite constant-coefficient diffusion operators,
in the sense of their diffusion matrices, and 0<=B<=M. Moreover

    partial_h S_(u,h)=B_(u,h)S_(u,h),                (TCG1.3)
    (partial_u-b(u)xi partial_eta)Phi_(u,h)
       =-c a(u)|eta|^2
                    +(c/h) integral_0^h |eta-r xi|^2a(u+z)dz. (TCG1.4)

For an exact derivation write the integral over w in [u,u+h]. Its lower
endpoint gives -c a(u)|eta|^2, its upper endpoint has zero weight, and the
weight derivative gives the positive average. Differentiating
t(w)-t(u) gives -b(u)partial_r, canceled by the Fourier transport term
because xi partial_eta|eta-rxi|^2=-partial_r|eta-rxi|^2.
The identities hold almost everywhere, or distributionally for the bounded
measurable clock speeds, by approximation.

Consequently p=S_(u,h)mu and Q=S_(u,h)((A_u-c)mu) satisfy

    (partial_u+b(u)v partial_x)p
                          =a(u)partial_vv Q+M_(u,h)p. (TCG1.5)

The sign of the additional averaged diffusion is favorable. No derivative
of A_u is introduced. Its posterior label Q/p remains in the fixed interval
[lambda_0-c,Lambda_0-c]. The usual scalar entropy algebra would therefore
leave a coefficient-label cost proportional to

    a(u) integral p |partial_v(Q/p)|^2 dx dv.        (TCG1.6)

Auxiliary posterior variance dissipates in the B_(u,h) directions. Relating
TCG1.6 to that dissipation is the missing comparison; a and b need not both
be positive at the same operational time.

## TCG2. Step smoothing, rank-one derivatives, and the actual leverage

The step exponent

    Phi^step_(u,h)=c integral_0^h |eta-r(u,z)xi|^2a(u+z)dz

has the exact identity

    (partial_u-b xi partial_eta)Phi^step
       =-c a(u)|eta|^2+partial_h Phi^step,
    partial_h Phi^step=c a(u+h)|eta-r(u,h)xi|^2.     (TCG2.1)

Thus the smoothed equation has its added diffusion equal to the auxiliary
h-generator. But that generator has rank at most one at each h, so it does
not pointwise dominate the vertical direction unless its shear is zero.
The full covariance of the smoother and its derivative are different
objects and cannot be substituted for one another.

For any measure nu of nonnegative shear values, define

    C=int l_r l_r^T dnu(r),
    M_j=int r^j dnu(r), j=0,1,2.

When C is positive definite, the best constant in
e_v e_v^T<=L C is

    L=e_v^T C^(-1)e_v
      =1/[M_0-M_1^2/M_2].                          (TCG2.2)

The denominator is the Schur complement, equivalently
min_z integral(1-zr)^2dnu(r). A mass rho at shear r=0 adds exactly rho to
this denominator. This is the linear residual-noise leverage relevant to a
step covariance. In contrast, the triangular B measure in TCG1 has weight
z/h^2. During a current noise-only interval with remaining operational
length rho, its zero-shear contribution is

    c min(h,rho)^2/(2h^2).                         (TCG2.3)

For a triangle parameterized by *physical* future horizon, the analogous
weight is the physical shear r; the current noise at r=0 contributes zero
to B. Therefore neither triangular derivative has the unweighted residual
mass rho used in the logarithm below.

An amplitude modification h^theta Phi_(u,h), 0<theta<1, restores a linear
current contribution to its derivative: the B weight becomes

    c h^(theta-1)[theta+(1-theta)z/h],

while its positive M weight is c h^(theta-1). Hence B<=M still holds, and
the current correction subtracted from A_u is c h^theta. This observation
is only algebra; its extra small-h powers have not been paid in an entropy
estimate.

## TCG3. Stable future-clock covariance has all negative moments

Let S be a positive stable subordinator of index alpha in (0,1), with
Laplace transform E exp(-theta S_h)=exp(-k h theta^alpha), k>0. For a
physical horizon h>0, define the future covariance and vertical Schur
complement

    C_h=int_(0,h] l_r l_r^T dS_r,
    A_h=min_z int_(0,h] (1-zr)^2dS_r.              (TCG3.1)

Then A_h>0 almost surely, A_h has the scaling law

    A_h equals in law h^(1/alpha) A_1,             (TCG3.2)

and for every p>0,

    E A_h^(-p)<=C_(p,alpha,k) h^(-p/alpha).         (TCG3.3)

To prove the lower bound needed for integrability, retain only increments
on I_1=[h/4,h/3] and I_2=[3h/4,h]. Let their independent masses be U,V.
For every z, either |1-zr| is bounded below by a structural constant
throughout I_1, or it is so throughout I_2. Equivalently, the determinant
of the two-interval covariance is at least c h^2 U V, whereas its r^2
moment is at most h^2(U+V). The variational characterization shows that
discarding all other increments only decreases A_h, so

    A_h>=c U V/(U+V)>=c' min(U,V).                 (TCG3.4)

The precise determinant calculation uses
det C=(1/2)double integral(r-r')^2 dnu(r)dnu(r'). The two cross intervals
have a fixed separation comparable to h. Finally, for p>0,

    E U^(-p)=1/Gamma(p) integral_0^infinity
                       theta^(p-1)exp(-k|I_1|theta^alpha)dtheta
       =Gamma(p/alpha)/[alpha Gamma(p)]
                                      (k|I_1|)^(-p/alpha).

The same formula holds for V. Since min(U,V)^(-p)<=U^(-p)+V^(-p),
TCG3.3 follows. Scaling r=hq in the variational formula proves TCG3.2.

These are estimates for the full infinite-activity clock. A finite-jump
clock can have no noise in one or both required intervals; then A_h may
vanish. One may retain a separate additive small-jump baseline, as proposed
in the clock construction, or keep a strictly positive covariance regularizer.
It is invalid to claim uniform inverse moments for a finite clock by ignoring
its no-jump event.

## TCG4. Exact Palm logarithm, and why it is not yet an entropy estimate

At a clock jump of size q, traverse its noise interval and let rho decrease
from q to zero. If A>0 is the independent future Schur complement, then

    integral_0^q d rho/(rho+A)=log(1+q/A).          (TCG4.1)

For stable jump intensity k_alpha q^(-1-alpha)dq,

    integral_0^infinity log(1+q/A)q^(-1-alpha)dq
       =A^(-alpha) J_alpha,
    J_alpha=integral_0^infinity log(1+y)y^(-1-alpha)dy<infinity. (TCG4.2)

Near zero the integrand is O(y^(-alpha)); at infinity it is
O(y^(-1-alpha)log y). This proves finiteness without needing a special-
function identity. Integration by parts also gives
J_alpha=(1/alpha)integral_0^infinity y^(-alpha)/(1+y)dy.

By the independent-increment/Palm property of a Poisson jump clock, the
expected sum of these jump-interval leverage integrals per unit physical
time, with a fixed future physical horizon h, equals

    k_alpha J_alpha E A_h^(-alpha)<=C/h.           (TCG4.3)

One may justify the equality first by counting only current jumps with
finite lower/upper mark cutoffs and then using monotone convergence. The
future A_h is kept from the full infinite-activity clock throughout; truncating
it as well can create A_h=0 and does not justify this limit. The future clock excludes the current jump,
so its independence from the current mark is genuine.

TCG4.3 is a critical logarithmic-scale clock estimate. It is not a bound for
TCG1.6: the coefficient posterior variance/gradient depends on the same
smoothing covariance and cannot simply be pulled out of the expectation.
Moreover TCG4.1 uses the full step covariance, whereas the elementary
posterior-variance identity differentiates the covariance in h. For the step
family that derivative is rank one; for the triangular family the current
noise weight changes as in TCG2.3. A correct cross-scale posterior comparison
or another actual entropy argument must connect these objects before the
clock lift yields uniform occupation. The unweighted integral C/h by itself
has a divergent h-integral at zero.

## Next exact mathematical obligation

Prove a joint, clock-averaged posterior comparison that pays the source
coefficient Fisher cost by the bounded auxiliary variance loss across
geometric h scales, retaining the correlation with the random covariance.
Alternatively derive a scalar local kinetic estimate on the two-clock law
with constants whose expectation is controlled by TCG3--4. The necessary
physical-time observation measure is b(u)du, and ordinary simultaneous
dt-ellipticity must not be inserted. No such comparison is established here.
