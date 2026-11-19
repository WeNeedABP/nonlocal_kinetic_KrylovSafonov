# Polynomial density bounds for the independent-inner reference

Date: 18 November 2026 UTC. Author: `/root`.
Identifier: **PIR31**, version 1.
Status: written auxiliary estimate; independent audit requested.
This sharpens the explicit cutoff dependence of the smooth kernel used in
AIR31. It does not give a cutoff-uniform density of the original rough law.

TBI, `research/2026-10-28-continuation/truncated_baseline_interlacing_density.md`,
blob `289c16f3fa2521eea1e591e26979c92315bf116f`, already proves smoothness of
this kernel. AIR31 v2, `alternative_arbitrary_outer_inner_refresh_approximation.md`,
blob `ced193e256ef08c074835bb9ad3253448bb1ad6a`, keeps the original outer
history and uses an independent inner kernel. Both exact sources were
read. The estimate below replaces the exponentially large Fourier bound
in epsilon by its actual two-regime polynomial bound.

## 1. Exact kernel and scale

Let L^epsilon be the symmetric Levy process with density
`a(w) 1_(|w|<epsilon) |w|^(-d-sigma)`, where the deterministic even a obeys
lambda<=a<=Lambda. Let p_(epsilon,t) be the density of

    (integral_0^t (t-s)dL_s^epsilon, L_t^epsilon),  t>0.

Define the velocity scale

    ell_epsilon(t) = t^(1/sigma),                  t<=epsilon^sigma,
                   (t epsilon^(2-sigma))^(1/2),  t>=epsilon^sigma.   (PIR1)

The two expressions coincide at the threshold. For every pair of
multiindices A,B there is a structural finite C_(A,B) such that

    ||partial_x^A partial_v^B p_(epsilon,t)||_infinity
       <= C_(A,B) t^(-d-|A|)
                   ell_epsilon(t)^(-2d-|A|-|B|).                   (PIR2)

For the spatial marginal k_(epsilon,t),

    ||partial_x^A k_(epsilon,t)||_infinity
       <= C_A [t ell_epsilon(t)]^(-d-|A|).                         (PIR3)

These are bounds on densities and their derivatives, not Gaussian
pointwise tail bounds. The constants are independent of epsilon,t.

## 2. Characteristic-exponent proof

Put f_sigma(z)=min(z^2,z^sigma), z>=0. Restricting the integral of
1-cos(zeta dot w) to a small ball of radius
min(epsilon,c/|zeta|), on which the quadratic lower bound holds, gives

    Psi_epsilon(zeta)
       >= c epsilon^(-sigma) f_sigma(epsilon |zeta|).              (PIR4)

The orthogonal angular integral of (zeta dot w)^2 is a positive
structural multiple of |zeta|^2. This proves PIR4 for arbitrary even a
with the stated lower bound; smoothness in w is not needed.

Write R=|eta|+t|xi|. On a subinterval of [0,t] of length at least c t,

    |eta+s xi| >= c R.                                             (PIR5)

For example one of the two endpoint norms is at least R/3, and the
slope bound t|xi|<=R preserves a fixed fraction of that norm on a
fixed relative neighborhood of that endpoint. The phase characteristic
function consequently satisfies

    |p_hat_(epsilon,t)(xi,eta)|
       <= exp[-c t epsilon^(-sigma) f_sigma(epsilon R)].            (PIR6)

Use the change of frequency variables (z_x,z_v)=(epsilon t xi,
epsilon eta). If A0=t epsilon^(-sigma), then in any fixed frequency
dimension n and for any polynomial degree j>=0,

    integral |z|^j exp[-c A0 min(|z|^2,|z|^sigma)] dz
       <= C_(n,j) A0^(-(n+j)/sigma),  A0<=1,
       <= C_(n,j) A0^(-(n+j)/2),      A0>=1.                       (PIR7)

Split at radius one. For A0<=1 the outer stable scaling dominates the
bounded inner integral. For A0>=1 the inner Gaussian scaling has the
stated size, while the outer integral is bounded by the same quantity
using exp(-c A0/2) and stable scaling on the remaining factor.

Fourier inversion with n=2d and j=|A|+|B|, keeping the factors
(t epsilon)^(-|A|) epsilon^(-|B|), proves PIR2. For the spatial marginal
set eta=0 and use the last half of [0,t] in PIR5; the same calculation
with n=d gives PIR3. All polynomially weighted characteristic functions
are integrable, so the derivative inversions are justified.

## 3. The actual AIR reference and a precise temporal-complexity consequence

For the AIR law, conditioning on the entire original history leaves
this independent noise translated by the actual original outer path.
The original initial weight and stopping indicator belong to that
history. Their values are between zero and one. Hence the stopped
reference phase density and its derivatives obey PIR2 at every fixed
t>0. Its projected scalar spatial density obeys the scalar version of
PIR3, with constants depending on the original dimension.

In particular, for t in [t0,H], epsilon^sigma<=t0, and any unit e,

    density of E[I 1_(t<tau) delta_(e dot X_t^ref)]
       <= C epsilon^(-(2-sigma)/2) t0^(-3/2).                     (PIR8)

The projection of the full truncated mark ball satisfies the same
Fourier lower bound by restriction, so no false one-dimensional mark
cutoff is substituted here.

One explicit consequence of AIR's uniform primitive-TV rate epsilon^theta
is the following limited small-set test. Let 0<=g(t,x)<=1 be a Borel test
on [t0,H] times R with finite variation in time for the **pointwise
supremum norm** of bounded spatial functions. Put

    M_g = ||g||_infinity + Var_t(g; sup_x norm),
    G_g = integral g(t,x) dx dt.

Then, writing a=(2-sigma)/2,

    E[I integral_(t0)^(H wedge tau) g(t,e dot X_t)dt]
       <= C_(t0,H) M_g^(a/(a+theta)) G_g^(theta/(a+theta)).         (PIR9)

For G_g/M_g sufficiently small, integrate the primitive comparison by
parts against g. It costs at most C epsilon^theta M_g, including the
terminal boundary. PIR8 bounds the reference term by
C epsilon^(-a) G_g. Optimize epsilon=(G_g/M_g)^(1/(a+theta)); the
remaining large-ratio cases follow from the total occupation mass and
a fixed allowable epsilon. The convention g=0 covers M_g=0.

A norm-BV function is regulated, so this integration by parts follows
first for step functions and then by uniform approximation away from
its countably many jump times; ordinary dt occupation charges none of
those times. The pointwise supremum convention is essential. Variation
only in L-infinity modulo Lebesgue-null spatial sets would not control
actual tests on possibly singular instantaneous marginals: the moving
graph indicator 1_(x=t) is the basic obstruction.

PIR9 controls finite temporal complexity; its constants deteriorate with
that complexity. The exponent is b/(1+2b) when AIR uses
 theta=(2-sigma)b/[2(1+b)]. This consequence is not claimed optimal:
interpolating the inherited time-erased spatial Krylov bound with the
ordinary dt marginal gives related, and in some regimes stronger,
BV-time test bounds directly. No new unrestricted spacetime Krylov
estimate is claimed.

PIR8 also does not control arbitrary original-history source weights
through AIR's TV comparison: SOP's translation estimate and AIR's
comparison have their specified immutable initial weight and single
actual stopping rule. A generic rough q-weight cannot be inserted into
that signed primitive comparison by domination alone. No native
classical work or common state-only row is transferred to the reference.
