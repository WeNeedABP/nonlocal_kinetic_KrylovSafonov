# Broad-source CDF control for bounded-variation velocity tests

Date: 2026-11-03. Author: /root/communication.
Status: new auxiliary estimate and exact cumulative-source consequence.
Independent audit requested. All source futures are actual original
futures. This refines LCF's fixed-smooth-test interface; it supplies no
density, Borel-label transfer, or activation lower bound.

## BVC1. Retained assumptions and the additional broad mark premise

Use LCF1's actual scalar original kinetic law, upper stable row of order
sigma in (0,2), bounded initial velocity, positive-time buffer [t_*,T],
and actual constant-rate source lambda Gamma(dw). Retain every residual
jump. The finite source marks are bounded, even, and now have a bounded
density:

    Gamma(dw)=g(w)dw,       ||g||_infinity<=G_0.          (BVC1)

A uniform interval source is one example. Only bounded density and a
finite p moment enter the comparison below. Evenness is retained for
compatibility with the original source and its moment identities.

Fix 0<p<min(1,sigma). On the buffer assume the paid spatial concentration

    sup_x P(|X_t-x|<=r)<=C r^beta,   0<r<=1, beta in (0,1).

For the time-modulus consequence in BVC5 also use the velocity
concentration with the same, or a smaller, beta. These are precisely
PTC's two terminal projection bounds; FTC transfers both to the inherited
bounded-jump setting.

Let T_h, n_h=a_h mu, zeta(t,x), and Q_Gamma be exactly LCF's objects.
For a bounded velocity function f define

    A_f,h(t,x)=E[T_h(t) zeta(t,X_t) f(V_t)1_(X_t<=x)],
    B_f(t,x)=lambda E[zeta(t,X_t)Q_Gamma f(V_t)1_(X_t<=x)].

All bounds below use a fixed smooth bounded physical cutoff zeta.

## BVC2. The true source comparison for a velocity half-line

Disintegrate an actual source at time s=t-u by its PREhistory and mark.
On this disintegration, compare its unchanged source future to an
ordinary original future from that PREhistory, chosen independently
of the source mark conditional on the PREhistory. LCF5 gives

    E|V_src-(V_ord+w)|^p <=C u^(p/sigma),
    E|X_src-X_ord|^p <=C(u^p+u^(p+p/sigma)).             (BVC2)

The ordinary comparison's terminal law is exactly the original law
at t. This statement is about this comparison only; the source future
has not been resampled or assigned that ordinary law.

For a velocity threshold r and epsilon in (0,1),

    P(1_(V_src<=r) != 1_(V_ord+w<=r))
      <= P(|V_ord+w-r|<=epsilon)
                         +P(|V_src-V_ord-w|>epsilon)
      <= 2G_0 epsilon+C u^(p/sigma)epsilon^(-p).        (BVC3)

The density bound uses the independence of w from the ORDINARY
comparison future after conditioning on the original PREhistory.
It does not assert independence of w from its actual source future.

Similarly, for a spatial threshold x and a in (0,1),

    P(1_(X_src<=x) != 1_(X_ord<=x))
                       <=C[a^beta+(u/a)^p].           (BVC4)

The cutoff difference costs at most C u^p and is absorbed in these
bounds. Choose

    a=u^(p/(beta+p)),
    epsilon=u^(p/[sigma(1+p)]),
    kappa_BV=min{beta p/(beta+p), p/[sigma(1+p)]}>0.

Then, uniformly in BOTH thresholds x,r and terminal t in the buffer,

    |E_src[zeta(t,X)1_(X<=x)1_(V<=r)]
       -E_ord[zeta(t,X)1_(X<=x)F_Gamma(r-V)]|
                         <=C u^kappa_BV,  0<u<=1.     (BVC5)

No bounded variation or regularity of the original velocity graph has
been used. The estimate holds even without a whole-graph premise.

## BVC3. Uniform bounded-variation test class

A bounded BV function on the real velocity line has finite one-sided
limits and is a constant plus a Stieltjes integral of half-line
indicators. Applying BVC5 under that finite signed derivative measure
gives a bound by C(||f||_infinity+TV(f))u^kappa_BV.

The actual exponential source-lag identity, including its missing
initial lag or its specified equilibrium seed, therefore gives

    sup_(t in [t_*,T], x)
      |A_f,h(t,x)-B_f(t,x)|
       <=C (||f||_infinity+TV(f))
                    [h^kappa_BV+exp(-t_*/h)].          (BVC6)

The constant is independent of how steeply a smooth f approximates a
velocity step. It is also uniform for all BV tests in the indicated
unit ball. It is a CDF/BV-dual estimate, not total-variation convergence
of phase measures: arbitrary bounded Borel velocity tests do not have
a uniform BV norm.

For the full linear population C_f,h of LCF, add its unweighted ordinary
term. Thus C_f,h converges in the same norm to

    C_f,0(t,x)
      =E[zeta(t,X_t)(f(V_t)+lambda Q_Gamma f(V_t))
                                                   1_(X_t<=x)].  (BVC7)

## BVC4. The exact reaction CDF has a smaller clock

For smooth compact f, the actual linear-age entropy balance is

    partial_t rho_f,h+partial_x j_f,h
       = s_f,h^ordinary
           +h^-1[lambda zeta Q_Gamma f mu-zeta f n_h].    (BVC8)

Here rho_f,h and j_f,h are the f and vf moments of
zeta(1+a_h)mu. The ordinary source includes the original collision
operator tested against f, the physical cutoff derivatives, and no
discarded phase or source face. For an adapted row, its precise form is
the expectation of (1+T_h) times the actual tested original generator;
one need not assert that the posterior weight leaves its state-projected
row unchanged.

Because E T_h(t)<=lambda (up to the stated bounded seed), the stable
upper row gives

    sup_(t,x)|s_f,h^ordinary(t,(-infinity,x])|
       <=C[||f||_infinity+||L_K f||_infinity
                                 +||v f||_infinity].      (BVC9)

The notation ||L_K f||_infinity means the uniform upper-row test bound,
valid for every original history, rather than coefficient continuity.
The exact cumulative reaction term in BVC8 equals
h^-1[B_f-A_f,h]. Thus BVC6 proves

    sup_x |G_f,h(t,x)|
       <=C_f+C(||f||_infinity+TV(f))
                    [h^(kappa_BV-1)+h^-1 exp(-t_*/h)].    (BVC10)

This can be much smaller than the unintegrated source variation O(h^-1).
It is an estimate of the SIGNED SPATIAL CUMULATIVE source. No improved
total variation of the underlying signed source is asserted.

For a smooth compact interval indicator f_epsilon, with transition width
epsilon, height at most one, uniformly bounded support and TV<=2,
the original collision bound can be taken as

    sup_actual_row ||L_K f_epsilon||_infinity
                                             <=C epsilon^(-sigma).

Indeed its second difference is bounded by
C min(1,|w|^2/epsilon^2), whose stable integral is C epsilon^(-sigma).
Consequently the entire compact entropy cumulative source has clock

    beta_(h,epsilon)(dt)
      =C[1+epsilon^(-sigma)+h^(kappa_BV-1)
                         +h^-1 exp(-t_*/h)]dt.          (BVC11)

On the buffered finite interval, if epsilon=h^a with 0<a<1/sigma, then

    h beta_(h,epsilon)([t_*,T])
                       <=C[h+h^(1-a sigma)+h^kappa_BV+o(1)] ->0.
                                                               (BVC12)

All actual endpoint entropy faces are retained. If an interior buffered
law is extended by zero, add their genuine cumulative atoms to the clock;
their masses are O(||f||_infinity), and hence their h-scaled contribution
also tends to zero.

OCC's compact-entropy adjugate calculation needs the bound
|G_eta|<=A_eta beta, not the stronger sufficient hypothesis
timeproj|s_eta|<=A_eta beta. Thus BVC10 or BVC11 may be used for the
EXTRA compact-entropy time stretch for these tests on the buffer.
This statement applies to tests vanishing at the two cemetery velocities,
whose cumulative entropy source equals the active one. Cemetery mass
and momentum completion, normal-current bounds, and chart transitions
are separate: their Jordan source masses have NOT been reduced by BVC10.
The Lipschitz norm of f_epsilon still grows as epsilon^-1 in the pair
numerators. That cost is not hidden in the clock improvement.

## BVC5. Uniform potential oscillation cannot be rescued by steep BV tests

For bounded BV f with ||f||_infinity+TV(f)<=1, the velocity concentration
and actual increment bound give, for a velocity half-line and a time
increment delta,

    indicator error <=C[b^beta+delta^(p/sigma)b^(-p)].

Choosing b=delta^(p/[sigma(beta+p)]) and using the spatial version of
the same split gives the uniform physical modulus

    |C_f,0(t,x)-C_f,0(s,y)|
       <=C[|t-s|^kappa_0+|x-y|^beta],
    kappa_0=min{beta p/(beta+p),
                         beta p/[sigma(beta+p)]}>0.      (BVC13)

Convolution Q_Gamma does not increase the BV norm. This proves BVC13
for every test in that BV unit ball, including h-dependent smooth tests.

At each fixed h, the positive-time original spatial and velocity
marginals are nonatomic. The weighted law n_h is absolutely continuous
with respect to the original phase law at that time, and its weak
continuity follows from the actual finite source count, as in LCF5.
The joint phase CDF is therefore continuous on buffered compact sets.
For smooth f, the exact OCC representative remains
c_f,h=C_f,h composed with G_h. No step-test Lipschitz work or chain rule
is asserted merely from the CDF continuity.

For the LINEAR MBC/OMB positive normal cohorts of mass <=C/h and
integrated physical time/space variation <=C, BVC6 and BVC13 yield

(For this owned-chart application all tests below have support in one
fixed retained velocity-cutoff plateau and vanish at the cemeteries.)

    h integral sup_(||f||infinity+TV(f)<=1, f smooth compact)
                         osc_gamma c_f,h dPi_h
                  <=C[h^kappa_BV+h^kappa_0]+o(1) ->0.      (BVC14)

To check the supremum, for every f its arc oscillation is bounded by
the SAME expression
C[h^kappa_BV+exp(-t_*/h)+(Var t+Var x)^kappa_0].
One can take the supremum before integrating and then apply Jensen
with cohort mass C/h. The chart and the cohorts are the same fixed-h
ones, not separately rebuilt for each test. Genuine first buffer-exit
faces are handled exactly as in LCF6.

Thus merely steepening a uniformly bounded BV velocity test cannot
produce a fixed activation displacement of these entropy CDF potentials.
A test with growing height or growing total variation has an explicit
cost and is outside BVC14. A derivative/source trace remains a distinct
unpaid interface. This result rules out one naive use of h-dependent
tests, while leaving actual even-source communication open.

## Supporting versions

LCF: communication_linear_age_entropy_cdf_limit.md,
1e10d09d9e695c89115054989bf6f36dfe4d8f75, audited in
pairing_audit_linear_age_cdf_limit.md,
895854487ef638fcec8a7cea6306f7f000ac4d80.

PTC: ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, PTC1 and PTC5.
FTC: ../2026-11-02-window/current_small_mark_completion_concentration.md,
d15b87dee21c3c77af26452736516fc0854db66d.

OCC: ../2026-11-02-evening/entropy_owned_chart_compact_entropy_calculus.md,
5697a2620905ca513212dd908f0ba104edf18ed5, especially OCC3--8.
TCM: ../2026-11-02-evening/entropy_two_cemetery_moment_completion.md,
5ff4e90651890ae0ea1c67454246c9ccd6e9ad3d, retaining its full source costs.
OMB: communication_owned_cohort_physical_motion_budget.md,
8ed9f0bf2ccd79ffd62e209a9a79692d24e679c2.
