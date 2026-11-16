# A lower-order residual gives a fixed native spatial decoder and rules out separation

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: NSC26, version 1.
Status: complete actual native interface candidate; independent audit requested.

This note closes the native near-bit communication contradiction when
the ACTUAL constructed smooth rows have LOR's uniform lower-order
residual moment. The proof uses their SAME future reward, their SAME
natural laws, literal product receiving fidelity, original birth
coordinate, and actual compact-path reachability.

It does not assign a sign to HBT21's immutable reset source, nor assume
that a folded/Pucci-selected row preserves an extra condition imposed
only on the original target kernel. The resulting target-shaped
proper-class regularity regime is also covered by earlier ASV work;
Section 7 records that provenance. The contribution here is the exact
actual decoder and native contradiction interface.

## 1. Actual rows, the fixed future buffer, and what is uniform

Use LOR26 v1 at the NLA smooth classical stages. Fix d>=1,
0<sigma<2, a0>0, and one 0<=vartheta<sigma. The ORIGINAL row of
each of the actual native continuations satisfies

    q_j(t,x,v,w)=a0+b_j(t,x,v,w),
    lambda<=q_j<=Lambda,             q_j(z,w)=q_j(z,-w),

    sup_j sup_(t,x,v) int_(0<|w|<=1)
              |w|^vartheta |b_j(t,x,v,w)|nu_sigma(dw)
                       <=K_vartheta<infinity,                (NSC1)

where nu_sigma(dw)=|w|^(-d-sigma)dw. Every physical large mark
is retained. Bounded ellipticity already bounds its total large
mark rate; no large-mark residual moment is needed.

Keep the native Student ground and actual receiver

    g(v)=c_g< v >^(-d-sigma),       Z=int g(v)^2dv,
    eta(v)=g(v)^2/Z,
    A_j^g F=g^(-1)A_(q_j)(gF)-V_(g,j)F,
    |V_(g,j)|<=C.                                      (NSC2)

The exact natural canonical drift is part of this identity.
The natural row itself is generally not increment-even.

Let U_j in [0,1] be NLA's common actual adjoint of its one fixed
later spatial reward Y_j. Before the reward begins at T1,

    (partial_t+A_j^g)U_j=0.

Fix a source strip whose times t satisfy t<=T1-Delta, Delta>0.
All constants below are uniform in j and in every source point
on that strip. The individual classical derivative norms are
used only to justify variation of constants, never in a bound.

Choose once and for all LOR's exponents

    max(vartheta,sigma/chi)<beta<sigma,
    chi=(d+2sigma)/(d+sigma),

and its short time ell0. Put

    ell=min(Delta/2,ell0,1).                              (NSC3)

The same ell works for all j and all source times. LOR17 implies
that F_j=g U_j obeys, throughout t<=T1-Delta/2,

    ||F_j||_infinity<=||g||_infinity,
    [F_j]_(beta,v,infinity)<=C ell^(-beta/sigma).          (NSC4)

Only the velocity Zygmund estimate in LOR17 is needed below.
Its later receiving-energy interpolation is not assumed as an
independent new premise.

## 2. Initial-position Gaussian scores include the full kinetic covariance

Let S_h be the constant kinetic a0-stable semigroup. For every
bounded measurable phase function F, every unit spatial direction
e, and 0<h<=1,

    ||partial_(x,e) S_h F||_infinity
                     <=C h^(-1-1/sigma)||F||_infinity.    (NSC5)

Here x is the INITIAL position. There is no spatial smoothness
assumption on F and no almost-everywhere-x exception.

To verify NSC5, use the exact Gaussian mixture already constructed
in FNT/LOR. With the raw native measure, kappa0=c_(d,sigma)a0.
The velocity is B_(S_t), with Brownian covariance 2t I and

    E exp(-u S_t)=exp(-kappa0 t u^(sigma/2)).

The phase noise is (J_h,L_h), J_h=int_0^h(h-r)dL_r. Its conditional
covariance C_h has, for D_h=diag(h I_d,I_d),

    D_h^(-1) C_h D_h^(-1)
      >=c min(S([h/8,h/4]),S([3h/4,7h/8])) I_(2d).

Translation of INITIAL x in direction e translates this Gaussian
in direction (e,0). Consequently its squared first Gaussian score
has expectation at most

    C h^(-2) E min(S(I1),S(I2))^(-1)
                                      <=C h^(-2-2/sigma).

The exact negative-moment identity is

    E S_t^(-p)=Gamma(2p/sigma)/
                      [(sigma/2)Gamma(p)] (kappa0 t)^(-2p/sigma).

Gaussian integration by parts and Cauchy--Schwarz therefore prove
NSC5. Bounded measurable F is covered by the Gaussian convolution
itself; derivatives are taken after integration. The full kinetic
covariance is essential: a terminal-velocity-only score would
give the wrong spatial time scale.

For any 0<gamma<1, first differences obey

    |S_hF(x+y,v)-S_hF(x,v)|
       <=min(2,C|y|h^(-1-1/sigma))||F||_infinity
       <=C_gamma |y|^gamma h^(-gamma(1+1/sigma))
                                                    ||F||_infinity.

Thus

    [S_hF]_(C_x^gamma)
        <=C_gamma h^(-gamma(1+1/sigma))||F||_infinity.    (NSC6)

This is a global supremum in x and v, uniformly over the initial
velocity and any spatial dependence of the terminal F.

## 3. Exact actual Duhamel gives the uniform spatial decoder

The common ACTUAL field F_j=gU_j satisfies

    (partial_t+A0)F_j=-(L_(b_j)-V_(g,j))F_j,
    A0=v dot grad_x+a0 L0.

Original increment evenness gives the precise residual estimate

    ||L_(b_j)F||_infinity
        <=(K_vartheta/2)[F]_(beta,v,infinity)
                                      +C||F||_infinity. (NSC7)

For small marks this follows from the paired second difference and
|w|^beta<=|w|^vartheta. For the complete large marks it follows
from their finite stable mass and the bounded row. The natural
row is not incorrectly paired; ground conjugation occurs first.

For 0<=h<=ell and a source time t<=T1-Delta, t+h still has gap
at least Delta/2. Hence NSC4--7 give

    ||(L_(b_j)-V_(g,j))F_j(t+h)||_infinity
                       <=C(1+K_vartheta)ell^(-beta/sigma). (NSC8)

Variation of constants for this existing actual classical function is

    F_j(t)=S_ell F_j(t+ell)
       +int_0^ell S_h[(L_(b_j)-V_(g,j))F_j(t+h)]dh.       (NSC9)

This identity estimates the actual field. It replaces neither its
law nor its future reward by a constant-coefficient one.

Fix any

    0<gamma<sigma/(1+sigma),    a_x=gamma(1+1/sigma)<1.  (NSC10)

NSC6, NSC8 and the time integral of h^(-a_x) yield

    [F_j(t)]_(C_x^gamma)
       <=C_gamma ell^(-a_x)
          + C_gamma(1+K_vartheta)ell^(-beta/sigma)
                                    ell^(1-a_x)/(1-a_x).

LOR's choice of ell0 ensures
(1+K_vartheta)ell^(1-beta/sigma)<=C. Therefore

    sup_(j,t<=T1-Delta) [gU_j(t)]_(C_x^gamma)
                                  <=C_gamma ell^(-a_x). (NSC11)

Define the spatial decoder from THIS same harmonic field:

    Theta_j(t,x)=int eta(v)U_j(t,x,v)dv
               =Z^(-1)int g(v)F_j(t,x,v)dv.             (NSC12)

It lies in [0,1]. Since g is integrable, NSC11 implies

    BOX:
    sup_(j,t<=T1-Delta) [Theta_j(t)]_(C_x^gamma)
       <=M_gamma
       :=C_gamma (||g||_1/Z)ell^(-gamma(1+1/sigma))
       <infinity.                                     (NSC13)

No division by g(v) at large velocities was used. The full receiver
eta and its complete tails remain in the decoder. This modulus is
independent of the native small error and of all individual smooth
norms. No temporal modulus is needed for the communication step.

## 4. Its fidelity is the literal existing native receiving fidelity

For each binary value i, affinity gives the EXACT equality

    |Theta_j(t,x)-i|
                  =int eta(v)|U_j(t,x,v)-i|dv.           (NSC14)

It would be false for a general nonbinary target without this
affinity. There is no posterior substitution in NSC14.

Let S be the original observed first birth time, with S<=T0<T1.
The genuine natural reset rate is the structural constant a_*.
NLA19, retaining all genuine receivers and future paths, gives

    E^g_j int_S^T1 a_* |Theta_j(t,X_t)-I|dt<=C d_j.      (NSC15)

Here d_j=C alpha+o_j(1)+C epsilon_j has its original nonnegative
error interpretation. The same normalization of the one positive
first-source cohort is retained. In particular for any fixed
0<a<b with

    T0+b<=T1-Delta,

    E^g_j int_a^b |Theta_j(S+c,X_(S+c))-I|dc<=C d_j.     (NSC16)

Thus the new decoder inherits native fidelity directly, without
transferring the old decoder's alpha-dependent Holder exponent.
All time and source integrations in NSC16 are over actual births.

## 5. Actual lower balls, with the original birth coordinate retained

State explicitly the native entrance data used here. Disintegrate
the finite normalized first-source family by its OBSERVED birth
record S with a common finite measure kappa(dS). Its color-i
initial phase law has the form

    m_i(S) pi_(i,S)(dx) eta(v)dv,

where m_i(S)>=0, pi_(i,S) is a probability when m_i(S)>0, and all
pi_(i,S) are supported in one fixed compact spatial set. Zero
fibers require no choice of pi. No positive lower bound on either
m_i(S) at individual S is assumed. The same argument applies with
the complete retained birth record in place of a scalar timestamp.

For a fixed radius Rv, eta(|v|<=Rv)>0 independently of S,i,j.
Condition on those actual initial velocities and positions.
Apply IFC1--2 to the ORIGINAL q_j continuation from each initial
point, at age c in [a,b], with target y=0 and any fixed sufficiently
small radius r. This supplies one event E with

    P^(q_j)(E | initial history)>=c_delta r^(d+sigma+delta),
    |X_(S+c)|<r,       sup_(S<=t<=S+c)|V_t|<=R_delta.    (NSC17)

The constants are uniform over the retained compact initial data,
j,S,c. The original law exists at every point at each NLA smooth
stage. Its full row is used globally; the event is not conditioned
to remain inside the original target unit cylinder.

Starting at an individual v0, the exact natural endpoint change
of law is

    dP^g_j/dP^(q_j)
       =g(V_(S+c))/g(v0)
                   exp[-int_S^(S+c) V_(g,j)(t,Z_t)dt].

On E, with |v0|<=Rv, this density is at least

    exp(-Cb) min_(|v|<=R_delta)g(v)/
                                    max_(|v|<=Rv)g(v)>0.

Thus the SAME actual natural spatial law, without conditioning on
success, obeys for each color fiber

    mu^g_(j,i,S,c)(B_r(0))>=c_r m_i(S),                 (NSC18)

where c_r>0 is independent of j,S,c. Integration over the true
initial eta compact costs only its fixed positive probability.
Every remaining initial receiver and every unsuccessful path is
retained in the full measure; a subevent is used only to lower-bound
its mass. Neither a phase density nor a spatial density is assumed.

Only positivity of c_r at one fixed r is needed below. IFC's
near-d+sigma exponent is not essential to this particular argument;
earlier compact steering support bounds would also suffice at
their justified same-law scope.

## 6. A fixed native error floor and the complete conditional contradiction

Choose ONE radius, before the native limit, satisfying

    0<r<=min(1,r_IFC),
    M_gamma r^gamma<=1/4.                               (NSC19)

It exists by NSC13, uniformly in j. At each fixed j,S,c, examine
the single number Theta_j(S+c,0).

If this number is at least 1/2, then Theta_j>=1/4 throughout
B_r(0), so the color-0 error on that ball is at least 1/4.
If it is less than 1/2, then Theta_j<=3/4 on the ball, so the
color-1 error there is at least 1/4. Together with NSC18,

    sum_(i=0,1) int |Theta_j(S+c,x)-i|
                                  mu^g_(j,i,S,c)(dx)
                    >=(c_r/4) min(m_0(S),m_1(S)).       (NSC20)

The chosen color can depend on j,S,c; both are included in the
sum, so no conditioning or measurable selection issue is created.
Integrating preserves the exact retained birth record:

    E^g_j int_a^b |Theta_j(S+c,X_(S+c))-I|dc
       >=(b-a)c_r/4 int min(m_0(S),m_1(S))kappa(dS).     (NSC21)

The last integral is controlled by the ORIGINAL positive coarse
Brier face. Indeed, for any observation that retains S, its
color-i output submeasure on fiber S has total mass m_i(S).
The homogeneous binary Brier risk at that fiber is at most both
constant-predictor risks m_0(S) and m_1(S). Hence for a family of
coarse horizons L and a finite measure rho(dL) of total mass M_L,

    int B_coarse(L)rho(dL)
       <=M_L int min(m_0(S),m_1(S))kappa(dS).            (NSC22)

This inequality holds without disclosing latent reset times and
without normalizing individual small fibers. If the established
native coarse face has left side at least b_*>0, then

    int min(m_0,m_1)dkappa>=b_*/M_L.

Combining NSC16, NSC21 and NSC22 gives the quantitative native floor

    BOX:
    C d_j >= (b-a)c_r b_*/(4 M_L)>0.                   (NSC23)

The right side depends on the fixed native entrance data, the
uniform lower-order moment and its exponents, and the fixed
reward buffer. It is independent of alpha and j.

Therefore no native sequence with these SAME-law inputs,
positive coarse face, fixed uniform NSC1 and d_j tending to zero
can exist. In the prescribed native order first let j tend to
infinity at fixed alpha, removing the explicit classical and
reward mollification errors. Then let alpha tend to zero.
The one fixed r and the fixed reward/source buffers do not change
during this passage. NSC23 is the contradiction.

This closes the entire communication contradiction in the declared
actual-row class. It does not merely pay the product cross term.
It bypasses the unresolved HVR source-minus-square sign; it neither
asserts nor needs that HBT21 has become a positive-error ledger.

## 7. Provenance and exact target-facing scope

### Earlier quadratic-action communication

QGS, research/2026-11-03-window/communication_quadratic_row_action_overlap.md,
ad1d802c1564d3093962dcb832ca5fdcb73622fd, already proves quantitative
same-physical-time full-phase overlap under a deterministic pathwise
quadratic row action relative to a constant stable row. It permits
history-dependent rows and different true entrance times. FNT's finite
absolute activity implies that premise, so finite-activity communication
is not a new conclusion of this note.

LOR's class includes uniform square-integrable residuals by
Cauchy--Schwarz, but is strictly larger as a row class. For example,
choose 0<gamma0<=sigma/2 and vartheta in (sigma-gamma0,sigma), and set

    b(z,w)=epsilon A(z)|w|^gamma0 1_(|w|<=1),     |A|<=1.

The constants can be chosen inside fixed ellipticity bounds. Its
NSC1 moment is finite because gamma0+vartheta>sigma. At every state
with A(z)!=0 its quadratic residual integral against nu_sigma is
infinite, since 2gamma0<=sigma. Thus QGS alone does not cover every
row admitted by NSC1. This is a comparison of hypotheses, not an
assertion that the example is an obstruction to any other method.

### Earlier ASV proper-class target theorem

ASV, research/2026-10-28-window/reset_trace_augmented_scalar_viscosity_holder.md,
cbef58ecc2b2f208b3ba33bf1322417d9d2b2a63, was read completely.
Its fixed augmented scalar-reference class has the GLOBAL logarithmic
square budget

    int |q(z,w)-A(z)|^2 |w|^(-d)dw<=B,

and it proves a target-shaped viscosity Holder estimate through the
inherited entropy-growth and residual-transfer chain. The scalar
reference may vary with the base point. Its scale-invariant control
class and the class-preservation argument are part of that earlier
theorem; they are not reconstructed here.

NSC1 implies the SMALL-mark version of that budget:

    int_(|w|<=1)|b(z,w)|^2 |w|^(-d)dw
       <=||b||_infinity int_(|w|<=1)|b(z,w)|
                                           |w|^sigma nu_sigma(dw)
       <=C K_vartheta.

Finiteness of NSC1 also forces a0 in [lambda,Lambda]; otherwise
|b| is bounded below on all small marks and the NSC1 integral
diverges. Replace q by a0 on |w|>1. The resulting row therefore
belongs to ASV's global class, while the difference in the equation
of a bounded solution is a bounded source, since the large stable
mark mass is finite. Accordingly this note makes NO claim of a
new target regularity regime beyond the inherited ASV theorem.

### What is still extra in this native closure

NSC1 is required for the ACTUAL smooth rows used to build U_j and
the native cohorts, uniformly through the native limit. The ordinary
target ellipticity bounds do not imply it. Imposing it only on an
original input row does not, by itself, prove that a later folded
or extremal coefficient selection preserves it. No such preservation
is assumed silently. A target-facing application must either verify
that interface or use the existing ASV proper-class route.

The new interface established here is specific: an actual fixed-gap
harmonic spatial decoder with a uniform positive Holder exponent,
its exact genuine-receiver fidelity, and its contradiction with
actual compact-path ball support while preserving all birth fibers.
The unrestricted principal-order rough row remains outside this
argument.

## Exact proof inputs and audit scope

- LOR26 v1, 4285c7695af42592a912deba344573690d0e7be7:
  velocity Zygmund absorption and same native classical fields.
  Independent root audit: 34e74dcccc3b2c405f407d03061ff64c2e6e7f98.
- FNT26 v3, 88af61c0382ad9242510aeb9abf12bf6705d40d1:
  exact Gaussian covariance and raw stable normalization; NSC5 is
  reconstructed above for the different initial-position direction.
- IFC v1, 5adba58800b2772c59c101b9b80e2585390e0561:
  actual conditional compact-path ball support, IFC1--2.
  Independent root audit: 16419b906d46597c472a4c94db5d26783bde9312.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  common actual reward, the global fixed-stage field, genuine constant
  reset receiver and NLA19's literal receiving fidelity.
- HBT26 v1, a5ea5d5688beadd69fbd916179c24752334d5463:
  the distinct immutable source retained when only current transfers
  are made. No estimate for that unsigned source is imported.
- QGS and ASV exact bindings and comparisons are given in Section 7.
  Their broader chains are credited at their recorded scopes; this
  is not a new independent audit of either entire inherited theorem.

Independent review should check the spatial covariance score, the
two-half-buffer Duhamel use, the ground-weighted decoder, the per-fiber
natural lower bound, the coarse-face inequality and the exact native
limit order before this note is marked checked.
