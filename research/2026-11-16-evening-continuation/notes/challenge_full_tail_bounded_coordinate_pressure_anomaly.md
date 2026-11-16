# Full-tail bounded-coordinate pressure on the same original population

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **BPA**, version 2 (wording-only covariance clarification).
Status: auxiliary exact identity and conditional anomaly theorem;
author checked; independent audit requested.

This is a full-tail, endpoint-grounded refinement of the older QSA/VRA
moment calculation. The original paths, original full stable row, and
original physical time are retained. A bounded velocity coordinate and
the native Student endpoint ground replace the bounded-jump change of
law and the third velocity moment used in QSA/VRA. The remaining
commutator is still present. No singular-carrier restriction, native
spatial fidelity estimate, or target Holder theorem is inferred.

## BPA1. Actual law and finite weighted moments

Work in one spatial and velocity dimension, on a finite time interval.
Let an existing conservative kinetic semimartingale satisfy X'=V,
with cadlag V, no continuous velocity martingale, zero symmetric
truncation drift, and predictable physical jump compensator

    q_t(w)|w|^(-1-sigma) dw dt,
    0<sigma<2,   lambda<=q_t(w)<=Lambda,
    q_t(w)=q_t(-w).                                      (BPA1)

The row may depend on the full retained history. No Markov projection
or new natural-law construction is required. An initial probability
law is sufficient, with NO position or velocity moment assumption.
A finite positive mixture of such cohorts is also permitted, with
its total mass included in constants. Work on an open time strip J
after the last external birth of the cohorts, so no birth boundary
is hidden in a local evolution equation.

Fix

    g(v)=(1+v^2)^(-(1+sigma)/2),
    beta(v)=arctan(v),       B=pi/2.                       (BPA2)

Write M_t for the actual original phase law and

    mu_t(dx,dv)=g(v) M_t(dx,dv),
    rho(dt,dx)=dt integral mu_t(dx,dv).                   (BPA3)

This is precisely an endpoint-grounded original measure. It is not
the law conditioned on a good event and not a ground-transformed
path law. All original receiving tails remain.

Both g and |v|g are bounded, and

    sup_(|v|>R) |v|g(v)<=C R^(-sigma),      R>=1.          (BPA4)

Thus the mass and the absolute physical flux of every bounded
function of beta are finite, uniformly on finite time strips.
No global unweighted first, second or third velocity moment is used.

For a fixed current row define the algebraic ground operators

    V_g=L_q g/g,
    L^g F=g^(-1)L_q(gF)-V_g F,

    Gamma_g F(v)=integral [F(v+w)-F(v)]^2
                   q(w)g(v+w)/g(v) |w|^(-1-sigma)dw.      (BPA5)

L^g includes its actual canonical small drift. It is generally
NOT increment-even. These formulas are only identities evaluated
on the original paths; they do not change those paths.

Uniformly over the admissible rows,

    |V_g|+|L^g beta|+Gamma_g beta<=C.                      (BPA6)

Here is a direct full-tail check. For |w|<=1, g(v+w)/g(v) and the
relative first two derivatives of g are uniformly bounded. The
centered difference of gF, divided by g(v), is therefore O(w^2)
for F=1,beta,beta^2. This is integrable because sigma<2.
For |w|>1,

    g(v)^(-1) integral g(v+w)|w|^(-1-sigma)dw<=C.           (BPA7)

When |v|>=4, split at |w|=|v|/2. In the first part g(v+w)<=C g(v);
in the second |w|^(-1-sigma)<=C g(v), and integral g(v+w)dw is
finite. Bounded v is immediate. This proves the relative generator
bounds and then BPA6 by the exact square identity.

Moreover, for every finite R there is c_R>0 such that

    Gamma_g beta(v)>=c_R,       |v|<=R.                   (BPA8)

For example integrate marks in (3/4,5/4). On |v|<=R,
beta(v+w)-beta(v) has a uniform positive lower bound, the ground
ratio has a positive lower bound, and the physical stable density
is bounded below. This uses a genuine positive original subchannel.

## BPA2. Exact smoothed pressure identity

Let k_epsilon(x)=epsilon^(-1)k(x/epsilon), where k is the standard
Gaussian probability density. Other positive smooth kernels with
the stated integrability properties can be used, but the kernel is
fixed throughout each identity.

At each physical time and observation y define

    p=integral k_epsilon(y-x) dmu_t,
    m=integral beta(v) k_epsilon(y-x) dmu_t,
    m_2=integral beta(v)^2 k_epsilon(y-x) dmu_t,

    j=integral v k_epsilon(y-x) dmu_t,
    r=integral v beta(v) k_epsilon(y-x) dmu_t,
    s=integral v beta(v)^2 k_epsilon(y-x) dmu_t.             (BPA9)

Set

    b=m/p,
    pi=m_2-p b^2
       =integral (beta(v)-b)^2 k_epsilon(y-x)dmu_t,

    J=r-bj
       =p Cov_mu(V,beta(V) | t,X+epsilon Z=y),

    K=s-2br+b^2j
       =integral v(beta(v)-b)^2 k_epsilon(y-x)dmu_t.         (BPA10)

The density p is strictly positive. These are posterior quantities
under ONE weighted original observation; Z is independent noise.
In one dimension monotonicity of beta gives

    J=(1/(2p)) integral integral
         (v-w)[beta(v)-beta(w)]
         k_epsilon(y-x)k_epsilon(y-x')dmu_t dmu_t'>=0.      (BPA11)

The observed finite moments are locally absolutely continuous in
time. Indeed the exact original weak equations for g beta^ell,
ell=0,1,2, give

    partial_t m_ell+partial_y j_ell=c_ell,
    c_ell=E[k_epsilon(y-X_t)L_(q_t)(g beta^ell)(V_t)].      (BPA12)

The physical fluxes are bounded by BPA4 and all c_ell are bounded
relative to p by the relative generator calculation. At fixed
epsilon the usual quotient and product rules are legitimate
locally; equivalently one may first use a time mollification and
remove it on compact time buffers.

A direct expansion of BPA12 gives the exact conservative identity

    partial_t pi+partial_y K+2J partial_y b
                   = A_epsilon+R_epsilon,                (BPA13)

where

    A_epsilon
      =E[k_epsilon(y-X_t)g(V_t)Gamma_g beta(V_t)],

    R_epsilon
      =2E[k_epsilon(y-X_t)g(V_t)(beta(V_t)-b)L^g beta(V_t)]
       +E[k_epsilon(y-X_t)g(V_t)V_g(V_t)
                                      (beta(V_t)-b)^2].   (BPA14)

Every row value in these expectations is the actual current row
of that original history. No factorization of the posterior row
has been made. BPA6 yields

    |R_epsilon|<=C sqrt(p pi)+C pi.                       (BPA15)

The coefficient 2 in BPA13 is the conservative coefficient.
The transport covariance is J; it generally differs from the
nonnegative variance pi. Both are nonnegative. Replacing arctan(V)
by V would recover QSA's J=pi, but would reintroduce unavailable
moments in the full-tail regime.

## BPA3. Quantitative payment of the bounded-coordinate flux

Let J_0 be a fixed compact time buffer and define

    e_epsilon=integral_(J_0 times R) pi(t,y)dt dy.          (BPA16)

Finite total cohort mass makes integral p uniformly bounded.
By Cauchy--Schwarz and BPA15,

    ||R_epsilon||_L1(J_0 times R)
                       <=C(e_epsilon^(1/2)+e_epsilon).    (BPA17)

For every R>=1, splitting the actual integral defining K at
|V_t|=R gives

    ||K||_L1(J_0 times R)
                 <=R e_epsilon+C R^(-sigma).              (BPA18)

The first term is the compact-velocity contribution. On the
complement, |beta-b|<=2B and BPA4 bounds |V|g pointwise, so
the second term uses only the ORIGINAL cohort mass. Taking
R=e_epsilon^(-1/(1+sigma)) when 0<e_epsilon<=1 gives

    ||K||_L1<=C e_epsilon^(sigma/(1+sigma)).                (BPA19)

This is a full-tail quantitative flux bound at every stable order.
It does not require a velocity cutoff in the physical process.

If the WHOLE population satisfies a Borel bounded-coordinate graph

    beta(V_t)=b_0(t,X_t),   dt times P-almost everywhere,   (BPA20)

then e_epsilon tends to zero. To prove this, approximate the bounded
function b_0(t,x) in L2(rho) by bounded continuous functions. Use
their values at (t,X_t+epsilon Z) as predictors and use the
conditional expectation as the optimal L2 predictor. First let
epsilon decrease to zero, then remove the continuous approximation.
This argument uses the actual weighted law, not a spatial density.

Since beta is injective in one dimension, BPA20 is equivalent to
whole monokineticity of V, but the bounded coordinate is what makes
the convergence proof moment-free. BPA20 is not currently known
for a native sharp-failure law; a graph only on a Borel singular
component does NOT suffice.

## BPA4. A full-tail positive jump-segment source

For an original departure v and current row define a finite positive
measure on the bounded coordinate interval (-B,B) by

    m_(v,q)(d xi)
      = {integral q(w)g(v+w)/g(v)
          |beta(v+w)-xi|
          1_(xi strictly between beta(v) and beta(v+w))
                             |w|^(-1-sigma)dw} d xi.      (BPA21)

Its total mass is

    integral m_(v,q)(d xi)=(1/2)Gamma_g beta(v)<=C.          (BPA22)

For every smooth eta on a neighborhood of [-B,B], Taylor's integral
remainder gives

    L^g[eta(beta)](v)
      =eta'(beta(v))L^g beta(v)
                           +integral eta''(xi)m_(v,q)(d xi). (BPA23)

This formula includes the canonical drift inside L^g: the drift
cancels in the Bregman remainder. No evenness of L^g is assumed.

Push the actual positive source onto physical spacetime:

    M_beta(dt,dx,d xi)
      =dt E[g(V_t)delta_(X_t)(dx)m_(V_t,q_t)(d xi)].         (BPA24)

It is finite on finite time strips, has positive mass on every
positive-rho region, and is diffuse in xi over its spatial base.
In particular, for ANY Borel b_0(t,x),

    M_beta{(t,x,xi):xi=b_0(t,x)}=0.                        (BPA25)

This follows from the Lebesgue dxi in BPA21 and Tonelli, not from
weak convergence on a Borel graph.

On the native NCM compact-mass strip, BPA8 gives a structural
positive lower bound for the total source of each retained color:

    M_(beta,i)(J_0 times R times (-B,B))>=c |J_0|.          (BPA26)

Here the source uses the SAME full original endpoint-grounded
population in NCM; no later survival condition or changed row
has been introduced. Spatial compact cutoffs can retain a
positive source mass by NCM's simultaneous spatial/velocity
compact event.

## BPA5. Exact velocity-resolved anomaly

Use the same smoothed moments and write

    m_eta=integral eta(beta(v)) k_epsilon(y-x)dmu_t,
    j_eta=integral v eta(beta(v)) k_epsilon(y-x)dmu_t,

    D_(eta,epsilon)=m_eta-p eta(b),
    F_(eta,epsilon)=j_eta-j eta(b)-eta'(b)J.                (BPA27)

Their actual sources are

    c_eta=E[k_epsilon(y-X_t)L_(q_t)(g eta(beta))(V_t)].

The first two moment equations in BPA12 imply

    partial_t[p eta(b)]
      +partial_y[j eta(b)+eta'(b)J]
        =eta'(b)c_1+[eta(b)-b eta'(b)]c_0
                                      +eta''(b)J partial_y b.

Consequently the exact original identity is

    partial_t D_(eta,epsilon)+partial_y F_(eta,epsilon)
      +eta''(b)J partial_y b
       =(integral eta''(xi)M_beta(d xi))*_x k_epsilon
                                      +R_(eta,epsilon),   (BPA28)

where

    R_(eta,epsilon)
      =E[k_epsilon g {eta'(beta)-eta'(b)} L^g beta]
       +E[k_epsilon g V_g
               {eta(beta)-eta(b)-eta'(b)(beta-b)}].         (BPA29)

All factors in BPA29 belong to the actual original observation.
The relative generator bound and Taylor's formula yield

    |D_(eta,epsilon)|<=C_eta pi,
    |R_(eta,epsilon)|<=C_eta sqrt(p pi)+C_eta pi,
    |F_(eta,epsilon)|
       <=C_eta integral |v|(beta(v)-b)^2
                                        k_epsilon dmu_t. (BPA30)

Thus BPA17--19 pay all three remainders whenever e_epsilon tends
to zero. For every compact smooth spacetime test psi and smooth
velocity-coordinate test q supported inside (-B,B), choose eta
with eta''=q. Under BPA20,

    lim_(epsilon->0) integral psi(t,y)q(b)J partial_y b dt dy
                =integral psi(t,x)q(xi) M_beta(dt,dx,d xi). (BPA31)

More quantitatively, for a fixed compact time buffer containing
the support of psi, the error in BPA31 is bounded by

    C_(psi,q)[epsilon+e_epsilon^(1/2)
                  +e_epsilon+e_epsilon^(sigma/(1+sigma))]. (BPA32)

The epsilon term is only the spatial approximate-identity error
against the smooth test, using the Gaussian first moment and the
finite source mass. No rate for e_epsilon is asserted.

For eta(z)=z^2, BPA28 is exactly BPA13. Therefore whole
monokineticity would require the nonzero distributional anomaly

    A=distribution-limit_(epsilon->0) 2J partial_y b,      (BPA33)

where A=2 projection_(t,x) M_beta is the full original positive
quadratic source. The terms paid in BPA17--19 cannot cancel it.

## BPA6. Source-forced entropy divergence of the exact commutator

This is the same variational mechanism as VRA4, now with the
full-tail source, bounded beta coordinate and the different
physical covariance J. Its mathematical mechanism is credited
to VRA rather than claimed as new.

Assume BPA20 and choose nonnegative compact smooth psi(t,x) and
chi(xi), with chi supported inside (-B,B), such that

    integral psi(t,x)chi(xi)M_beta(dt,dx,d xi)>0.

Define finite measures on (t,y,xi) by

    nu_epsilon=psi(t,y)chi(b)p dt dy delta_b(d xi),
    A_epsilon=psi(t,y)chi(b)J|partial_y b|dt dy delta_b(d xi),
    B_epsilon=psi(t,y)chi(b)J partial_y b dt dy delta_b(d xi).

Then |B_epsilon|<=A_epsilon, and A_epsilon=f_epsilon nu_epsilon
with

    f_epsilon=(J/p)|partial_y b|>=0.                       (BPA34)

At every fixed epsilon these locally cut-off integrals are finite.
The moment equations and positive spatial convolution make b
locally regular; the weighted first flux is finite.

Let ell(a)=a log a-a+1, with ell(0)=1. Necessarily,

    integral ell(f_epsilon)dnu_epsilon ->+infinity         (BPA35)

as epsilon tends to zero. Hence for every r>1,

    integral f_epsilon^r dnu_epsilon ->+infinity.           (BPA36)

Proof. The bounded-coordinate prediction convergence and the
approximate identity give

    nu_epsilon ->nu_*
      =psi(t,x)chi(b_0(t,x))rho(dt,dx)delta_(b_0)(d xi).

This limit is carried by the graph xi=b_0(t,x). Suppose BPA35
were bounded along a sequence. Superlinearity gives bounded
masses of A_epsilon and tightness on their common compact
support. Along a subsequence let A_epsilon tend weakly to A
and B_epsilon to B. The variational formula

    integral ell(dA/dnu)dnu
      =sup_f {integral f dA-integral (exp(f)-1)dnu}

over continuous f gives joint lower semicontinuity and A<<nu_*.
Passing |B_epsilon|<=A_epsilon yields |B|<=A. But BPA31
identifies B as the NONZERO positive measure psi chi M_beta.
By BPA25 this measure gives zero mass to the graph supporting
nu_*. This contradicts B<<A<<nu_*. Thus there is no bounded
entropy subsequence. The same argument and a^r dominating ell(a)
give BPA36.

The conclusion is a necessary concentration of the exact
commutator. It is not a bound on it.

## BPA7. What remains open in the native problem

BPA keeps the full original law and all stable orders without an
unweighted velocity moment. Its additional quantitative point is
the flux power e^(sigma/(1+sigma)) in BPA19/BPA32. It refines the
QSA/VRA interface without altering their earlier conclusions.

Two distinct obligations remain:

1. The native sharp family supplies a spatially readable immutable
   BIT, not whole readability of beta(V). Moment wave-cone arguments
   can constrain a singular spatial component, but BPA28 cannot be
   restricted to that component without retaining the incoming and
   outgoing physical flux. No such singular-part localization is
   proved here.

2. Even if whole readability were available, the actual source
   requires the commutator f_epsilon in BPA34 to concentrate.
   A source-paid uniform entropy bound, an appropriate uniform
   integrability statement, or another estimate ruling out BPA35
   would exclude that graph. Native receiving curvature and the
   existing repeated-reset ledger have not yet supplied this bound.

In particular this note does not bound the SAME native spatial
decoder increment D_epsilon of IFC6 and does not combine a
convenient alternate population with native fidelity. The exact
classical Holder target remains unresolved.

## Read source bindings and prior contributions

- QSA:
  `../../2026-10-28-window/label_rigidity_quadratic_source_anomaly.md`,
  blob `0457857c602737b0d97683748c45b621afe84807`.
  Whole monokinetic bounded-jump pressure identity and the conservative
  factor 2; no singular-carrier localization.
- VRA:
  `../../2026-10-28-continuation/source_velocity_resolved_anomaly.md`.
  Blob `1c1074ccb05c9b24736a8fd283602551414c3578`.
  Full source read. Velocity-resolved anomaly and variational
  entropy-divergence mechanism; bounded jumps and third moments there.
- MC:
  `../../2026-11-02-evening/root_measure_clock_bounded_moment_chart.md`.
  Blob `ca74c551d2bc91ec3c3e46a48b05ecfc784914e8`.
  Full source read through its moment-chart/current interface.
  Earlier use of arctan for full-tail monotone covariance and bounded
  entropy charts is expressly acknowledged.
- RPM:
  `../../2026-11-01-window/direct_rational_physical_moment_hierarchy.md`.
  Blob `df890f2120d2c75c9697708f35a32fa764c6a3c2`.
  Full source read. Exact current/pressure algebra and warning that
  positive covariance and bounded potential alone do not pay signed
  spatial compression.
- NLA v2:
  `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
  Native Student ground and bounded potential/canonical-drift scope.
- NCM:
  `../../2026-11-15-continuation/notes/native_compact_color_mass_and_the_actual_output_bridge_cost.md`.
  Same original product-born population and compact color masses.

A targeted code search found no earlier displayed combination of
BPA28--32 with this full-tail endpoint-grounded law. This is not an
exhaustive novelty claim. The main anomaly mechanism and bounded
monotone-coordinate idea are inherited and credited above.

Fixed project deadline: 17 November 2026, 05:39:07 UTC.

Version 1 is preserved at
`../versions/challenge_full_tail_bounded_coordinate_pressure_anomaly_v1.md`,
blob `a8eda3f32da694480ca8efe1026b265aac70f543`. Its independent audit is
`../audits/fourier_audit_full_tail_bounded_coordinate_pressure_anomaly.md`,
blob `58bb6ba8916a57dabae6a81252530c78b07836ba`, with verdict
NO_GAP_FOUND in the stated auxiliary scope and the wording-only
clarification above. No displayed formula or hypothesis changed.
