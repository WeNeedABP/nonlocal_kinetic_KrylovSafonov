# Independent reconstruction of the conditional pair-trace criterion

Date: 2026-10-28. Reviewer: `/root/mixed_current`.
CANDIDATE_VERSION: `label_rigidity_conditional_pair_trace_obstruction.md`,
Git blob `984b43bfb17bd8acf98fb6fbd81defc50a7ffecc`.

PROVENANCE: read the whole candidate; independently reconstructed its
weak-L1 trace passage, digit convolution, free kinetic realization, and
conditional-versus-averaged crossing measures. The reviewer previously
audited RTB and derived the PCT/PFA pair estimates used by CPT1.

VERDICT: **NO_GAP_FOUND** in CPT1--CPT4. The sufficient product-space
uniform-integrability estimate is not proved for the stable law, and
the free example is not an admissible stable-kernel counterexample.

## 1. Product-space uniform integrability really supplies the required trace

For fixed r, the smoothed CDF composed with the first path differentiates
to q_r. On compact time intervals, the mollifier derivative is bounded
and the bounded-jump moment assumptions give the required integrability
of V and the independent copy. Thus the pathwise time-derivative formula
is justified before taking r to zero.

Uniform integrability of R_r implies that of q_r because |q_r|<=R_r.
Dunford--Pettis gives a subsequence weakly convergent in L1(P dt).
The PFA convergence of M_r to M in L1(P dt) passes the derivative identity
against h(omega) eta(t), with h bounded measurable and eta compactly
supported and smooth. Hence for every eta in a countable determining
family the scalar distributional identity holds for almost every path.
Density of that family and Fubini extend it to all time tests. The
result is a W1,1 path representative with integrable derivative.

Under the separately stated terminal nonatomicity and continuity of X,
the actual CDF rank M is continuous. It therefore agrees everywhere
with that representative. Weak L1 lower semicontinuity gives the stated
expected total-variation bound. These are stronger than the localized
rank-interval integrability hypotheses in RTB, so the criterion genuinely
closes that trace interface if its new uniform-integrability premise
can be established.

## 2. The complementary digit computation is exact

The coefficients 2*4^(-n) are the odd binary positions and 4^(-n) the
even positions. Independent fair bits therefore make A+B uniform on
[0,1], apart from the immaterial ambiguous binary expansions. Each
separate law is nonatomic and supported on a zero-Lebesgue-measure
compact digit set. Since 2/3-A has the same law as A,

    A-B = 2/3 - [(2/3-A)+B]

has the uniform distribution on [-1/3,2/3]. The rational mixtures remain
nonatomic and singular and acquire full support. Their Gaussian-damped
positive weights give every finite moment. Mixing the independent
differences gives exactly the sum of interval indicators in CPT2.1;
its total weights sum to one, so g<=1. Dense rational differences put
every point inside an interval of positive weight.

## 3. Every path has singular rank despite a bounded averaged current

For the free V=I law, the mixed CDF and its two path formulas follow
directly by translation. The singular CDFs are strictly increasing by
full support, continuous by nonatomicity, and have derivative zero
Lebesgue almost everywhere. Translation or reflection preserves this
last property for each fixed path, while strict monotonicity persists
on every nonempty interval. Thus the ranks are singular BV and not AC.

Tonelli proves exact spatial visibility of the tag on dt times path
measure, although the two measures have full topological support. A
positive atom or a fixed support gap is not being used in this example.

The two opposite-tag pair cases each have probability one quarter.
Their crossing time is the same A-minus-B mixture variable, and |W|=1.
Hence their combined crossing density is g/2. The identity
G''=2 E[delta(Y) W^2] gives G''=g, so G is indeed C1,1. For an even
mollifier the prelimit expectation is exactly (phi_r*g)/2<=1/2.
No factor of two or sign changes this conclusion.

One can also see the failure of product-space uniform integrability
directly. Conditional on each first path, R_r is one half of a translated
or reflected mollification of a singular measure. It tends to zero for
Lebesgue almost every time. Therefore R_r->0 for P dt-almost every
point, whereas on every nonempty compact interval J,

    lim int_J E R_r(t)dt = (1/2) int_J g(t)dt > 0.

Vitali convergence would contradict this if the family were uniformly
integrable on P dt. The signed q_r has a fixed sign on each tagged path,
so an internal signed cancellation does not repair the example.

This establishes exactly the source's warning: even a uniform L-infinity
bound after averaging over the first path is too weak. Conditioning on
that whole path turns its velocity into a fixed signal and does not
preserve the original two-martingale characteristic calculation. A
stable-law proof must pay that conditional interface or use another
actual chain rule. No repair requested.
