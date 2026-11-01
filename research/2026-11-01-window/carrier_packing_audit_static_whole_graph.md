# Independent audit: a one-dimensional time-independent whole graph is impossible

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: independent reconstruction of `/root`'s argument communicated
2026-11-01; no gap found in the statement below. This is a whole-law,
time-independent graph result, not exclusion of an arbitrary singular
component or of a general Borel spacetime graph.

## SGA1. Precise scope

Let X be an absolutely continuous real-valued process on an open time
interval I, with

    X_t-X_s=integral_s^t V_u du,

where V is cadlag. Its jump measure has a predictable compensator
`K_t(w)dw dt`, with on every fixed small finite annulus a finite
deterministic upper bound, and with

    K_t(w)>=lambda |w|^(-1-sigma),  0<|w|<R_*,

for constants lambda,R_*>0 and `0<sigma<2`. The upper stable bound in
the target is more than enough. No continuous-martingale exclusion,
zero drift, increment evenness, or Markov property is needed here.

Then there is no finite-valued Borel function b:R->R such that

    V_t=b(X_t) for dt dP-almost every (t,omega) in I.       (SGA1)

The proof only uses jump compensation, cadlag paths, and one-dimensional
geometry. It is therefore a useful independent chronological check on
the static experiments in CGS: those experiments cannot be jointly
realized by a kinetic law with these jump characteristics.

## SGA2. The essential jump set of an arbitrary Borel function is countable

Let J_b be the set of real x at which finite essential left and right
limits `b_-(x), b_+(x)` exist and differ. Here essential limit has its
usual uniform almost-everywhere meaning: for every epsilon>0 there is
delta>0 such that `|b(y)-b_+(x)|<epsilon` for almost every
`x<y<x+delta`, and similarly on the left.

To prove countability choose a rational q strictly between the two
limits. For the threshold set `A_q={b>q}`, x then has an essential
0/1 transition: on some left half-neighborhood its indicator is
almost everywhere one constant, and on the right it is almost
everywhere the other constant. Let J_q be the set of all such points,
allowing either orientation.

Each point x of J_q has a neighborhood containing no other point of
J_q. Indeed, on either punctured side of x, the threshold indicator
is almost everywhere constant. If y in that side also belonged to
J_q, a sufficiently small half-neighborhood on one side of y would
require the opposite constant, contradicting the positive length of
the overlapping intervals. Thus J_q is a discrete subset of R and is
countable (assign rational intervals isolating its points). Since

    J_b subset union_(q rational) J_q,

J_b is countable. This argument needs no BV, regulated-function, or
global one-sided-limit assumption on b.

## SGA3. Every same-sign velocity jump lands at an essential jump of b

By Fubini, work on a probability-one set of paths on which (SGA1)
holds for almost every time. At a jump time tau in the interior of I,
suppose `V_(tau-)` and `V_tau` are nonzero and have the same sign.
The cadlag property gives a path-dependent neighborhood of tau on
which V has this sign and its magnitude is bounded both below by a
positive constant and above by a finite constant. Consequently X is
strictly monotone and bi-Lipschitz on that neighborhood.

The image under X of the exceptional null set of times in (SGA1) is
spatially null, because X is locally Lipschitz. Its inverse is also
Lipschitz, although only the first fact is needed to transfer the
almost-everywhere identity. The one-sided limits of V therefore give
the two essential one-sided limits of b at `x=X_tau`. For positive
velocities these are respectively `V_(tau-)` and `V_tau`; for negative
velocities their order is reversed. They are finite and unequal.
Thus

    X_tau in J_b.                                          (SGA2)

The jump time can be random and totally inaccessible. No trace of b
at the single spatial point is used; only its essential side limits
are used. This avoids confusing the pre-jump trace supplied by
compensation with a right-continuous pointwise representative.

## SGA4. Occupation of a countable spatial set vanishes at nonzero speed

For every compact subinterval I0 of I, the one-dimensional area
formula applied pathwise to the absolutely continuous map X gives

    integral_(I0) 1_(J_b)(X_t)|V_t|dt=0.                    (SGA3)

One can avoid the full area formula here: on the level set of an
absolutely continuous real function its derivative is zero almost
everywhere, and J_b is countable. Summing these zero contributions
gives the same statement. Therefore, for every c>0,

    integral_(I0) 1_(J_b)(X_t)1_(|V_t|>c)dt=0.             (SGA4)

Since a cadlag path has only countably many jumps, V_t may be
replaced by V_(t-) in this dt identity. X is continuous, so the
spacetime integrand with V_(t-) is predictable.

## SGA5. Compensation rules out every nonzero velocity

Fix c>0 and a nonempty finite annulus

    A_c={r_c<|w|<2r_c},  2r_c<min(c/2,R_*).

Every jump with prevelocity `|V_(tau-)|>c` and increment in A_c has
postvelocity of the same sign, still bounded away from zero. By
(SGA2) it must occur with `X_tau in J_b`. But compensation and (SGA4)
give zero expected count for jumps in A_c satisfying these two source
conditions. The annular upper bound justifies compensation directly
on a compact time interval; localization would also suffice.

Hence the count of all A_c jumps with `|V_(tau-)|>c` is zero almost
surely. Applying compensation once more and using the stable lower
bound yields

    0 >= lambda integral_(A_c) |w|^(-1-sigma)dw
                    E integral_(I0) 1_(|V_(t-)|>c)dt.

Its prefactor is strictly positive. Exhaust compact subintervals and
positive rational c. It follows that `V=0` for dt dP-almost every
time. On almost every cadlag path this forces V to vanish at every
interior time, by right continuity. Such a path has no interior
jumps, contradicting positive compensator mass on any nonempty
annulus and any positive-length compact time interval. This proves
SGA1.

## SGA6. Extensions and exact limitations

The same proof applies locally where the entire path law obeys a
single static graph throughout a spacetime neighborhood and the
chosen same-sign jumps remain inside that neighborhood. More care
is needed at entrance/exit times; no arbitrary occupation-component
localization is asserted.

A deterministic Galilean change of variables gives the corresponding
whole-graph exclusion for

    V_t=c+beta(X_t-c t),

and a smooth deterministic moving coordinate gives analogous
statements when it converts the graph into a static one and preserves
local nondegeneracy of the jump map. These are coordinate variants,
not a result for arbitrary Borel b(t,x).

For a general spacetime graph b(t,x), the pathwise image is a curve
in two dimensions. An almost-everywhere identity along that curve
does not produce essential limits with respect to two-dimensional
Lebesgue measure, and there is no countable spatial essential-jump
set to which (SGA4) can be applied. For a graph constraint holding
only on a proper carrier, the short path intervals on either side of
a jump need not remain in that carrier. Those are the two precise
obligations not addressed by this theorem.
