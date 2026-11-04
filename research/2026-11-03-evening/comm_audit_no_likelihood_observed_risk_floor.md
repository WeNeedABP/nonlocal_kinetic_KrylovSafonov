# Independent audit of the Gaussian observed-risk floor

Date: 2026-11-04. Auditor: `/root/communication2`.
Verdict: **NO_GAP_FOUND**.

Audited source: `root_no_likelihood_observed_risk_floor.md` (ORF),
Git blob `50b680b3380d645af154b5e7ff7656c2e63df26c`, read in full.
The scope is the actual original Gaussian-observed error for the
stated compact tagged initial laws and parameter ranges.

## ARF1. Exact observed error and smooth test

The observed tag measures are Gaussian convolutions, hence admit
positive smooth densities. Choosing the larger posterior tag defines
a measurable binary Bayes classifier B_a. For F_a=g_a*B_a,
0<=F_a<=1 and the Gaussian derivative L1 bound gives
||D^2 F_a||_infinity<=C_d a^(-2), without any regularity of B_a.

For a bit i, the function u -> |u-i| is linear on [0,1]. Thus

    E|F_a(Y_h)-I| = E|B_a(Y_h+aG)-I| = R_a(h)

is exact, with the independent observation noise and the ORIGINAL
joint tag/endpoint law. It is not an identification of posterior
variance with misclassification error.

## ARF2. Actual completion and the absent likelihood charge

SOC's added small-jump martingale is centered conditionally on the
entire original history. The original tag is measurable in that
history. Its outgoing displacement is integral_0^T M_t dt+hM_T,
whose conditional second moment is bounded by C_(T,H)r^(2-sigma).
Conditional Taylor expansion therefore cancels the linear term in
the binary loss and leaves the asserted C a^(-2)r^(2-sigma) error.
This is a weak smooth-test estimate; no quadratic estimate on the
pointwise absolute path difference is being inferred.

The completed row has the deterministic baseline Lambda inside the
core and lambda outside, with a nonnegative finite-rate remainder
on |w|>r. That mark set is unbounded but its stable measure is finite.
The two CFB tagwise mimics preserve exactly the respective completed
ONE-TIME endpoint measures. Their baselines, stable constants and
initial compact set are common, but their feedbacks may differ.

Applying the last quiet potential-proposal interval separately to
each mimic gives the SAME OAI observation submeasure: the additive
bound is uniform over every incoming phase in the fixed compact set
and every permitted deterministic baseline. Equality of the two
feedback rows is not used. Balanced binary linearity therefore gives
ORF3 directly on the completed endpoint measures, with no likelihood
action. The distinction from a common-semigroup close-anchor estimate
and from a random stopping-clock law is explicitly retained.

Consequently ORF4 is supported for all 0<a,r<=1 and 0<=h<=H,
after adjusting only structural constants.

## ARF3. Power optimization

For h=0 put p=sigma(1+sigma). The ratio of the completion error to
the lower term is C a^(-2)r^(2-sigma-p). This has a positive power
of r precisely when sigma<sqrt(3)-1. Substitution
r=kappa a^(2/(2-sigma-p)) makes the ratio C kappa^(2-sigma-p),
which a fixed small kappa absorbs. The remaining power is exactly

    2sigma(1+sigma)/(2-2sigma-sigma^2).

For h>=h_*>0 the lower term is c_(h_*) r^sigma. The analogous
positive difference is 2-2sigma, giving sigma<1,
r=kappa a^(1/(1-sigma)), and risk power sigma/(1-sigma).
Both comparisons are uniform in the stated fixed parameter ranges.

Increasing independent Gaussian noise cannot improve Bayes error:
the larger-noise observation is a Markov degradation of the smaller
one. This justifies extending a sufficiently-small-a bound to 0<a<=1
by decreasing its constant. At or above the two critical orders the
specific displayed error estimate does not give these optimizations;
the note makes no stronger negative claim.

## ARF4. Scope

These are positive polynomial floors for smoothed observations,
not density estimates for the unobserved endpoint measures. They are
compatible with the focal singular-law examples and with the existing
logarithmic sharp-profile trace bounds. No regularity resolution or
fixed-tuple counterexample follows from the floor alone.

Inputs independently read and reconstructed during this window:
SOC `c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`;
OJC `666f7db8ca258d4d48e317c5272a918585fd1b8a`;
OAI `b36fdf7ac51bc6d10f082b8a3b68926d1d68f938`, audited in
`comm_audit_outgoing_observation_communication.md`,
`70231f316e0ee0030b8ed5e114475553e56d157c`.
The relevant CFB finite-rate tagwise marginal interface is retained
with its unbounded-but-finite-measure extension already stated in SOC.
