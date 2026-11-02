# Audit of the strong free collision/graph diagnostic

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact source: `root_strong_collision_graph_trace_diagnostic.md`,
blob `99dfdee2938ee6b56c70497c1f52e8036911297c`.
Verdict: PASS, including all factors, signs, and rank pushforwards.

The graph v=1_C(x-t) carries the moving singular population and misses
the smooth stationary population only on an ordinary occupation-null
set. The cumulative F_t is continuous and strictly increasing because
p is strictly positive and the Cantor law is nonatomic. Thus it pushes
the total position law to uniform rank. Its restriction to C+t has
mass exactly one half of the shifted Cantor measure, and injectivity
gives (F_t)_#mu_C,t=2 1_(G_t)dm. In particular |G_t|=1/2. The sets
and maps used in these formulas are Borel: F is jointly continuous,
Q is its strictly monotone inverse, and C is compact.

The two different-population orientations each have probability 1/4.
Their relative speeds have magnitude one. With a symmetric mollifier
their equal tube integrals add to exactly the factor 1/2 in FGT2;
without symmetry the reflected mollifiers give the stated same bound.
Same-population paths are distinct almost surely and have zero relative
speed. Hence every positive tube power, the pathwise count N<=1, and
the endpoint/noncollision qualifications are correct.

For the stationary population, dR is minus one half of the shifted
Cantor Stieltjes measure in time. Averaging its population weight 1/2
and its smooth starting density produces
-1/4 p(x)dt mu_C,t(dx) at velocity zero. The moving population gives
the opposite +1/4 measure at velocity one. Their total variations add,
giving FGT3 and the pathwise bound TV(R)<=1/2.

Pushing that signed physical current to rank multiplies the Cantor
measure by two, so Xi has coefficient (1/2)p(Q)1_G against
delta_1-delta_0, exactly as in FGT4. Its total-variation base density
is p(Q)1_G, whereas its signed base projection vanishes. Since
partial_v 1_(0,1)=delta_0-delta_1, the positive primitive in FGT5 has
the correct sign and factor. It also agrees directly with PRC10:
one half of the expected different-population meeting count fills
the velocity interval (0,1).

On G_t the ordinary velocity is one, yet Xi has a nonzero negative
velocity-zero component on exactly that base. Thus even the bounded
rank-base density does not validate an ordinary graph representative
on the current. All claimed strong geometric/time properties hold,
but this example has zero jump source. It cannot refute any claim
that additionally uses the actual stable lower source; the source
explicitly preserves that distinction.
