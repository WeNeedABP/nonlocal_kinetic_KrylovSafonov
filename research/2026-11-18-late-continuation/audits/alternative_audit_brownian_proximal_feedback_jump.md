# Independent audit of the Brownian proximal feedback jump

Date: 18 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: BPF31 v3,
`notes/communication_brownian_proximal_feedback_parameter_jump.md`,
blob `61d7cd74763a7cad02ebc896b4ed8b8d2f617fb8`.

**Verdict: NO_GAP_FOUND in the stated generic-interface counterexample.**
The counterexample concerns pathwise absolute continuity of the
ordered parameter maps under the displayed one-sided source ledger.
It does not disprove averaged occupation overlap, and it does not
supply complementary sharp native deficits or a target counterexample.

I read the complete v1 candidate, reconstructed the argument, and
checked the full v1--v2 and v2--v3 diffs. I also read the complete SOF
source, `native_overlap_scalar_source_paid_outward_fan.md`, blob
`8722c1037b5281e83375a0a2b2e89c891a4c2300`, to check the exact
quantifiers of the interface being ruled out. The newer versions
repair the two explicit quantifier details identified below.

## 1. Full source and minimum receiver

The cutoff chi may be chosen smooth, odd, monotone, with derivative
between zero and one, and with `a||chi''||<=1/2` by enlarging its
fixed linear core. Thus h_n is globally nonnegative and bounded.
Its material derivative is nonpositive because `v chi(v)>=0`.
The full even velocity second-difference integral is bounded uniformly
in x, v, and n: use the bounded second derivative for small marks and
the bounded range for large marks. This is valid for every
`0<sigma<2` and every upper-bounded admissible row.

At x_n=1/n and v_*=3R, both cutoff factors are on their positive
plateaus, so h_n=0. The receiver deficit vanishes in a neighborhood
of v_* and is bounded elsewhere. Its full stable weighted integral
is finite uniformly in n. These are the actual full source and
minimum-receiver assumptions displayed in SOF1--2; no contact-only
or finite-tail replacement is used.

## 2. Exact finite-field proximal laws

The velocity objective has Hessian between b and 3b and a unique
smooth minimizer. Implicit differentiation gives

\[
 g-c=a\vartheta(nx)\chi'(g),\qquad
 g_c=(1-a\vartheta(nx)\chi''(g))^{-1}\in[2/3,2],
 \qquad g_x\ge0.
\]

On the stated center range the minimizer lies in the linear core and
g=c+a theta(nx) exactly. The actual ODE with Brownian center is
globally well posed for each fixed n, because its spatial Lipschitz
constant is finite and `|g|<=|c|+a`. The uniform height bound follows
by taking v=c as competitor. The same inequalities give the stated
outward ranges and time-derivative tightness.

For two parameters, scalar comparison first preserves order. The
positive center derivative and nonnegative spatial derivative then
give the lower slope bound `X^(z2)-X^(z1)>=2t(z2-z1)/3`. This is a
statement about the evolving actual spatial input, not a frozen
center calculation.

## 3. Positive Brownian event and interior sign brackets

The displayed Brownian tube event has positive probability and keeps
all centers in the linear-core range. The early interval forces the
left endpoint across the thin spatial transition; the right endpoint
stays on its positive plateau.

Version 2 makes the required interior sign information explicit.
For every z<=-9/2 the early derivative is at most -1/4, so the path
exits left by delta for large n; the later left derivative is at most
z+1/4<0. For every z>=-13/4 the right derivative is at least
z+7/2>=1/4, so it stays right. Therefore the limiting sign threshold
lies in `[-9/2,-13/4]`, strictly inside the full parameter interval.
Opposite endpoint signs and a lower slope bound alone would not have
ruled out a limiting threshold at the boundary; the added calculation
does rule it out.

On the late interval, every center lies strictly between -5/4 and
5/4. Outside the transition layer the velocity points outward with
absolute value greater than 11/4. The weaker uniform speed two used
in the passage is consequently justified.

## 4. Every retained common-family limit has the gap

The Brownian path and all rational-parameter paths form a tight random
element of a countable product of continuous-path spaces. In any
Skorokhod representation of a retained subsequential limit, all those
paths converge uniformly, and the Brownian marginal remains Brownian.
The strict tube event is open in the uniform topology, so its margins
hold eventually for the represented approximants on every limiting
outcome in that event.

The lower slope inequality passes to the limit at tau and leaves at
most one zero parameter. The interior signs define the unique cut
z_*. Every rational q below it has strictly negative limiting position
at tau, and every rational q above it has strictly positive position.
For each such rational, the approximating path is eventually outside
the 1/n transition layer at tau. The late speed bounds then pass to
the continuous limiting path.

Version 3 records the consequence simultaneously for every
`t in (tau,T]`:

\[
 X^q(t)\le-2(t-\tau)\ (q<z_*),\qquad
 X^q(t)\ge 2(t-\tau)\ (q>z_*).
\]

Thus every monotone extension of the retained rational family has a
jump at z_* of size at least `4(t-tau)`, throughout a positive-length
time interval on the same positive-probability Brownian event. This
is the correct quantified obstruction to SOF's almost-everywhere
`(omega,t)` absolute-continuity premise; failure only at one fixed
terminal time would not have sufficed for that claim.

If an independent uniform parameter Z is retained as well, independence
from the whole rational family survives the joint limit. Rational
squeezing identifies the sampled endpoint with a monotone extension
for almost every Z at each fixed time, since a monotone map has only
countably many discontinuities. No unrelated solution of a limiting
differential inclusion is substituted for that actual mixture.

## 5. Exact scope

The construction permits large negative material work near the
transition. It therefore omits the two-sided material and shared-field
restrictions of the genuine complementary native pair. Also, the
random threshold and random image gaps may average out across Brownian
paths. The pathwise gap does not show singularity or absence of a
common component of the averaged occupation measures.

At that scope the obstruction is complete: the generic full one-sided
source/minimum/receiver/Brownian proximal ledger does not imply the
pathwise absolute continuity used as SOF's sufficient criterion.
