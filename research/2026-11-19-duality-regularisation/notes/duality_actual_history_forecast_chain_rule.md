# A moment-free actual-history chain rule for the forecast-averaged perspective

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved conservative-law chain rule; independent audit requested.
The argument uses finite-jump approximations built from the SAME
original path and compensator. It requires neither a velocity moment
nor uniqueness for a changed Borel feedback equation.

Functional input:
`duality_forecast_average_collision_coercivity.md`, blob
`df6f90459f90f53b60cf6a6196f881cbc84b9445`.
The matching forecast/free-transport ledger is
`root_forecast_averaged_power_ledger.md`, blob
`f485af1d3c1f12a6527050c579c8d96b3b69d46f`.

## 1. Actual process and fixed functional

Let `(X_t,V_t)` be a conservative kinetic semimartingale on a finite
time interval `[0,T]`, with

    X_t=X_0+int_0^t V_s ds,
    V_t=V_0+int_(|w|<=1)w(N-k_s(w)nu(dw)ds)
                    +int_(|w|>1)w N(ds,dw),
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2,
    lambda<=k_s(w)<=Lambda,
    k_s(w)=k_s(-w), predictable.                         (C1)

There is no additional continuous martingale or drift. The row may
depend on the entire actual history. The initial phase law is any
finite measure of mass M>0; equivalently, multiply a probability law
by M. No moment of X0 or V0 is assumed.

Fix h>0, epsilon>0, m>0 and `q=1+a in (1,2]`, with
`m epsilon^2<=1`, and retain the observation kernels and weights
(F1)--(F2) of the collision note. Let omega be a nonnegative C1
probability density on [-1,1], vanishing at the endpoints, and set

    Fbar_h(mu)=int omega(u)F_(h,hu)(mu)du,
    Ubar_h[mu]=int omega(u)U_(h,hu)[mu]du,
    P_h(mu)=-(1/h)int omega'(u)F_(h,hu)(mu)du.             (C2)

If `mu_t=M Law(X_t,V_t)`, then Fbar_h(mu_t) is absolutely continuous
and obeys the exact identity

    Fbar_h(mu_t)-Fbar_h(mu_0)
       =int_0^t P_h(mu_s)ds
        +(M/2)E int_0^t int delta_w^2 Ubar_h[mu_s](X_s,V_s)
                                             k_s(w)nu(dw)ds. (C3)

Predictable pre-jump versions can be used in the last line; the
distinction is immaterial in dt occupation. In particular this is
the original collision, with its original full stable tail.

## 2. Fixed-scale continuity and uniform test bounds

Every observed ratio satisfies `0<r<=r0`, independently of the
prior and c. The first-variation formula therefore gives

    ||Ubar_h[mu]||_infinity
       <=W[q r0^a+a r0^q].                              (C4)

This crude finite fixed-scale bound is sufficient here. The sharper
logarithmic common-source bound in the root ledger is compatible
with it but is not needed for the conservative argument.

Differentiating the ORIGINAL source-velocity mean of the Gaussian
observation kernel shifts the observation by `(cw,w)`. Its precision
is at most `2/epsilon^2` for |c|<=h. Gaussian derivative L1 norms,
together with `0<=J(r^q)<=r0^q`, give

    ||D_v^j Ubar_h[mu]||_infinity<=C_h, j=0,1,2,
    |delta_w^2 Ubar_h[mu](z)|<=C_h min(|w|^2,1).          (C5)

C_h is finite and depends only on the fixed smoothing parameters,
q,d and omega; it is independent of mu and the actual row. Its
possibly large powers of h are harmless because this proof fixes h.
The right side of (C5) is integrable against the complete stable
measure for every 0<sigma<2.

If finite positive measures mu_n converge narrowly to mu with their
common mass M>0, the Gaussian observed densities converge pointwise
and in L1. The pointwise convergence uses bounded continuous kernels;
the L1 convergence follows from positivity and preservation of mass.
Convolution by J then gives L1 convergence of the potential densities.

On the cone `0<=f<=r0 g`, the perspective derivatives are bounded by
`q r0^a` and `a r0^q`. The segment formula thus gives

    |int f_n^q g_n^(1-q)-int f^q g^(1-q)|
       <=q r0^a ||f_n-f||_1+a r0^q ||g_n-g||_1.          (C6)

Consequently F_(h,c), Fbar_h, and P_h are narrowly continuous.
The same is true jointly in c on a fixed compact interval. Since
the ratios converge pointwise and remain bounded, Gaussian/Bessel
kernel domination also proves

    Ubar_h[mu_n] -> Ubar_h[mu]
                    locally uniformly with two velocity derivatives. (C7)

For the beta term, one may move J onto the observation kernel;
its derivatives are convolutions of Gaussian derivatives with the
probability kernel J and have integrable envelopes on each compact
set of source points. This gives (C7) without a relative derivative
bound for an individual Bessel density.

## 3. Free transport is differentiated through the forecast weight

Write `Phi_t(X,V)=(X+tV,V)`. The exact observation identity is

    F_(h,c)((Phi_t)#mu)=F_(h,c+t)(mu).

The function on the right is bounded and continuous in c even for
a heavy-tailed prior. Change variables in the forecast average:

    Fbar_h((Phi_t)#mu)
       =(1/h)int omega((c-t)/h)F_(h,c)(mu)dc.

Differentiating this bounded convolution gives

    (d/dt)|_(t=0) Fbar_h((Phi_t)#mu)=P_h(mu).             (C8)

Thus the free-group derivative exists without differentiating a
factor V inside a prior integral. Since `int omega'=0`, it can
equally be written `(1/h)int omega' D_(hu)`, as used in the root
ledger. Its absolute value is bounded by a fixed multiple of M/h.

## 4. Finite-jump approximations on the original probability space

For `0<r<1`, define

    V_t^r=V_0+int_0^t int_(|w|>r) w N(ds,dw),
    X_t^r=X_0+int_0^t V_s^r ds.                         (C9)

The accepted jumps in (C9) are the actual original jumps; their
compensator is still the original predictable k_s(w). No coefficient
is re-evaluated at a modified path. The number of retained jumps is
finite on finite intervals because its rate is at most
`Lambda nu(|w|>r)`.

Evenness makes the compensation of every bounded symmetric annulus
zero. Therefore

    V_t-V_t^r=int_0^t int_(|w|<=r)w(N-k_s(w)nu(dw)ds).

The omitted martingale has the explicit bound

    E sup_(t<=T)|V_t-V_t^r|^2
       <=4 Lambda T |S^(d-1)|r^(2-sigma)/(2-sigma),
    sup_(t<=T)|X_t-X_t^r|
       <=T sup_(t<=T)|V_t-V_t^r|.                       (C10)

These estimates concern differences of paths and do not require a
moment of their common initial velocity. They imply uniform-in-time
convergence in probability of the two phase paths.

## 5. Finite-jump chain rule without a Banach derivative shortcut

Let `mu_t^r=M Law(X_t^r,V_t^r)` and pass to the free frame

    nu_t^r=(Phi_(-t))#mu_t^r.

Between retained jumps this frame is constant; a retained mark w
changes it by `(-tw,w)`. Its law consequently has a weak signed
measure source R_t^r satisfying

    nu_t^r-nu_s^r=int_s^t R_u^r du    weakly,
    |R_u^r|(phase)<=2M Lambda nu(|w|>r).                 (C11)

In particular the law has TV-Lipschitz increments. We do NOT infer
that it has a derivative in total-variation norm: that inference
is not automatic for measure-valued curves.

Here is the direct chain-rule justification. For two positive priors
of equal mass, the exact segment formula is

    Fbar_h(mu_1)-Fbar_h(mu_0)
       =int_0^1 <Ubar_h[(1-theta)mu_0+theta mu_1],
                                                  mu_1-mu_0>dtheta. (C12)

It follows by differentiating the positive observed densities along
the segment; (C4) dominates the derivative. Apply (C12) on a time
partition to the functional
`G_t(nu)=Fbar_h((Phi_t)#nu)`, and insert the weak source (C11).
The resulting first-variation tests are bounded continuous functions.

As the partition mesh tends to zero, (C7), narrow continuity, and
TV continuity of the finite-jump free-frame law give locally uniform
convergence of those tests to the current tests. The finite measure
`|R_t^r|(dz)dt` is tight on the finite time interval. Its mass outside
a large phase compact therefore controls the remaining error by
the uniform bound (C4). This proves convergence of the source sums.

The explicit time changes of G_t are handled separately by (C8).
Their derivatives are bounded and narrowly continuous, so their
partition sums converge by dominated convergence. This proves

    Fbar_h(mu_t^r)-Fbar_h(mu_0)
      =int_0^t P_h(mu_s^r)ds
       +M E int_0^t int_(|w|>r)
           [Ubar_h[mu_s^r](X_s^r,V_s^r+w)
                       -Ubar_h[mu_s^r](X_s^r,V_s^r)]k_s(w)nu(dw)ds.
                                                               (C13)

Under Phi_s, a free-frame jump `(-sw,w)` becomes precisely the
original velocity jump `(0,w)`, explaining the last line. Evenness
pairs that line into half the centered second difference. This
entire argument permits the compensator to retain the removed
small-jump history and to depend on more than the current phase.

## 6. Passage to the actual full-jump law

By (C10), mu_s^r converges narrowly to mu_s for every s. The family
of path marginals is tight on finite intervals because the actual
cadlag paths are bounded on each such interval almost surely.
Equations (C6)--(C7) therefore give convergence of the endpoints,
the free terms, and the first-variation tests on the actual nearby
source paths.

For each nonzero w, the paired integrand in (C13) converges in
probability to the paired integrand in (C3). It is bounded by

    Lambda C_h min(|w|^2,1),

independently of r, s, and the source path. This is integrable in w
and in finite time. Dominated convergence in expectation and marks
passes the complete collision term to the limit. The omitted core
itself is bounded by `C_h Lambda r^(2-sigma)`.

This proves (C3). Its two integrands are bounded at the fixed scale,
so the resulting functional is absolutely continuous. The actual
row can be conditionally averaged given the present phase when
applying a deterministic source-by-source inequality such as (F21);
that average remains even and between lambda and Lambda. No
source-receiver symmetry is created or required.

## 7. Scope

The lemma applies to any already specified conservative law with
the exact characteristics (C1). It does not assert existence or
uniqueness for every Borel kinetic martingale problem. It also does
not discard local source exits. A killed, injected, or otherwise
nonconservative law carries its additional signed source paired
with Ubar; that is a separate source/exit ledger.

For the conservative law, however, no velocity truncation stop,
first moment, density, or feedback approximation is needed. The
full original-history chain rule is now available for the fixed-h
forecast maximum-gap argument.
