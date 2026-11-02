# Audit of the scalar Pucci-power trace refinement

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `carrier_packing_gaussian_pucci_pair_trace.md`, blob
`582be7ffe6d74f7302644dd87fedea55ee85b4fb`, complete GPC1--4.
Verdict: NO_GAP_FOUND for the explicit positive-Pucci-power criterion
and the separately stated scalar-multiple specialization.

The scalar increment integral is absolutely finite for y!=0 when
0<q<sigma. Scaling gives the exact |y|^(q-sigma) factor. The displayed
Fourier constants have the correct signs: the |y|^q transform has a
negative coefficient, the stable generator contributes a negative
multiplier, and |y|^(q-sigma) has a positive transform coefficient.
Here q-sigma is strictly between -1 and zero, so no homogeneous
distribution supported at zero can enter. This proves the equal-row
positive sign for all sigma-1<q<1.

For predictable scalar multiples K_t=a_t K_0 with unequal scalar
bounds, that same specialization follows DIRECTLY from
L_(a_t K_0)|y|^q=a_t c_q |y|^(q-sigma), with a_t bounded below.
It does not require the more restrictive general-row Pucci constant
A_q(lambda,Lambda) to stay positive at every such q.

Gaussian averaging of the TEST is valid with the current row fixed.
The absolute symmetric-increment integral is bounded by
C|y|^(q-sigma), whose singularity is Gaussian-integrable precisely
because q>sigma-1. This justifies the Fubini step for both even and
odd profiles. The negative-power Gaussian comparison and the heat
derivative bounds follow by the stated scaling and local/tail split.

For t_D=a^2+b|D|, transport has magnitude at most Cb S^(q-1).
When S<=1, sigma>=1 gives S^(q-1)<=S^(q-sigma); when S>1 it is
bounded because q<1. Thus a small b and then a large even-profile
coefficient give the required lower generator bound with a constant
error. The D jump is 2P_(a^2)o(Y), and Y times this quantity is
nonnegative by oddness and monotonicity. Pointwise convergence and
Fatou suffice; no unproved monotonicity in the Gaussian variance is
needed.

The local lower-floor extension retains the same ellipticity bounds
after replacing the missing tail by its maximum with lambda times
the stable density. Uniform q-Holder bounds pay its removal. D-only
convolution, actual predictable rows, sub-sigma endpoint moments and
the one-sided visit limit then use the already audited BPT passage.
The changed position growth |D|^(q/2) is still below the available
moment exponent.

The exclusions are necessary and correctly stated: sigma<1 fails
this Gaussian small-scale transport absorption, and q=sigma-1 loses
the integrable translated-power estimate and the positive equal-row
coefficient. The result sharpens the supported trace range but does
not identify arbitrary-source trace density or solve the target.

## Addendum: the positive stable smoothing extension

Extended source: blob `3af97e542d27d268658d161c30d351e06f9ac299`,
including the clarified scalar-multiple argument and complete GPC5.
Verdict: NO_GAP_FOUND in the all-order extension.

For sigma<1, kappa=1+sigma belongs to (1,2), and q in (0,sigma)
gives nu=kappa-q in (1,2). The auxiliary stable density is bounded;
two Fourier integrations by parts give its O(|y|^-2) tail because
the second derivative of exp(-xi^kappa) is integrable at zero and
infinity, and the first derivative vanishes at zero. This tail is
enough for every q moment used here, since q<1. It also suffices for
the convolution estimate with exponent q-sigma in (-1,0): the
singular neighborhood contributes O(|y|^(q-sigma-1)) at large y,
while a fixed positive-probability bounded noise interval supplies
the lower comparison.

The even cosine and odd sine power representations are absolutely
interchangeable with the stable probability convolution at this q;
the integral of the absolute sine expression is a constant times
|y|^q, whose expectation is finite. After the time derivative, the
Fourier amplitude is xi^(nu-1) exp(-xi^kappa). Splitting at 1/|y|
and integrating the outer piece twice by parts gives O(|y|^-nu):
both boundary terms have this size, and the small-frequency second-
derivative integral is O(|y|^(2-nu)). Scaling gives exactly the
displayed S^(q-kappa) heat-time derivative.

Consequently transport has size b|Y|S^(q-kappa)<=b S^(q-sigma),
with no loss at either scale. The physical row remains order sigma;
only the deterministic test smoothing uses kappa. Translated-test
Fubini, nonnegative odd source, q-Holder lower-tail error, D-only
regularization and endpoint uniform integrability all remain valid.
Thus GPC8 is supported for every stable order, and scalar stable
multiples have every trace exponent p>max(1,sigma), with the stated
bounded-velocity extension. No critical endpoint is included.

The p=1 exclusion can be checked for the constant additive kinetic
stable pair started at (D,Y)=(0,0). Its self-similar joint density has
scale t^(1+1/sigma) in D and t^(1/sigma) in Y, and is bounded below
on a fixed compact rectangle 0<=D<=delta_0, 1<=Y<=2 at unit time.
For t>=C delta^(sigma/(1+sigma)), the p=1 tube expectation restricted
to t^(1/sigma)<=Y_t<=2t^(1/sigma) is therefore at least c/t. Its time
integral up to a fixed small horizon diverges logarithmically as
delta decreases to zero, even inside a bounded velocity patch. This
rules out a uniform p=1 tube bound; no stronger assertion about the
pointwise zero-level visit count is needed.
