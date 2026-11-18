# Scalar crossing gives zero-lag overlap after genuinely rare removals

**ZLC29 v1, 18 November 2026.** For one scalar spatial projection a
continuous crossing removes the zero-lag time-kernel restriction of
EFO29. At orders \(\sigma\ge1\) the resulting blurred lower power is
strictly below the physical jump order for every fixed contrast.
The estimate is for the true positions, including the original compact
histories. A positive-lag forecast and an unblurred common marginal have
different requirements.

Use two independent original kinetic paths with arbitrary predictable
even comparable rows as in SFB29, bounded initial phase and the same
deterministic initial time, taken as zero. They may have different rows
and initial laws. Write \(x_t^i=e\cdot X_t^i\) for any fixed unit
direction in \(\mathbb R^d\). Fix \(0<a<b\) in their common running
interval. There are a compact prehistory gate \(G_{t-}\), a compact
scalar output interval \(K\), numbers \(c>0,\delta>0\) and a structural
\(0<\kappa<1\) such that the following holds. Let \(C_i\) be true
whole-path events with \(\sum_iP_i(C_i^c)<\delta\), and
\[
 \mu^i_t(A)=P_i(C_i,\,G_{t-},\,x_t^i\in A).
\]
Then, with actual scalar balls and fixed \(0<r<r_0\),
\[
 \int_a^b r^{-1}\int_K \min_i\mu^i_t((y-r,y+r))\,dy\,dt
                                 \ge c\,r^{\,1-\kappa}.              \tag{1}
\]
For two genuine stopping times with
\(\sum_iP_i(\tau_i\le b)<\delta\), take the ordinary alive laws instead,
using \(\tau_i>t\). Normalizing probabilities conditional on the same
events can only enlarge the submeasures. Constants including \(\delta\)
depend on the fixed strip and initial bound, not on \(r\). An output
interval with prescribed positive interior can also be used by steering
both positions through the same small central spatial region as described
below only if their crossing locations are so constrained; the theorem
as stated chooses \(K\) large enough for the whole compact flight.

Choose two distinct times \(a<t_-<t_+<b\). At \(t_-\) steer the two
actual positions into fixed small balls about \(-e\) and \(e\),
respectively, staying in the compact from SFB29 (1). This gives fixed
positive product probability. Its proof applies conditionally on
any initial history in the input compact. Apply that estimate again
to each original continuation from \(t_-\) to \(t_+\), with the two
target balls exchanged. On this event all positions and velocities
through \(t_+\) lie in one deterministic compact. Use positivity
and the conditional estimates to obtain a uniform \(p_*>0\) for
the combined event \(E\); no enumeration of marks on a future-selected
row is involved. Reversal of flight changes only the sign convention.
The separation between scalar positions changes sign from at most
\(-1\) to at least \(1\). On these paths \(|V^i|\le B\), for a fixed
\(B>0\). Increase the compact slightly for the predictable gate.
Take \(\delta=p_*/2\). Under the independent *original* product,
\(P(E\cap C_0\cap C_1)\ge p_*/2\) by the union bound regardless of
any dependence of each \(C_i\) on its own future.

The continuous scalar difference \(D_t=x_t^0-x_t^1\) is
\(2B\)-Lipschitz on these paths. For \(0<r<1/2\), the time before
\(t_+\) spent inside \((-r,r)\) after \(t_-\) is at least \(r/B\).
For instance take its first visit to \(r\) and last visit to \(-r\)
before that first visit. On this portion of the interval the two
radius-\(r\) scalar balls have intersection length at least \(r\),
and all such intersections lie in one fixed interval \(K\).
The two marginal restrictions used in the definition of \(\mu_t^i\)
are independent at each \(t\). Tonelli and the last product event give
\[
 \int_a^b\int_K \mu^0_t(B_r(y))\mu^1_t(B_r(y))\,dy\,dt
                                               \ge c_1 r^2 .         \tag{2}
\]
Pair crossings may occur at exceptional times. Equation (2) is instead
an ordinary-time estimate on a positive-width band along every such
pair, and has no singular crossing-time value of a solution in it.
For stopping, the paths alive through \(b\) suffice for (2).

The all-contrast scalar upper dispersion bound in WRC29 (2) gives
\(\sup_{t\in[a,b],y}P_i(x_t^i\in B_r(y))\le C r^\kappa\)
uniformly in \(e\). This is the previously available positive-power
terminal projection principle (PTC); WRC29 supplies a short barrier
proof with the required conventions. Since both nonnegative ball
masses are at most this bound, their minimum is at least their
product divided by \(C r^\kappa\). Inserting (2) proves (1).
In particular rare removals cannot arrange oppositely and uniformly
separated scalar position supports on this strip. For \(d=1\) this
uses the entire physical spatial variable and not a further projection.

## What can be put on a genuine physical receipt

For \(d=1\), use stopping as above so that a sender-alive indicator is
predictable up to ordinary-time null sets; fix any bounded postvelocity
interval \(J\) of positive length separated from the velocity gate.
Given an alive compact sender, the intensity of a true jump landing
in \(dV'\) on \(J\) dominates \(c_J1_J(V')dV'\). Label those marks
with independent spatial output uniformly in \(B_r(x_t^i)\).
These are thinnings/labels on real velocity jumps. Their marginal
\((t,y,V')\) intensity dominates
\[
       c_J 1_J(V')\,\mu^i_t(B_r(y))\,dt\,dy\,dV'/(2r).
\]
Take the smaller density at the same \(t,y,V'\) and disintegrate
the two labeled measures over this output. This yields genuine pairs
of marks of total mass at least \(c' r^{1-\kappa}\), with identical
physical time and postvelocity, and original physical positions
within \(2r\). Integrating on the scalar cube uses (1).
The rate statement is a sender-alive, **pre-removal** receipt and
does not assert that both actual receivers survive. A fixed whole-path
conditioning may also change the postmark compensator, so (1) alone
does not give this particular rate on a future-conditioned law.
In dimensions above one the corresponding scalar projection has no
implication for transverse positional distance.

The zero-lag power in (1) and the positive-lag marked rate
\(u^\sigma r^{-\sigma}\) in JOC29 cannot be multiplied: a physical
velocity jump at lag zero keeps the position exactly fixed. On a
transverse crossing the two velocities can be macroscopically
different. The genuine common postvelocity above therefore uses
a bounded-rate channel rather than the diverging small-mark channel
of the positive-lag argument. Closing the spatial route would require
a conversion on the *same* receivers or a critical upper bound on
their spatially resolved work.

Sources: SFB29 f59f3ef98ad76cebb2c74072f73eb5d89923dd6e; PTC
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; WRC29
955a7ed343a99226d30e4b59a594b14b0d19e28b; FBC
ee723d4514d6f402be562c20b5dc028f3d1e1d34 (earlier buffered
transverse crossings); EFO29 2396882e831582759d01da301b05732794d2e9e6
and JOC29 b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab.
