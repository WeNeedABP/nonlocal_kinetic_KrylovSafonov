# Log conditional variance: exact production and a matching singular cubic flux

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: exact moment identity and actual finite-activity diagnostic; independent
audit requested. The example has NO stable lower bound. It tests an attempted
localization using only zero row divergence and a uniformly positive quadratic
source; it does not refute the original stable-law objective.

Inputs inspected: TBR1--4 in `temporal_binary_regression_system.md`, and the
complete `weighted_variance_singular_flux_probe.md` (VSF), including its
one-reset normal-trace mechanism. The additive martingale model below differs
from VSF's receiving resets: its first velocity moment has exactly zero source,
and its quadratic source is a positive constant at EVERY state.

## LVE1. A scalar with exact positive inverse-variance production

Use any one-dimensional bounded-jump actual law with compact initial phase,
zero symmetric velocity drift and even jumps. For a positive smooth spatial
observation define the unweighted moments p,j,P,Q and actual quadratic source
a exactly as in TBR. Set

    u=j/p,  q=P-j^2/p,  theta=q/p,
    J_3=< (V-u)^3 >.

On the region where theta>0 (everywhere at positive times for the retained
stable law and for the compound-Poisson example below), the exact equations give

    D_t theta=a/p-2u_x theta-(J_3)_x/p,
    D_t p=-p u_x.

Consequently the LOCAL logarithmic identity is

    partial_t[p log(theta/p^2)]
      +partial_x[p u log(theta/p^2)+J_3/theta]
       =a/theta-J_3 theta_x/theta^2.                     (LVE1.1)

The factor p^(-2) cancels the otherwise remaining -2p u_x term. This is an
algebraic consequence of the actual moment equations, not a closure relation.
It is valid first with compact spacetime tests and their explicit flux terms.
Whenever those fluxes permit global integration, writing
S_r=int p log(theta/p^2) gives

    S_r'=int a/theta-int J_3 theta_x/theta^2.              (LVE1.2)

Under the retained stable lower bound, a>=a_*p, so its positive term is at least
a_* int p/theta. The cubic term has no sign.

The bounded observation score gives |theta_x|<=C theta/r. TBR's posterior
fourth/second bound gives |J_3|/theta<=C p[1+log(1/r)] in its quantitative
regime. Their direct use therefore pays the cubic term only by
C[1+log(1/r)]/r. Zero row divergence of [[p,j],[j,P]] does not make that term
vanish. The following exact actual-law calculation shows why a bound uniform
in r cannot be inferred from those moment facts alone.

## LVE2. An additive bounded-jump martingale with uniform quadratic source

Choose a smooth even probability density gamma supported in [-R,R], positive
near zero, with m_2=int w^2 gamma(w)dw>0. Let N be Poisson of rate lambda_0>0,
let its independent marks W_k have law gamma, and start X_0=V_0=0. Define

    V_t=sum_(S_k<=t) W_k,
    X_t=sum_(S_k<=t)(t-S_k)W_k.

This is a conservative literal kinetic law with bounded velocity jumps,
a square-integrable martingale V, and every exponential moment on finite
horizons. Its generator is translation invariant with finite density
lambda_0 gamma(w). Exactly,

    L1=LV=0,        L(V^2)=a_0:=lambda_0 m_2>0.

Thus the two current rows have zero divergence and a(t,x)=a_0 p(t,x), with a
uniform strictly positive quadratic source on the ENTIRE actual occupation.
Nevertheless the no-jump subpopulation is

    p_0(t) delta_(x=0,v=0),       p_0(t)=exp(-lambda_0 t),

and is a positive monokinetic singular projected component at every t>0.
It is not an invariant path class: subsequent jumps leave it. The same
bounded-mark positive-weight argument as BQP2--4 gives short-window
(delta<=r) matrix retention with a positive cdelta source here: bounded
relative weight ratios and the covariance a_0 suffice in that regime.

The law fails the stable lower bound at small marks. Its quadratic source
and bounded-current equations therefore test only that proposed weaker
mechanism, not the full hypotheses of the research target.

## LVE3. Actual absolutely continuous moments next to the atom

Write m_j(t,x), j=0,1,2,3, for the spatial densities of the populations with
at least one jump, weighted by the actual V_t^j. The exactly-one-jump term is

    m_j^(1)(t,x)=lambda_0 p_0(t)
       int_(sign(w)=sign(x), |w|>|x|/t) w^j gamma(w)/|w| dw.
                                                               (LVE3.1)

For two or more jumps these moment densities are bounded and continuous near
x=0, uniformly on compact positive-time intervals. Indeed, conditional on n
ordered jump times, put h=t-S_1. The coefficient of W_1 in X_t is h, so its
spatial density is bounded by ||gamma||_infinity/h. Since |V_t|<=nR, the
absolute j-th weighted density is at most (nR)^j||gamma||_infinity/h. The
remaining ordered clock simplex has volume h^(n-1)/(n-1)!, making this bound
integrable in h for n>=2 and summable in n after the Poisson weights. For each
fixed clock the density is continuous, by smoothness of gamma; dominated
convergence then applies. Simultaneous sign symmetry makes the higher-jump
odd moments zero at x=0.

It follows, with M_2(t)>0, that

    m_0(t,x)=lambda_0 p_0(t)gamma(0) log(1/|x|)+O_t(1),
    m_1(t,0+)=lambda_0 p_0(t)/2,
    m_1(t,0-)=-lambda_0 p_0(t)/2,
    m_2(t,x)->M_2(t)>0,
    m_3(t,0+)=a_0 p_0(t)/2,
    m_3(t,0-)=-a_0 p_0(t)/2.                              (LVE3.2)

In particular the quadratic flux has jump a_0p_0(t), exactly matching the
singular source a_0p_0(t)delta_0. The first-moment current still has zero row
divergence: its ordinary momentum flux m_2 is continuous there.

## LVE4. Mollification displays a genuine inverse-variance divergence

Take phi(z)=c_(p_tail)(1+z^2)^(-p_tail/2), p_tail>1, normalized on R,
and phi_r(x)=r^(-1)phi(x/r). All moments in this paragraph are
convolved with phi_r in x. Let

    H(z)=int sign(z-y)phi(y)dy=2 int_(-infinity)^z phi(y)dy-1.

Fix t>0. Uniformly for z in each compact interval, LVE3 and the actual atom give

    r p_r(t,rz)->p_0(t)phi(z),
    j_r(t,rz)->[lambda_0 p_0(t)/2]H(z),
    P_r(t,rz)->M_2(t),
    Q_r(t,rz)->[a_0p_0(t)/2]H(z).

Since j_r^2/p_r=O(r), these imply

    q_r(t,rz)->M_2(t),
    theta_r(t,rz)/r -> A(z):=M_2(t)/[p_0(t)phi(z)],
    J_(3,r)(t,rz)->[a_0p_0(t)/2]H(z).                     (LVE4.1)

The same convolution argument gives theta_(r,x)(t,rz)->A'(z):
r q_(r,x)->0 and r^2 p_(r,x)->p_0phi'. For the logarithmic m_0 density this
also follows directly by convolution; more generally its absence of an atom
makes the rescaled derivative contribution vanish. Polynomial phi and phi'
provide the required integrable domination, with the local logarithm handled
by its displayed asymptotic.

Therefore for every fixed M>0,

    lim_(r->0) r int_(|x|<=Mr) p_r/theta_r dx
       =[p_0(t)^2/M_2(t)] int_(-M)^M phi(z)^2 dz >0.       (LVE4.2)

In particular the inverse-variance occupation has an actual order 1/r lower
divergence on each positive-time strip. This is not merely a failure of an
estimate. The determinant current is consistent with it: on this same core,
 det[[p_r,j_r],[j_r,P_r]]=p_r q_r is only of order 1/r and its spatial integral
is bounded. A determinant/row-divergence bound does not control (LVE4.2).

## LVE5. The cubic entropy flux pays the same leading singular source

The scaled core limit of the cubic term in LVE1 is

    lim_(r->0) r int_(|x|<=Mr) J_(3,r) theta_(r,x)/theta_r^2 dx
       =-[a_0p_0(t)^2/(2M_2(t))] int_(-M)^M H(z)phi'(z)dz.
                                                               (LVE5.1)

By H'=2phi and evenness, this equals

    [a_0p_0(t)^2/M_2(t)]
       [int_(-M)^M phi^2-H(M)phi(M)].                      (LVE5.2)

On the other hand the corresponding positive production satisfies

    lim_(r->0) r int_(|x|<=Mr) a_r/theta_r dx
       =[a_0p_0(t)^2/M_2(t)] int_(-M)^M phi^2.

Letting M increase to infinity makes H(M)phi(M) tend to zero. Thus the
ITERATED scaled-core limits of the cubic flux and the positive inverse-variance
source coincide exactly. No assertion about interchanging that iterated limit
with an uncontrolled global entropy limit is needed.

This supplies the exact nonlinear normal-flux payment in the same zero-row-
divergence, uniform-positive-quadratic-source system used by TBR. It strengthens
the warning that a singular component cannot be isolated before differentiating
the variance entropy. The actual stable lower bound may still exclude such a
carrier, but that step must use its infinite-activity information beyond the
moment equations and short-window quadratic source retained here.
