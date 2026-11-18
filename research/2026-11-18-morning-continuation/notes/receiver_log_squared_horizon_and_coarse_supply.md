# Compatible log-squared tails and a quantitative mixed coarse face

18 November 2026. LTH29 v1. The same actual physical horizon can have an all-moment fine decoder and logarithmic-square relative upper bounds on every honest one-block likelihood. This gives a signed coarse supply on partially integrated faces.

## Matched observer

Write sigma=2s for the velocity order. In the free coordinates and notation of TKH29 choose c_1,c_2>0 with c_1+c_2<lambda. Add to its independent physical horizon observer at mark time u in [t,T] the deterministic common intensity
$$
 c_2 m(|w|/(T-u)^{1/\sigma})|w|^{-d-\sigma}dw\,du,\qquad
 m(r)=\exp[-\log^2(2+r)].
$$
The original exponential channel of TKH29 uses c_1. The time-to-go derivative subtracts the sum of the two deterministic same-axis intensities at the actual current time. Its residual lower row is at least lambda-c_1-c_2, and its rough contrast has not increased. The two channels can be independent convolutions in the observation law. The TKH global log gradient bound for the standardized density is preserved after convolution, by translating just the exponential channel. Denote the standardized resulting probability density by K in the orientation ((x_free+tv)/h^(1+1/sigma),v/h^(1/sigma)), h=T-t.

For every finite p the added standardized law has a finite absolute p moment. In fact for some b>0 the full two-channel observation Z has
$$
 E\exp[b\log^2(2+|Z|)]<\infty.                                      \tag{1}
$$
In the standardized variables 0<u<1 the direction is (-uw,w) and (1-u)^(1/sigma)<=1. The second moment of small compensated increments is finite; the bounded-jump part has all coordinate exponential moments by its symmetric Levy formula. The additional large jumps have a uniformly finite activity. Their individual mark distribution, conditional on being in this part, has a finite exp[b_0 log^2(2+|mark|)] moment for fixed sufficiently small b_0>0. Their count N is Poisson. Conditional on N, 2+sum |mark| is at most (2+N)(2+max |mark|). Squaring the logarithm costs a factor two. The expectation of the exponential of the resulting maximum is bounded by one plus N times the single mark moment. The remaining factor exp[2b log^2(2+N)] and this linear N are integrable. The exponential TKH channel and the bounded-jump component are included by the same two-term logarithmic inequality with b decreased. This proves (1).

There are constants c,C>0 with
$$
 c\exp[-C\log^2(2+|z|)]\le K(z)\le C                                \tag{2}
$$
everywhere for its positive continuous representative. For the lower bound fix two positive-length separated time intervals inside (0,3/4) in standardized variables. On each interval split off a finite Poisson packet of positive rate with marks of density proportional to exp[-D log^2(2+|w|)] for D sufficiently large. This is dominated by the added channel: for large radius the difference of the two leading log-square coefficients pays the algebraic factor |w|^(-d-sigma) and the fixed scaling of the logarithm; near zero that factor diverges. A sufficiently small packet intensity gives domination globally. Condition on exactly one packet mark in each interval. The times lie in the two separated intervals, and the map of the pair of marks is
$$
 (w_1,w_2)\longmapsto(-u_1 w_1-u_2 w_2,w_1+w_2).
$$
Its inverse and determinant are bounded above and away from degeneracy uniformly there. Evaluating the product density at the inverse yields a lower bound c exp[-C log^2(2+|z|)] at every z. All the remaining independent noise, including TKH, has positive probability in some fixed ball. Translation by a point of that ball preserves the lower profile with an enlarged C. Integrating the two timestamps and this remaining event proves the first part of (2). Global log-Lipschitz comparison integrated on a unit ball proves the second part since K is a probability density. This argument does not require a physical kinetic heat kernel.

If ordinary correct original sources are separated by a fixed positive kinetic distance, their common honest decoder has observed mistake mass at most C exp[-c(log(1/h)-C_R)_+^2], using (1) in the physical scales. The constants may depend on the fixed cap through the separation. In particular the rate in z=-log(h)/sigma exceeds every predeclared linear exponential as z tends to infinity. On a nested band one uses the actual d(z)-to-width ratio against (1).

## Logarithmic likelihood and mixed coarse supply

Use OTR29's fixed one-block cap. At every physical time under consideration let p_i be the observed full one-block conditional densities and g_i their original good subdensities. Assume g_1 has at least c_0>0 physical source mass in a fixed compact; this follows from its one-block failure probability a bounded away from one together with the original path's fixed positive phase moment. Work in a bounded absolute time interval and 0<h<=H<=1. From (2), with Q=d(1+2/sigma),
$$
 p_0(y)\le C h^{-Q},\qquad
 g_1(y)\ge c h^{-Q}\exp[-C(1+|\log h|^2+\log^2(2+|y|))].             \tag{3}
$$
Indeed over that compact the physical standardized distance from y is bounded by C(1+|y|)h^(-1-1/sigma). The true full p_0 law has a uniform finite log-square moment: combine the original positive moment with (1) for its independent observation. No regularity in physical time is used.

Take k conditional copies of the original path with possibly different deterministic observation times and positive widths h_j. Let x be any original dominant sublaw of the full tensor of p_0 at those coordinates, of mass >=mu>0. Let y be an original rare surviving law that includes the product of its all-good original statuses (in particular the global qth-failure rule). Jensen and (3) give
$$
 \int x\log(x/y)\le C\sum_{j=1}^k(1+|\log h_j|^2),\qquad
 \int x^{1-\theta}y^\theta
 \ge |x|\exp[-C\theta\sum_j(1+|\log h_j|^2)/|x|].                   \tag{4}
$$
To see the first inequality use x<=product p_0, y>=product g_1, and bound each positive logarithmic ratio by (3) integrated against p_0. At the given positive floors the negative part of x log(x/y) is integrable since its pointwise magnitude is <= y/e whenever x<y. This justifies Jensen for the probability x/|x|.

Suppose the widths off one fixed coarse group are drawn with normalized density proportional to h^(-Gamma) on [h_f,H] in each group, with Gamma<=Gamma_*<1; copies in a group may share the same width, and different groups may share a common unobserved bit exactly as before. The fixed H>0 is structural. Uniformly over 0<h_f<H, each width has bounded second log moment depending only on H,Gamma_* (it is a lower truncation of the corresponding integrable law on (0,H]). Averaging (4) with Jensen gives a mixed coarse affinity at least mu exp(-C k theta/mu). The same conclusion holds after independent averages over bounded physical horizons provided all stipulated compact-mass and moment bounds are uniform there.

For the fully conservative x of mass one and OSR29's frozen epsilon>0 signed density, a quantitative bound holds without a small-theta limit:
$$
 \mathbb E_{\rm face}\int x[(y/x+\epsilon)^\theta-\epsilon^\theta]
 \ge \theta\epsilon^\theta\log(1+\exp[-Ck]/\epsilon).                \tag{5}
$$
The pointwise inequality exp(v)-1>=v first bounds the left below by theta epsilon^theta times the joint (x, width, horizon) expectation of log(1+y/(epsilon x)). The function u -> log(1+exp(u)) is convex, and the joint expectation of log(y/x) is at least -Ck by (4). This proves (5). The constants are independent of k,theta and the fine endpoint while depending on the fixed coarse age, the fixed time strip, the cap's uniform one-block compact good mass and the structural observer data. Estimates (4)-(5) are coarse supplies. They do not estimate the active true marked source in the intermediate region.

Inputs are TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49, PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c, OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e with matching review d5190ba9f2d942112d2587b01f9521da192aff58, and OSR29 v1 825c5b088b9cbf7f1a816b08df24c8c3407499ee for the particular signed functional.
