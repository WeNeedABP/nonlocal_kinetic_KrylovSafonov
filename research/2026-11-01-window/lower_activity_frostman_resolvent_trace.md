# The Frostman trace and collision estimates for temporal resolvents

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: independent reconstruction of the analytic inputs proposed by
`/root` for its temporal-resolvent averaging argument. No full target
resolution is claimed. The estimates below retain correlations between
position, velocity, and the actual predictable row.

## FRT1. Uniform one-dimensional trace from power concentration

Let m be a probability measure on R with

    m([z-r,z+r])<=C_0 r^beta,   0<r<=1, all z,

where 0<beta<1. For (1-beta)/2<q<1/2,

    ||f||_(L2(m))<=C ||f||_(H^q(R)).                 (FRT1)

The constant depends only on q,beta,C_0. To prove it, let J_q be the
Bessel-potential operator with Fourier multiplier (1+eta^2)^(-q/2).
The kernel of J_q J_q^*=J_(2q) is bounded by
C|z|^(2q-1) for 0<|z|<=1 and is bounded away from zero distance (it
actually decays exponentially). The heat-kernel integral formula gives
these bounds directly. The Frostman condition and a dyadic decomposition
give

    sup_x integral J_(2q)(x-y) dm(y)<infinity,

because beta+2q-1>0. Schur's test bounds the operator J_(2q) on L2(m).
The TT* argument then bounds restriction of J_q from L2(dx) to L2(m),
which is FRT1. Smooth functions suffice for all applications here, so
no representative ambiguity is needed. Translates of m have exactly
the same bound, uniformly in the translation.

Inherited PTC gives this hypothesis uniformly for every scalar velocity
projection e.V_t, |e|=1, on each fixed interior time strip. CPC supplies
the same input with a retained outer clock under its stated lower-floor
and finite-horizon conditions. The present note never assumes a
conditional density of V given X.

## FRT2. A temporal resolvent and all velocity derivatives

Let k>=2, 1<=D<=k, and let b:R->C be measurable with |b|<=1. Extend b
as desired outside the time interval. Set

    A(t,z)=integral_0^infinity exp(-D u)exp(-ik z u)b(t-u)du.

It solves (partial_t+ikz+D)A=b in distributions, and by smooth temporal
approximation it can be used in the weak kinetic equation. Its Fourier
transform in z is supported on one half-line and, up to the fixed
Fourier-normalization factor, equals

    k^(-1)exp(-D|eta|/k)b(t-|eta|/k).

For every integer ell>=0, direct integration yields

    ||partial_z^ell A(t,.)||_(H^q)
       <=C_(q,ell) k^(q+ell-1/2)D^(-q-ell-1/2).      (FRT2)

Indeed the squared norm is bounded by a constant times
k^(-2) integral_0^infinity(1+eta^2)^q eta^(2ell)
exp(-2D eta/k)deta. Put L=k/D>=1 and gamma=1/2-q>0. Then

    B_0=k^(-gamma)D^(gamma-1),
    ||partial_z^ell A||_(H^q)<=C L^ell B_0.          (FRT3)

No temporal regularity norm of b enters these estimates.

## FRT3. Actual position/velocity correlations are harmless for this test

Let lambda(dx,dv,dhistory) be any actual time marginal whose scalar
velocity projection e.v has the Frostman bound in FRT1. Let F(x,v)
be smooth with bounded velocity derivatives through order two. Its
position argument may be fully correlated with velocity and history.
The actual history-dependent increment-even row has the upper bound
K_history(dw)<=Lambda |w|^(-d-sigma)dw.

For f(x,v)=F(x,v)A(e.v), one has

    integral |L_history f(x,v)| d lambda
                                <=C_F L^sigma B_0. (FRT4)

One must NOT apply FRT1 to an arbitrary random x-dependent function
v->F(x,v)A(e.v), as if the conditional velocity measure at fixed x
were Frostman. Instead expand the symmetric product difference
pointwise. For small increments it is bounded in expectation by

    C_F |w|^2 [||A''||_(H^q)+||A'||_(H^q)+||A||_(H^q)],

using Taylor's integral formula, the uniform derivatives of F, and
FRT1 on the UNCONDITIONAL projected velocity measure and all its
translates. Cauchy--Schwarz converts its L2 trace into an L1 bound.
For every increment, the crude bound is C_F||A||_(H^q), since F is
bounded and the same trace estimate applies to A(e.v+e.w). Thus

    E|delta_w^2 f|<=C_F B_0 min(1,L^2|w|^2).

Evenness permits symmetric second differences before integration.
The radial integral of min(1,L^2|w|^2)|w|^(-d-sigma) is C L^sigma
for 0<sigma<2, proving FRT4. No conditional row is replaced by a
common or frozen coefficient.

## FRT4. The exponent check for the kinetic weak test

For a fixed smooth phase test F(t,x,v) with compact time/phase support,
use Phi=F exp(ik e.x)A(t,e.v). Its transport derivative contains
F exp(ik e.x)b plus the terms D F A and A (partial_t+v.grad_x)F.
The latter amplitude is bounded because F is fixed and compactly
supported. FRT1--3 pay these terms by C_F(D+1)B_0. FRT4 pays its
actual collision term by C_F L^sigma B_0. Hence the proposed estimate
for all |b|<=1 has right side

    C_F [D+1+(k/D)^sigma] k^(-gamma)D^(gamma-1).

The choice D=k^(sigma/(sigma+1)) gives

    C_F k^(-gamma/(sigma+1)).                        (FRT5)

Both the D A term and the collision term have exactly this exponent;
the fixed-amplitude transport term is smaller. Since q can be any
number in ((1-beta)/2,1/2), one may choose any

    0<gamma<beta/2.

Temporal duality therefore supports the claimed all-dimensional bound

    integral |E[F(t,X_t,V_t) exp(i xi.X_t)]|dt
                              <=C_F |xi|^(-delta),  (FRT6)

for any fixed 0<delta<beta/[2(sigma+1)], uniformly over nonzero spatial
frequency directions xi/|xi|. The full weak-test approximation and
its corollaries are recorded in the root temporal-resolvent note;
FRT supplies the independent trace, correlation, and exponent checks.

This decay still does not assert a spatial density or exclusion of an
arbitrary Borel velocity carrier. Its direct use is against fixed
spatial Fourier digits with arbitrary bounded deterministic temporal
multipliers, where no phase-derivative cost remains.
