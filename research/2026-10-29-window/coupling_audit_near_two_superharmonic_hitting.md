# Independent audit of the near-two stable superharmonic and hitting theorem

Date: 2026-10-29. Reviewer: `/root/coupling`.

**Verdict: NO_GAP_FOUND within NSH1--8's stated scope.** This is an
internal mathematical audit. It does not make F_sigma a classical
solution at the phase origin and does not settle the Holder target.

## ANH1. Exact sources

Candidate read in full:

- `root_near_two_stable_superharmonic_hitting.md`, Git blob
  `b4e632ad4d44aa79df0b848454f879555fac5855`.

The exact NSA source was reread in full:

- `coupling_nonlocal_adjoint_non_l2_stationary_density.md`, Git blob
  `292227a25792001eea041490b653049cc5182ca5`.

The reviewer had independently derived the local quadrature, its
tail constants, and the strict concave-power profile in LHH/HSP:

- LHH blob `8b6d92dc0c40aa7438c561655c2caec07efb39fd`;
- HSP blob `a339148d39f3ab6fa692fca6f2f86d726425fbe6`.

The full growing-power fractional-tail calculation was independently
frozen before this audit in
`coupling_fractional_growing_power_tail_control.md`, Git blob
`012d78dd14b9f3d093031b19f5fa326c294cb749` (FGT). It reconstructs
NSH3 without replacing receiving tails by a local approximation.

## ANH2. Coefficient convergence and the angular layer

NSA's weighted integral construction gives compact uniform convergence
of phi_sigma to the local phi away from zero, including across the
moving second-derivative junction of g. The coefficient itself is
continuous at that junction. Uniform positive lower profile bounds
permit division. At zero the limit phi can have unequal one-sided
traces, so NSH correctly does not claim uniform coefficient convergence
there.

On tails, NSA11 gives relative profile errors of order
|z|^(-(sigma+2-gamma)), uniformly near two. Translation of g changes
its relative tail by O(1/|z|). The common tail coefficient and the
numerator tail constants converge to their local values. These facts
give exactly NSH2.1 and its prescribed order of choices: first take
the angular radius large, then take sigma close to two. No coefficient
derivative bound is required.

Near zero, HSP gives K''(0)<0. Compact convergence of L_sigma K then
makes its collision term uniformly negative on a small fixed interval.
Uniform positivity of a_ang,sigma suffices there; the transport term
is O(|z|). Thus the nonuniform angular coefficient layer is handled
without an invalid continuity assumption.

## ANH3. Full fractional tails and the strict sign

The power constant satisfies c(q,sigma)=q(q-1)+O(2-sigma), hence is
strictly negative near two. For E=K-C_0|z|^q, the tail Hessian handles
marks smaller than |z|/2. The remaining receiving integral is bounded
by (2-sigma)|z|^(-1-sigma)||E||_1. This is the correct order for
imports from the compact angular core, and E is locally integrable
despite the subtracted power's cusp. The resulting error is exactly
the one displayed in NSH3.2/FGT1.1.

After factoring C_0 a_0(z)|z|^(q-sigma), the positive transport
contribution contains |z|^(sigma-2)<=1 on either large tail. The
limiting worst-case coefficient is

    q(q-1)+theta kappa(1-kappa)
                  =-theta(1-theta)kappa^2<0.

The signs of D'_+ and D'_- give positive transport on BOTH tails;
NSH does not inadvertently reverse the negative-end sign. The
fractional remainder, transport remainder, and coefficient-tail
errors can all be made smaller than this strict margin in the stated
order. Compact angular sets away from zero are handled by ordinary
uniform convergence, and ANH2 handles the remaining interval. This
proves the global weighted inequality NSH1.4.

## ANH4. Phase scaling and axis regularity

For x!=0, reflection and stable scaling give exactly the factor
|x|^((q-sigma)/(1+sigma)) multiplying the angular operator. The
tail correction has power |z|^(q-3), so in phase coordinates it is
O(|x|^(3/(1+sigma))|v|^(q-3)). Since sigma<2, its first spatial
derivative tends to zero at x=0 for v!=0. The differentiated angular
tails also give continuous first and second velocity derivatives
there. Thus the required C1_x C2_v regularity off the phase origin
and the homogeneous derivative bounds are valid.

At x=0 the entire velocity row is C_0|v|^q. Its exact fractional
collision term is negative by the power-constant calculation, while
the transport derivative is zero. Consequently arbitrary admissible
axis values of a_sigma preserve the inequality. The phase origin
itself is excluded from this classical generator assertion.

## ANH5. Stopping with exit overshoots retained

For a fixed positive inner level and finite outer level, choose
0<=G<=F equal to F on a neighborhood of the whole stopped annulus,
with a smaller inner cutoff and a larger outer cutoff. At a departure
inside the annulus both the transport derivative and departure value
are unchanged; lowering receiving values can only lower the full
nonlocal generator. Hence A G<=A F there.

The bounded-test martingale identity therefore gives the strict
negative drift integral plus a nonnegative terminal expectation.
When the cutoffs are removed, pointwise convergence and Fatou give
NSH6.1. No exit overshoot was discarded, and no unjustified uniform
integrability or singular origin Ito formula was used. The radius
upper bound before outer exit turns the negative-power drift into
the stated finite expected stopping-time bound. At an outer exit,
F is at least the outer level, giving the displayed exit probability
bound even when the velocity overshoots by a jump.

## ANH6. Accumulating inner hits are actual origin hits

The inner hitting times are increasing as their levels decrease.
The uniform expected bound makes their limit finite on the event
of reaching every inner level before the outer exit. If they become
constant, their values already force F(Z_S)=0. Otherwise cadlag
paths give the phase origin as the left limit at S.

For a fixed positive jump threshold, the jump count has bounded
predictable intensity. On bounded horizons the stochastic interval
(S_n,S] is predictable, and compensation gives

    E N_h((S_n,S])<=C_h E(S-S_n)->0.

One applies this to the stopping times themselves, without inserting
the future event of all inner hits into a compensator. Truncating
S_n,S at deterministic horizons justifies localization on the full
probability space. On the event where all S_n<S, a jump at S would
be counted in every such interval; hence no positive-size jump occurs
there. Taking countably many thresholds excludes every velocity jump.
The left-limit origin is therefore the actual state at S, and cannot
coincide with an outer exit.

For a finite horizon, the same argument is applied to the decreasing
events that each inner level is hit before both the outer exit and
the terminal time. Their probabilities have NSH7.1's common lower
bound, by the exit probability and expected-time estimates. Passing
to their intersection gives the claimed finite-horizon hitting
probability. No continuation beyond the available horizon is assumed.

## ANH7. Audited scope

At every fixed order in the sufficiently short near-two interval,
the coefficient is exactly NSA's autonomous scalar coefficient and
the physical stable constants remain positive and finite. The proof
uses the local profile only to construct a comparison function; its
final generator and all receiving tails are genuinely nonlocal.

The theorem establishes a positive superharmonic function and actual
origin hitting. A finite marginal lower-density law and the cutoff
clock composition are separate inputs. No weak uniqueness, strong
Markov property, excursion process, classical counterexample, or
failure of the exact Holder estimate is inferred here.
