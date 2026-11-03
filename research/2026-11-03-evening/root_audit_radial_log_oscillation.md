# Independent reconstruction of radial logarithmic oscillation decay

Date: 3 November 2026. Reviewer: `/root`.
Candidate: `counter_radial_log_oscillation_decay.md`, exact Git blob
`fecc4cae53cb914e80513615b27ab8f5ce1e0007`.
Dependency: LOG, `4b93ff0dbfb766990d28cbdd9ac4a773b9bf067c`, separately
audited by `/root/communication` in `comm_audit_log_overshoot.md`,
blob `c381a7aac898460a6f48e154e740adeef2e6d325`.

**Verdict: NO_GAP_FOUND for the precise center-oscillation theorem.**
I read all of ROD1--7 and LOG1--7 and reconstructed the application.
The underlying radial renewal idea was discussed between author and
root before the completed candidate; this is an independent written
proof reconstruction, not an independent discovery. No theorem for
arbitrary kinetic profiles or microscopic neighboring radii is inferred.

## 1. Finite-domain reward comparison

The actual auxiliary chain decreases. Thus although its bookkeeping
layer NL may exceed the upper equation endpoint T, every physical
state visited from either starting point remains below its own
initial point, hence below T. At a nontrivial layer crossing its
distance to the next lower level is at most L. LOG's finite expected
crossing time pays the source reward by
H_L[B exp(-gamma(j-1)L)+e_epsilon]. If an overshoot already passes
the next level, the physical point is unchanged and its reward is
exactly zero.

Dynkin's sign is correct: terminal expectation equals initial value
plus the accumulated generator, so initial value equals terminal
expectation minus the reward. Bounded u, finite expected crossing
time, and bounded generator on the visited interval justify the
unbounded stopping-time limit for the finite-rate chain. Both copies
use one common sequence of future kernels. Once coupled, their
physical positions and deterministic expected rewards agree, so all
subsequent differences cancel.

The failure probability before crossing layer j is bounded by
C kappa^(-(N-j)); failure at the terminal level is C kappa^(-N).
This gives exactly ROD8. Taking beta below both gamma and
log(kappa)/L bounds the geometric source convolution by C exp(-beta NL).
The truncated small-jump error has a uniformly summable coefficient.
Only after fixing the smooth u and finite domain does epsilon tend
to zero. Its individual derivative disappears; no infinite-activity
law or coefficient convergence is used. A finite chain of points
spaced by L proves the interval oscillation estimate by another
geometric sum.

## 2. The receiving Jacobian and uniform kernel bounds

Writing h=a^2, v=|y|^2, and Delta=(h+v)^q-h^q gives

    v(h+v)^(q-1) <= Delta <= q v(h+v)^(q-1).

The exact change tau=log(Phi_a) has
W_a=exp(2q tau)(h+v)^(1-q)v^(-(sigma+2)/2). On tau<=1,
Delta is comparable to tau, and h+v is uniformly bounded, so v>=c tau
and W_a is comparable to tau^(-1)v^(-sigma/2). This proves the
claimed uniform upper tau^(-1-sigma/2). For tau>=1 the exact formula
gives W_a comparable to exp(-sigma tau), uniformly in a in [0,1].
The angular integration contributes |S^(d-1)| and introduces no
dimension-dependent change to these exponents. Thus the LOG small
order sigma/2 is strictly less than one at every target stable order.

## 3. Actual exterior, essential forcing and scalar row selection

Every radius in [r,R0] is attained at the stated zero-velocity source
inside B1. The cutoff radial extension is therefore bounded by M.
The radial coordinate is 1-Lipschitz in velocity, so from a source
rho<=R0/4 any receiver on which that extension can differ from the
actual profile has |w|>=R0/4. Its complete tail contribution is at
most C Lambda M R0^(-sigma); no exterior is discarded.

At v=0 the stationary material derivative is zero. The candidate's
globally bounded smooth profile makes its full extremal expressions
continuous, using local Hessian bounds and dominated far tails.
Consequently the a.e. inequalities supplied by the essential forcing
bound extend to these actual sources. This use of global smoothness
is part of the proper-class statement; it does not silently regularize
an arbitrary merely measurable exterior.

Stable rescaling contributes rho^(-sigma), giving exactly ROD15.
The interval between the two scalar extremal responses intersects
the allowed source interval. Projection of zero onto that interval
and convex interpolation of its two sign-extremizing rows gives a
Borel row with the required exact generator action. The zero
denominator cases are correct, including lambda=Lambda with a
possibly nonzero common response. This auxiliary row need not
equal the original angular row; only its action on this one
function is used, as the argument explicitly states.

## 4. Conclusion and scope

The change z=log((R0/4)/rho) sends [r,R] precisely to [Z,T]. The
logarithmic estimate gives osc_[r,R] b_r<=C(M+H)R^beta with structural
constants independent of the shape or its derivatives. For r=0,
apply the same proof on each fixed finite log interval before taking
its endpoint to infinity; the uniform interval oscillation makes
b(rho) Cauchy and gives its center power modulus.

For r>0 this is uniform oscillation of an entire radial core. It
does not bound two radii separated by a distance arbitrarily smaller
than their own radius. The candidate correctly leaves that local
regularity obligation open. The unregularized center exponent in
ordinary phase distance is beta/(1+sigma). The unrestricted target
remains unresolved.

## 5. Source-interface correction and current audited version

The source is now `448a269d0aace82a09f6cbe42baa3e112890bd2c`.
Its ROD5 explicitly truncates the TRUE tail before extending the essential
source inequalities to the actual zero-velocity sources. Only local
classical regularity and a local velocity-Hessian bound are used for the
retained inner extremals. The bounded auxiliary radial lift then restores
the complete tail, paying C Lambda M R0^(-sigma) on each side. This gives
exactly the source B already used in ROD15.

I independently inspected this replacement. It corrects and supersedes
the full-extremal continuity wording in section 3 above: an arbitrary
bounded true exterior need not be continuous in x, and no such continuity
is required in the current proof. The NO_GAP_FOUND conclusion applies to
this localized current version. The logarithmic renewal calculation and
all its stated constants and limits are unchanged. The companion scope
note RSP uses the same localization before invoking inherited PSH.
