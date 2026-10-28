# Finite interlacing pays the crossing trace; the infinite-activity limit needs uniform integrability

Date: 2026-10-28. Author: /root/conditional_rank.
Status: new auxiliary theorem and precise limiting obligation; independent audit requested.
This does not resolve the unrestricted Holder problem.

## FIC1. A conditional additive remainder is enough

Work in dimension one on [0,T]. Construct a velocity by finite marked-Poisson
interlacing over an additive cadlag path B:

    V_t=V_0+B_t+sum_(S_j<=t) W_j,       X_t=X_0+integral_0^t V_r dr.

The accepted marked jumps (S_j,W_j) have predictable density
q_t(w) dt dw, finite total rate bounded on the interval. The acceptance
rule may depend arbitrarily and measurably on the past of (X,V).
The additive path B is independent of the underlying Poisson driver and
initial state. Thus after revealing the ENTIRE path B at time zero, the
driver is still a Poisson random measure and accepted jumps still have
their displayed predictable density. This is an assumption about this
interlacing construction, not a claim for every weak actual law.

Let g be an absolutely continuous target path, either deterministic or
independent of the entire construction. In the latter case reveal its
entire path together with B; the accepted compensator is unchanged.
For each accepted jump time s, before the next accepted jump we have

    X_t=X_s+(t-s)(V_(s-)+w)+integral_s^t (B_r-B_s)dr.       (FIC1.1)

There is almost surely no simultaneous accepted jump and jump of B:
conditional on B, its jump times are a countable deterministic set and
the accepted compensator has dt density. Consequently B_s in (FIC1.1)
has no convention ambiguity at an accepted jump.

Fix a Lebesgue-null deterministic N subset (0,T]. If a crossing
X_t=g(t), t in N, occurs strictly after the accepted jump s and before
the next accepted jump, its mark must belong to the image of N under

    w_s(t)=[g(t)-X_s-integral_s^t(V_(s-)+B_r-B_s)dr]/(t-s).
                                                               (FIC1.2)

For every positive epsilon this is an absolutely continuous function of
t on [s+epsilon,T]: g is AC and a cadlag B is bounded on the finite
interval. Its image of a null set is null. Countable exhaustion in
epsilon proves that w_s(N intersect (s,T]) is a null set.

The mark of each accepted jump has an AC conditional intensity with
respect to dw. Apply the predictable compensator to these null mark
sets, without retaining the future event that there is no later jump.
The expected number of qualifying jumps is zero. The relevant image
sets can be taken in the completed predictable sigma field: their
graphs are analytic images of the measurable past parameters and the
fixed Borel set N. Equivalently one can use measurable outer null
envelopes; the compensator integral is still zero.

Crossings at an accepted jump time belonging to N have zero probability
directly from its dt-density compensator. We conclude:

**Every measurably selected crossing time after at least one accepted
jump has an absolutely continuous law.** This includes bounded future
weights, by domination. Neither transversality nor a bound on the
number of crossings is needed for the null-set assertion.

The finite-activity assumption ensures there really is a last accepted
jump before each such crossing. No future conditioning was used to
declare a compensated process actual.

## FIC2. The initial branch and raw cutoff models

Suppose the conditional distribution of X_0 given V_0 is AC, and is
independent of B and g. Before the first accepted jump a crossing at
t in N requires

    X_0=g(t)-t V_0-integral_0^t B_r dr.

For every fixed V_0, B and g, the right side is an AC function of t.
Its image of N is null, so the initial AC position law gives zero
probability. Dropping the future no-jump event is again legitimate.
Combined with FIC1, every selected crossing time has AC law.

In particular the literal finite interlacing models used in the saved
raw classical-to-actual construction have this property when their
initial phase law has a density. Their independent additive
stable baseline can be revealed in full because it is an independent
driver. All remaining state-dependent accepted jumps have marks
bounded away from zero and finite total rate. One may independently
reveal a second actual path as g. Thus each raw model has the required
physical-time AC crossing trace, despite arbitrary measurable
state-dependence in its finite jump acceptance rule.

This assertion concerns each fixed raw model. It is not an assertion
that revealing the future additive component of an arbitrary weak
limit preserves that limit's compensator.

## FIC3. A localized density estimate displays the loss

Here assume q_t(w)<=M, and retain a subprobability of selected crossings
for which the last accepted jump precedes the crossing by at least
epsilon>0 and the absolute velocities of source and target at the
crossing are bounded by L. For the candidate mark (FIC1.2), at almost
every candidate time

    |w_s'(t)|=|g'(t)-[V_(s-)+w_s(t)+B_t-B_s]|/(t-s).

The derivative g' is used at its almost-everywhere defined values; its
exceptional times have zero crossing probability by FIC1, conditionally
on the revealed target. On the retained candidate set the displayed
derivative is at most 2L/epsilon. The
one-dimensional area formula bounds the Lebesgue measure of its mark
image over any Borel time set A by

    (2L/epsilon) |A|.

Applying the compensator, integrating 0<s<T, and dropping the future
no-next-jump condition gives

    lambda_last(A)<=2 M L T epsilon^(-1) |A|.             (FIC3.1)

For this estimate it is harmless that the candidate image may include
several crossings: counting their preimages only enlarges the bound.
The retained velocity bound is imposed on the candidate endpoint in
the area formula; it is not used to condition the actual compensator.

If the initial conditional position densities are bounded by C_0,
the same area formula on the no-accepted-jump branch gives

    lambda_initial(A)<=2 C_0 L |A|.                      (FIC3.2)

For a stable cutoff at mark size delta, the elementary density bound
is M<=C delta^(-1-sigma). Hence (FIC3.1) deteriorates at least as
delta^(-1-sigma) epsilon^(-1). Also the last accepted jump age tends
to zero as the cutoff is removed. These estimates do not supply a
uniformly integrable family of crossing-time densities.

## FIC4. The exact infinite-activity debt

For 0<sigma<1 the limiting actual velocity is pure-jump BV and its
small-jump total variation tends to zero as the mark cutoff tends to
zero. Nevertheless it has no last nonzero jump before a generic
positive time. Formula (FIC1.1) therefore does not hold on a final
free/additive interval after any one actual jump.

Weak convergence of the raw crossing-time laws does not preserve AC.
A singular nonatomic measure can be approximated weakly by smooth
densities; even a structural positive Frostman exponent, as supplied
by PTC/SPC, does not exclude this. Pure-jump BV by itself also fails
to repair the issue, as HPJ's audited Hencl construction demonstrates.

One precise sufficient next estimate is uniform integrability of the
densities of appropriately localized raw crossing-time laws. Under a
Skorokhod coupling, a transverse crossing at which the two limiting
velocities are continuous has a locally stable root: on a small
interval the relative limiting velocity has fixed nonzero sign;
J1 convergence of velocities and uniform convergence of positions
give the unique nearby crossing and convergence of its time. Uniform
integrability would then make the limiting selected crossing law AC.
Actual dt-diffuse jump compensators exclude velocity jumps at
predictable first transverse crossing times. This pays root stability,
but does not pay uniform integrability.

FIC therefore isolates a useful distinction: the finite raw models
already have the desired trace, and the missing assertion is a
quantitative stability theorem for that trace as infinitely many
state-dependent jumps are restored. No source or tag is transferred
through that limit merely from the fixed-cutoff AC statement.

Sources used: rank_hencl_pure_jump_compensator_obstruction.md;
source_subcritical_tangent_parameter_gap.md;
source_spacetime_and_crossing_capacity.md; and the literal finite
interlacing construction in position_independent_exact_holder.md.
