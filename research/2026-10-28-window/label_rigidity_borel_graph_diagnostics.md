# Exact diagnostics for an arbitrary Borel velocity graph

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: checked elementary auxiliary constructions and an exact trace
obligation. None satisfies the full stable kinetic hypotheses, and none is
a counterexample to the research target.

## BGD1. Finite variation, martingality, and a dt clock do not suffice alone

Let tau be an exponential time of rate q>0 and let S be an independent fair
sign. Define on [0,T]

    V_t=S 1_{t>=tau},  X_t=S(t-tau)_+.

In the natural right-continuous filtration this is a bounded cadlag velocity
martingale, has finite variation, no continuous velocity martingale, and a
continuous kinetic position with X'=V almost everywhere. Its jump compensator is

    q 1_{t<tau} dt (delta_1+delta_(-1))/2.

Thus its velocity jumps are centered and increment-even, and the jump clock
is absolutely continuous in physical time. Nevertheless

    V_t=b(X_t) for dt tensor P-almost every (t,path),
    b(x)=1 if x>0, 0 if x=0, and -1 if x<0.                    (BGD1.1)

The only failure at the actual jump instant is irrelevant to dt occupation.
At a deterministic t>0 the position law is

    e^(-qt) delta_0(dx)
      +(q/2)e^(-q(t-|x|)) 1_{0<|x|<t}dx.

It is monokinetic on both the singular and absolutely continuous components.

This construction has atomic jump marks and loses all noise after the first
jump. It violates the full stable density and lower bound. It refutes a
proposed exclusion based ONLY on finite-variation velocity, the martingale
property, increment centering, kinetic transport, and dt jump times. It does
not refute an argument which uses full mark density and persistent lower
ellipticity. In particular ICG with time-independent b has that latter input.

## BGD2. Continuous mark density alone does not replace a dt clock

Fix a deterministic a in (0,T), and let W be a nondegenerate symmetric random
variable with an absolutely continuous bounded compactly supported density.
Reveal W at time a and set

    V_t=W 1_{t>=a},  X_t=W(t-a)_+.

The velocity is again a martingale with one jump, and

    V_t=b(t,X_t) for dt tensor P-almost every (t,path),
    b(t,x)=0 for t<=a, and b(t,x)=x/(t-a) for t>a.

Every spatial section of b is continuous. The compensator has the time atom
delta_a(dt) Law(W)(dw), so this does not meet WGC's dt-clock hypothesis.
It shows why WGC must explicitly exclude deterministic exceptional time sets
from the jump measure; spatial continuity alone is not sufficient for an
arbitrary jump clock.

## BGD3. The saved polygon example also carries one Borel velocity graph

The saved DFP construction uses one null Borel additive subgroup H containing Q,
a number c outside H, a fixed H-supported initial random variable Z, and paths

    X_t=Z+(1-I)c+P_N(t),

where every segment of every P_n has rational intercept and rational slope.
Its cadlag velocity is the corresponding rational slope. Its original claim
concerned one immutable spatial tag. There is an additional exact observation:
the whole occupation is also monokinetic for ONE Borel field, simultaneously
for every level n and every equivalent level mixture.

Indeed on a segment of slope r in Q and label I, the position lies in the coset

    (1-I)c+H+t r.                                            (BGD3.1)

For two distinct pairs (I,r),(I',r'), their cosets can coincide only when

    (I'-I)c+t(r-r') in H.

When r=r' and I!=I', this is impossible because c is outside H. When r!=r',
the exceptional times form one affine image of H and hence a Lebesgue-null
set. Taking the countable union over all pairs leaves a deterministic null
set N. For every t outside N, all cosets (BGD3.1) are pairwise disjoint.

Enumerate the pairs (I,r). Define b(t,x) to be r at the first coset in that
enumeration containing x, and zero if none does. Every membership predicate
is Borel, so b is Borel. Then, outside N and the countable segment endpoints,

    V_t=b(t,X_t).

All DFP velocities have only finitely many jumps at each level and therefore
finite variation. This reinforces that geometric path regularity by itself
does not exclude an arbitrary Borel kinetic graph. The construction does not
supply a velocity martingale with the actual stable compensator; in particular
its velocity jumps occur on deterministic dyadic time grids.

Source inspected in full: `dynamic_fixed_partition_frostman_obstruction_20261027a.md`,
Git blob d80d8589cf972a0a1740b5754a637ef4c8701287. The subgroup and polygon
properties used above are precisely those proved in its DFP1--DFP3.

## BGD4. The exact Palm trace that a full Borel graph would have to break

Now return to an ACTUAL law with the full stable hypotheses in dimension one,
and suppose hypothetically that V_t=b(t,X_t) for dt tensor P-almost every
point on a nonempty time interval. Choose any nonzero finite absolutely
continuous increment channel J(w)dw below the stable lower kernel, and mark
it among original jumps. Restrict births to a compact interior time interval
so every child has a positive remaining horizon.

At birth, condition on the physical base (s,X_s) and the pre-jump velocity.
The selected receiving velocity is distributed with density proportional to
J(v'-V_(s-)). Because X is continuous, the graph value b(s,X_s) is a single
fixed scalar at that base. Therefore the birth measure beta_J gives the graph

    G={(t,x,v): v=b(t,x)}

zero mass:

    beta_J(G)=0.                                             (BGD4.1)

The ordinary actual phase occupation rho, by the hypothetical graph identity,
is carried by G. Let eta_h be the normalized original post-jump child occupation
over ages (0,h), with actual continuations retained. The elementary count/Fubini
identity gives eta_h<<rho; hence eta_h is also carried by G. Path right
continuity and finite-channel compensation give weak convergence

    eta_h -> beta_J as h decreases to zero,                   (BGD4.2)

against continuous compact tests (with the usual interior localization and
normalization). The two assertions are compatible because G is only Borel.

They force failure of uniform integrability of d eta_h/d rho. If those
densities were uniformly integrable, weak convergence of finite measures
would pass to fixed Borel sets by approximation of bounded measurable tests
in L1(rho), giving beta_J<<rho and beta_J(G^c)=0. This contradicts (BGD4.1)
and the positive birth mass. Equivalently choose compact sets inside G carrying
arbitrarily much of rho and use (BGD4.2) to see that the children must move
their mass to rho-small complements. Hölder's inequality then forces their
relative Lp norms to diverge along a subsequence for every p>1.

The saved renewal upper bound does not exclude that divergence: for a fixed
channel rate q it permits a relative second moment of order 1/(q h) at young
age. In contrast, the bounded-relative-moment regime q_epsilon h_epsilon>=c
uses shrinking jump channels; their birth measures then converge back to rho,
so (BGD4.1) has no fixed positive displacement left in the limit.

Thus the explicit missing estimate is a right trace for this original
finite-channel birth measure against the graph, or an actual-process uniform
integrability bound for the young-age children that would imply that trace.
WGC proves the trace under whole-graph spatial continuity by a different
pathwise argument. CHX and ICG avoid graph occupation under quantitative
regularity in one coordinate. None of these conclusions supplies the Borel
trace from the full stable characteristics alone.
