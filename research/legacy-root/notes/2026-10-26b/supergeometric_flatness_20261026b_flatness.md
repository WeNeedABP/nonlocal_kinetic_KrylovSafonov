# Supergeometric comparison under uniform velocity-fiber flatness

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: written proof, author checked; independent review requested.
This is an auxiliary theorem with an extra solution-flatness hypothesis.
It neither supplies that hypothesis nor proves the unrestricted target.

Write `sigma=2s in (0,2)`. Use the repository's local C1(t,x)/C2(v)
classical convention, compact-continuous derivatives, essential source and
solution norms, and bounded measurable exterior velocity values.

## SGF1. Statement

Let `M=||f||_(L-infinity(D))`, `H=||h||_(L-infinity(Q))`, and `N=M+H`.
In addition to the target assumptions, suppose

    osc_(v in B_(3/4)) f(t,x,v) <= epsilon

for every `(t,x) in (1/4,1) times B_(3/4)`, with `0<epsilon<=2M`.
Put `g(t,x)=f(t,x,0)`. For `1/2<b<1`, set

    D_b = 1 + sup {|D_x g(t,x)| : 1/4<=t<=b, |x|<=5/8}.

There is a structural constant C, independent of b, D_b and epsilon, such
that for `t,t' in (1/2,b]`, `x,x' in B_(1/2)` and `v,v' in B_(3/4)`,
with `r=|t-t'|+|x-x'|`,

    |f(t,x,v)-f(t',x',v')|
      <= C N r^(1/2)
         + C epsilon [1+log log(e^e+D_b/epsilon)].          (SGF1.1)

All logarithms are natural. The exponent 1/2 is a convenient choice and
is not asserted sharp. The sharper finite-step statement SGF4 below
retains the spatial scale and the number of steps explicitly.

Compared with ADF1 in `all_dimension_flatness_20261026.md`, the derivative
loss here is double logarithmic rather than logarithmic. The spatial
power is weaker. In particular, for a bounded-N sequence with
`epsilon_n -> 0` and

    epsilon_n log log(e^e+D_(n,b)) -> 0                    (SGF1.2)

for each b<1, the sequence is asymptotically equicontinuous on interior
compacts. Its locally uniform subsequential limits are velocity independent
and have a structural 1/2-Hölder modulus in (t,x). The derivative condition
is additional and is not provided by the target.

## SGF2. An original-law short-flight bound

At a source `(t,x,v)` in the fixed comparison compact, construct the
approximating backward process with `X'_u=-V_u` and kernel

    k_zeta = lambda + (k-lambda) 1_(|w|>=zeta).

It has a full additive lambda-stable baseline and finitely many measurable
state-dependent residual proposals. This is SCI1--SCI4 of
`steering_classical_interface_20261026.md`, frozen Git blob
`764547c3adad09528467d3acd4cd30ac93844a29`.

For completeness, the properties needed here are these. The path is
constructed by interlacing the stable driver and the finite PROPOSAL
schedule. Conditioning on the last proposal leaves a positive-time
additive kinetic density; thus occupied source bases are absolutely
continuous in spacetime. Exterior values may be clipped to [-M,M], and
the a.e. equation and essential H bound apply at occupied bases. Restoring
the exact receiving value at an exit jump cancels the artificial velocity
cutoff source in the stopped Dynkin formula. On a fixed interior compact,

    |(L_zeta-L_K)f| <= C ||D_v^2 f||_compact zeta^(2-sigma)
                      =: e_f(zeta) -> 0.                 (SGF2.1)

Consequently, if tau is a comparison stop with tau<=delta, then

    |E f(t-tau,X_tau,V_tau)-f(t,x,v)|
        <= (H+e_f(zeta))delta.                            (SGF2.2)

No limiting rough martingale problem or cutoff-uniform derivative estimate
is assumed.

For `0<a<=1/4`, the same actual approximating path satisfies

    P{sup_(u<=delta) |V_u-v|>=a} <= C delta a^(-sigma),     (SGF2.3)

uniformly in zeta. Indeed, the expected number of jumps of size greater
than a/4 is at most `C delta a^(-sigma)`. The compensated sum of the
remaining jumps is a martingale, because its predictable compensator is
zero by increment evenness. Its quadratic-variation expectation is at
most `C delta a^(2-sigma)`. Doob's L2 inequality, together with the
large-jump event, proves (SGF2.3). This argument only uses the upper bound
on the actual compensator, and applies to a Borel extension retaining
increment evenness and the same bounds. No first moment of the unbounded
large-jump tail is used.

On the complementary event,

    |X_delta-(x-delta v)| <= delta a.                     (SGF2.4)

Stop at the first velocity departure from the radius-a ball around v, or
at delta. With the geometric choices below, alive positions and times
remain in the comparison compact. Terminal exit values are retained in
(SGF2.2), and are bounded by M after the essential-norm repair.

## SGF3. One synchronized comparison step

Take a same-time pair x_0,x_1 with separation at most R. Let

    delta=4R,   m=(x_0+x_1)/2,
    v_0=(x_0-x_1)/(8R),   v_1=-v_0,
    gamma=1/(2sigma),   a=R^gamma.

Then `|v_i|<=1/8` and `x_i-delta v_i=m`. Choose a structural R_* so
small that a<=1/4, all stops are interior, and the later recursion stays
inside the fixed compact. Construct the two original approximating paths
independently; no modified law or likelihood is used. Let E be the event
that neither velocity exits its radius-a ball before delta. Equations
(SGF2.3)--(SGF2.4) give

    P(E^c)<=C R^(1/2),
    X_delta^i in closed B_(4R^(1+gamma))(m),
    V_delta^i in B_(3/4) on E.                            (SGF3.1)

Let A be the oscillation of g at time t-delta on this closed spatial ball.
It is nonnegative. On E the terminal f difference is at most A+2epsilon;
on E^c the stopped difference is at most 2M. At the starting points,
fiber flatness gives

    f(t,x_0,v_0)-f(t,x_1,v_1)
        >= g(t,x_0)-g(t,x_1)-2epsilon.

Apply (SGF2.2) to each path and subtract. We obtain

    g(t,x_0)-g(t,x_1)
      <= A+4epsilon+C M R^(1/2)+8(H+e_f(zeta))R.

Since this estimate is uniform in zeta and A concerns the fixed original
solution, let zeta decrease to zero after fixing this comparison. Swapping
the pair gives

    |g(t,x_0)-g(t,x_1)|
      <= osc_(closed B_(4R^(1+gamma))(m)) g(t-4R,.)
            +4epsilon+C N R^(1/2).                       (SGF3.2)

The two terminal values are at the SAME physical time. Their spatial
distance is at most `8 R^(1+gamma)`. There is no density lower bound,
terminal overlap, or replacement by free transport: only the actual
small-flight event was used.

## SGF4. Finite iteration and its exact scale

Put `q=1+gamma` and choose R_* further so that

    8 R_*^gamma <= 1/2,   R_*<=1/128.

For `0<R_0<=R_*`, define

    R_(j+1)=8 R_j^q,      t_j=t_0-4 sum_(k<j) R_k.

Begin with x_0,y_0 in B_(9/16), t_0 in (1/2,b], and
`|x_0-y_0|<=R_0`. Each oscillation in (SGF3.2) is attained on its compact
closed ball. Select a maximizing pair there and iterate the estimate.
Their new separation is at most R_(j+1). Their maximal norm increases
by at most R_(j+1)/2, so all selected endpoints stay in B_(5/8).
Moreover `sum R_j<=2R_0`, whence `t_j>=t_0-8R_0>1/4`.
Alive source positions, which move by at most `2R_j` during one stopped
step, also stay inside a fixed interior compact after this choice of R_*.

For every finite integer n>=0,

    |g(t_0,x_0)-g(t_0,y_0)|
      <= D_b R_n + 4n epsilon + C N R_0^(1/2).            (SGF4.1)

The error sum uses `R_(j+1)<=R_j/2`; the final pair difference is bounded
by its individual classical spatial derivative on the fixed compact.
One may equivalently choose a single zeta after n and remove the total
consistency error at the end. No infinite sequence of controls or rough
processes is constructed.

Let `A=8^(1/gamma)`. The recursion is exact:

    R_n=A^(-1)(A R_0)^(q^n).                              (SGF4.2)

Our choice gives `A R_0<=2^(-1/gamma)<1`; hence its logarithm is bounded
away from zero by a structural constant. Choose the first n with
`D_b R_n<=epsilon`. From (SGF4.2),

    n <= C [1+log log(e^e+D_b/epsilon)].                  (SGF4.3)

For R_0>R_*, the trivial bound 2M is absorbed by `C N R_0^(1/2)`.
Thus (SGF4.1) proves the spatial version of (SGF1.1), for spatial points
in B_(9/16).

If desired, a sharper n is obtained directly from (SGF4.2): when
`D_b R_0>epsilon`, take the least integer with

    q^n >= log(D_b/(A epsilon))/log(1/(A R_0)).

The right side is greater than one in this case. Retaining this integer
in (SGF4.1) avoids discarding the improvement as R_0 decreases.

## SGF5. Time comparison and compactness

For `0<h<=h_*`, start one original process at `(t+h,x,0)` and run for h,
stopping on velocity departure from the fixed radius a_0=1/8. The bad
probability is at most Ch and the good endpoint lies in
`B_(a_0 h)(x) times B_(a_0)`. The same Dynkin/flatness argument yields

    |g(t+h,x)-g(t,x)|
      <= osc_(closed B_(a_0 h)(x)) g(t,.)
            +C epsilon+C N h.                           (SGF5.1)

Here the initial velocity is zero and the endpoint velocity replacement
cost is at most epsilon; writing C epsilon allows both signs uniformly.
The spatial estimate applies to the ball because x is in B_(1/2).
It gives the time version of (SGF1.1). Larger h are covered by 2M.
A time/spatial triangle inequality and two fiber-flatness errors prove
the complete statement.

For the compactness assertion, write `A_n=e^e+D_(n,b)`. Elementary
logarithmic inequalities imply, for sufficiently small epsilon_n,

    log log(e^e+D_(n,b)/epsilon_n)
       <= C + log log A_n + log log(e^e+1/epsilon_n).

The last term times epsilon_n tends to zero. Under (SGF1.2), therefore,
the additive error in (SGF1.1) vanishes. Finite-net extraction yields
locally uniform subsequential limits and the asserted modulus. This is
ordinary sequential compactness, not a target regularity theorem.

## SGF6. A quantitative complexity consequence

Suppose a fixed same-time pair has gap at least nu>0 and separation R
small enough that `C N R^(1/2)<=nu/2`. Equation (SGF1.1) forces

    epsilon [1+log log(e^e+D_b/epsilon)] >= c nu.          (SGF6.1)

For epsilon sufficiently small relative to nu, this implies

    D_b >= epsilon [exp(exp(c' nu/epsilon))-e^e]          (SGF6.2)

after adjusting a structural c'>0. Thus a sequence with a fixed interior
value gap, small separation and vanishing uniform velocity oscillation
must develop at least doubly exponential spatial-derivative complexity.
This strengthens the diagnostic from ADF1. It does not exclude such
complexity under the target assumptions and does not produce a
counterexample.

## Remaining obligation

The exact derivative-free flatness question remains open here. The
iteration pays at most four epsilon per fresh pair of starting velocities.
There is no proved summable replacement for this cost over infinitely many
supergeometric stages. Nor is uniform velocity-fiber flatness established
for general target solutions. Both limitations are retained.
