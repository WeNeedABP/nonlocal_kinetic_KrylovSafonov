# Audit of fixed-inflow kinetic outflow concentration

Date: 2026-10-26.

## Required audit record

**CANDIDATE_VERSION:** `boundary_exit_uniform_integrability_obstruction_20261026b.md`,
Git blob `0fd0fd2514a5b94ac9bf6fca83529fe8536c0f0e`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate LLM reviewer
`/root/entropy_flux/boundary_injection_audit`, assigned by `/root/entropy_flux`.
The reviewer read the complete candidate and the complete supplied
`invariant_measure_probe.md`, reconstructing its process construction,
uniform reset, Fourier/two-scale argument and IM2 moment estimate. The exact
target and procedure had been read during the preceding auxiliary audit.
No prior audit file was consulted. Status/verdict labels present in the
source document were disregarded as evidence. A supporting child,
`/root/entropy_flux/boundary_injection_audit/exit_timechange_check`, directly
checked BEO2--4 assuming BEO1 and found no material gap. That child inherited
the parent context; its contribution is supporting scrutiny, not a
fresh-context independence claim. This is written mathematical review, not
formal verification or human-expert certification.

The first materialized IM source had hash
`bd1463920a21a6f245ddf3c9b167cb5a94b6b4b1`. The parent identified and removed
one extra trailing newline, restoring the requested frozen bytes. At the
observed timestamp 2026-10-26T19:17:36Z the reviewer verified both the candidate
hash above and the exact IM source hash
`f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`. The mathematical contents did not
change during this correction.

**SCOPE_CHECKED_AND_NOT_CHECKED:** IM1--2 as inputs to BEO1, and the new
fixed-initial-density, microscale-mixing, kinetic time-change and boundary
outflow conclusions BEO2--4. IM1's separate entropy-growth result is not
needed, although its two-scale proof is needed and was checked. IM3's
concentrated-initial-data result is not used. No target regularity theorem,
irregular solution, or complete counterexample to the Holder target is
established here. The candidate's incidental statement about previously
available backward regularity results is not needed or certified by this
audit.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material mathematical gap found. The exact fixed ellipticity
pair exhibited is `(lambda0/8, Lambda0)`, for fixed `0<lambda0<Lambda0`.
The construction does not assert failure for every prescribed near-one
ellipticity ratio or for the constant-kernel case. The displayed boundary
intensity is smooth in velocity and has a time indicator. A fixed smooth
time bump gives the fully time-smooth variant by the same argument, as
explained below. These are scope clarifications, not defects in BEO1--4.

## Exact auxiliary conclusion

For each fixed sigma in (0,2) and fixed strict pair lambda0<Lambda0, the
construction produces one fixed positive width L, one fixed bounded smooth
initial velocity density H0, one fixed bounded boundary injection intensity,
and a sequence of actual original increment-even kernels satisfying one
fixed stable ellipticity tuple. Their total left-exit measures have densities
on a common bounded time-velocity region, but these densities are not
uniformly integrable relative to Lebesgue measure.

The width, inflow, and ellipticity constants do not change with N. Only the
finite shell frequencies, microperiod epsilon_N, kernel and concentrating
velocity set change. This disproves a generic parameter-only outflow UI
estimate even if its constants may depend on this fixed positive width and
fixed inflow. It does not produce a nonregular backward solution.

## Reconstruction of the invariant input

The disjoint shell condition n_(j+1)>2n_j ensures that at most one cosine
perturbation is active at any increment. Thus lambda0<=b_N<=Lambda0 and
increment evenness hold everywhere, with all shells in |w|<2. Each finite
list has a positive smallest shell radius r. Below r the process is an
additive symmetric small-jump Levy process; above r there is a finite
dominating proposal measure with state-dependent acceptance. This constructs
the real process globally for each N. Large rates may depend on N, but are
finite; no uniform finite-activity assertion is required.

On the circle the integrated coefficients are continuous in the base
variable. The construction therefore gives a Feller process. Averaging its
laws and using compactness gives an invariant probability. There is a
state-independent increment channel of density

    c = a0 (4 pi)^(-1-sigma)

on [2 pi,4 pi), outside every selected shell. Modulo 2 pi, a uniform
increment over that interval gives a uniform destination from every initial
phase. Its rate is gamma=2 pi c. Subtracting this finite channel leaves a
nonnegative kernel. Using common reset times and common destination phases
couples two circle copies after their first reset. Once equal, the same
additive paths and proposal/acceptance marks keep their phases equal.
Consequently, with the candidate's total-variation convention,

    ||xi P_t^N-mu_N||TV <= 2 exp(-gamma t)

for every initial circle probability, uniformly in N and all frequencies.
The reserved channel need not be even; the complete original kernel is
even and its generator is unchanged by this decomposition.

The Fourier identities are valid on smooth periodic tests. Their fixed-list
bounded shell multipliers bootstrap invariant Fourier coefficients to decay
faster than every power, proving a smooth invariant density. The invariant
measure is characterized by these identities: Fejer approximation gives a
core for the additive convolution generator, and the remaining finite-rate
operator is bounded. Annihilation on trigonometric polynomials therefore
extends to the generator domain and implies invariance.

To check the load-bearing two-scale step, keep the old list fixed and add
one frequency n tending to infinity. At a fixed test frequency k, the new
shell multiplier is O(k^2 n^(sigma-2)), which tends to zero. Thus any lifted
limit has the old invariant measure as its first marginal. At test frequency
k+ell n, divide stationarity by n^sigma. The old shell terms vanish because
their multipliers are bounded. The surviving relation is the microscopic
generator equation in the second variable, weighted by each first-variable
Fourier test. Disintegration and countability of the second-variable tests
then force almost every conditional measure to be the unique microscopic
invariant measure pi. This proves the product limit used in IM2 without
passing to an infinite shell generator.

For psi=-cos, the microscopic bias is

    m0 = [e q(1)/(2 a0 c_sigma)] (1 + integral cos(2y) d pi) > 0.

The last strict inequality follows because equality would concentrate the
smooth probability density on the finite zero set of 1+cos(2y). For each
fixed final N, the product limit permits all the finitely many moment
conditions with eta=N^(-2). Their accumulated first-moment errors are at
most N eta, and the off-diagonal centered second-moment errors are at most
5 N eta. Hence, for S_N=N^(-1) sum psi(n_i v),

    integral (S_N-m0)^2 d mu_N <= 4/N + 5 N eta = 9/N.

Chebyshev gives mu_N{S_N>m0/2}>=1-36/(m0^2 N). Distinct integer cosine
frequencies are orthogonal under Haar measure, giving
H{S_N>m0/2}<=2/(m0^2 N). This proves exactly BEO1.1, including its constants
and the permission to choose a different finite list for each final N.

## Most fragile new step: phase mixing and literal kinetic exit

Let epsilon=epsilon_N. Applying the scaled real generator to phi(v/epsilon)
and substituting w=epsilon z gives exactly

    L_(N,epsilon)[phi(./epsilon)](v)
       = epsilon^(-sigma) (L_N phi)(v/epsilon).

The complete scaled kernel is even and retains the same stable bounds.
Its projection modulo 2 pi epsilon therefore has the stated circle law at
time s epsilon^(-sigma). Uniform reset mixing applies to the arbitrary
initial phase distribution induced by the fixed H0; no stationary initial
bias is inserted.

Let d be the fixed distance from supp H0 to J^c. Split real increments at
d/2. Larger jumps have probability at most C L by their stable upper rate.
The smaller compensated jumps have zero drift by the full increment
evenness and bracket at most

    Lambda0 L integral_(|w|<=d/2) w^2 |w|^(-1-sigma) dw.

The L2 maximal inequality bounds displacement of size d by another C L.
This proves BEO2.3 uniformly in N, epsilon and every frequency, despite
the arbitrarily rapid microscopic phase dynamics. It uses the complete
original compensator, not a separate zero-drift claim for the reset channel.

Choose the fixed L with C0 L<=1/8 and L<1/64. The two further errors are
each at most 1/16 for the selected large N and sufficiently small epsilon_N.
The union bound then gives

    P(tau_J>L, Z_L/epsilon_N mod 2 pi in E_N) >= 3/4,

up to immaterial endpoint-null distinctions. In particular this is a
concentration statement from a single fixed smooth H0, not IM3's varying
concentrated initial distributions. At most two partial microperiods give

    |A_N| <= |J| H(E_N) + 4 pi epsilon_N <= C/N.

Next fix the positive smooth bounded a, equal to v on a neighborhood of
the closure of J. The clock B(s)=integral_0^s 1/a(Z_q) dq is continuous,
strictly increasing and bi-Lipschitz. Its inverse A(t) is a bounded stopping
time on every bounded physical-time interval. Time-changing the original
test martingale and changing variables shows that U_t=Z_(A(t)) has generator
a(v)L_(N,epsilon). There is no derivative of a and no extra transport or
compensation drift. This verifies the actual original kernel K_N.

Before velocity exit from J, a(Z_s)=Z_s>0. Therefore

    integral_0^t U_r dr = integral_0^(A(t)) Z_s/a(Z_s) ds = A(t).

The literal kinetic trajectory launched at X_0=L is X_t=L-A(t). It enters
the tube immediately, cannot return to its right endpoint before velocity
exit, and reaches its left endpoint exactly when the spatial clock reaches
s=L. On survival through L the delay is B(L), the exit mark is Z_L, and

    (8/5)L <= B(L) <= 4L.

A velocity exit before that time kills the receiver and is kept as a
separate terminal channel. A deterministic-time jump at spatial-clock L
has probability zero; endpoint boundary coincidences also carry no mass
because Z_L has a density. Thus no terminal convention can remove the
positive left-exit mass supplied above.

The final kernels are globally defined, measurable, increment-even and
independent of time and position. Since 1/8<=a<=1, they satisfy the fixed
displayed bounds lambda0/8 and Lambda0 on all real velocities, hence on
the target's admitted states.

## Joint density and the failure of UI

The density claim does not require a uniform heat-kernel estimate. H0 is
absolutely continuous. Between the finite proposed large jumps, additive
convolution preserves absolute continuity. Conditional on proposal times,
increments and acceptance uniforms, each proposal maps the current velocity
either to itself or to its translate by the proposed increment on measurable
subsets. The preimage of a Lebesgue-null set under this piecewise translation
is null, so absolute continuity is preserved. Induction over the finitely
many proposals proves that Z_L has a density for each fixed N and epsilon_N.
The surviving endpoint sublaw is dominated by this density law.

Let F be the event of surviving in J to spatial clock L. For the displayed
time-homogeneous injection and any nonnegative measurable Phi, the exit
measure has the representation

    integral Phi d N_N
      = E[1_F integral_0^T0 Phi(r+B(L), Z_L) dr]
      <= E integral_R Phi(t,Z_L) dt.

This proves absolute continuity jointly in time and velocity even though
the single-launch pair (B(L),Z_L) need not have a joint density. It also
shows why no independence between the delay and the exit mark is needed.
Launch-time integration is independent and the dynamics is time homogeneous.

The event in BEO2.4 yields

    N_N([0,T0+4L] x A_N) >= 3 T0/4,
    |[0,T0+4L] x A_N| -> 0,
    N_N(total) <= T0.

The densities are supported on one fixed finite-measure region. The first
two inequalities contradict uniform absolute continuity of their integrals,
and hence uniform integrability. Holder's inequality rules out a uniform
Lp bound for any p>1. A fixed positive superlinear density-functional bound
would also imply UI by splitting the integrals above a large density
threshold; it is therefore excluded. A uniform pointwise domination is a
still stronger excluded estimate. Dependence on the fixed L cannot repair
these contradictions because L does not vary in the sequence.

For a completely time-smooth boundary inflow, choose one nonnegative smooth
function g compactly supported in (0,T0), with positive integral G, and use
beta(r,u)=g(r)H0(u). The preceding representation has g(r) inserted. Its
right side is bounded by ||g||_infinity times dt times the law of Z_L, and
the concentrating mass lower bound becomes 3G/4. Thus the same obstruction
also holds with a fixed smooth time-and-velocity intensity. This is an
immediate strengthening of the displayed construction, not a needed repair.

Finally T0+4L<3/16 and t_star=3/4 keep physical times strictly inside
(1/2,1); the spatial tube and alive receiving velocities are compactly
inside the target geometry. The construction never specifies artificial
exterior solution values and never constructs a candidate solution f.
Its implication is limited to generic receiver-law estimates.

## Files and verification limits

The candidate and input hashes recorded above were verified. The candidate,
IM source, checkpoint, SUMMARY and README were not edited by this reviewer.
Only this separate audit file was written; no commit or push was made.
No external theorem lookup, computation experiment or formal proof assistant
was used. The supporting child check confirmed the generator scaling,
confinement estimate, exact kinetic time change and launch-time density
argument, with the same ellipticity and time-smoothness scope qualifications.
