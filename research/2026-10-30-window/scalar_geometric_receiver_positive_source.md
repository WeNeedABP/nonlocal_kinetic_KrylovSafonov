# Geometric receiver weights give a bounded positive source and a sharp spatial prior

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: complete same-law auxiliary construction; author reconstructed,
independent audit requested. The geometric-count proposal is due to `/root`.
No coefficient-current closure or scalar forward identification is claimed.

The key identity is pathwise: the birth weights
`(1/2)2^(-N_(tau-))` sum to `1-2^(-N_t)<=1`. Thus the resulting
positive-source population is dominated by the original population, with
no growing count cap. On the exact common SSN state row, its weak forward
equation uses the SAME operator before taking the outer alpha limit.

## GRS1. Exact inputs and a global literal receiver

Use the full ancient NCF/SSN family on a fixed finite horizon [0,T].
Write Z=(X,V), retain the initial bit I, and let G_alpha be the repaired
field and B_alpha=clip_[0,1] G_alpha. The actual common deterministic
state row q_alpha is increment-even and lies in a fixed interval
[b,B], with b>0. The following already proved inputs are used:

    E|B_alpha(theta,Z_theta)-I|<=C_T alpha
                      for EVERY stopping time theta<=T;          (GRS1.1)

    G_alpha(t,Z_t)=G_alpha(0,Z_0)+M_t+S_t,
    E TV_[0,T](S)+E[M]_T
       +E integral_0^T integral |D_w G_alpha(t,Z_t)|nu(dw)dt
                                                   <=C_T alpha;  (GRS1.2)

    |B_alpha(t,x,v)-B_alpha(t,y,v)|
                       <=(1+C alpha)|x-y|^(alpha/(1+sigma)).       (GRS1.3)

The corresponding stopped unclipped deficit and square-deficit bounds
follow from NCF's stated overshoot estimates. Both initial tag masses
are at least p_*>0, and a positive-order maximal velocity moment is
uniform on [0,T]. The original anchor/initial laws are unchanged.

Exact sources: NCF `current_common_state_narrow_cap_field.md`, frozen
`4590b4f1ea7698d90135d2d112aff62c77958577`; SSN
`current_saturated_selector_narrow_caps.md`, frozen
`bf8d3eeedd4af68b9520c275a3cb1a452ccefc33`, and their listed audits.
For longer horizons replace C_T alpha throughout by the paid AHB/NCF
horizon envelope; no uniform-in-T claim is inserted.

Let B_rec be one fixed bounded velocity ball, with uniform density
r_rec(v')=1_(B_rec)(v')/|B_rec|. Put

    h(v)=(1+|v|^2)^(-(d+sigma)/2)>0.

There is a fixed q>0 such that the finite receiving kernel

    J_z(dv')=q h(v) r_rec(v')dv'                      (GRS1.4)

is bounded above by the actual jump kernel for EVERY departure velocity.
Indeed for v' in B_rec,
`|v'-v|<=C_rec sqrt(1+|v|^2)`, so the lower stable density is at least
`b C_rec^(-d-sigma)h(v)`. Choose
`q||r_rec||_infinity<=b C_rec^(-d-sigma)`.

The total selected rate is qh(v)<=q. Independently thin the actual
jump measure with this predictable subkernel and let N count the selected
points. This only marks existing jumps. The actual law and its row q_alpha
are unchanged. The rate is globally finite and positive; no velocity
cutoff boundary is differentiated in what follows.

## GRS2. All stopping times pay the geometrically weighted receivers

Let tau_j be the jth selected point and W_t=2^(-N_t), with N_0=0.
For the nonnegative clipped tag deficit

    D_alpha(t,x,v,I)=|B_alpha(t,x,v)-I|,

apply GRS1.1 at tau_j wedge T. Since the deficit is nonnegative,

    E[1_(tau_j<=T)D_alpha(tau_j,Z_tau_j,I)]<=C_T alpha.

Consequently Tonelli gives

    E sum_(tau_j<=T) 2^(-(j-1))D_alpha(tau_j,Z_tau_j,I)
                                                   <=2 C_T alpha. (GRS2.1)

This is an infinite SUM of stopping-time bounds with summable deterministic
coefficients. It does not multiply a terminal estimate by the random count.
Compensation identifies the actual receivers and gives

    q E integral_0^T W_(t-)h(V_(t-))
            integral r_rec(v')D_alpha(t,X_t,v',I)dv'dt
                                                   <=2 C_T alpha. (GRS2.2)

At dt-almost every time the left and right versions of N,V agree.
Define the finite tagged spatial source priors

    nu_(alpha,i)(dt,dx)
       =E[W_t h(V_t)1_(I=i)delta_(X_t)(dx)]dt,        (GRS2.3)

and the ONE spatial field

    bar B_alpha(t,x)=integral r_rec(v')B_alpha(t,x,v')dv'.

Binary linearity of absolute deficit implies

    sum_i integral |bar B_alpha(t,x)-i|dnu_(alpha,i)
                                                   <=C_T alpha. (GRS2.4)

The field bar B_alpha takes values in [0,1] and has the sharp spatial
modulus GRS1.3. It need not retain the original pointwise anchors: those
remain in G_alpha and the original initial law. Its near-bit statement
is the source-prior integral GRS2.4, which is what is actually proved.

## GRS3. Positive mass and a fixed positive future-path submeasure

Choose fixed R,n so that, uniformly over alpha,

    P(sup_(t<=T)|V_t|>R)<=p_*/4,
    P(N_T>n)<=p_*/4.

The first bound follows from the original maximal moment. The second
follows from the rate bound q, for example by the ordinary Poisson
exponential count estimate. Put

    F_i={I=i, sup_(t<=T)|V_t|<=R, N_T<=n}.

Then P(F_i)>=p_*/2. For every nonnegative spatial-time test f,

    integral f dnu_(alpha,i)
       >=2^(-n) inf_(|v|<=R)h(v)
                         E[1_(F_i)integral_0^T f(t,X_t)dt].       (GRS3.1)

Thus each source prior dominates the time-position occupation of a
uniformly positive submeasure on FULL future paths, with a fixed positive
factor. Its total mass is bounded below uniformly in alpha.
The event F_i concerns a full path; conditioning on it is NOT claimed
to preserve the original generator or stable characteristics.

An additional useful domination without a confinement event is

    E[W_t 1_(I=i)delta_(Z_t)]dt
                  >=E[W_T 1_(I=i)delta_(Z_t)]dt.       (GRS3.2)

Here W_T is strictly positive pathwise. Normalizing the right side would
produce a terminally tilted law with its own characteristics. The forward
description below instead uses the adapted weight W_t exactly.

## GRS4. Exact weighted forward equations on the common prelimit row

Let rho_(alpha,i)(t) be the original tagged phase marginal and set

    rho_(alpha,i)^W(t,dz)=E[W_t 1_(I=i)delta_(Z_t)(dz)],
    beta_(alpha,i)(t)=rho_(alpha,i)(t)-rho_(alpha,i)^W(t)>=0.

For a smooth compact phase test phi, the jump product formula gives

    d E[W_t 1_(I=i)phi(t,Z_t)]
      =E[W_t 1_(I=i)(partial_t+transport+L_(q_alpha))phi(t,Z_t)]dt
        -(q/2) integral phi(t,x,v') r_rec(v')dv'
                                               nu_(alpha,i)(dt,dx). (GRS4.1)

At a selected jump W halves. Its EXTRA product contribution is
`-(1/2)W_(t-)phi(t,X_t,V_t)`, evaluated at the receiving velocity.
This checks the receiving source and its sign; it is not local killing
at the departure phase.

Since q_alpha is the same deterministic state row on all these marginals,
GRS4.1 is the weak forward equation

    (partial_t+transport-L_(q_alpha)^*)rho_(alpha,i)^W
                       =-(q/2)nu_(alpha,i) tensor r_rec,            (GRS4.2)

with the SAME initial law as rho_(alpha,i). Subtract it from the original
forward equation to obtain

    (partial_t+transport-L_(q_alpha)^*)beta_(alpha,i)
                       =+(q/2)nu_(alpha,i) tensor r_rec,
    beta_(alpha,i)(0)=0.                               (GRS4.3)

This is a nonnegative zero-initial-data population with a positive fresh
velocity-density source on the exact SAME state operator. Source TV is
at most qT/2 and its total birth mass equals beta_(alpha,i)(T)(1).
There is no O(alpha) claim for its TOTAL mass; only its field deficit
is small as in GRS2.4.

The weighted spatial prior nu by itself has not been given a closed
kinetic equation. It is the explicit base of the source in GRS4.3.
Differentiating h(V) would create additional terms and is unnecessary.

## GRS5. Pathwise birth weights and the inherited future budgets

At every t,

    1-W_t=sum_(tau_j<=t) (1/2)W_(tau_j-).               (GRS5.1)

Therefore beta_(alpha,i) is exactly the sum of actual future populations
born at the selected points with weights `(1/2)W_pre`. Its occupation is
dominated by rho_(alpha,i), because the sum of weights available at any
future time never exceeds one. In particular, for any nonnegative actual
path integrand F_t,

    E sum_j (W_(tau_j-)/2)1_(I=i) integral_(tau_j)^T F_t dt
       =E integral_0^T (1-W_t)1_(I=i)F_tdt
       <=E integral_0^T 1_(I=i)F_tdt.                 (GRS5.2)

The same formula holds for integration against the continuous positive
variation measure of the original source S, and against its predictable
jump-energy/curvature rates. Thus the full future source-variation,
jump-energy and absolute-curvature budgets of this population are
O(alpha), with no factor n. The born field deficit costs O(alpha) by
GRS2.1 after the factor one half.

If an individual conditional future law is disintegrated at a selected
point, it is the regular conditional future of the ACTUAL process.
The estimates above concern the correctly weighted mixture of those
futures. They do not assert a uniform normalized estimate at every birth.

Using the stopped unclipped deficit and square-deficit estimates from
NCF gives analogous O(alpha) bounds for the receiving absolute deficit
of G_alpha and its square. Consequently multiplying the centered field
`G_alpha-I` by W gives an O(alpha) source-variation budget as well,
after retaining the explicit finite receiver jump term or compensating
it. An assertion that this raw receiver contribution is continuous would
be false; the positive-source formulation GRS4.3 keeps it explicit.

## GRS6. A fixed-scale logarithmic classifier for the source prior

Normalize `nu_alpha=nu_(alpha,0)+nu_(alpha,1)` to a probability, using its
uniform positive total mass from GRS3. Observe its source time t exactly
and its position with independent Gaussian noise exp(-s)G. Let R_nu,alpha
be the expected posterior variance of I for this observation.

For structural S0<=s and alpha s<=1+sigma,

    R_(nu,alpha)(exp(-s))<=C_T/s+C_T exp(-3s/4).        (GRS6.1)

Here is the exact level-set argument. Set
`epsilon=alpha s/[16(1+sigma)]`. GRS2.4 makes the source mass outside
the appropriate low/high epsilon level set at most C_T/s. The sharp
modulus separates the two level sets by at least

    [(1-2epsilon)/(1+C alpha)]^((1+sigma)/alpha)
                                      >=exp(-C_1-s/4).

For the displayed alpha s range, the elementary logarithmic inequalities
justify the last bound uniformly. A nearest-level-set classifier is
correct when the point is in its proper level set and Gaussian noise
is smaller than half this separation. Its tail error is at most
C exp(-3s/4), already by a first-moment bound. Empty level sets are
harmless and can be assigned an arbitrary tie convention. Continuous
bar B supplies measurable level-set distances. Posterior variance is
bounded by this classification error, proving GRS6.1.

Neither a velocity-tail cutoff nor a growing count cap enters this
weighted-prior classifier. It is a bound for nu, not automatically the
same quantitative rate for the unweighted original spatial occupation.

## GRS7. Passage to a tagged limit and the coefficient-conditioning caveat

Retain the actual marked variables `(I,X,V,N,control)` in the usual
path/control compactness. The bounded selected rate makes N tight and
precludes fixed deterministic selected jumps. The explicit receiver
operator is continuous in the departure phase on compact smooth tests:
it is `q h(v) integral r_rec(v')phi(x,v')dv'`. It can therefore be retained
as a literal receiving channel in the limit, separately from the relaxed
stable control.

At almost every physical time, bounded continuous h and finite N give
convergence of the weights `2^(-N_t)h(V_t)`. As in OLU4, Gaussian
translation continuity and convergence of total masses yield L1
convergence of the weighted tagged Gaussian densities at each fixed
noise radius. GRS6.1 passes with s fixed first. Sending s to infinity
then gives a Borel spatial bit under the limiting nu.

The weight `2^(-N_t)h(V_t)` is STRICTLY positive at every finite state
and count. Thus the limiting nu and the full spatial occupation have
the same null sets, with the corresponding tagged domination. The
same bit is therefore readable from (t,X_t) under the full limiting
actual law. This argument need not transfer the quantitative 1/s rate
to that unweighted law.

GRS4.2--3 are exact common-phase-operator statements BEFORE the alpha
limit. Without an additional product-identification argument, conditioning
the limiting relaxed row on phase may give different conditional averages
under the weights W and 1-W. One must retain the marked count/control
state, or keep the actual conditional-future formulation, when using the
limiting equations. Their common prelimit row does not by itself identify
a scalar limiting generator or close the mixed coefficient current.

The construction pays the same-law source, bit and initial-law interfaces.
The unresolved analytic obligation is to use this bounded positive fresh
source together with its inherited small field energy on the actual
future operator, without dropping that coefficient-conditioning issue.

## GRS8. The exact marked generator and square source payment

For clarity, the generator of the retained pair (N,Z), applied to a test
psi(n,z), is

    A_full psi(n,z)
      + integral J_z(dv')
               [psi(n+1,x,v')-psi(n,x,v')].          (GRS8.1)

The first term uses the FULL original kinetic generator at the fixed
count n. The second only relabels the receiving state of selected
jumps. In particular the non-even residual kernel obtained by removing
J is not silently treated as a new zero-drift stable law.

NCF also gives `E A_T^2<=C_T alpha`, where A_T=TV(S), and the uniform
stopped estimate `E|G_alpha(theta,Z_theta)-I|^2<=C_T alpha`. Put

    a_j=(1/2)W_(tau_j-)=2^(-j),
    C_rec=sum_(tau_j<=T) a_j |G_alpha(tau_j,Z_tau_j)-I|.

Since sum a_j<=1, the convexity inequality for a subprobability sum gives

    E C_rec<=C_T alpha,
    E C_rec^2
       <=sum_j a_j E[1_(tau_j<=T)|G_alpha(tau_j,Z_tau_j)-I|^2]
       <=C_T alpha.                                 (GRS8.2)

The raw product `W(G_alpha-I)` has the stochastic integral `W_- dM`,
the continuous variation `W_- dS`, and the explicit receiving jump
variation `-sum a_j(G_alpha(tau_j,Z_tau_j)-I)`. Thus its variation
has mean O(alpha) and second moment O(alpha), while the martingale
bracket has mean O(alpha). If the receiving term is compensated, its
extra martingale bracket is bounded in expectation by
`E sum a_j^2|G_alpha(tau_j,Z_tau_j)-I|^2<=C_T alpha`.
The predictable compensator of C_rec has L2 norm at most twice the
L2 norm of C_rec, by the positive-compensator inequality proved in
CSM. Hence the compensated version retains a continuous BV source
with the same mean and square bounds. The same conclusions follow
for `(1-W)(G_alpha-I)` by subtraction.

The whole born population has an even simpler square payment:

    sum_j a_j integral_(tau_j)^T |dS_t|
        =integral_0^T (1-W_t)|dS_t|<=A_T.            (GRS8.3)

Consequently both the mean and the second moment of its total future
source variation are bounded by the corresponding NCF quantities.
This is a genuine count-free L2 source statement. It does not assert
an L2 density of the spatial source prior with respect to dt dx.

## GRS9. Recent-age currents and the exact trace obligation

The following calculation is stated for the ordinary kinetic transport
X'=V. Its linear OU analogue replaces V by V-kappa X in the spatial
component and also stops in a fixed COMPACT POSITION box; a velocity
stop alone does not bound the OU spatial speed. Fix a bounded nonnegative receiving-velocity
function f, supported in the interior of a fixed ball |v|<R. Stop each
born curve at its first exit from |V|<R, and also at T. For eps>0 let
J_eps^f be the spacetime current obtained by averaging its first eps
units of actual future age:

    J_eps^f
      =(1/eps) E sum_j a_j f(V_(tau_j))
          integral_(tau_j)^(tau_j+eps wedge exit_j wedge T)
                     (1,V_t) delta_(t,X_t) dt.       (GRS9.1)

Its time component and the absolute value of its spatial component are
dominated by `C_(f,R) mu/eps`, where
`mu(dt,dx)=P(X_t in dx)dt` is the SAME original spatial occupation.
The unnormalized current is dominated by C_(f,R) mu. It is a normal
current: its distributional divergence is its birth measure minus its
stopped endpoint measure, both divided by eps. Its total divergence
variation is bounded by C_f/eps. Tests supported strictly inside (0,T)
remove the terminal-time boundary in the usual way.

Right continuity of V at the receiving time makes the exit age strictly
positive for source-almost every birth in the support of f. Boundedness
of the stopped velocities and sum a_j<=1 therefore permit dominated
convergence. In the weak topology of vector measures,

    J_eps^f -> (q/2) nu(dt,dx)
                     integral f(v)(1,v) r_rec(v)dv,   (GRS9.2)

with the same statement for each tag separately. This explicitly retains
every receiving direction by varying f; merely using a centered receiver
and f=1 would average away the spatial component.

Equations GRS9.1--2 isolate the missing trace. The bounds available here
do NOT give uniform integrability of the densities of J_eps^f relative
to mu, nor a uniform bound on their divergence variation. A weak limit
of currents with densities in a measurable tangent bundle need not
remain in that bundle under these bounds. In particular a source
absolutely continuous with respect to the projected occupation does not
justify passing the outgoing tangent through eps=0 by itself.

The small field source has a different scale. GRS8.3 gives a normalized
mean source error at most C_T alpha/eps, and its L2 norm at most
C_T sqrt(alpha)/eps. Taking alpha to zero first at a fixed eps pays
these COLORED errors. The uncolored birth-minus-endpoint variation in
GRS9.1 is still of order 1/eps. Choosing eps=eps(alpha) cannot simply
erase that independent debit. Neither the square source estimate nor
the sharp field has here supplied the required trace or compression
estimate.

For comparison, if a separately proved uniform-integrability theorem
did pass all the directions in GRS9.2 through the rank-one tangent of a
singular spatial occupation, the positive receiver density would
contradict that rank-one constraint. This is the proposed trace gate,
not a conclusion of the present construction.

## GRS10. Time-erased weighted lower density, with its exact limitation

In d=1 the UTM bounded-speed crossing proof also applies directly to the
TIME-ERASED priors

    nu_i^x(E)=E integral_0^T W_t h(V_t)1_(I=i)1_E(X_t)dt.

Suppose a fixed compact phase box at the beginning of a positive
subinterval carries at least p_*>0 of each tag. UTM supplies, uniformly
over actual predictable rows, a good crossing event of probability p>0
on which the whole flight has |V|<=M and |X'|<=L, and its occupation of
an arbitrary Borel E subset [-R,R] is at least |E|/(2L). First retain
N_a<=n_0 at the subinterval's initial time a: a fixed n_0 leaves at
least p_*/2 of each compact tagged event by the unconditional Poisson(qT)
tail bound. Given the past at a, N_T-N_a is dominated by a Poisson
variable of parameter q(T-a). Choose a fixed n_1 so that its tail is
at most p/2. Intersecting the good flight with N_T-N_a<=n_1 leaves
conditional probability at least p/2 on the retained event and makes
the weight at least 2^(-(n_0+n_1))h(M).
Thus there are constants c_(i,R)>0, uniform in alpha in the sharp
family, such that

    nu_i^x(E)>=c_(i,R)|E|,         E subset [-R,R].    (GRS10.1)

This does not require conditioning the physical law on the good flight;
it is an event lower bound under the unchanged actual law. It is also
not a claim of dt dx domination of nu_i. If bar B_alpha is independent
of t, GRS10.1 contradicts GRS2.4 for small alpha directly. That gives
an alternate no-time-decoder bridge, not a new stationary Hölder theorem:
the repository already contains the stationary results in
`../../stationary_holder.md` and
`../../planar_stationary_holder_all_velocity_dimensions.md`.

## GRS11. A positive Gaussian receiver and phase equivalence of the born law

There is an optional variant replacing the compact receiver by a fixed
strictly positive Gaussian density gamma(v'). The same h(v) works:

    sup_(v,v') h(v) gamma(v') |v'-v|^(d+sigma)<infinity.

This follows from the polynomial growth of |v'-v| and the Gaussian
tail. For small q, J_z(dv')=qh(v)gamma(v')dv' is again dominated by the
full lower stable kernel. All preceding same-time spatial statements
and source payments remain valid. For GRS9 use f with compact support.

For any FIXED actual law marked independently in this way, let p_s be
the marking probability of its actual jump at s. Conditional on the
full unmarked jump path and its control, all p_s are strictly positive
and

    E[1-W_t | unmarked path/control]
        =1-product_(0<s<=t)(1-p_s/2)>0,       t>0.    (GRS11.1)

Indeed the full stable lower bound entails infinitely many actual jumps
on every positive interval. The selected-rate upper bound gives
E sum_(s<=t)p_s<=qt, so that sum is finite almost surely; every one of
its nonzero jump terms is positive. Independent marking proves the
product formula. Thus beta_i(t) and rho_i(t) have the SAME phase null
sets for every t>0 (and for occupation), not merely beta_i<=rho_i.
No uniform positive Radon--Nikodym lower bound is asserted.

This equivalence is a fixed-law statement. Equivalence of a sequence of
measures need not survive weak convergence. A compactness use must retain
the independent marking representation, or prove domination on visible
compact annulus jumps and then exhaust those events. For such a jump,
with pre- and post-velocities in a fixed compact set and |w|>=delta>0,
the marking probability has a uniform positive lower bound from the
Gaussian positivity and the upper stable bound. This is the available
route to that marked-limit interface; weak convergence alone is not a
proof of it. The phase equivalence also does not identify the birth
source gamma(v')nu(dt,dx) with a density relative to the phase occupation.
