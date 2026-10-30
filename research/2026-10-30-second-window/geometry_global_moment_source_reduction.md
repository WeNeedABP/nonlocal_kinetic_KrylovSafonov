# An all-order source-trace reduction with global second moments

Date: 2026-10-30. Author: /root/label_geometry.
Status: complete auxiliary reduction; independent reconstruction requested.
The exact unrestricted Holder problem remains unresolved.

Finite suppression of large jumps is inherited and is not claimed as a
new method. The new interface combines that reduction with USP's 2-W
population and a compact INCREMENT receiver. It gives a bounded positive
self-source, qualitative old-birth coverage, global second moments and a
strictly positive receiving moment matrix at every stable order. Thus the
RSE/EPD singular-source gate can be studied without an unpaid spatial
boundary or an extra large-velocity moment premise. The receiver is not
an absolute Gaussian velocity reset.

## GMS1. A fixed-horizon bounded-jump law retaining the exact bit

Start with the actual limiting law carrying the immutable physical-time
spatial bit I=chi(t,X_t), with both bit probabilities positive. Its full
increment-even multiplier satisfies lambda<=k_t(w)<=Lambda, 0<sigma<2.
Fix a finite horizon T and a finite cutoff R>0 once and for all.

If necessary condition first on the initial event |X0|+|V0|<=M. For some
finite M this event has positive probability in both colors. It is
initially measurable, so the predictable stable characteristics remain
unchanged. The exact bit survives, and both conditional initial color
masses remain positive. This is a fixed restriction of the limiting law,
not a parameter-dependent loss of an initial anchor.

Let N^big count jumps |w|>R and let

    l_t=integral_(|w|>R) k_t(w)nu_sigma(dw)<=C_R.

The inherited no-large-jump likelihood is

    Z_T=exp(integral_0^T l_t dt)1_(N^big_T=0).         (GMS1.1)

Its nonnegative counting-process stochastic exponential is bounded by
exp(C_R T), hence is a true martingale of mean one, also conditionally
on the initial sigma field. Under dQ=Z_T dP, large jumps are absent and
the small-mark compensator is unchanged. Evenness makes the compensation
over any removed annulus inside the unit truncation zero. Thus Q has

    lambda 1_(|w|<=R)nu_sigma(dw)
       <=K^Q_t(dw)<=Lambda 1_(|w|<=R)nu_sigma(dw),

zero symmetric drift and no continuous velocity martingale. Its initial
joint tagged law is unchanged. Since Q is absolutely continuous with
respect to P with a fixed bounded density, the exact readable bit and
every finite nonnegative information/curvature budget survive with that
fixed multiplicative factor. No converse absolute continuity is claimed.

The auxiliary law no longer has a stable lower bound at |w|>R. It is used
only as a necessary consequence of target failure; proving the desired
rigidity for this reduced law would suffice for that contradiction route.

## GMS2. Global moments are now paid at every order

Under Q, V-V0 is a square-integrable martingale and

    E|V_t|^2<=E|V0|^2+C_(d,sigma,Lambda)R^(2-sigma)t,
    E sup_(t<=T)|V_t|^2<=C[M^2+R^(2-sigma)T].          (GMS2.1)

These follow directly from the compensated-jump isometry and Doob's
inequality. The retained lower bound also gives a strictly positive
quadratic-variation rate in every fixed direction. Integrating X'=V
gives a finite second moment for sup_(t<=T)|X_t| as well.

The moment constants depend on the FIXED M,R,T and structural constants;
they do not claim original full-tail second moments. At this stage the
exact spatial bit, not a hypothetical phase-density premise, has been
transported to a genuine bounded-jump actual law.

## GMS3. Compact increment births and the uniformly equivalent population

Choose an even smooth probability density Gamma supported in |w|<R and
strictly positive at every |w|<R. Choose q>0 sufficiently small that

    q Gamma(w)dw <=lambda 1_(|w|<=R)nu_sigma(dw).

Mark actual jumps with fresh independent seeds to select the increment
channel J(dw)=q Gamma(w)dw. Its total compensator is exactly q dt.
Let N count these marked jumps and W=2^(-N). Define on the UNCHANGED Q
paths

    rho_t=E_Q delta_(Z_t),
    beta_t=E_Q[(1-W_t)delta_(Z_t)],
    mu_t=E_Q[(2-W_t)delta_(Z_t)]=rho_t+beta_t.          (GMS3.1)

As in USP, rho<=mu<=2rho, the initial population is mu_0=rho_0, and
all global moment bounds in GMS2 transfer to mu with a factor two.

Write nu^W(dt,dx,dv)=E_Q[W_t delta_(Z_t)]dt and disintegrate

    nu^W(dt,dx,dv)=nu^W_x(dt,dx)pi^W_(t,x)(dv).

The source is now

    lambda(dt,dx)=(q/2)nu^W_x(dt,dx),
    B_(t,x)(dv')=integral Gamma(v'-v)dv' pi^W_(t,x)(dv).

The exact product formula gives

    (partial_t+v.grad_x-L_(k_mu)^*)mu=lambda B,
    lambda=a m,       0<a<=q/2,       m=pi_(t,x)mu.    (GMS3.2)

The receiving velocity is the ORIGINAL prevelocity plus an independent
compact increment. Consequently B depends on the conditional incoming
velocity law. It is not an independent absolute Gaussian velocity and
must not be substituted for one without this explicit formula.

The multiplier k_mu is the actual 2-W weighted conditional row and
retains exactly the truncated bounds in GMS1. Both colors share k_mu,
a and B because I is a function of (t,x). Recent-age cohorts can still
have different conditional history distributions and rows.

The source is equivalent to m on every finite time strip because W>0
almost surely, and nu^W_x is equivalent to the original spatial
occupation. It has total mass E_Q(1-W_T)<=1.

## GMS4. Qualitative postbirth coverage is also retained

Every nonzero actual jump in the retained ball has positive marking
probability, and the lower small-mark stable activity gives actual jumps
before every deterministic t>0 almost surely. The mark probabilities
have summable total on finite horizons because their expected sum is qt.
Conditional on the complete original path/control, the fresh seed formula

    E[1-W_t|original path/control]
                  =1-product_(u<=t)(1-p_u/2)>0

therefore proves beta_t equivalent to rho_t for every t>0. This holds
for future occupation and separately in each nonzero color. The same
argument with 1-W_s gives equivalence of every fixed old-birth cohort
after s>0. No deterministic lower density ratio is asserted.

Thus this source system has BOTH uniform original-prior equivalence
rho<=mu<=2rho and the inherited qualitative postbirth coverage beta~rho.
It is not an arbitrary static old population with unsupported outgoing
fans. All births and their future controls are actual selected jumps of
one stable-small-mark law.

## GMS5. The variable receiving moment matrix has full rank

Let Xi(v)=exp(-|v|^2)(1,v) tensor (1,v), and define the Borel matrix

    A(t,x)=integral Xi(v')B_(t,x)(dv').                (GMS5.1)

Its norm is bounded by one. For every nonzero vector z=(z0,zv),

    z^T A(t,x)z
      =integral pi^W_(t,x)(dv)
         integral Gamma(w)exp(-|v+w|^2)
                         |z0+zv.(v+w)|^2 dw >0.      (GMS5.2)

Indeed a nonzero affine function cannot vanish throughout the open ball
on which Gamma is positive, for any fixed incoming v. The integral is
therefore positive for every incoming v and hence for its probability
mixture. Thus A(t,x) is positive definite at every admitted source fiber.

No uniform global eigenvalue lower bound is claimed; large incoming
velocities can make the Gaussian weight small. Since lambda is finite,
any positive-lambda set contains a positive-lambda restriction where
lambda_min A>=c for some c>0. Such a restriction is sufficient for the
RSE moment argument.

## GMS6. RSE, RAD and EPD apply without a fixed Gaussian matrix

Retain a finite source restriction lambda0 B with positive remaining
horizon. For its actual normalized recent-age cohorts C_h,

    C_h(all)=lambda0(all),        h C_h<=beta<=mu.

Right continuity at each original selected birth and boundedness of Xi
give, against continuous compact base tests,

    M_(C_h) -> A(t,x)lambda0(dt,dx).                 (GMS6.1)

This is the only place where the fixed matrix A_gamma entered the RSE
proof. If a PSH affine-hyperplane component S has positive source mass,
choose its measurable unit null normal u and a restriction lambda0 in
S on which lambda_min A>=c>0. Then

    integral u^T A u d lambda0 >=c lambda0(S)>0.

Every C_h is phase-dominated by mu/h, so the same null normal annihilates
its moment matrix on S. The continuous-test comparison in RSE3 now works
with the VARIABLE bounded positive matrix A: no derivative or continuity
of A is used. It again forces fixed positive recent mass into arbitrarily
m-small fixed sets, and hence divergent truncated recent-base entropy.

The base continuity and age equations in RTE/RAD do not depend on the
shape of B. Their bounded source condition follows from lambda0<=q m/2.
Thus the exact age damping and the EPD production lower bound apply.
The matrix normal is still used only on the singular component; no
continuity equation is manufactured by restricting to that component.

## GMS7. Spatial infinity and cohort moments introduce no remaining debit

The source has finite integrated second velocity moment:

    integral lambda(dt,dx) integral |v'|^2 B_(t,x)(dv')
      =(q/2)E_Q integral_0^T W_t
                          [|V_t|^2+integral |w|^2Gamma(w)dw]dt
      <infinity.                                    (GMS7.1)

The cross term vanishes because Gamma is centered. Conditional on each
actual birth, the future bounded-jump velocity is a square-integrable
martingale. The isometry therefore gives a second-moment bound for C_h
UNIFORM over admitted h, in terms of (GMS7.1), its finite source mass and
the fixed remaining horizon. In particular the global absolute flux of
K_h is uniformly finite, while the global flux of J is finite by GMS2.

Consequently the EPD balance may use a cutoff only in physical time and
exhaust the entire spatial domain at each fixed positive pair of age
cutoffs. The spatial boundary term tends to zero. For the weighted age
identity, use r<=1/h and

    |F_h|<=log_+(1/(Ah))|K_h|+(A+1/h)|J|.

A spatial cutoff with gradient at most C/R_space makes the weighted
boundary integral, divided by its upper age delta, at most C/R_space,
uniformly for small delta, up to a harmless delta log(1/delta) term.
Thus spatial exhaustion is paid also in that weighted formulation.
For the unweighted age formula, its boundary is O(log(b/a)/R_space),
which likewise vanishes after the stated fixed-age exhaustion.

If the singular-source premise holds, EPD therefore yields the PURE
signed-commutator condition at every stable order:

    lim_(a->0) {1/log(b/a)}
       liminf_(e->0) integral_a^b P_e(h)dh=+infinity,  (GMS7.2)

with physical-time traces still retained exactly as in EPD. No source
or spatial boundary term has been silently canceled to reach (GMS7.2).

## GMS8. What this reduction leaves open

The missing step is an actual upper bound for (GMS7.2), using the
full sharp ancient family or another valid kinetic mechanism. The new
reduction pays the moment and spatial-exhaustion interfaces; it does
not supply that upper bound. It also does not turn PSH's singular-part
normal into a globally monokinetic subsystem, or show that absence of
singular projected mass alone excludes two disjoint readable colors.

The earlier large-jump suppression and bounded-jump martingale framework
are credited to the inherited LSP/label-rigidity work, including
research/2026-10-28-window/label_rigidity_bounded_jump_replacement_corollary.md.
USP supplies the 2-W weighting; EBS/OBS/CVR supply actual marking and
postbirth coverage; RSE/RAD/EPD supply the entropy gate. The new combined
interface is the compact increment receiver, its variable full-rank
matrix, and the all-order global-moment/exhaustion consequence.
