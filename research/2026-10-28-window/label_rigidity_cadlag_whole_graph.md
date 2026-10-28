# Spatially cadlag whole-occupation graphs also exclude continuous jump marks

Date: 2026-10-28. Author: `/root/label_rigidity`, extending `/root`'s WGC
time-Lusin mechanism. Status: complete auxiliary candidate.
This is a WHOLE-occupation graph theorem in dimension one. It is not a
theorem about a graph only on a singular projected carrier.

## CDG1. Statement

Use WGC's actual-law hypotheses with scalar continuous X and scalar cadlag V,
an absolutely continuous-in-time and velocity jump compensator K_t(w)dw dt,
the annular upper bound, and a positive stable lower bound on an open
spacetime patch O. Transport and increment evenness are unnecessary here.

Let b(t,x) be jointly Borel, and suppose that for each fixed physical time
its spatial section is cadlag: right-continuous with finite left limits.
No uniform variation bound, common modulus, or temporal regularity is imposed.
If the ENTIRE occupation in O satisfies

    V_t=b(t,X_t) for dt tensor P-almost every point in O,       (CDG1.1)

then the occupation of O is zero.

Thus WGC's spatial continuity can be weakened to spatial cadlag regularity
for a whole monokinetic graph. Dense sets of spatial jumps are allowed.
An arbitrary Borel section need not be cadlag or have finite one-sided limits.

## CDG2. Time measurability and Lusin traces

For a compact spatial interval K=[A,B], t->b(t,.) is a Borel map into the
separable Skorokhod space D(K) with its J1 topology: evaluations on a fixed
countable dense set, together with the right endpoint, generate its Borel
sigma-algebra, and all those evaluations are Borel by the joint assumption.
Time Lusin followed by the density theorem therefore provides, at almost
every physical time s, a density-one compact time set on which these spatial
paths converge to b(s,.) in J1 as t->s.

Here is an explicit compact-graph formulation which also verifies the
measurability needed in that argument. It avoids needing a uniform bound
on b as time varies. Put theta(v)=v/(1+|v|), and let

    F_t=closure{(x,theta(b(t,x))):x in K}
              subset K x [-1,1].                             (CDG2.1)

Cadlag spatial sections imply that this is the closure of the same graph
sampled only at rational x in (A,B), together with the endpoint values.
Every graph value is obtained by rational approximation from the right;
left limits are already in the closure. Consequently, for every relatively
open set W in the compact phase rectangle,

    {t:F_t intersects W}

is a countable union of Borel conditions on those samples. Thus t->F_t is
Borel into the compact metric hyperspace of nonempty compact subsets with
Hausdorff distance. Applying Lusin and the density theorem to this map gives
exactly the following usable trace: outside a deterministic null time set,
each s belongs to a compact time set E having density one at s, and

    dist_H(F_t,F_s)->0 as t->s through E.                     (CDG2.2)

This compact-graph proof is sufficient by itself; no analytic-projection or
uncountable-selection measurability assertion is hidden in (CDG2.1).

For every interior x in K, the vertical fibre of F_s is the finite set

    {theta(b(s,x-)), theta(b(s,x))}.                          (CDG2.3)

Indeed every spatial sequence approaching x has a subsequence approaching
from one side or equal to x, and the one-sided cadlag limits give precisely
these possibilities. The values are finite, so theta's endpoints +/-1
do not occur in that fibre.

Equivalently, the same fibre conclusion follows directly from J1 convergence:
if f_j->f in J1 and x_j->x in the interior, any convergent sequence f_j(x_j)
has limit f(x-) or f(x). The aligning homeomorphisms move x_j by o(1), and
uniformly align f_j with f, proving that statement.

## CDG3. Post-jump receiving support is finite

Use a countable family of compact product boxes with interiors covering O.
The union of the exceptional time sets from CDG2 is deterministic and null.
As in WGC2, the jump compensator gives probability zero to any nonzero jump
at those times, by successively restricting to finite annuli.

Fix a sample path on which (CDG1.1) holds at almost every physical time.
Let s be a jump time with (s,X_s) interior to one of the boxes, outside the
exceptional set. Continuity of X keeps the base inside that box for a short
time after s. Intersect the path's full-measure set of graph times with the
density-one time set E in CDG2, and choose t_j decreasing to s there. Then

    (X_(t_j),theta(V_(t_j))) belongs to F_(t_j),
    (X_(t_j),theta(V_(t_j)))->(X_s,theta(V_s)).

Hausdorff convergence (CDG2.2) gives (X_s,theta(V_s)) in F_s. Therefore

    V_s in S(s,X_s),
    S(t,x)={b(t,x-),b(t,x)}.                                 (CDG3.1)

Only the post-jump trace is needed. There is no assumption that the field's
actual value at the jump point already equals the post-jump velocity.

## CDG4. Compensation rules out all such jumps

The left limit b(t,x-) is jointly Borel, for example as the pointwise limit
of b(t,x-1/n) in local spatial coordinates. Hence S(t,X_t) is a predictable
finite-valued set: X is continuous and both deterministic fields are Borel.
For every fixed annulus A, the compensator of jumps satisfying

    (t,X_t) in O, Delta V_t in A,
    V_(t-)+Delta V_t in S(t,X_t)

is zero, because the mark density is absolutely continuous and the receiving
set S(t,X_t)-V_(t-) has at most two points. CDG3 says that every jump in O
satisfies this receiving restriction. Therefore the expected number of
annular jumps in O is zero. The stable lower bound on that same annulus gives

    0>=lambda [integral_A |w|^(-1-sigma)dw]
                      E integral_0^T 1_O(t,X_t)dt,

which proves the statement.

## CDG5. Exact limitation

For a partial Borel carrier, the actual path can leave the graph immediately
after the jump, so there need not be graph times t_j decreasing to s. Neither
CDG nor WGC supplies that missing right trace. They cannot be applied directly
to PSH's singular component unless its graph identity holds for the whole
occupation in an open patch.

The proof relies on a finite spatial cluster fibre, not on a positive Hölder
modulus. A fully arbitrary Borel graph can have a spatial graph closure whose
vertical fibre is all of R; the DFP monokinetic encoding in BGD3 illustrates
why this possibility cannot be discarded. The unrestricted target remains
unresolved.
