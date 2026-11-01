# Spatially regulated whole graphs are incompatible with diffuse velocity jumps

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete actual-law auxiliary candidate; independent audit requested.
This is the time/space dual of TGC's compact-graph argument. The time
version is simpler: actual dt-compensated jumps avoid a fixed null set
of bad times directly, so no spatial area formula or nonzero-speed
restriction is needed.

## SCG1. The whole-graph theorem

Let X be real-valued and continuous, let V be cadlag, and let the velocity
jump measure have predictable compensator `K_t(w)dw dt`. Suppose its
intensity on every fixed finite annulus is bounded on compact time
intervals, and that it has the target's positive stable lower bound on
some fixed small mark ball. The kinetic identity X'=V is permitted
but is not needed in this theorem beyond the continuity of X.

Let b(t,x) be a finite-valued jointly Borel function. Suppose that for
Lebesgue-almost every t its GIVEN spatial section x->b(t,x) has finite
left and right limits at every x, with arbitrary finite actual point
values. Thus it may be regulated with isolated spikes, and it may
depend on time in any Borel manner.

Then it is impossible that

    V_t=b(t,X_t) for dt dP-almost every (t,omega)              (SCG1)

on a nonempty open time interval. Neither evenness, zero drift, a
Markov property, a temporal modulus, nor spatial BV is assumed.
The condition is on the entire occupied law, not a proper carrier.

## SCG2. A time-indexed compact spatial graph

Fix a compact spatial interval J and compact time interval I0. Use
`theta(v)=(2/pi)arctan(v)` and define

    Gamma_t=closure{(x,theta(b(t,x))):x in J}
                                subset J times [-1,1].      (SCG2)

The compact-set map t->Gamma_t is universally measurable. For any
ambient open O, its open-hit set is the projection of the Borel set
`{(t,x):(x,theta(b(t,x))) in O}`. It is therefore analytic. The compact
hyperspace is a separable complete metric space, so choose a Borel
version GammaBar_t agreeing outside one deterministic null time set.
The completed-measure/Borel-version construction is written in TGC2.

By the elementary separable-metric approximate-continuity lemma SFG2,
GammaBar is approximately continuous in Hausdorff distance outside a
second deterministic null time set. Enlarge their union T to a Borel
null set. The annular dt jump compensator proves that every nonzero
actual jump avoids T almost surely, simultaneously on countably many
annuli and compact intervals.

When proving SCG1, also put in T the null set of times with an
unregulated spatial section. A countable cover by compact spatial and
time intervals makes the ensuing statements simultaneous at every
interior jump with finite X and V.

## SCG3. The actual post-jump velocity belongs to a fixed spatial cluster fiber

Fix a path on which the graph identity holds almost everywhere in time,
and let tau be a jump time outside T with X_tau in the interior of J.
The continuity of X keeps X_u in J for u sufficiently close to tau.
For every m, the set

    {u:d_H(GammaBar_u,GammaBar_tau)<1/m}

has density one at tau. The graph identity holds outside a pathwise
null time set, and the deterministic set T is null as well. Therefore
one can choose u_m decreasing to tau from the right such that

    u_m notin T,
    d_H(GammaBar_(u_m),GammaBar_tau)->0,
    V_(u_m)=b(u_m,X_(u_m)).

This selection uses only existence of a sequence for a pathwise
argument; no random sequence is inserted into a compensator formula.
Because X is continuous and V is right-continuous,

    (X_(u_m),theta(V_(u_m))) -> (X_tau,theta(V_tau)).

Each point on the left belongs to GammaBar_(u_m). Hausdorff convergence
and closedness give

    V_tau in C_J(tau,X_tau),
    C_J(t,x)={z in R:(x,theta(z)) in Gamma_t}.                (SCG3)

This is a post-jump trace derived from actual future occupation, rather
than a pointwise substitution of (SCG1) at a stopping time.

## SCG4. Diffuse mark compensation excludes the regulated fibers

For a regulated spatial section and an interior x, its compact graph
fiber has at most three values:

    C_J(t,x) subset {b(t,x-),b(t,x),b(t,x+)}.                 (SCG4)

The receiving graph formed with the Borel GammaBar version is Borel:
membership is the zero-distance condition between `(x,theta(z))`
and GammaBar_t. Hence on a fixed annulus the predictable marked test

    1_(X_t in interior J)
      1_(V_(t-)+w in Cbar_J(t,X_t))

has zero compensator integral: for every (omega,t), its allowed w
set is finite at good times, and bad times belong to T, which has
zero dt measure. Thus almost surely no actual annular jump can have
its receiver in that fiber.

But SCG3 says every annular jump with X_tau in the interior of J has
exactly this property. All such jumps are therefore absent. Exhaust J
and the annuli. This contradicts the positive stable lower intensity
on every nonempty time interval, proving SCG1.

The same argument does not actually need finiteness: it suffices that
all these spatial cluster fibers have zero Lebesgue measure in receiving
velocity, at every x and almost every t. The regulated case supplies
that property without any quantitative regularity assumptions.

## SCG5. Necessary spatial cluster intervals for a general Borel whole graph

Without the regulated-section hypothesis, SCG2--SCG3 still apply.
Compensate instead the complement of Cbar_J(t,X_t). Its actual jump
count is zero by SCG3. The stable lower bound then gives, at
occupation-almost every source `(t,x,v)` with x in the interior of J,

    (v-R_*,v+R_*) subset C_J(t,x).                           (SCG5)

The proof first obtains almost every receiving mark; closedness of the
fiber fills the interval. Unlike TGC4, no v!=0 restriction is needed.
This statement depends on the chosen extension/representative of b
away from the actual occupation. Spatially dense modifications on
irrelevant sets can enlarge the cluster fiber, so it is a necessary
support condition, not an intrinsic regularity bound.

In higher dimension the same proof applies to a full vector whole graph
V=b(t,X), using a compact spatial box and compactification of velocity.
It yields a small receiving ball in the spatial graph fiber. If those
fibers are Lebesgue-null in R^d, whole-graph occupation is impossible.
The one-dimensional regulated condition is the explicit finite-fiber
corollary proved here; no higher-dimensional regulated notion is used.

## SCG6. Exact obstruction for a proper carrier

Suppose the identity V=b(t,X) is known only during occupation of a
proper Borel carrier E. At a jump time tau, SCG3 would still work if
the actual future carrier-time set had positive right upper density:

    limsup_(h down to0) h^(-1)
           integral_tau^(tau+h) 1_E(u,X_u,V_u)du >0.         (SCG6)

Indeed the Hausdorff-good time set has density one at tau, so it
intersects the positive-density carrier times arbitrarily near tau;
choose the same sequence there. For a finite/null receiving cluster
fiber, the diffuse mark compensator therefore forces (SCG6) to fail
at almost every actual jump from the relevant source carrier.

No argument above proves (SCG6). The ordinary Lebesgue differentiation
theorem gives right density one at dt-almost every occupied time, but
the future-density event is not predictable and cannot be inserted
unchanged into the jump compensation formula. A predictable carrier
indicator can have density one before a totally inaccessible departure
and density zero immediately afterward.

PCR proves high return FRACTIONS in experiments whose mark size and
observation length both tend to zero. It does not prove positive
right density at any one fixed actual jump. CPK/OCK allow every fixed
jump to have a small refractory interval while imposing substantial
multiscale return. Thus the exact remaining extension is a justified
post-jump density/trace theorem for the same proper carrier, or a
different mechanism to pay that trace. The unrestricted singular
carrier and the authoritative Holder target remain open.

## SCG7. An actual stable-clock diagnostic for that missing density premise

The failure of a generic predictability argument can be demonstrated
inside an ordinary additive symmetric stable kinetic law. Let its Levy
measure be `nu(dw)=c|w|^(-1-sigma)dw`, fix gamma>0, and choose

    ell(w)=epsilon min(|w|^(sigma+gamma),1).

Then `L=integral ell(w)nu(dw)<infinity`, and epsilon can make L<1/2.
For every actual jump time tau, delete the time interval
`(tau,tau+ell(Delta V_tau)]`. Define A_t to be the indicator that t
belongs to none of these deleted intervals.

This A is predictable. Each deleted stochastic interval has predictable
indicator `1_(t>tau)-1_(t>tau+ell)`: both terms are left-continuous and
adapted, and the end time is a stopping time because its delay is known
at tau. A countable union over annular jump enumerations preserves
predictability. The current jump itself does not enter its own deleted
interval at its left endpoint, so A_tau is a legitimate pre-jump source
indicator.

On a finite horizon [0,T], the expected total deleted time is at most

    E sum_(tau<=T) ell(Delta V_tau)
      =T integral ell(w)nu(dw)=TL.

Hence `E integral_0^T A_t dt >=T(1-L)>T/2`. Nevertheless, at EVERY
actual jump tau<T with A_tau=1, the same jump makes A identically zero
on a nonempty interval immediately afterward. Its right upper density
is therefore zero at that jump. The process V still has its full
symmetric stable lower intensity throughout; no noise was suppressed.

Thus positive predictable occupation, the dt-density compensator, and
stable infinite activity are jointly compatible with failure of SCG6
at every source jump. This is a diagnostic of a proposed time-density
inference only. A is a history-dependent clock functional; no Borel
set of the original (t,x) variables, and no hyperplane or graph
constraint, is supplied. It is not a counterexample to the research
target or to any base-carrier theorem.
