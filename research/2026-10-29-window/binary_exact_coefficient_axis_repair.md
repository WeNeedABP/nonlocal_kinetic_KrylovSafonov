# Exact scalar coefficient retention for the NSA finite-source law

Date: 2026-10-29. Author and independent checker: `/root/binary_current`.

**Status: NO_GAP_FOUND in the repair proposed by `/root`; complete
auxiliary proof below.** For the particular NSA coefficient, the
finite-source construction can retain its exact original coefficient.
It also admits a product initial probability dominating the tempered
source and preserves phase-occupation absolute continuity. No arbitrary
Borel-coefficient existence theorem, immutable tag, or target
counterexample is asserted.

## EAR1. Exact input versions and the special continuity set

The sources read for this check are:

- NSR, `root_nonlocal_subsolution_realization.md`, blob
  `e0d60aaaa37b3b0b3fa403748f12b392847bdce1`.
- NSA, `coupling_nonlocal_adjoint_non_l2_stationary_density.md`, blob
  `292227a25792001eea041490b653049cc5182ca5`.
- FST, `trace_nonlocal_finite_source_tempering.md`, blob
  `5467103a2bc346823b2f575a3c63c6cad3cccdfe`.
- PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
- FRA, `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  retrieved at the original frozen head, blob
  `2f510031b18ab0f23d485fe1b806a6c45185c454`.

Fix one NSA order sigma<2 sufficiently close to two, and write
p=1+sigma and 2<gamma<p. Its scalar coefficient is

    a(x,v)=G(sign(x)v/|x|^(1/p))
                  /phi_sigma(sign(x)v/|x|^(1/p)),  x!=0.

Both angular functions are continuous, and phi_sigma is strictly
positive. Thus a is continuous on the open set {x!=0}. Its piecewise
second-derivative structure does not cause a jump of a there.
Values on x=0 may be assigned arbitrarily within its fixed positive
bounds. The only continuity set needed below is {x!=0}.

The FST probability q=Z^(-1)w mu_sigma, with
w=(1+x^2+|v|^(2p))^(-m), is positive and continuous on {x!=0}.
So is aq. Globally q and aq belong to L1, and q has a finite
sub-sigma beta moment once m is chosen large. FST supplies

    R=Cq+L_a* q>=0,  R(R^2)=C,

as a finite measure (in fact a density). We retain NSR's convention
for the stable normalization. If the physical kernel includes
2-sigma, absorb that fixed factor in its ellipticity constants once;
none of the following limits changes that normalization.

## EAR2. Uniform off-axis convergence of the sheared quotient

Use NSR4's exact free-transport mollifier

    g_(epsilon,t)(x,v)=g_epsilon(x-t v,v),
    a_(epsilon,t)=((aq)*g_(epsilon,t))/(q*g_(epsilon,t)).

For every compact K contained in {x!=0} and every finite T,

    sup_(0<=t<=T,z in K)|a_(epsilon,t)(z)-a(z)| ->0.      (EAR2.1)

Here is a direct verification, including the possible singularity
of q near the axis. Choose a compact neighborhood K' of K still
disjoint from the axis. On K', q and aq are uniformly continuous
and bounded, while q has a positive lower bound on K. The shears
(x,v)->(x-tv,v) have uniformly bounded norms and inverses for
0<=t<=T. Hence their Gaussian kernels form an approximate identity
uniformly in that time interval.

Split each convolution into increments of size less than a fixed
delta<dist(K,(K')^c) and the remaining increments. Uniform continuity
pays the first part. For the second, the uniform Gaussian tail bound
g_(epsilon,t)(u)<=C_T epsilon^(-2)exp[-c_T|u|^2/epsilon^2]
and the global L1 norms of q and aq make the contribution tend
uniformly to zero. Therefore q*g_(epsilon,t)->q and
(aq)*g_(epsilon,t)->aq uniformly on [0,T] times K.
The denominator is uniformly bounded below there for small epsilon,
which proves (EAR2.1).

No global uniform continuity of a, q, or aq is required, and no
continuity on the axis is inserted.

## EAR3. Identify the exact coefficient AFTER obtaining an actual limit

Apply NSR4--5 without modifying their order of limits. They first
produce a joint subsequential limit of the phase paths and scalar
control measures, and identify an ACTUAL conservative kinetic law
with some predictable scalar multiplier in the same interval.
At this stage exact equality to a has not yet been used.

PTC5 applies to this actual law, including its potentially
past-dependent scalar control. Taking the terminal projection
X_t has deterministic operational clock t^(1+sigma)/(1+sigma).
Consequently, for every deterministic t>0,

    P(X_t=0)=0.                                         (EAR3.1)

In particular, by Fubini,

    integral_0^T 1_(X_t=0)dt=0 almost surely.             (EAR3.2)

This is the precise nonconcentration input; no density of the
limiting phase or spatial law is assumed at this step.

On the joint Skorokhod representation, Z_t^epsilon->Z_t at almost
every time, almost surely. At each such point with X_t!=0, choose
a compact off-axis neighborhood containing Z_t and eventually
Z_t^epsilon. Uniform convergence (EAR2.1), followed by continuity
of a on that neighborhood, gives

    a_(epsilon,t)(Z_t^epsilon)->a(Z_t)
                              for dt times P-a.e. (t,omega).

The coefficient interval bounds every term. Dominated convergence
therefore gives both the pathwise integrated convergence and

    E integral_0^T |a_(epsilon,t)(Z_t^epsilon)-a(Z_t)|dt ->0.
                                                               (EAR3.3)

Left limits may be used throughout: they differ only at countably
many phase jump times on each path. Thus the limiting control
measure is exactly

    eta(dt,dc)=dt delta_(a(Z_t))(dc),

and its predictable representative is a(Z_(t-)). The martingale
problem already passed jointly with eta in NSR5, so it is now
the original martingale problem for L_a. No later state averaging
or changed coefficient is needed.

NSR5's lower measure argument remains unchanged, giving an actual
law P^q with initial q and the EXACT coefficient a such that

    P_t^q >=exp(-Ct)q(z)dz,  0<=t<=T.                    (EAR3.4)

The proof first establishes an admissible relaxed law, then invokes
PTC, and finally identifies its coefficient. Using PTC before the
actual-law identification would have been a circular shortcut;
that shortcut is not taken here.

## EAR4. Existence for other initial probabilities under this same a

For this particular a, every initial probability nu with a finite
moment of some 0<beta<min(1,sigma) has at least one actual conservative
law with coefficient a. To prove it, convolve a itself with an
ordinary positive phase Gaussian. The approximations remain smooth,
positive, and in the same fixed coefficient interval, and converge
uniformly to a on every compact off-axis set.

Use the smooth stable SDE construction from NSR4 with the SAME
initial nu for each approximation. The moment bound and relaxed
control compactness in NSR5 apply. The resulting actual limit again
obeys PTC5, so its axis occupation is zero. The same argument as
EAR3.3 pins its control to a(Z_(t-)). This proves the asserted
existence. No uniqueness or common transition family is required.

In particular initial mass on the axis causes no difficulty: only
the single time t=0 is affected, while PTC removes its occupation
at positive times. This argument uses the specific continuity of
a away from one axis of zero occupation and does not claim to solve a general
Borel stable martingale problem.

## EAR5. A legitimate product probability dominating q

By the uniform NSA profile bound,

    mu_sigma(x,v)<=C |x|^(-gamma/p),  x!=0.

Also

    (1+x^2+|v|^(2p))^2
                   >=(1+x^2)(1+|v|^(2p)),
    1+|v|^(2p)>=2^(1-p)(1+v^2)^p.

These inequalities give the proposed global domination

    q(x,v)<=C |x|^(-gamma/p)(1+x^2)^(-m/2)
                                      (1+v^2)^(-pm/2).  (EAR5.1)

The spatial factor is integrable near zero because gamma/p<1.
For sufficiently large m both factors are integrable at infinity.
Normalize them separately to probabilities rho(x)dx and r(v)dv,
and put pi(x,v)=rho(x)r(v). Then q<=C_pi pi for a finite C_pi.
Their sub-sigma beta moments are finite if

    gamma/p+m>1+beta,  pm>1+beta,

which are compatible with every required FST moment condition.

The receiving density r is smooth, strictly positive, and has
bounded relative first and second derivatives. If additionally
pm>=1+sigma, then for every bounded departure-velocity set

    sup_(|v|<=R,v') r(v')|v'-v|^(1+sigma)<infinity.

Thus a positive constant multiple of r(v')dv' is dominated by
the original stable lower kernel from those departures. It is a
legitimate finite fresh-velocity receiving profile. This statement
does not assert that the chosen spatial factor rho is already the
first-receiver spatial marginal of the sharp two-anchor family.

Choose 0<c<min(1,1/C_pi), and define the complementary probability

    q_comp=(pi-cq)/(1-c).

It is nonnegative and has a finite beta moment, since
q_comp<=pi/(1-c). Let P^comp be a law from q_comp supplied by EAR4.
Both P^q and P^comp have the SAME deterministic state coefficient a.
Their convex mixture

    P^prod=c P^q+(1-c)P^comp

is therefore an actual martingale-problem law for that same a, with
initial product pi, and

    P_t^prod>=c exp(-Ct)q(z)dz.                          (EAR5.2)

Mixing distinct hidden coefficients would not prove this assertion;
the exact-a repair is what makes this particular mixture legitimate.

## EAR6. The scalar entropy input applies only after existence is paid

FRA1 explicitly includes arbitrary bounded measurable scalar
amplitudes as a one-factor class and is conditional on an existing
actual law with a sub-sigma initial moment. EAR3--5 have now paid
those premises for P^q, P^comp and P^prod with the same exact a.
Thus FRA1.2/FRA7 give an absolutely continuous phase occupation
measure and finite spacetime integral of rho log_+ rho for each law.
The projected spatial occupation is also absolutely continuous.

This is an occupation conclusion, with physical time retained.
It is not an assertion that every deterministic-time marginal
has a phase density, and it is not an L2 bound. In particular it
is consistent with the lower spatial singularity in EAR5.2 and
with the proposed clock countertest that motivates this repair.

## EAR7. Supported conclusion and remaining scope

The finite-source law for the particular NSA scalar coefficient
retains that exact coefficient; it can be embedded with positive
weight in a law from a product initial probability using the same
coefficient throughout. The initial velocity factor can satisfy
the finite receiver domination and score requirements. FRA then
provides ordinary occupation densities for these actual laws.

This note does not prove a pathwise collision-clock divergence or
any particular lower probability for such a clock. Those are
separate dynamic assertions. It also does not identify this
product law with an original sharp-family first cohort, construct
an immutable spatial tag, or resolve the classical Holder target.
