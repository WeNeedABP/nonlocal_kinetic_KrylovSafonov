# Independent audit of actual high-contrast phase-origin hitting

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact sources:

- `carrier_packing_high_contrast_phase_hitting.md`, blob
  `273a097e6e90e58031fc6dd98074753c360393fe`;
- `root_scalar_kinetic_timechange_existence.md`, blob
  `a97a4cd0eb99ea5f9b710562be3512b38f415d86`.

Verdict: no gap found in the stated actual single-process construction.
It does not produce the difference of independent common-kernel paths
and does not contradict the authoritative Holder target.

## HPA1. Angular construction and signs

The selected constant-amplitude solution h_1 solves h_1'-u^2 h_1=-u;
its two-tail expansion is 1/u-1/u^4+O(|u|^-7). The negative-interval
lambda rescaling in HPH3 is correct. The matching function F has
derivative exp(x^3/3)/x^2 and ranges from minus to plus infinity, so
the endpoint is uniquely defined and tends to the stated finite x_0.
The negative-tail coefficient is asymptotic to
-lambda^(-1/3)/x_0. Its integral contribution diverges negatively,
whereas the rescaled middle interval stays bounded. Thus the negative
principal-value mismatch in HPH5 follows. Fixed-lambda smoothing of
the amplitude preserves that strict sign by the integrating-factor
continuity argument.

The correction k is negative and solves a k'-u^2 k=1, with integrable
tail -1/u^2. Since both Delta_0 and integral k are negative,
gamma=-Delta_0/integral k is indeed negative. The corrected derivative
h has expansion 1/u-gamma/u^2-1/u^4+O(|u|^-5); integrating gives
log|u|+C+gamma/u+O(|u|^-3). Zero total mismatch gives the SAME constant
on both sides. The chain rule for exp(e g) produces exactly
e F_e(gamma+e a h^2), which is strictly negative for the chosen e.

For sigma near two, normalized stable convergence is uniform on each
compact angular set. The small-mark absolute bound uses the bounded
ratio c_sigma/(2-sigma), and the large-mark bound uses e<sigma. They
give the claimed tail order |u|^(e-sigma), uniformly near two. The
transport term e gamma F_e+O(|u|^(e-2)) is strictly negative in both
tails and dominates it. Thus the global near-two inequality follows
from one fixed tail cutoff and then compact convergence.

## HPA2. Actual law and physical lift

For STC, the spatial inf-convolutions b_n are globally n-Lipschitz,
increase to b, and remain bounded by |y|/lambda. Scalar comparison
orders their adapted ODE solutions. Their common pathwise Lipschitz
bound makes the monotone limit continuous and the convergence uniform
on finite intervals. Local uniform convergence of b_n(.,y), for each
fixed y, and dominated convergence then give the original random ODE.
No future-dependent subsequence or Peano selection is needed.

The clock integral has slopes between 1/Lambda and 1/lambda. Its inverse
is a stopping time, and the absolutely continuous change of variables
gives D'=Y exactly. The time-changed stable jump compensator is
a(D,Y_-)nu dt; even symmetric compensation is preserved. The HPH
amplitude satisfies the continuity premise because its two angular
tails have the same constant value and |Y/a|<=|Y|/lambda at the origin.

With r=((1+sigma)|D|)^(1/(1+sigma)), the physical transport factor is
r^(e-sigma)u(eF-uF'). The stable velocity generator has the same
r^(e-sigma) factor. This verifies HPH11, including the inequality
r^(-sigma)(r+|Y|)^e >= (r+|Y|)^(e-sigma). Equal angular tail constants
make U continuous across D=0 and eliminate a spatial delta source.

## HPA3. Annular Ito and hitting

The operational stable velocity spends zero Lebesgue time at zero;
the bi-Lipschitz clock preserves this. Since an absolutely continuous
D has derivative zero almost everywhere on its zero set, D'=Y implies
the zero set of D also has zero time measure. Predictable annular
compensation therefore excludes nonzero velocity jumps at D=0.
On a stopped phase annulus every D zero is consequently transverse.
An infinite accumulation would force Y or its left limit to be zero
at D=0, contradicting the annular lower radius. Thus only finitely
many zeros occur on each stopped compact path interval.

The spatial singularity of U_D has exponent sigma/(1+sigma)<1 and
is integrable along each such crossing. Velocity derivatives and the
absolute jump generator are bounded on the annulus; outside jumps
are square-integrable for the martingale because 2e<sigma.
The stated nonsmooth Ito passage is consequently legitimate.
One equivalent implementation is to mollify only the TEST U in D,
apply ordinary Ito with the actual coefficient unchanged, and pass
to the limit: the velocity terms are uniformly bounded on slightly
enlarged annuli, while transversality pays the spatial derivative.
Further stopping on the finite crossing count can be used before
removing that localization. No coefficient convolution is required.

Stopped positivity of U gives the uniform expected exit-time bound
and upper-exit probability in HPH12. Inner-hit-before-outer events
decrease with the inner radius; their probabilities stay at least
one half, and the stopped times increase with a uniform expectation
bound. On the intersection their limit is finite. Either a zero is
already reached at one of these times, or cadlag convergence gives
the origin as the left limit. Continuity of D and the exclusion of
velocity jumps at D=0 identify the actual state there with the origin.
Thus the claimed positive-probability finite-time hit follows.

This independently verifies the contrast calibration at the stated
scope: a genuine scalar even stable-comparable kinetic row can hit
its phase origin for sufficiently large contrast and sigma near two.
No assertion about pair-row realization, arbitrary source traces, or
failure of Holder continuity is inferred from that fact.
