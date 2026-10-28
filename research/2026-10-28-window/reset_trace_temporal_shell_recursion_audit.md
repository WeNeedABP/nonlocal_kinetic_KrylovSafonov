# Independent audit of temporal shell response and the actual lacunary recursion

Date: 2026-10-28. Reviewer: `/root/reset_trace`, a separate worker from
the author `/root/counterexample_probe`. Verdict: **NO_GAP_FOUND within
the stated auxiliary scope**. This is not a resolution of the unrestricted
kinetic Holder target.

Frozen sources:

- `counterexample_probe_temporal_shell_entropy_response.md` (TSR),
  blob `8a3b85abace47cb09e57420bfe4725c7c62e374e`.
- `counterexample_probe_lacunary_actual_response_recursion.md` (LAR),
  blob `99ad31d83f15277288aac5291f0271171cd9bf5d`.

I reconstructed both arguments, including all entropy and actual-law
interfaces. The Euclidean-to-torus entropy passage in TSR5 and the
distinction between finite-head Borel passage and infinite Borel
identification were supplied in discussion by this reviewer; those
pieces are audited here but are not represented as independently
discovered by the author. The pre-existing EAD phase entropy theorem
is an explicitly retained input, separately audited in its own files.

## 1. The causal operator estimates

The half-centered velocity difference commutes through the additive
free semigroup as the spatial shift `s w`, with the entire signed source
retained. The projected density has stable time parameter proportional
to `s^(sigma+1)`. Gaussian subordination gives the Hessian L1 bound
`C tau^(-2/sigma)`, so the difference kernel is bounded in L1 by

    C min(1, |w|^2 s^(-2/sigma)).

Its integral over all positive physical lags is `C|w|^sigma` precisely
because `sigma<2`. The normalization of the half difference only changes
constants. Periodization does not enlarge the L1 estimate. Thus TSR1.2
is valid without an OU drift or a velocity moment assumption.

For the L2 estimate, on a nonzero torus mode `n`, set `N=|n|>=1` and
`h=N^(1/(sigma+1))`. The change of variable `u=Ns` gives

    ||K_(N,w)||_2 <= C N^-1 h^(1/2) min((h/m)^2,1).

The temporal-frequency multiplier has modulus one and creates no loss.
After multiplication by `m^sigma`, optimization over `h>=1` gives
`m^-1/2` for `sigma<=3/2` and `m^(sigma-2)` for `sigma>=3/2`.
At equality both give `m^-1/2`; there is no logarithm. The zero spatial
mode vanishes. The lower bound `N>=1` is part of the torus setup and
must not be silently discarded in a Euclidean extrapolation.

The Fourier-ray restriction in higher dimension is legitimate: integrate
the physical velocity source over the hyperplane perpendicular to `n`;
fiber Cauchy--Schwarz bounds its L2 norm by the weighted source norm
times the square root of the bounded one-dimensional marginal of `pi`.
One-dimensional Plancherel controls its Fourier transform on the ray.
Full time/space Plancherel then proves TSR1.3. This does not evaluate an
arbitrary unweighted higher-dimensional L2 Fourier transform on a ray.

## 2. Actual sources and the entropy interpolation

For an even finite-shell multiplier the exact forward perturbation is
`int D_w[B_w rho] nu(dw)`. Increment differentiation acts on the whole
product. Consequently TSR4 applies to the actual density, including
arbitrary dependence of B on time, phase, and increment.

For `u=rho/pi`, truncation at `u=L` gives low weighted L2 norm at most
`||B|| sqrt(LT)` and high L1 mass at most `||B|| E_T/log L`.
The shell mass cancels the `m^-sigma` in the L2 bound, while
`int_shell |w|^sigma nu(dw)` is a fixed constant in the L1 bound.
Restriction to output times `[0,T]` contributes `sqrt(T)` in the
L2-to-L1 step. Thus the low term is correctly `T e_sigma(m) sqrt(L)`.
Taking `L=e_sigma(m)^-1` gives TSR4.2 with denominator comparable to
`log m`. There is no hidden L2 assumption on rho.

Every finite-head kernel has an actual finite-proposal construction:
use the additive density a0 outside the active shell union and lambda
inside it, and interlace its paths with the bounded finite nonnegative
remainder. Borel acceptance is allowed. Evenness preserves zero
symmetric truncation drift. The finite active union has finite Levy
mass, although its mass can be large; no uniform-in-head bound on that
mass is claimed.

EAD applies with constant factor a0 and remainder supported on the
active shells. Disjointness makes the actual squared critical remainder
budget at most `C T B_*^2 N`. Each fixed-width shell contributes the same
logarithmic integral. This gives a bound growing like `1+N`, not a bound
uniform in the number of shells.

The torus interface is valid as written. Lift the initial uniform
position to a compact cell and integrate the same velocity path on
Euclidean space. For `beta<min(1,beta0,sigma)`, stable upper bounds give
uniform beta moments of the lifted position and velocity. EAD supplies
Euclidean positive entropy. Compare with the integrable reference whose
cell weights are proportional to `(1+|k|)^(-d-beta)` and whose velocity
factor is pi. Its negative log is paid by those moments. Projection
modulo the torus maps this reference to Haar times pi, and Jensen/data
processing decreases `D(actual || reference)`. The negative part of
`u log u` is at most `1/e` under a probability reference at each time.
Therefore the torus positive relative entropy is indeed `C_T(1+N)`.

Finally, the finite-annulus signed source has finite total variation on
every bounded time interval. Testing against the free backward semigroup
gives the measure-level Duhamel identity before any density assertion.
Uniform initial position makes the free projected baseline identically
one. EAD and the response estimates then give TSR5.2--5.3. This is an
occupation estimate, with no fixed-terminal conclusion.

## 3. Fixed-head Borel stability and response compactness

Uniform stable upper characteristics give compact containment, a beta
moment of the velocity supremum, and Aldous increment control, by the
usual compensated-small/finite-large jump split. They also exclude
deterministic-time jumps in subsequential limits. Position paths are
continuous integrals with modulus bounded by the velocity supremum.
For a smooth compact phase test, evenness bounds the new-shell generator
error by `C ||D_v^2 phi|| m^(sigma-2)`, uniformly over its Borel multiplier.

At a FIXED total head length the entropy bound is uniform over the new
scale and multiplier. Its truncation inequality is

    int |g| dmu <= L int |g| dQ + ||g||_infinity C_N/log L.

Approximate the bounded Borel old generator test in L1(Q) by uniformly
bounded continuous functions. This inequality pays all approximation
errors uniformly, including errors multiplied by a bounded past cylinder
factor. Relative entropy lower semicontinuity gives the same payment for
the limit occupation. Continuous time-integral tests pass under cadlag
convergence; cylinder times are chosen among the deterministic continuity
times. Removing approximants identifies the old Borel martingale problem.

The finite old problem is well posed: the additive baseline plus bounded
finite positive perturbation has an interlacing construction. The
backward additive semigroup test gives the bounded-perturbation Volterra
formula; total-variation Gronwall gives marginal uniqueness, and
conditional restarting gives path-law uniqueness. This does not require
a uniqueness theorem for a general infinite-activity measurable kernel.
Tightness and uniqueness make convergence uniform over all new blocks by
the stated contradiction argument.

For a fixed Borel old response, continuous approximation is performed in
the product reference `Q times |w|^sigma nu|_E`. Its density is the same
u independent of w, so the fixed entropy truncation remains applicable.
TSR1.2 pays the output error by exactly this weighted product L1 error.
For a continuous approximant, remove lags below delta at cost
`C nu(E) T delta`, then remove the uniformly tight velocity tails. The
remaining compact-source, positive-lag kernel is continuous; a continuous
lag cutoff at the causal diagonal ensures continuity across source time
equal to target time. Uniform continuity and a finite target net turn
weak source convergence into uniform target convergence. Removing the
cutoffs proves strong spatial-time L1 convergence. No source-density
convergence, or convergence of entropy values, is used.

## 4. The recursion, infinite scope, and overlap

Subtracting the two exact Duhamel identities retains ALL old terms:

    sum_(j<N) R_Ej[B_j(rho_N-rho_(N-1))] + R_EN[B_N rho_N].

The first sum has a qualitative modulus tending to zero uniformly over
the new block by the preceding fixed-head arguments. The second costs
`C_T[sqrt(e_sigma(m_N))+(1+N)/log m_N]`. Both payments can be made smaller
than their prescribed halves of epsilon_N before choosing B_N. Constants
in the old modulus may depend on the old coefficients and head length.
There is no unproved interchange with an infinite-head entropy bound.

The resulting spatial occupations are Cauchy in L1. Every weak path limit
has this same spatial occupation by testing against continuous bounded
time/position functions. Thus its spatial occupation is absolutely
continuous even if the specified infinite coefficient has not yet been
identified.

For that further identification, the frozen LAR5 assumes base continuity
of each old block uniformly on compacts over its shell. The summable tail
`sum m_j^(sigma-2)` then makes the full generator a uniform limit on
compact smooth tests of continuous finite-head generators. Martingale
passage and localized coordinate/exponential tests identify the specified
infinite jump characteristics. No uniqueness of this infinite problem
is asserted. For unrestricted Borel velocity dependence, the growing
entropy bound does NOT pay passage through a fixed Borel old block as
N tends to infinity; the manuscript correctly leaves that interface open.

For two normalized tagged populations of occupation mass T, each within
delta of one in L1, the overlap is at least `T-delta`. The common schedule
can pay both old moduli at each finite stage. This excludes the stated
sufficiently separated construction of mutually singular spatial
occupations, including when the two coefficient choices differ by tag.
It does not prove overlap for arbitrary infinite-shell laws.

Finally, LAR6 correctly identifies an estimate limitation: geometric
shell schedules keep `(1+N)/log m_N` of constant order, and filling every
logarithmic gap makes the EAD budget grow at the same rate as the entropy
denominator. Neither observation constructs a bad law. The results leave
the unrestricted exact target, arbitrary dense-scale accumulation, and
general Borel infinite-coefficient identification unresolved.
