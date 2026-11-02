# The absolutely continuous pressure has an actual graph endpoint

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate; independent reconstruction requested.
This is a one-endpoint trace, not a full collision-graph trace.

## PPA1. Scope and conclusion

Use the scalar bounded-jump actual law in PWM/WCP, with its even
predictable row, stable upper bound, globally retained small-mark lower
floor, continuous X with X'=V, and pure-jump martingale V. Assume

    E|X_s|<infinity,       E sup_[s,T]|V_t|^6<infinity,

and work on a buffered nonatomic spatial-law strip. The bounded upper
bracket density gives deterministic-time L2 continuity of V. All the
arguments below concern this explicit auxiliary moment scope.

Assume a WHOLE ordinary graph. In rank coordinates it says
V_t=u(t,R_t) for dt times probability almost every point. Let

    Lambda=(1/2) E sum_(actual transverse meetings tau)
                  |V_tau-V'_tau|
                  delta_(tau,R_tau,V_tau,V'_tau)

be the positive two-velocity crossing-pressure measure of WCP/PWM.
Its base projection is Pi=-H_tt. Write Pi=Pi_ac+Pi_s with respect to
ordinary time--rank Lebesgue measure ell=dt dm. Then

    Lambda restricted to the Pi_ac base
       is carried by {v=u(t,m)} union {v'=u(t,m)}.   (PPA1)

More formally choose a Borel null set N carrying Pi_s and containing
all ordinary exceptional sets used below; then

    1_(N^c) Lambda({(v-u)(v'-u)!=0})=0.

Changing N by an ell-null set does not affect the assertion. It does
not say both crossing velocities equal u, and it says nothing about
an ordinary u representative on Pi_s.

For every velocity power paid by PWM, a consequence is

    integral |u|^r dPi_ac
       <= integral (|v|^r+|v'|^r) dLambda.           (PPA2)

The proof also gives a new Sobolev lift of all smooth Lipschitz entropy
primitives through the physical-observation inverse chart. It uses
weak Jacobian continuity; it does NOT import MCC6's direct-mollifier
moving-center argument into nonlinear physical observation.

## PPA2. Physical observation and its inverse chart

Observe X^epsilon=X+epsilon N with one independent standard Gaussian
N fixed along the path, as in CPP. Let H_epsilon be the partial
Legendre potential of that actual observed law. At a time--mass point
write

    q_e=(H_e)_mm=1/rho_e(t,Q_e),
    a_e=(H_e)_tm=E[V | R_e=m],
    pi_e=-(H_e)_tt=rho_e Var(V | R_e=m).

The symbol a_e in this section is a conditional mean, not a chart
coordinate. Thus

    Var(V | R_e=m)=pi_e q_e.                         (PPA3)

CPP supplies local strong L2 convergence of grad H_e and a_e to grad H
and u, local uniform convergence H_e->H, and under the graph

    pi_e q_e ->0 in L1(dt dm).                       (PPA4)

Define

    S_e(t,m)=(t-(H_e)_t,m+(H_e)_m),
    D_e=(1+pi_e)(1+q_e)+a_e^2.

On a common inverse chart Y put z_e=S_e^(-1)=(t_e,m_e), so

    Dz_e=[[alpha_e,beta_e],[-beta_e,delta_e]]
       =(1/D_e)[[1+q_e,a_e],[-a_e,1+pi_e]],
    J_e=det Dz_e=1/D_e.

The symmetric part of DS_e is at least I. Hence z_e is 1-Lipschitz.
After a subsequence it converges locally uniformly to z on every
common chart with compact buffered base preimages.

The proof of MCC2--5 uses only the convergence inputs just listed,
strong monotonicity and smooth change of variables, so it applies to
this physical-observation sequence. In particular, if

    Dz=[[alpha,beta],[-beta,delta]],       J=det Dz,

then

    S_#ell=J dy,
    beta=u(z)J,
    0<=J<=alpha,delta<=1,
    (alpha-J)(delta-J)=0.                            (PPA5)

On {J=0}, Dz is diag(1,0) or diag(0,1). No strong convergence of
Dz_e is required here or asserted for this observation sequence.

## PPA3. Common charts cover the pressure being tested

The local chart condition does not discard a pressure carrier. Fix a
compact base rectangle K inside a larger convex buffered rectangle
Omega. The first-moment bounds uniformly bound S_e on K. Extract a
Hausdorff-convergent subsequence of the compact image sets S_e(K),
with compact limit L.

Choose r>0 much smaller than dist(K,boundary Omega). Strong monotonicity
and the local inverse theorem put B_r(S_e(x)) inside S_e(Omega) for
every x in K: the boundary image stays at least r away, so inverse
continuation cannot reach the boundary before that distance. Hausdorff
convergence now puts a fixed neighborhood Y of L inside S_e(Omega)
for all sufficiently small e. The inverse Lipschitz bound puts its
compact preimages in a fixed compact subrectangle of Omega.

Thus one can pass to a uniform inverse limit on Y while retaining all
the pressure with base in K. A compact rectangle exhaustion gives the
global local statement. This uses no unproved global maximal-monotone
extension and no continuity of the original row.

## PPA4. The observed pressure-pair measure has bounded base density

Let nu_e be the conditional velocity probability law given the observed
rank, and let s_e^2=Var_(nu_e)V. At y in the chart define

    sigma_e=pi_e/D_e=delta_e-J_e,

    dlambda_e(y,v,v')
       = sigma_e(y) (v-v')^2
                  /(2 s_e(y)^2) nu_e(dv)nu_e(dv')dy. (PPA6)

All base quantities on the right are evaluated at z_e(y). When the
variance is zero, pi_e=0 and the entire measure is set to zero. The
base density of lambda_e is sigma_e, which lies in [0,1].

Its velocity-label moments are paid uniformly by PWM. Indeed, before
the chart change the pressure-pair density in time--mass space is

    (rho_e/2)(v-v')^2 nu_e(dv)nu_e(dv')dt dm.

Since dm=rho_e dx, its full mass with weight
F_k=(1+v^2+v'^2)^k is exactly

    (1/2) E integral g_(sqrt(2)e)(X-X')
                       (V-V')^2 F_k(V,V')dt.        (PPA7)

The equality uses the overlap of the two centered Gaussian observation
kernels. Dropping a chart restriction only increases this positive
quantity. PWM with k=1 and p=2 is paid by the displayed H^6 hypothesis.
Its future-path velocity-tail estimate also makes the second label
moments uniformly integrable, not merely bounded.

After extraction,

    lambda_e ->lambda(dy,dv,dv')
               =lambda_y(dv,dv')dy,
    lambda_y(total)=sigma(y)=delta(y)-J(y),           (PPA8)

with locally integrable second label moments. The bound by Lebesgue
measure of the base marginal follows from sigma_e<=1. Thus tests with
bounded Borel base factors can be obtained by L1 approximation; label
tails are paid by PPA7 and PWM.

## PPA5. Secants and affine interpolants

For a smooth Lipschitz eta define the symmetric secant

    s_eta(v,v')=[eta(v)-eta(v')]/(v-v'),

using eta'(v) on the diagonal. Define the affine interpolant evaluated
at c by

    L_eta(v,v';c)=eta(v)+(c-v)s_eta(v,v').            (PPA9)

It is symmetric in v,v'. Its diagonal value is
eta(v)+(c-v)eta'(v). For eta with at most linear growth,

    |s_eta|<=Lip(eta),
    |L_eta(v,v';0)|<=C_eta(1+|v|+|v'|).             (PPA10)

Let b_eta,e=E_(nu_e)eta(V), and let
j_eta,e=rho_e Cov_(nu_e)(eta(V),V). The two-copy covariance expansion
gives the exact identities

    ell_eta,e=j_eta,e/D_e=integral s_eta dlambda_(e),y,

    integral L_eta(v,v';0) dlambda_(e),y
        =sigma_e b_eta,e-a_e ell_eta,e.              (PPA11)

These formulas retain both velocities. No ordinary graph value has
been substituted for either one.

## PPA6. Uniform convergence of cumulative entropy values

For the actual law define

    C_eta(t,m)=E[eta(V_t)1_(R_t<=m)],
    G_eta(t,m)=integral_0^m E[L eta(V_t)|t,R_t=r]dr.

For now take eta smooth and Lipschitz with bounded second derivative;
the bounded bracket density makes L eta bounded. Write C_eta,e and
G_eta,e for the corresponding physically observed cumulative functions.

The actual C_eta is jointly continuous on compact time--mass strips.
Its mass modulus is bounded by a constant times |m-n|^(1/2), using the
uniform second moment and the uniform rank law. At each fixed m,
deterministic-time L2 continuity of V and continuity of R give time
continuity of the expectation. This fixes the values even at isolated
deterministic times at which the graph might fail.

Moreover

    C_eta,e ->C_eta locally uniformly.              (PPA12)

To verify uniformity, the actual CDF is jointly uniformly continuous
on buffered compact physical rectangles. Uniform first position moments
and the independent Gaussian tail give
sup_t P(|R_e-R|>h)->0 for each fixed h>0. Split the two rank indicators
at distance h from m. Cauchy--Schwarz bounds the nearby part by C sqrt(h)
and the other part by C sqrt(P(|R_e-R|>h)), uniformly in t and m.
First let e decrease and then h decrease.

CPP's conditional-expectation operator also gives

    b_eta,e ->eta(u) strongly in L2(dt dm),
    G_eta,e ->G_eta in L1(time; C(mass)).             (PPA13)

The first statement uses the whole graph. The source statement follows
by applying the operator to the bounded conditional generator source
and then taking its cumulative mass integral. The source functions
are uniformly bounded.

## PPA7. A new W1,2 entropy lift with no pressure-times-u assumption

Let

    c_eta,e(y)=C_eta,e(z_e(y)).

The actual observed entropy balance is

    (C_eta,e)_t=G_eta,e-j_eta,e,
    (C_eta,e)_m=b_eta,e.

The exact inverse-chart derivatives are

    (c_eta,e)_a=G_eta,e alpha_e
                          -b_eta,e beta_e-j_eta,e alpha_e,

    (c_eta,e)_b=G_eta,e beta_e+b_eta,e J_e
                         +integral L_eta(v,v';0) dlambda_(e),y.
                                                            (PPA14)

The first derivative is bounded uniformly in e. Indeed
|j_eta,e|<=Lip(eta)pi_e and
pi_e(1+q_e)<=D_e. Also

    |b_eta,e|<=C_eta+Lip(eta)(|a_e|+s_e),
    s_e=sqrt(pi_e q_e),
    D_e>=1+a_e^2+s_e^2.

These inequalities bound |b_eta,e beta_e| and |b_eta,e J_e| by constants
depending only on eta. The source and inverse matrix entries are bounded.

For the final term in the b-derivative, Jensen, sigma_e<=1 and PPA10
give

    |integral L_eta(.;0) dlambda_(e),y|^2
       <=C_eta integral (1+v^2+v'^2) dlambda_(e),y.

PPA7 therefore proves a uniform local W1,2 bound for c_eta,e, with
the a-derivative uniformly bounded. The same proof yields W1,r
whenever the corresponding pressure-label r-moment is paid by PWM.

By PPA12 and uniform convergence of z_e,

    c_eta,e -> c_eta=C_eta circ z locally uniformly,
    c_eta belongs to W1,2_loc(Y).                   (PPA15)

This removes the possible singular b-variation left in HBC under the
additional PWM moment hypotheses. The estimate concerns physical
observation, where the conditional variance identity PPA3 is exact;
it is not an estimate of an arbitrary direct mollification product
pi_e u_e.

## PPA8. Three exact limiting identities

Use the convention Jac(f,g)=f_a g_b-f_b g_a. Smooth algebra gives

    Jac(t_e,c_eta,e)=b_eta,e J_e,
    Jac(m_e,c_eta,e)=ell_eta,e-G_eta,e J_e.           (PPA16)

Uniform convergence of the potentials, the inverse Lipschitz bound,
and the W1,2 estimate pass these Jacobians distributionally to their
ordinary Sobolev Jacobians. For example use
Jac(t,c)=partial_a[t partial_b c]-partial_b[t partial_a c]
or its equivalent formula with c times the derivatives of t. No a.e.
matrix value is multiplied into a singular BV derivative.

The ordinary-mass pushforward from PPA5 and strong convergence in
PPA13 identify the first right-hand side. The second uses PPA11 and
the bounded source. Consequently, almost everywhere on Y,

    alpha (c_eta)_b-beta (c_eta)_a=eta(u(z))J,

    -beta (c_eta)_b-delta (c_eta)_a
                         =ell_eta-G_eta(z)J,        (PPA17)

where ell_eta(y)=integral s_eta dlambda_y and eta(u(z))J is set to
zero where J=0.

The second formula of PPA14 also passes to the limit directly. Source
times beta is the pushforward of G_eta,e a_e dt dm, whose base product
converges strongly in L1. Likewise b_eta,e J_e is an ordinary-mass
pushforward. Moment tightness passes its affine-interpolant term.
Thus

    (c_eta)_b=G_eta(z)beta+eta(u(z))J
                         +integral L_eta(.;0) dlambda_y. (PPA18)

All three are identities of ordinary integrable densities. No strong
convergence of Dz_e was used.

## PPA9. The regression identity on the regular part of the chart

At a point with J>0 put c=u(z)=beta/J. Solve the two linear equations
in PPA17 for (c_eta)_b. Since alpha delta+beta^2=J, they give

    (c_eta)_b=delta eta(c)-c ell_eta+G_eta(z)beta.

Compare this with PPA18 and use sigma=delta-J:

    integral L_eta(v,v';c) dlambda_y
                         =sigma(y) eta(c).          (PPA19)

This is the precise commutation statement. It was not assumed as a
pointwise collision trace. First establish it for a countable dense
family of smooth linear-growth entropies; the uniform label moments
and secant bounds extend it to the special tests in PPA10.

## PPA10. Two interpolation tests force an endpoint at c

For eta(v)=|v-c| the affine interpolant at c is the continuous
nonnegative function

    K_c(v,v')=0                         if (v-c)(v'-c)>=0,

    K_c(v,v')=2|(v-c)(v'-c)|
                     /(|v-c|+|v'-c|)    otherwise.   (PPA20)

It is zero on the diagonal. Use smooth even convolutions of |v-c|
in PPA19. Their affine interpolants at c converge to K_c with a
uniform O(smoothing-width) error: outside the smoothing interval the
absolute value is unchanged; if an endpoint enters that interval,
the Lipschitz bound and the explicit secant formula give that error.
Their value at c tends to zero. Hence

    integral K_c dlambda_y=0.

Thus lambda_y gives no mass to pairs strictly straddling c.

Next use smooth convex linear-tail truncations of (v-c)^2. They can
be chosen equal to that quadratic on growing compact intervals, with
|eta'_R(v)|<=C|v-c| and
|L_(eta_R)(v,v';c)|<=C[(v-c)^2+(v'-c)^2].
The second label moment permits dominated passage in PPA19. For the
quadratic itself,

    L_(v-c)^2(v,v';c)=-(v-c)(v'-c).                 (PPA21)

On the remaining nonstraddling pairs this is nonpositive. Its integral
is zero by PPA19. Therefore

    lambda_y({(v-c)(v'-c)!=0})=0                    (PPA22)

for almost every y with J>0. The diagonal, if present in this chart
limit, can only occur at v=v'=c. This proves the endpoint conclusion
in inverse-chart coordinates.

## PPA11. Transfer back to the actual Pi_ac crossing trace

Before the inverse-chart change, the observed pressure-pair measures
converge to the actual Lambda. This is WCP/PWM's Gaussian two-copy
formula with both velocities retained. The bounded label tests pass
at transverse crossings by cadlag continuity and absence of meeting
jumps; BPT pays tangency; PWM pays label tails. The base rank in the
Gaussian overlap tends to F_t(X_t), by joint CDF continuity. Thus the
base limit is the actual rank of the same meeting.

The uniform inverse limit implies that pushing the chart limit back
by z gives this same actual crossing measure on each compact base
region retained by PPA3.

At almost every base point x, H is differentiable. Any bounded limit
of gradients of H_e at points x_e->x equals grad H(x): bound the two
partial derivatives between fixed coordinate difference quotients,
use uniform convergence of H_e and separate convexity/concavity, and
then let the coordinate increments decrease. Thus the completed
inverse fiber over such an x is the singleton y=S(x).

PPA5 also implies J(S(x))>0 for almost every ordinary base point:
the preimage of {J=0} under S has Lebesgue mass
integral_(J=0) J dy=0. The null exceptions can therefore be discarded
under Pi_ac. The actual crossing measure over this base component
lifts into the regular chart, where PPA22 applies with c=u(x).
This proves PPA1. The compact chart exhaustion in PPA3 handles all
interior time--mass points.

## PPA12. What is still unresolved

PPA1 allows an off-graph second crossing velocity. It is compatible
with the free smooth/Cantor calibration, whose ordinary graph velocity
is one of its two crossing labels. It is stronger than an arbitrary
base-pressure support statement but weaker than FGT's false full
collision-graph assertion.

The singular pressure Pi_s can lift onto {J=0}; there is no ordinary
u trace there in this theorem. Although ordinary jump sources lift
with density J and avoid that collapsed set, derivatives of singular
currents can still affect the ordinary source equations. No argument
here turns that separation into an entropy chain rule or rules out
the admissible stable source. The exact remaining question is how
the actual absolutely continuous source interacts with these fully
identified Sobolev entropy primitives and the still-unanchored singular
pressure component.

## PPA13. Quadratic entropy lift and its strictly positive source

For the quadratic entropy eta_2(v)=v^2/2, increase the displayed
moment assumption to E sup|V|^10<infinity. This pays PWM with k=2,p=2,
and hence fourth velocity-label moments of lambda_e. Then the actual
quadratic cumulative entropy

    C_2(t,m)=E[(V_t^2/2)1_(R_t<=m)]

also satisfies

    C_2 circ z in W1,2_loc(Y).                       (PPA23)

Here is the additional estimate; it does not use an ordinary u trace
on pressure. Let b_2,e=E_(nu_e)V^2/2. The same derivative formulas hold,
with

    ell_(2),e=integral (v+v')/2 dlambda_(e),y,
    integral L_(eta_2)(.;0) dlambda_(e),y
                         =-(1/2)integral vv' dlambda_(e),y.

The latter has an L2 chart bound by Jensen and the fourth label moment.
For the a-derivative split

    j_(2),e alpha_e=ell_(2),e+q_e ell_(2),e.

Introduce the additional positive pair measure q_e lambda_e. Its base
density is pi_e q_e/D_e<=1, and

    integral_Y integral F_k q_e dlambda_e
      <=(1/2) integral_(base)
          E_(nu_e tensor nu_e)[(v-v')^2 F_k(v,v')]dt dm
      <=C_k E integral (1+|V_t|^(2k+2))dt.           (PPA24)

In particular q_e ell_(2),e is uniformly L2 by k=1. Its L1 norm tends
to zero, since the total mass of q_e lambda_e is bounded by
integral pi_e q_e dt dm ->0 and its second label moment is bounded.
This is an ordinary moment payment for the extra q factor.

Also

    integral_Y |b_2,e a_e/D_e|^2dy
       <=integral_(base) b_2,e^2 dt dm
       <=(1/4)E integral V_t^4dt,

and the same bound, without the a_e factor, holds for b_2,e/D_e.
The source is bounded because

    L eta_2(V_t)=(1/2)integral w^2 k_t(w)dw.

These bounds prove the uniform W1,2 estimate. Uniform convergence of
the quadratic cumulative values follows by the proof of PPA6 using
the fourth velocity moment, and identifies the limit in PPA23.

Writing G_2 for the cumulative quadratic source, the limiting formulas
are

    (C_2 circ z)_a
       =G_2(z)alpha-(1/2)u(z)^3 J
                         -(1/2)integral(v+v')dlambda_y,

    (C_2 circ z)_b
       =G_2(z)beta+(1/2)u(z)^2 J
                         -(1/2)integral vv' dlambda_y. (PPA25)

Terms multiplied by J are set to zero on {J=0}. Their passage uses
strong conditional-moment convergence in the ordinary rank measure;
the q_e ell term vanishes by PPA24. All terms in PPA25 are integrable
in the stated moment scope.

The source term G_2,e alpha_e requires a separate passage; an
arbitrary measurable-time representative cannot simply be composed
with a collapsed chart. On every compact chart with buffered mass
preimages [a,b], change of variables gives

    integral_Y f(t_e) alpha_e dy
       <=integral f(t) [b-a+Q_e(t,b)-Q_e(t,a)]dt
       <=C integral f(t)dt                         (PPA26)

for nonnegative f. The compact-quantile bound follows from the uniform
first position moment. Thus the time marginal of alpha_e dy, and
in the limit alpha dy under t, is uniformly bounded by C dt.
The sources G_2,e are uniformly Lipschitz in m, and PPA13 gives
G_2,e->G_2 in L1(time; C(mass)). Hence PPA26 pays the difference
G_2,e-G_2 even after multiplication by alpha_e and composition with
z_e. Approximate G_2 by continuous time--mass functions in that same
L1(time; C(mass)) norm (finite mass grids followed by time
approximation suffice). For each continuous approximation, uniform
z_e convergence and weak convergence of alpha_e pass the product;
PPA26 removes the approximation in both the sequence and the limit.
This proves G_2,e(z_e)alpha_e ->G_2(z)alpha distributionally and
defines the latter independently of changes on time-null sets.
It is the same source payment used in HBC. The beta-weighted term
was already paid by ordinary mass and strong conditional moments.

The lower small-mark floor and upper bounded-jump row give constants
0<c_0<=C_0<infinity such that

    c_0<=partial_m G_2(t,m)<=C_0

at ordinary time--mass points. Thus G_2 is uniformly strictly increasing
and Lipschitz in m, with a genuine absolutely continuous source. This
extra source fact has NOT been converted into a contradiction with
the collapsed pressure state.

More generally the same calculation works for smooth polynomial-growth
entropies whenever PWM pays the required pressure-label moments and
the ordinary moments in PPA24 are finite. The moment order must be
retained: the H^6 assumption in PPA1 alone pays the quadratic
interpolant in L1, whereas the W1,2 quadratic assertion here explicitly
uses H^10.

## PPA14. Compact velocity entropies have a Lipschitz lift

For eta in C_c^2(R), with support in [-B,B], there is a stronger
estimate than PPA7:

    |L_eta(v,v';0)|<=||eta||_infinity+B Lip(eta).     (PPA27)

If both endpoint values vanish, the interpolant is zero. Otherwise
choose an endpoint at which eta is nonzero, necessarily inside
[-B,B], and use L_eta=eta(v)-v s_eta. The diagonal formula has the
same bound. Thus the estimate is global, including arbitrarily
large velocities and arbitrarily small gaps.

Since lambda_e has base density at most one, PPA14 now bounds BOTH
inverse-chart derivatives uniformly: b_eta,e is bounded, the source
is bounded, |j_eta,e alpha_e|<=Lip(eta), and the affine-interpolant
term is bounded by PPA27. Consequently

    C_eta circ z belongs to W1,infinity_loc(Y)      (PPA28)

for every compact smooth velocity entropy. No pressure-label moment
above the finite CPP/WCP scope is needed for this estimate itself.
In particular the continuous representative is Frechet differentiable
at almost every chart point. Ordinary sources have chart density J,
so they hit those good points after predictable compensation.

This bound does not apply to an unbounded hinge or quadratic entropy;
their separate moment payments remain necessary. Nor does it make
an arbitrary bounded past tag Lipschitz in the chart: its two-copy
secant need not cancel at a small velocity gap, which is why TSL
uses the additional CIE inverse-speed estimate.
