# A whole-occupation graph cannot absorb transverse jumps through a continuous base

Date: 2026-10-28. Mechanism proposed by `/root`; proof written and reconstructed
by `/root/label_rigidity` after discussion. Status: complete auxiliary candidate.
This note concerns a graph constraint on the ENTIRE occupation in an open
patch. It must not be applied to PSH's graph constraint only on a singular
projected carrier. The unrestricted target remains unresolved.

## WGC1. Statement and exact scope

Let X be a continuous adapted R^d-valued process, and let V be a cadlag
R^d-valued semimartingale. Assume its jump compensator is

    K_t(w) dw dt,

where, on each fixed annulus away from zero, K has a finite deterministic
upper bound by an integrable function of w. Suppose on an open spacetime
patch O subset (0,T) x R^d it also satisfies

    K_t(w)>=lambda |w|^(-d-sigma), 0<sigma<2, lambda>0,

for every nonzero w at occupation-almost every base point in O. The original
stable upper and lower hypotheses are more than sufficient. Neither transport
X'=V nor evenness nor the absence of a continuous velocity martingale is
needed for this particular lemma.

Let n:O->S^(d-1) and c:O->R be jointly Borel, with CONTINUOUS spatial sections
x->n(t,x),c(t,x) for each fixed t. No common modulus, positive Hölder exponent,
time continuity, or time integrability of their sup norms is assumed.

Assume the WHOLE occupation in O obeys the graph constraint

    n(t,X_t).V_t=c(t,X_t)
       for dt tensor P-almost every (t,path) with (t,X_t) in O. (WGC1.1)

Then

    E integral_0^T 1_O(t,X_t)dt=0.                            (WGC1.2)

In particular, a law with positive occupation in O cannot be entirely
monokinetic there with a spatially continuous Borel-time field b(t,x) in
dimension one. The same conclusion holds for a full affine hyperplane
constraint in any dimension.

This is stronger than the critical-Hölder condition for a WHOLE graph, but
weaker in scope than CHX: CHX excludes occupation on a regular graph even
when the actual law also visits points outside that graph. WGC requires
(WGC1.1) throughout the open patch and does not make that latter assertion.

## WGC2. Almost every physical time has a uniform spatial trace

First work in a compact product box J x K whose interior is contained in O,
where K is a compact spatial ball and J is a compact time interval. The map

    F(t)=(n(t,.),c(t,.)) in C(K;R^(d+1))

is Borel into a separable Banach space. Indeed all countably many evaluations
on a fixed countable dense subset of K are Borel, and those evaluations
generate its Borel sigma-algebra; continuity of the spatial sections supplies
the C(K)-valued range. Individual sup norms are finite on K, but need not
be bounded as t varies.

Lusin's theorem for a finite time measure and a separable metric-valued Borel
map gives compact time sets E_m in J such that F restricted to E_m is
continuous in the sup norm and Leb(J minus E_m)<1/m. Their union covers J
up to a null set: its complement has measure at most inf_m 1/m=0. Almost
every point of each E_m is a two-sided Lebesgue density point of that set,
after discarding the endpoints of J. Thus, outside one deterministic null
time set N_(J,K), every s belongs to at least one E_m, is a density point of
E_m, and satisfies

    ||F(t)-F(s)||_(C(K))->0 as t->s through E_m.                (WGC2.1)

No spatial Lusin approximation has been made. The continuity already assumed
in the spatial variable is retained exactly; Lusin is applied only to time
with values in C(K).

Take a countable collection of compact product boxes whose interiors cover O.
The union N of their exceptional time sets is still Lebesgue-null. Every
nonzero jump of V occurs at a time outside N, almost surely. To see this,
restrict jumps successively to 1/k<|w|<k; their expected number at times in N
is zero by the dt compensator and the annular upper bound. Take the countable
union over k. This conclusion does not require jump independence or a Markov
description.

## WGC3. Every jump inside the patch must be tangent

By Fubini, choose a probability-one set of sample paths on which (WGC1.1)
holds at almost every physical time when the base lies in O. Also choose
paths on which X is continuous, V is cadlag, and all nonzero jump times avoid N.

Fix such a path and a jump time s with (s,X_s) in O. Choose a product box
J x K from the countable cover with s interior to J and X_s interior to K.
Continuity of X gives a pathwise open time neighborhood of s in which the
base remains in the box's interior. Choose E_m from WGC2 for this s and box.
Since s is a density point of E_m, the intersection of E_m with the path's
full-measure set of graph times contains sequences t_k^- increasing to s
and t_k^+ decreasing to s from both sides. All their base points stay in K.

Along both sequences, (WGC2.1) and spatial continuity at time s give

    n(t_k^pm,X_(t_k^pm))->n(s,X_s),
    c(t_k^pm,X_(t_k^pm))->c(s,X_s).

The cadlag velocity limits are V_(s-) on the left and V_s on the right.
Passing the exact graph identity to each limit yields

    n(s,X_s).V_(s-)=c(s,X_s)=n(s,X_s).V_s.

Consequently every such jump satisfies

    n(s,X_s).Delta V_s=0.                                    (WGC3.1)

The argument would fail if graph times were only those in a nonopen Borel
carrier: after a jump there need not be any graph times accumulating from
the right. This is the precise reason WGC does not settle PSH's singular
component by itself.

## WGC4. The jump compensator gives the contradiction

Fix an annulus A={a<|w|<b}, 0<a<b<infinity. Because X is continuous,
(t,X_t)=(t,X_(t-)) is predictable, so

    1_O(t,X_t) 1_A(w) 1_{n(t,X_t).w !=0}

is a predictable jump test. WGC3 says its sum over actual jumps is zero
almost surely. Taking its compensator and using the lower bound gives

    0 = E integral_0^T 1_O(t,X_t)
                 integral_A 1_{n(t,X_t).w !=0} K_t(w)dw dt
      >= lambda [integral_A |w|^(-d-sigma)dw]
                 E integral_0^T 1_O(t,X_t)dt.

For every unit n, its orthogonal hyperplane has Lebesgue measure zero, so the
full positive annular integral remains. This proves (WGC1.2). All counts are
integrable by the annular upper bound.

## WGC5. Application boundary and continuation point

LSP gives an immutable spatial tag, not a velocity graph on the entire law.
PSH gives a conditional velocity hyperplane only on the singular part of a
projected occupation. That part may have a nonopen dense carrier which the
post-jump trajectory leaves instantly. WGC makes no assertion that such a
carrier has right traces, and supplies no countable open covering on which
the full law satisfies the graph identity.

Thus WGC rules out a stronger possible degeneration: a whole occupation
locally constrained to spatially continuous hyperplanes, even with arbitrary
Borel physical-time dependence and no spatial Hölder modulus. To apply it
to arbitrary Borel hyperplanes requires genuinely new information, either
spatial regularity plus whole-occupation support, or a justified right-trace
statement on the singular carrier. Mere Borel measurability and spatial Lusin
approximation supply neither.

The proof was developed directly from the jump compensator. Its only general
measure-theoretic inputs are Lusin's theorem for a separable metric-valued
map, the Lebesgue density theorem, and Fubini. No external regularity theorem
or uniqueness theorem is imported.
