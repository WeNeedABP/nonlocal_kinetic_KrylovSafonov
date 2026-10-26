# Audit of the small-clock spatial classifier source cost

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `spatial_classifier_source_cost_under_small_clock_20261026b.md`,
`2f5ba46a8caf607fbe5b4aeaee489f26ee3cf0f2`.
Verdict: **NO_GAP_FOUND in SCC1--5's spatial-color scope**.

The reviewer read the complete source and checked the following.

1. Every frozen odd Lipschitz Gaussian mark has conditional mean zero
   and variance at most `L^2 q`, including when its map depends on the
   original Gaussian mark and all past phase states. Thus the retained
   microscopic martingale satisfies the stated Doob bound. Summable
   clock lengths give L2 convergence; independence from the initial
   large Gaussian is neither true in general nor used.

2. Directly subtracting `Y_i=x_i-G` from the actual position at time
   `1+d` gives mean-square error `C_L(epsilon+d^2)`. Bounded Gaussian
   density plus Chebyshev yields CDF error `C_L kappa^(1/3)` by choosing
   the comparison displacement `kappa^(1/3)`. This is a CDF estimate,
   not a false total-variation estimate for concentrated endpoint laws.

3. Integration by parts for a bounded-variation test restricted to I
   has variation at most `Var_I(g)+2`, including its boundary jumps.
   Endpoint atoms can be handled by left/right CDF limits. Local
   Gaussian overlap has fixed positive mass m_I, so
   `m_I<=2e+2eta(Var_I(g)+2)`. The stated choices of e and eta leave
   `Var_I(g)>=m_I/(4eta)` with the advertised constants.

4. On the selected initial Gaussian interval and the two good events,
   actual velocity remains in `[13a/4,15a/4]` throughout the flight;
   its negative reflection gives the opposite direction. The maximum
   speed is `15/32<1/2`, and the whole path lies within
   `|X|<=a+a/8+15a/4=39/64<1`. For the positive event the path starts
   to the right of every required `y<=x_i-a/2` and ends to the left
   of all such y in I; the negative event is symmetric. The initial
   Gaussian event need not be independent of the good event: subtracting
   the failure probability suffices to retain probability p_*/2.

5. Every y in I is at distance at least a/2 from one of the two starting
   positions, so one selected monotone path family crosses it. The
   change of variables is valid for absolutely continuous X even with
   infinitely many velocity jumps. Tonelli yields the actual interior
   weighted occupation bound, with all microscopic intervals retained.

For the specified time- and velocity-independent F=g(x), the collision
operator and its energy vanish exactly, and the physical source has
magnitude `|v g'(x)|`. Consequently the diverging cost is an ORIGINAL
interior source cost, not an exterior-velocity quantity or a fictitious
Gaussian-source occupation. This positive estimate explains why the
conditional frozen-clock classifier is not by itself a bounded-source
solution example.

The proof does not control a general F(t,x,v), for which time transport
cancellation and the original nonlocal operator matter. Its source-cost
conclusion must not be applied after an unproved replacement of such an
F by g(x). No uniform stable-clock event probability or full Holder
estimate is approved by this audit.

Provenance: the child author proposed the CDF/BV mechanism. The reviewer
suggested localization to I and bounded interior velocities, and then
independently reconstructed the completed written argument. This was
a shared-development audit, not blind independent discovery.
