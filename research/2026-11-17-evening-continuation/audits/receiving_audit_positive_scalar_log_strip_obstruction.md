# Independent audit of the positive scalar-potential log-strip obstruction

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **PSO28-AUDIT**, version 1.
Verdict: **NO_GAP_FOUND** in the written local all-gradient / all-pairs
pointwise scope. No integrated or native impossibility is inferred.

## Frozen source

Audited `notes/product_positive_scalar_potential_log_density_strip_obstruction.md`,
PSO28 v1, blob `0adc1c3371edbed97c45bb8f7a1e1aeb380d6795`.
The CSP28 v2 Hessian and BPF16--17 current were independently read
in the EWR/CSE work and reconstructed again at this use-point.

## 1. Shannon current and general scalar potential

With fixed conditional coefficients A0,A1 and common copy rate
theta, the exact copy-minus-physical quadratic is

    J/P=-Delta g v-[(u A0+(1-u)A1-theta)/U]v^2.

For Q=P phi(log P,u), differentiating along affine color-density
directions gives the Hessian quadratic

    P[(phi_s+phi_ss)g^2+2phi_su g v+phi_uu v^2].

The terms containing phi_u cancel because the posterior has
second affine derivative -2gv. This verifies the signs and
cross coefficient in the necessary PSD matrix PSO4.

The proposed inequality is explicitly pointwise for ALL g,v.
It therefore really is equivalent to the PSD condition; no
integrated sign has been substituted for it.

## 2. Angular and radial uniform bounds

The angular diagonal condition implies phi_uu>=-c(u).
The displayed F satisfies -F''=c exactly:
its two terms contribute (A1-theta)/u and
(A0-theta)/(1-u). Thus phi-F is convex with zero endpoint
values, giving 0<=phi<=F. The upper bound is structural and
does not depend on the strip or the proposed potential.

On the larger interior posterior interval the same lower
second-derivative bound, together with bounded phi, bounds
both one-sided slopes. The fixed-length Taylor inequalities
therefore give a structural bound on phi_u on U0.

The radial condition is (e^s phi_s)'>=0. Its forward and
backward integrated inequalities have the correct direction
even if phi_s is negative. Bounded phi then bounds phi_s
above and below on the interior strip. If an endpoint
calculation reaches the open s-strip boundary, integrate
first a little inside it and pass the bounded inequality
to the limit; no s-boundary continuity assumption is needed.

Consequently the integral of a=phi_s+phi_ss is a difference
of bounded endpoint quantities, hence O(1), while the
integral of b=phi_uu+c is O(L). Both integrands are
nonnegative under the proposed PSD condition.

## 3. Mixed-term contradiction

The integral of phi_su over the rectangle is exactly the
four-corner alternating difference of phi. With 0<=phi<=B,
its absolute value is at most 2B.

The constant Delta/2 contribution has size
|Delta|L|U0|/2. Therefore the integral of the mixed matrix
entry grows at least linearly in L, up to a fixed error.
PSD implies its pointwise absolute value is at most sqrt(ab),
whose integral is at most sqrt((int a)(int b))=O(sqrt L).
These statements are incompatible for sufficiently large L.

Allowing the potential or its nominal prefactor to depend on
the strip does not evade the argument, since the angular
condition itself already gave the uniform bound.

## 4. Exact CSP extension

I independently reconstructed PSO10 rather than inferring it
from Shannon convergence. Write

    H_nonlinear=-P^r k_delta(u)/delta.

Its Hessian in the (g,v) representation is

    -P^(1+delta)
      [[r k_delta, k_delta'],
       [k_delta', k_delta''/delta]].

For the coefficient-weighted density direction, the two
coordinates are

    g_a=(A_bar-theta)g+Delta v,
    v_a=U Delta g+(A_tilde-theta)v.

Taking the exact bilinear Hessian with this direction gives
all three displayed j00,j01,j11 formulas, including their
signs and the factor two on j01.

On delta Z<=1, P^delta is bounded above and below.
The bounds k_delta<=delta log2 and
U|k_delta'|<=C delta give |j00|<=C delta.
Also k_delta''/delta<=C/U, giving -j11<=C/U.
On U0, k_delta=O(delta), k_delta'=O(delta), and
U k_delta''/delta tends to one, uniformly. Together with
P^delta->1 under delta Z->0 this gives
j01->-Delta/2 uniformly.

The repaired potential is linear in P and contributes no
Hessian, so omitting it from this particular quadratic
calculation is exact.

## 5. Perturbed strip budget

The CSP radial diagonal only gives
phi_s+phi_ss>=-C delta. The source correctly adds the
nonnegative affine correction C delta(s+Z), whose radial
operator is C delta. Its value remains uniformly bounded
when delta Z is bounded. Applying the earlier radial
argument therefore gives bounded phi_s.

Integrating the necessary matrix entries yields

    int a<=C+C delta L, int b<=C L.

The mixed integral still has a fixed nonzero linear term
for sufficiently small delta Z. Since delta L->0 in the
declared regime, the PSD upper bound remains O(sqrt L).
The contradiction persists for a width-dependent family
of potentials.

## 6. Scope and exclusions

A general fixed-label potential restricts to this scalar
fiber when the conditional coefficients are constant, so
the fixed-label reduction is legitimate for an ansatz
required to work on that whole domain. An all-pairs
pointwise inequality with this local quadratic limit
would indeed imply the failed PSD condition.

The source correctly does NOT infer that a full spatially
integrated stable estimate has to satisfy this arbitrary-
gradient condition. Gaussian or stable observation jets,
receiving tails, explicitly covariance-dependent terms,
signed potentials, and native time histories may supply
additional structure. A zero-order clock cannot repair
an inequality required for unrestricted gradient
magnitudes, but actual observed-gradient restrictions
would change that use-point and are explicitly retained.

Thus this is an obstruction to a specified positive
zero-axis pointwise completion, not a target
counterexample and not a rejection of every signed
finite-factor rectangle.

No repair is requested.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
