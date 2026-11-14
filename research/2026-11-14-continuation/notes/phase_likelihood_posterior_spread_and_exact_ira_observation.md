# Phase likelihoods, native posterior spread, and the exact IRA observation

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **PLP**, version 1.
Status: proved auxiliary candidate; independent exact-file audit requested.

The native posterior-spread argument extends from a spatial convolution
to any positive phase likelihood with bounded relative derivatives at
the kinetic scales. Integrating IRA's reference velocity FIRST puts
its exact likelihood in this class, including its terminal velocity
weight and an arbitrarily small or zero independent Gaussian floor.
No observation or physical law is changed. The conclusion concerns
the actual velocity V, not the reference velocity W or the physical
position X. It does not by itself pay the terminal-ground reaction.

## PLP1. Sources and the general theorem

The following exact sources were read in full before this derivation:

- GOP v1, `native_posterior_spread_for_general_smooth_observation_kernels.md`,
  `d2ac04479c87eab3bee2e7810f39a3f1053903a0`.
- FGP v1, `native_fast_ground_preserves_posterior_velocity_spread.md`,
  `3902f9d13064fc96e82a8d493ba1ed3606bb388b`.
- IRA v1, `infinite_reference_age_mixture_and_critical_ground_reaction.md`,
  `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
- RKP v1, `reference_kernel_supersolution_pays_complete_physical_current.md`,
  `d2e192bdf1acc218c770f314434f07260a7b53a8`, especially the
  two-sided reference-kernel and relative derivative estimates.
- PTC, `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.

Use the same actual natural law as GOP/FGP, with native

    g(v)=<v>^(-d-sigma),       Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),

including the canonical drift in FGP2. For the immediate native
application q is the full-mark smooth original-even q_j from NLA;
all constants are independent of its derivative norms. The same
argument applies whenever the actual law and finite-channel
interlacing assumed in FGP are available. It also applies to the
original even law with g identically one.

Fix a physical terminal time t and

    0<h<=min(t-s_0,1),       rho=h^(1/sigma),

where the law may have any finite positive initial measure at s_0.
Let L(x,v) be a bounded strictly positive C^2 function. It need not
be a probability density. Suppose, with one constant A, that

    h rho |D_x L| + rho |D_v L|
      +(h rho)^2 |D_xx L| + h rho^2 |D_xv L|
      +rho^2 |D_vv L| <= A L.                            (PLP1)

Norms may be Euclidean and operator norms; changing their fixed
convention only changes A. The mixed derivative bound is included.
For the probability measure obtained by multiplying the full actual
terminal law by L(X_t,V_t) and normalizing, one has

    sup_(|e|=1,b) P_L{|e.V_t-b|<epsilon rho}
                   <=C epsilon^eta,   0<epsilon<=1,       (PLP2)

where C depends only on the structural parameters and A. If beta
is GOP's small-natural conditional concentration exponent, one may
take

    eta=beta sigma/[sigma+beta(1+sigma)]>0.                (PLP3)

Arbitrary conditioning or positive mixing of histories available
at t-h is permitted. In particular an immutable source bit may be
retained in those histories. The assertion is relative to the
likelihood's own mass; there is no lower bound assumption on that
mass. An arbitrary future selection is not permitted.

## PLP2. Exact small-law likelihood and cutoff estimates

Keep GOP's exact decomposition at |w|=rho. The small-natural
generator contains

    b_rho^g=int_(|w|<=rho) w q(w)[g(v+w)/g(v)-1]nu(dw),

and the complementary genuine receiver is

    J_rho(t,x,v,dU)=q(t,x,v,U-v)g(U)/g(v)
             |U-v|^(-d-sigma)1_(|U-v|>rho)dU.             (PLP4)

Its hazard is at most C/h. The annular first moment of PLP4
recovers exactly the removed part of the canonical drift; it is
not also kept in the small generator. GOP9 gives the conditional
small-natural slab estimate

    P_small{|e.V_(s+a)-b|<r | F_s}
                  <=C min(1,(r/a^(1/sigma))^beta)        (PLP5)

for a<=h. This uses the actual small law and the uncolored
likelihood argument already proved in GOP. No native bit error
is transferred by Holder's inequality.

For s=t-a, a=u h, define the ballistic pullback

    L_r(x,v)=L(x+(t-r)v,v),       s<=r<=t.                 (PLP6)

It satisfies (partial_r+v.grad_x)L_r=0 identically. Its velocity
derivatives along a physical jump are controlled at scale rho:
the direction acting on L is ((t-r)w,w), and t-r<=h. From PLP1,
the first two derivatives in this direction have the relative
bounds C|w|/rho and C|w|^2/rho^2. The same first derivative
bound gives relative finite-shift bounds for |w|<=rho.

The exact paired form of the small generator on any smooth test
phi is

    L_small^g phi
      =(1/2)int_(|w|<=rho)q(w) delta_w^2 phi nu(dw)
       +int_(|w|<=rho)q(w)[g(v+w)/g(v)-1]
                           [phi(v+w)-phi(v)]nu(dw).      (PLP7)

Thus, with the transport derivative included,

    |(partial_r+v.grad_x+L_small^g)L_r|
                                      <=C h^(-1)L_r.     (PLP8)

Indeed set w=rho z. The first term is bounded by the integral
of C|z|^2 over |z|<=1, times rho^(-sigma). In the second term
the multiplier error is at most C rho|z| and multiplies a first
difference at most C|z| L_r. The same bound follows. No isolated
drift of size rho^(-1) has been introduced.

For the joint augmented process, set

    N_r=(V_r-V_s)/rho,
    M_r=[X_r-X_s+(t-r)V_r-(t-s)V_s]/(h rho).              (PLP9)

Both start from zero. Their transport derivatives vanish;
their jumps at w=rho z are z and ((t-r)/h)z. At the endpoint,

    M_t=[X_t-X_s-a V_s]/(h rho).

Let chi be smooth, zero on the ball of radius 1/2, equal to
one outside the unit ball, and take values in [0,1]. Put
chi_R(N)=chi(N/R), 0<R<=1. Applying the simultaneous-jump
form PLP7 to the products gives

    |D_small[chi(M_r)L_r]| <=C h^(-1)L_r,
    |D_small[chi_R(N_r)L_r]|
                            <=C h^(-1)R^(-sigma)L_r,     (PLP10)

where D_small includes partial_r and actual transport on all
augmented variables. For completeness, split normalized marks
at R. On |z|<=R the paired second difference is bounded by
C R^(-2)|z|^2 L_r; the multiplier error by
C rho R^(-1)|z|^2 L_r. On R<|z|<=1 finite shifts of L_r
are relatively bounded and the cutoff is bounded. Integrating
these estimates gives C R^(-sigma). There is no normalized
large tail in this small-law calculation.

Localized conditional Dynkin, PLP8, and Gronwall now give

    e^(-Cu)L_s(X_s,V_s)
       <=E_small[L(X_t,V_t)|F_s]
       <=e^(Cu)L_s(X_s,V_s),

    E_small[L(X_t,V_t)1_(|M_t|>=1)|F_s]
                              <=C u L_s(X_s,V_s),
    E_small[L(X_t,V_t)1_(|N_t|>=R)|F_s]
                     <=C u R^(-sigma)L_s(X_s,V_s).       (PLP11)

The product cutoffs have zero initial value. Boundedness of L,
the relative estimates, and localization justify the passage
to the full small law. On |M_t|<1 and |N_t|<1, PLP1 implies

    L(X_t,V_t)<=C L(X_s+a V_s,V_s).

Consequently PLP5 and PLP11 imply the small-law posterior bound

    C[epsilon^beta u^(-beta/sigma)+u]                     (PLP12)

at every positive age u h. This bound remains relative to each
starting history's own likelihood mass.

## PLP3. Genuine receivers, arbitrarily young ages, and full chronology

Fix a genuine PLP4 jump at a pre-jump state (x,v), with terminal
age 0<=a<=h. Its ballistic likelihood is L(x+aU,U). Along a
line U=U_perp+r e,

    |d_r log L(x+aU,U)|<=C/rho.                          (PLP13)

Consider the line density

    g(U)|U-v|^(-d-sigma)1_(|U-v|>rho)L(x+aU,U).           (PLP14)

From every supported point, move a distance rho along the line
outward from e.v. The segment stays outside the excluded ball.
The ground, the power kernel, and PLP13 each change by a bounded
factor on that segment. Hence the density at that point is at
most C/rho times its whole line integral. Integrating over any
slab of width 2epsilon rho proves the relative bound C epsilon.
The bounded two-sided original factor q in PLP4 changes only C;
no derivative of q is used.

Continue each receiver by the actual small-natural law for
age a=u h. On |V_t-U|<Rrho a terminal epsilon-rho slab implies
an (epsilon+R)-rho slab for U. Integrating the first and third
estimates of PLP11 against PLP4 and using PLP14 proves

    posterior slab mass <=C[epsilon+R+u R^(-sigma)].      (PLP15)

This remains valid for arbitrarily young receiver ages.

Choose u_* in (0,1]. For cohorts of age <=u_*h, take
R=u_*^(1/(1+sigma)) in PLP15. For older cohorts apply PLP12
only on their final interval of length u_*h, retaining the
preceding state and history. The no-large-event cohort is
handled by the same final-interval bound. Because the hazard
of PLP4 is at most C/h, all killed-small survival factors
over the final h interval lie in [e^(-C),1]. Therefore these
relative estimates survive killing by a common constant.

The exact positive last-event expansion on [t-h,t] is GOP's

    mu P_(t-h,t)^g = mu S_(t-h,t)
          +int_(t-h)^t mu P_(t-h,s)^g J_(rho,s) S_(s,t)ds. (PLP16)

Here S is the small law killed at the actual finite-channel
hazard. Every estimate above is relative to the corresponding
positive cohort's own likelihood mass, so it adds in PLP16.
No random last-event time is treated as a stopping time.

Finally choose

    u_*=epsilon^[beta sigma(1+sigma)/
                                    (sigma+beta(1+sigma))].

This balances epsilon^beta u_*^(-beta/sigma) and
u_*^(1/(1+sigma)), and proves PLP2--3. The result uses genuine
actual receiving and chronology; it is not an all-prior
posterior covariance estimate.

## PLP4. Native endpoint ground and positive likelihood mixtures

FGP22's exact bounded Feynman--Kac transformation transfers
PLP2 to the original-law endpoint-g measure

    g(V_t)L(X_t,V_t)dP^q.

On a bounded physical horizon the relative constant changes
only by e^(2CH). All nonnegative native error integrals keep
their existing linear C alpha+o_j(1) bound under this bounded
factor. Nothing in PLP changes the native field, its reward,
the source measure, or its continuation law.

PLP1 is preserved by positive mixtures of likelihoods with
the same scales and constant. Boundedness of the resulting
mixture can alternatively be checked directly. In particular
one may convolve a family L_f in its output index f by any
probability kernel, including a Gaussian of any width.

An output-only factor and a positive scalar normalization
cancel from a posterior. They do not enter PLP1 or PLP2.

## PLP5. Direct application to the exact IRA mixture

Write K_a(y)=int_a^infinity p_b(y)db/b and use IRA/RKP's
accelerated lower reference age a=A_0 tau, A_0>=1 fixed.
RKP's stable estimates imply, with l=a^(1/sigma),

    K_a(y) asymp (l+|y|)^(-d),
    |D^j K_a(y)|<=C l^(-j)K_a(y),       j=1,2.            (PLP17)

Let k be IRA's terminal weight exp(-<w>^beta), or another
fixed bounded strictly positive C^2 terminal weight satisfying

    |D k|+|D^2 k|<=C_k k                                 (PLP18)

and the already established IRA finiteness and fine-budget
hypotheses. This includes the fixed logarithmic weights where
those hypotheses were separately proved.

At zero independent Gaussian floor, integrate the reference
increment y first. For an output f, the likelihood of a physical
state (x,v) is exactly

    W_f(x)=(f-x)/tau,
    L_f(x,v)=tau^(-d)K_a(W_f(x)-v)k(W_f(x)).              (PLP19)

This is a positive bounded C^2 phase likelihood. At h=tau,
rho=tau^(1/sigma), its relative velocity derivatives cost
rho/l<=A_0^(-1/sigma). Its relative spatial derivatives cost

    (h rho)/tau * (l^(-1)+1)
                         =rho/l+rho<=C                  (PLP20)

for tau<=1. The product rule gives the mixed and second
derivative estimates with the same structural bound. Thus
PLP1 holds uniformly in f,tau, and A_0>=1.

With an independent Gaussian floor epsilon>=0 the likelihood is

    L_(f,epsilon)(x,v)
        =int phi_epsilon(f-f')L_(f')(x,v)df',             (PLP21)

where epsilon=0 means the point mass. This is the literal IRA
observation F=X+tau(V+y)+epsilon Z. Positivity preserves every
relative derivative bound. There is NO lower bound on epsilon
in this argument. The output factor h(f) and normalization 1/z
do not change the posterior.

It follows that, for the exact IRA posterior of the ACTUAL V,

    sup_(e,b) P_N{|e.V-b|<epsilon_0 tau^(1/sigma) | F=f}
                          <=C epsilon_0^eta              (PLP22)

for 0<epsilon_0<=1, uniformly in the independent floor epsilon.
This is valid provided the physical population has at least
age tau. For IRA's first-product birth strip S<=b and t=T-tau,
T>=T_-, this holds on the fine range

    0<tau<=min(1,(T_--b)/2).                              (PLP23)

Each immutable color separately satisfies the same relative
bound if it has positive mass, because its entire initial
history at t-tau may be retained. Mixing the colors gives
the displayed uncolored posterior statement.

The observation in PLP19 has not acquired a new spatial blur.
Its existing reference kernel itself supplies the smooth phase
likelihood needed by the actual-law argument. In particular
there is no new derivative of a varying blur in IRA14, and
IRA's already proved constant fine budget remains unchanged.

## PLP6. A sharper reference-age-wise consequence

For a single reference age b>=A_0 tau, replace K_a in PLP19
by p_b. Set

    ell_b=tau min(b^(1/sigma),1),
    h_b=ell_b^(sigma/(sigma+1)),
    rho_b=ell_b^(1/(sigma+1)).                            (PLP24)

Then h_b rho_b=ell_b. Stable relative derivative bounds and
PLP18 imply PLP1 at scales (h_b rho_b,rho_b). When b<=1,

    rho_b/b^(1/sigma)=(tau/b)^(1/(sigma+1))<=C,
    ell_b/[tau b^(1/sigma)]=1,
    ell_b/tau=b^(1/sigma)<=1.

For b>=1 all three ratios are again bounded, because
ell_b=tau and rho_b=tau^(1/(sigma+1))<=1. Thus, whenever
the actual source age is at least h_b, the conditional
single-age posterior satisfies PLP2 at the larger scale
rho_b. For all b>=A_0 tau, h_b<=tau^(sigma/(sigma+1));
a fixed source gap therefore suffices for every age when
tau is sufficiently small.

If the reference age is subsequently hidden, positivity gives
the more explicit mixture statement

    P_N{|e.V-c|<r | F=f}
       <=C E_N[min(1,(r/rho_B)^eta) | F=f],              (PLP25)

where B is the original latent reference-age variable with
its actual posterior distribution. Its prior measure dB/B
is sigma finite, but the IRA weight makes the joint measure
finite, so ordinary disintegration and Tonelli apply.
The Gaussian convolution in PLP21 may be retained here too.
Since rho_b>=tau^(1/sigma) for b>=A_0 tau and tau<=1,
PLP25 implies PLP22 in the range where all h_b are available.

## PLP7. Consequences, limits, and provenance

PLP22 gives the usual pointwise bounded dispersion and
truncated inverse-power pair-energy bounds at the scale
tau^(1/sigma). If its second moment is finite, the actual-V
posterior covariance is at least c tau^(2/sigma) times the
identity. The covariance moment hypothesis is separate.
These inequalities may be integrated against any nonnegative
function of the observed output, including an existing risk
or coefficient-potential weight, without a new alpha-power
loss.

They concern the exact same IRA posterior, but do not give
posterior spread of W=(F-X-epsilon Z)/tau, an instantaneous
receiving-value trace, or a bound for the signed terminal
reaction D_k. Source age remains explicit, and an arbitrary
future-selected or stopped subpopulation is not covered.
The target and IRA/RKR's native chronological current gate
remain unresolved.

The integrated-reference phase-likelihood route was derived
independently in discussion by /root and /root/covariance_gate.
The age-wise scales PLP24 were proposed by /root and checked
by /root/independent_route. The full PLP proof was written by
/root/covariance_gate, building on independent_route's actual
last-event argument in FGP/GOP. An audit should disclose this
shared design provenance while independently reconstructing
PLP7--16, the exact likelihood PLP19, and both scale regimes
in PLP24.
