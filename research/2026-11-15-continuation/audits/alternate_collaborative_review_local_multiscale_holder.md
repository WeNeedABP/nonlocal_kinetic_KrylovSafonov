# Collaborative check of the local multiscale coupling Holder theorem

Date: 2026-11-15 UTC.
Reviewer: /root/independent_route.
Reviewed MCH v2:
notes/uniform_common_reset_couplings_imply_local_holder_estimates.md,
blob f0e1683c88859509978cb1d481220f7410a00d1e.
Version 1, 09bb49916348779c04b53a9ceda92bd6921253c6, was also read
completely before the exterior-essential-norm repair.

Verdict: **CHECKED / NO_GAP_FOUND in the stated CFE proper-class theorem.**

This is a collaborative reconstruction, not a fresh independent audit.
I coauthored KMC, suggested the stagewise individual-Dynkin formulation,
and discussed the source representative and exterior-tail issues with
the author before v2. The fresh whole-note audit is separately assigned
to /root/spatial_trace. I checked the complete frozen v2, not only the
new paragraph.

## 1. Fractional-radius and exit bookkeeping

The endpoint kinetic radius includes the initial free-flight term:
over duration 2r^sigma, the position difference is bounded by
r^(1+sigma)(3+4B). The full original maximal tail gives a
structural beta moment for its normalized ratio, for every
0<beta<min(sigma,1).

The concavity inequality R^alpha-1 <=(alpha/beta)(R^beta-1)
is applied with R>=1. Thus the failure-weighted alpha moment
contracts without any independence of success and displacement.
Alive-next is a subset of the original KMC failure event, even
when a successful complete coupling had a local exit and is
therefore charged as bad. No unproved conditional success
probability after deleting exits is used.

The radius never decreases along alive histories. The contraction
therefore gives both the summable radius moments and P(A_n)<=q^n.
Planned durations rejected by the time precheck are legitimately
included as nonnegative quantities in the duration sum, while
no path beyond the allowed physical strip is simulated. The
radius precheck and time precheck costs follow from these same
moments.

Complete-path velocity increments retain their original marginal
moments under KMC. Subadditivity at alpha<=1 controls their sum
over stages and hence local velocity exits. With total time at
most 1/16 and velocity within 3/4, the position buffer is preserved.
The upper-row bounds retain every large mark and every overshoot.

## 2. Exact conditional representation

At the start of each stage, conditional on the complete joint
past, each INDIVIDUAL newly sampled segment has its genuine
Markov path law for the known duration. Its own exit is a stopping
time in that individual segment filtration. Dynkin can therefore
be applied separately there and the two conditional expectation
identities subtracted.

On continued stages the endpoint difference is precisely the next
starting difference. Good successful stages have equal endpoint
values. Bad stages have the bounded terminal difference, with
each value evaluated at its own exit or segment end. The remaining
unresolved difference tends to zero because P(A_n)<=q^n.
This is a discrete stage-boundary telescoping argument, not
optional stopping in an anticipating joint filtration. No global
coadaptedness or unstated martingale-pasting theorem is needed.

## 3. Essential source norm and merely bounded exterior data

For fixed (t,x), the interior velocity representative of L_q f
is continuous. The small paired part has the local classical
Hessian domination. For the tail, the state-Lipschitz change of
q is integrable away from zero, while the remaining change is
an L1 translation of a fixed integrable tail kernel acting on
bounded exterior receiving data. This does not require exterior
continuity in x or in v.

Fubini then makes the essential source bound valid at all interior
velocities outside one null (t,x) set. CFE/AFC spatial occupation
absolute continuity on a countable positive-age strip cover
removes that set along every individual segment from every
starting point. Its own stopping only restricts the occupation.
This validates the use of the target's ESSENTIAL source norm.

The v2 exterior essential-supremum repair is also exact. A jump
from |v|<3/4 to |y|>=1 has size at least 1/4 and receiving kernel
bounded by C(1+|y|)^(-d-sigma)dy. Its Levy-system measure is
dominated by this velocity density times actual spatial dt
occupation. It therefore ignores the product-null set of exterior
values exceeding the essential supremum. Interior/boundary stops
inside Q use classical continuity. Initial-time jumps have zero
probability.

Finally a local smooth extension across a slightly larger velocity
ball leaves a bounded Borel remainder supported a positive mark
distance away from every live sender. The stopped remainder is
paid exactly by its finite-rate jump compensator, including the
exit-causing jump. This justifies the local Dynkin formula without
an unsupported pointwise approximation of exterior values.

## 4. Unequal times and exact target scope

The preliminary backward segment from the later time has exit
probability O(Delta t) for the fixed interior margins. The stable
maximal moment supplies Delta t^(alpha/sigma) for velocity noise.
For integrated position noise, the exponent
alpha/(1+sigma) combines with its extra Delta t factor to give
the SAME Delta t^(alpha/sigma). Deterministic free flight is
bounded by |Delta x|+|v_1|Delta t.

Consequently alpha_E=alpha/(1+sigma)>0 controls the Euclidean
increments in time, position and velocity. The source integral,
true exit overshoots, and global-in-velocity bounded norm are
retained exactly as in the authoritative target. No derivative
norm or Fourier-library complexity enters the final constant.

The theorem still has its explicit fixed Fourier-envelope and
structural small-contrast hypotheses. It uses the original
realizing row directly and does not assign GSM's nonlinear folded
selector to this class. Thus it is a complete proper-class
resolution, not a resolution of the unrestricted target.

This new review was saved directly through the GitHub connector
after executor access became unavailable.
