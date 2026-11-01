# Audit of exponential-observation flux estimates

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_exponential_observation_flux.md`.
Verdict: NO_GAP_FOUND for EXF1--5 under the stated common independent
observation, finite mass, and finite entropy/cap hypotheses.

The posterior lift Q has the recent output marginal but the old
conditional latent/noise law; it must not be confused with the new
latent law. Its relative entropy is exactly D. Exponential integrability
of |U|/(2R) and the entropy variational formula therefore give the
old posterior first-noise-moment bound, while the genuine new joint
law retains the original noise distribution. Triangle/Jensen gives
EXF1, with no latent entropy or moment assumption.

For EXF2, on the high-density region log f>T/2>2 one has T<=2log B
and f log f<=2(f log f-f+1). Thus
fT^p<=2^(p+1)(log B)^(p-1)(f log f-f+1), with the asserted constants.
The complementary tail is bounded by the fixed exponential moment
of T^p. The B=1 and p=1 conventions are consistent because the
high-density region is empty when B=1. Posterior Jensen yields EXF3.

The same final observed pair can be viewed as first receiving the
exponential noise and then the independent Gaussian, because those
observations commute. Hence root GRF applies with precisely the same
entropy D. Its spatial score bound and EXF3 at p=2 give EXF4. This
is an absolute bound, so the physical current's minus sign relative
to the noise flux j does not affect it. The spatial inverse block
is the full inverse-Schur block, as required.

The potential V_R has bounded gradient and Hessian exactly as stated.
The source shift domination is pointwise before integration over the
actual adapted A mark; only its uniform exponential moment is used.
Upper-q Gaussian tilt supplies that moment, and symmetric small-mark
Taylor expansion supplies the O(q) collision payment. No extension
to untruncated stable exponential moments is made. The shift-KL
quadratic estimate uses the zero mean score and Hessian bound; the
linear estimate uses the bounded gradient. Its stable-tail threshold
alpha>1/2 is correctly identified.

Finally, the rational two-atom example has old posterior far-atom
probability O(1/L) on a set of fixed new mass. Its exact relative
noise flux there is -L e_1 n(1-pi), while the output KL is O(log L).
This proves the claimed failure of an entropy-only linear flux bound
for that observation. It is a static observation example, not an
actual-law or target counterexample.

The remaining near-diagonal lag singularity in EXF4 is real in the
bound and remains nonintegrable. No strict physical entropy-current
closure follows from these estimates alone.

## Subsequent audit of EXF6--9 sharpness examples

The two-atom exponential example has observed KL at most
delta_L KL(k1||k0)-log(1-eta_L), hence bounded as stated. On a fixed
noise-width neighborhood of the far atom, the old far posterior is
o(1), the new far posterior is 1-o(1), and the new mass is at least
c/L. The exact relative noise flux divided by n has magnitude
R L times their posterior difference. This verifies the superlinear
Orlicz divergence and the L^(p-1) lower moment bound. A convex
superlinear function is increasing beyond some fixed threshold,
which suffices for the displayed lower bound at large L.

For the phase-space example, Gaussian translation contributes L/2
to KL and exponential translation at most L. The local likelihood
ratio is exp(3L/2+O(sqrt(L))), while the old far prior is exp(-3L)
and the new far prior is 1/L. The posterior and r/(1+r) limits are
therefore uniform on E_L. Direct differentiation gives
partial_x log r=(a_L/epsilon)(pi_nu-pi_mu), and the noise flux is
-b_L n(pi_nu-pi_mu). Their physical-current product is nonnegative
everywhere, so the lower bound on E_L cannot be canceled outside it.
Its size is (R/sqrt(epsilon))sqrt(L), exactly as claimed.

The compact-position version with a=1, epsilon=1/L has the same
likelihood ratio and gives current at least c R L. These are valid
same-observed-pair examples with finite ratio cap. Their dependence
on arbitrary latent priors, growing velocity separation, and either
growing spatial support or shrinking blur is correctly disclosed.
They do not constitute actual chronological source-law examples.
