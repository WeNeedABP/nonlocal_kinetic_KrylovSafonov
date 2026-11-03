# Actual local superlinear velocity moments and the un-killed spatial balance

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary derivation; independent audit requested.
The result concerns the actual full original row. It does not assert a
joint phase density or a joint physical-spacetime occupation density.

Dependencies: the actual weak-sigma maximal velocity tail in EBR8 of
`trace_spatial_information_expanding_receiver_ball.md`; the additive-copy
moment profile in `trace_additive_copy_conditional_velocity_moments.md`
(CVM); and the information notation and directed balance of
`copy_stable_regression_combined_transport.md` (RFX).
The inherited `research/2026-11-01-window/direct_galilean_collapsed_occupation.md`
(GCO, blob `b692a41d14d5a87192345bbba0ab9a31dbc10e64`) already uses a
BOUNDED odd velocity test to obtain a time-collapsed spatial density with
a weight growing linearly at high velocity. The extension here uses a
substable unbounded test, giving a SUPERLINEAR weight, and applies it to
the RFX observation and spatial boundary. The upper row alone suffices
for the new weighted occupation estimate.

## LVM1. Hypotheses and a scalar weighted occupation estimate

Let the actual adapted kinetic law on [0,T] satisfy X'=V, with cadlag V,
no continuous velocity martingale, zero symmetric-truncation drift, and
an increment-even predictable row bounded above by Lambda |w|^(-d-sigma),
0<sigma<2. Assume bounded initial velocity, as in the sharp two-anchor
family. No initial-position moment is needed. Constants below may depend
on that initial velocity bound, T, Lambda, d, sigma, and displayed fixed
exponents. The full lower row remains present whenever it is part of the
original law; no jump channel is removed or replaced.

First take d=1. For any 0<beta<min(1,sigma), set

    psi_beta(v)=v(1+v^2)^((beta-1)/2),    q=1+beta.

Then psi_beta is smooth, odd and increasing. Its derivatives obey

    |psi_beta^(j)(v)|<=C_beta(1+|v|)^(beta-j), j=0,1,2,
    v psi_beta(v)>=c_beta |v|^q 1_(|v|>=1)>=0.

The even original generator satisfies, uniformly in the actual state
and predictable row,

    |L_t psi_beta(v)|<=C (1+|v|)^(beta-sigma)<=C.       (LVM1.1)

To see this, use its second-difference representation and split marks at
a=(1+|v|)/2. Below a, Taylor's formula gives
C (1+|v|)^(beta-2)|w|^2. Above a, the growth bound gives C |w|^beta.
Their stable integrals are both bounded by C(1+|v|)^(beta-sigma).
For |v| bounded the derivative estimate is uniform, so the same split
and bound apply. Integrability of the large-mark part uses beta<sigma.

EBR's actual weak-sigma maximal tail implies

    E sup_(0<=t<=T) |psi_beta(V_t)|<infinity,           (LVM1.2)

with a structural bound. The ordinary localized semimartingale formula
for this unbounded smooth test is legitimate: on compact v sets its
large-jump integrand is bounded by C(1+|w|^beta), integrable at infinity,
and its small-jump second difference is quadratic. One may equally
obtain it from compact smooth test cutoffs after localizing the state.

For nonnegative smooth compact phi, put
F(x)=integral_(-infinity)^x phi(y)dy, so 0<=F<=||phi||_1.
The localized product formula reads

    E integral_0^(T_n) V_t psi_beta(V_t) phi(X_t)dt
      =E[F(X_(T_n))psi_beta(V_(T_n))-F(X_0)psi_beta(V_0)]
          -E integral_0^(T_n) F(X_t)L_t psi_beta(V_t)dt. (LVM1.3)

Here T_n increases to T and also localizes the stochastic integral so
its expectation is zero. The right side is bounded uniformly in n by
C||phi||_1, using LVM1.1--2. The left integrand is nonnegative. Fatou
therefore proves the bound without first assuming a velocity occupation
moment. After this bound, dominated convergence also justifies the
unstopped product identity, if desired.

The positive measure

    eta(E)=E integral_0^T V_t psi_beta(V_t) 1_E(X_t)dt

thus has a density bounded by C with respect to spatial Lebesgue measure.
In particular,

    E integral_0^T |V_t|^q 1_(|V_t|>=1) 1_E(X_t)dt
                                  <=C |E|.           (LVM1.4)

This is explicitly a TIME-COLLAPSED estimate. For a moving test phi(t,x)
it does not license replacing the left side by C integral phi(t,x)dt dx.
No such stronger disintegration is used below.

## LVM2. Coordinate projections retain the complete row

For each coordinate j in dimension d, (X_j,V_j) has the same kinetic
relation and an even one-dimensional upper row. Indeed, integrating the
original row over transverse marks gives

    K_t^j(r)<=C_(d,sigma) Lambda |r|^(-1-sigma).

Evenness is preserved by transverse reflection. The possible change of
truncation between a full-vector ball and a coordinate interval has zero
drift because its integrand is odd. Thus LVM1 applies to every coordinate:

    E integral_0^T |V_t^j|^q 1_(|V_t^j|>=1) 1_E(X_t^j)dt
                                  <=C |E|.           (LVM2.1)

These d scalar bounds imply local integrability of the full actual
transport flux. For Q>=1,

    E integral_0^T |V_t|^q 1_(|X_t|<=Q)dt<=C(T+Q).    (LVM2.2)

Use |V|^q<=C_d sum_j |V_j|^q and the inclusion |X|<=Q => |X_j|<=Q.
The low-velocity portions cost at most C_d T. Thus, even for sigma<=1,
the original spatial flux E[V_t delta_(X_t)]dt is locally finite. This
does not assert a finite global first velocity moment.

## LVM3. Uniform observation-local copy moments down to h=0

Choose, from now on,

    max(1,sigma)<q<min(2,1+sigma),   beta=q-1.          (LVM3.1)

This interval is nonempty for every 0<sigma<2, and its beta is permitted
in LVM1. Let (G_h^x,G_h^v) be the independent reflected isotropic stable
copy of fixed amplitude A>0, with spatial and velocity scales

    a_h=(A h)^(1/sigma),   r_h=h a_h.

Write k_h for its joint density, kappa_h for its spatial marginal, and

    m_(q,h)(x)=integral |z|^q k_h(x,z)dz.

CVM's conditional moment profile and the stable spatial marginal bound
give

    m_(q,h)(x)<=C a_h^q r_h^(-d)
                      (1+|x|/r_h)^(-d-sigma+q).      (LVM3.2)

Here d+sigma-q>0 and 0<q-sigma<1. Integrating this decreasing radial
upper bound over any translated radius-Q ball yields

    sup_x integral_(|y|<=Q) m_(q,h)(y-x)dy
              <=C a_h^q (Q/r_h)^(q-sigma)
              =C A h^(1+sigma-q) Q^(q-sigma).         (LVM3.3)

For completeness, the dimensionless radial integral up to L is at most
C L^(q-sigma). For L>=1 split at one and integrate the tail power
r^(q-sigma-1); for L<1 use L^d<=L^(q-sigma). A translated ball cannot
increase the integral of a decreasing radial function. Notice that the
power of h in LVM3.3 is POSITIVE. No unconditional q-th copy velocity
moment exists here, since q>sigma; the spatial observation is essential.

Set O_x=X_t+G_h^x and O_v=V_t+G_h^v. The actual-velocity contribution to
its observation-local q moment is bounded independently of h. For each
coordinate j,

    P(|O_x|<=Q | X_t,V_t)
       <= integral_(-Q)^Q kappa_h^j(y-X_t^j)dy.

Integrate this against the time-collapsed high-|V_j|^q measure in LVM2.1.
Its bounded density and the mass-one kernel give at most 2 C Q. The
low-velocity part costs T. Summing coordinates proves

    integral_0^T E[|V_t|^q 1_(|O_x|<=Q)]dt<=C(T+Q).   (LVM3.4)

This convolution uses one FIXED h kernel and the already collapsed
coordinate measure. It does not introduce arbitrary current-time tests.
For the noise contribution, condition on X_t and use LVM3.3. Consequently
the full observed density p_Z satisfies

    integral_0^T integral_(|y|<=Q) integral |z|^q
                          p_Z(t,h,y,z)dz dy dt
      <=C[T+Q+A T h^(1+sigma-q) Q^(q-sigma)]
      <=C_H(1+Q),                 Q>=1, 0<h<=H.      (LVM3.5)

The last constant is UNIFORM down to zero copied horizon. The same bound
holds for every surviving subpopulation, with the same constant, by
positive domination. There is no dependence on an actual velocity-kill
radius R. The actual phase law may be singular throughout this argument.

## LVM4. Full un-killed spatial continuity and directed information balance

Let I in {0,1} be the original initial label. Denote the actual spatial
laws by rho_t=Law(X_t) and q_t=E[I delta_(X_t)]. LVM2.2 pays their local
fluxes, so the genuine distributional continuity equations are

    partial_t rho+div j=0,       j=E[V_t delta_(X_t)],
    partial_t q+div j^1=0,       j^1=E[I V_t delta_(X_t)]. (LVM4.1)

There is no actual velocity killing and therefore no artificial exit
source in these equations. The lack of a global first velocity moment
does not invalidate the displayed LOCALLY finite transport fluxes.

Let p_X=kappa_h*rho, q_X=kappa_h*q, b=q_X/p_X, and
E_X(t,h)=integral b^2 p_X dy. The convolved physical fluxes are locally
absolutely integrable in (t,y) by LVM3.4. The full observed first-moment
fluxes

    N(t,h,y)=integral z p_Z(t,h,y,z)dz,
    N^1(t,h,y)=integral z q_Z(t,h,y,z)dz

are locally absolutely integrable by LVM3.5, for almost every (t,y).
The copy equation and Fubini at precisely this justified localization
give, with D=partial_t-partial_h,

    D p_X=-div N,                D q_X=-div N^1.      (LVM4.2)

Equivalently N=kappa_h*j+n_h*rho, where
n_h(x)=integral z k_h(x,z)dz=-c_h x kappa_h(x),
c_h=(sigma+1)/(sigma h). This uses the conditional mean at each spatial
noise output; it does not assume an unconditional first copy moment.

Put Q=N^1-bN. Its posterior formula is legitimate locally:

    Q(t,h,y)=integral [b_Z(t,h,y,z)-b(t,h,y)]z
                                      p_Z(t,h,y,z)dz. (LVM4.3)

The centered z term can also be used. The perspective chain rule on
compact output sets yields

    D(b^2 p_X)+div(2bN^1-b^2N)=2 grad b dot Q.        (LVM4.4)

One justification of the time chain rule is to note that p_X and q_X
have locally integrable time derivatives: the bounded stable score
|grad kappa_h|<=C r_h^(-1) kappa_h and LVM3.4 pay them. They are positive
and continuous on compact positive-h spacetime sets, so p_X is locally
bounded below. Spatial and h derivatives are smooth. Thus the localized
perspective formula has its ordinary Sobolev meaning.

Take a smooth cutoff chi_Q equal to one on B_Q, zero outside B_(2Q),
with |grad chi_Q|<=C/Q. Since 0<=q_Z<=p_Z and 0<=b<=1, LVM3.5 and Holder
give the uniform physical-time boundary estimate

    integral_0^T integral |grad chi_Q| |2bN^1-b^2N|dy dt
      <=C Q^(-1) [C_H(1+2Q)]^(1/q) T^(1-1/q)
      <=C_H Q^(1/q-1),                    0<h<=H.    (LVM4.5)

It tends to zero, uniformly in copied horizon and without any velocity
cutoff, initial-position moment, or separate overshoot estimate.

For a positive-h rectangle R=[t0,t1]x[h0,h1], define its complete SIGNED
spatial current by the spatial-cutoff limit

    W(R)=lim_(Q->infinity) integral_R integral
                               2 chi_Q grad b dot Q dy dt dh.

The limit exists by LVM4.4--5 and equals the four actual faces

    W(R)=integral_(h0)^(h1)[E_X(t1,h)-E_X(t0,h)]dh
               -integral_(t0)^(t1)[E_X(t,h1)-E_X(t,h0)]dt. (LVM4.6)

No absolute global integrability of grad b dot Q is asserted at sigma<=1.
For any bounded smooth deterministic weight w(t,h), the same proof gives
the weighted four-face identity with the usual bulk term
-integral_R (D w) E_X. In particular w=w(t+h) has D w=0. The boundary
error in LVM4.5 integrated in h is uniform in the lower cutoff h0, but
the signed current is defined through the stated order of limits.

Since the full copied phase information is E_Z=E_X+J, RFX's actual full-row
current identity therefore has the exact un-killed version

    integral_R T_(k-A)^I=W(R)+B_R[J].                (LVM4.7)

Here B_R[J] means all FOUR true time/copy faces with RFX's signs, and the
integral is the same complete actual full-row current used there. The
weighted version is identical for D-invariant w. There is no delta_R
error and no choice of an R(h) diagonal. This does not permit dropping a
J face or imposing a sign on W.

## LVM5. Improved local J control and the exact remaining loss

For each fixed positive h, let

    J(t,h)=integral |b_Z-b_X|^2 p_Z dy dz.

Since q'=q/(q-1)>2 and |b_Z-b_X|<=1, Holder, LVM4.3, and LVM3.5 give

    integral_0^T |integral_(|y|<=Q) grad b_X dot Q dy|dt
      <=C r_h^(-1) [C_H(1+Q)]^(1/q)
                         [integral_0^T J(t,h)dt]^(1-1/q). (LVM5.1)

This bound has no velocity-kill radius and no additional negative power
of h from an observation-local velocity moment. The only displayed scale
loss is the spatial score r_h^(-1)=A^(-1/sigma)h^(-1-1/sigma).
The estimate is local in spatial output; it does not give a global
absolute-current bound by itself.

PST's uniform inverse-square-root logarithmic spatial trace does not
absorb this remaining score loss when integrated toward h=0. Nor do
LVM1--3 control arbitrary Borel tests depending on current physical time.
The next obligation is an interpolation or signed-current estimate using
the directed balance, with the true time/copy faces retained. The exact
Hölder target and its communication/oscillation conclusion remain open.

## LVM6. Full local moment range and the finite-variance endpoint above order one

The restriction beta<1 in LVM1 was unnecessary for its weighted occupation
argument. This improvement was noticed independently by `/root/entropy_gate`.
For EVERY 0<beta<sigma<2, the same smooth odd increasing function obeys
the same derivative and growth bounds; the split at (1+|v|)/2 still gives
LVM1.1, and the actual maximal beta moment still gives LVM1.2. In particular
the time-collapsed coordinate conclusion LVM2.1 holds for

                      1<q<1+sigma.                  (LVM6.1)

No concavity of psi_beta was used. When beta>1 its derivative grows, but
the large-mark estimate is still C|w|^beta on the chosen outer region,
and its second derivative decays because beta<2. Both facts are precisely
what LVM1.1 requires.

The observation-local calculation LVM3 is therefore valid in the larger
range max(1,sigma)<q<1+sigma. Its key exponent still satisfies
0<q-sigma<1, so the same uniform bound C_H(1+Q) and spatial entropy-flux
boundary Q^(1/q-1) follow. This includes q>2 when sigma>1, but never q=3
for the orders under consideration.

For q>2, the information exponent in LVM5 must NOT be increased to
1-1/q. Holder now has q'<2, so its binary factor is instead bounded by
J^(1/2) times the appropriate total-mass factor. The correct exponent for
the enlarged moment range is

                   gamma_q=min(1/2,1-1/q).           (LVM6.2)

The uniform local moment and high-velocity tail themselves keep the full
exponent q. In particular root's localized capped-source classifier may
use R^(-q) in its actual high-velocity error even when q>2.

If sigma>1, the especially simple choice beta=1 gives psi(v)=v.
Its even-row generator is EXACTLY zero; its large jumps have an integrable
first moment and E sup|V|<infinity. The product calculation therefore gives
the actual time-collapsed local second-moment density directly. In every
dimension, the full actual pressure tensor is locally finite:

    P(t,dx)=E[V_t tensor V_t delta_(X_t)(dx)]dt.

Together with the locally finite j, its original momentum equation is

    partial_t j+div P=0.                             (LVM6.3)

The colored equation with I multiplying every term is identical. To check
LVM6.3, apply the localized product formula to V_j phi(t,X_t). Its drift
is V_j partial_t phi+V_j V dot grad phi. LVM2.2 at q=2 makes these terms
integrable on the compact spatial support. The endpoints are dominated
by sup|V|, which is integrable. Passing the stopped formula to the limit
therefore pays the martingale term and gives LVM6.3, with no velocity exit
or residual collision source.

In dimension one, assume additionally E|X_0|<infinity, which holds for
the sharp anchors. The actual full hinge potential

                      F(t,x)=E[(x-X_t)_+]

is finite and jointly convex on the interior time-spatial strip, with
distributional Hessian

    D^2_(t,x) F = [[P,-j],[-j,rho]]
                =E[ [[V_t^2,-V_t],[-V_t,1]]
                                          delta_(X_t)(dx)]dt. (LVM6.4)

For a direct justification, convolve the hinge in x with a smooth positive
probability kernel. Its first derivative is bounded, so the martingale
V has no extra drift in the second time derivative. Its second spatial
derivative tests the already paid collapsed V^2 measure. This gives the
displayed positive semidefinite Hessian for every spatial smoothing.
The potentials converge locally uniformly, and their positive Hessian
measures converge distributionally. The same conclusion holds separately
for each initial color.

These potential and momentum identities are already present in EMD/OMG
under their bounded-jump, global-moment hypotheses. LVM6 pays them for the
actual un-killed full stable row when sigma>1. It does not supply EMD's
missing signed tag-difference lift, an inverse-velocity-gap bound, a whole
ordinary velocity graph, or a higher pressure-label moment automatically.

## Provenance correction after exact source recovery

`trace_pressure_scope_reconciliation.md` records the recovered MAP8 and
WCP1--8 full-tail H^p scope. The sigma>1 actual local-second-moment,
convex-potential and low pressure-label-moment consequences were already
paid there, without deleting large jumps. Any earlier wording suggesting
that those particular interfaces were newly extended from bounded jumps
is superseded by that reconciliation. The derivations here remain valid;
no new singular-carrier or whole-graph exclusion follows from them.
