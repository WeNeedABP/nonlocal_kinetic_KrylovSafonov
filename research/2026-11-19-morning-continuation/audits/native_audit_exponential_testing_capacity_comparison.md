# Independent audit of exponential testing-capacity comparison

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: ETC32,
`../notes/root_comparison_of_exponential_testing_capacities.md`,
frozen Git blob `4f1f4e8a067a043a2757291a27b319472587e0a4`.

ACTUAL REVIEW: read the complete candidate and checked it against the
complete ZDH32 source, including its exact Phi convention, integrating
factor, birth term, true source stop and native order. The reviewer
wrote ZDH32 and read its matching independent review. Every new
comparison and parameter choice in ETC was reconstructed directly.

VERDICT: **NO_GAP_FOUND** in the exact comparison and the stated
unweighted fixed-testing-parameter capacity bound. No causal observer
endpoint payment or source-age weighted bound is certified.

## 1. Exact Bregman identity for both receiver directions

ZDH uses Phi(r)=r-1-log r. Thus

    exp(-theta a)Phi(exp(-theta(b-a)))
       =exp(-theta b)-exp(-theta a)
                     +theta exp(-theta a)(b-a),

which is exactly the Taylor remainder of exp(-theta x) from a to b.
The integral remainder has the displayed coefficient theta^2 and
weight 1-s. The interpolated height (1-s)a+s b is nonnegative for
both b>=a and b<a. Increasing theta therefore decreases its
exponential factor, proving ETC1 after extracting the ratio of the
two theta-squared coefficients. No receiving direction or feature
has been omitted.

Integrating this nonnegative pointwise comparison against the SAME
actual row, live source population and full stable mark measure
proves ETC2, including by monotone convergence for extended mark
integrals. All time capacities here are taken up to the honest
source stop; post-exit population is not silently included in a
source estimate.

## 2. Same-law source bound and the order of limits

ZDH9 bounds the exponentially time-weighted source capacity. Its
weight is at least one, so it also bounds the unweighted capacity.
After the classical limit at fixed alpha and testing parameter, the
own birth is one and the opposite overlap is bounded by
exp(-theta0 s_alpha/alpha). This gives exactly ETC3. Applying the
pointwise capacity comparison before either limit proves ETC4.

Changing the TESTING theta does not rebuild or alter the already
constructed drift-preserving law. Its original field source remains
available for each such test. No posterior optimizer gain for the new
test follows, and the candidate explicitly keeps that distinction.

## 3. Polynomial parameter bound

For x=A theta T<=1, convexity gives e^x-1<=(e-1)x. For x>1 the
choice theta0=1/(AT) is fixed, lies below theta, and has comparison
factor (theta/theta0)^2=x^2. The exponentially small opposite overlap
vanishes in the subsequent alpha limit because s_alpha tends to one.
These two cases give exactly (e-1)x max(1,x). The A=0 case follows
directly from the same source estimate without division by A.

The parameters theta and theta0 remain fixed through the native
limits. The statement is correctly not a uniform exponential-moment
claim for alpha-dependent unbounded parameters.

## 4. Remaining scope

The resulting bound is for the UNWEIGHTED ordinary-time capacity.
Additional inverse-age or physical-time integrating factors in a
causal current are not eliminated by ETC1. No estimate is transferred
from this ODP/ZDH law to a newly constructed SHF/FCF forecast law.
Those exact exclusions are necessary and are retained by the source.
