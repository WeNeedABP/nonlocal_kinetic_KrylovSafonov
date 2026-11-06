# Independent reconstruction of fast-reset actual/free coupling and smoothed overlap

Date: 2026-10-27. Reviewer: `/root/final_geometry`.
Candidate: `fast_reset_actual_random_flight_coupling_20261027a.md`,
frozen Git blob `be63cb4b8a286e970baca549ede5a65fe063c7d6`.

Result: **NO_GAP_FOUND in FRF1--FRF7 within their stated actual coupling,
tagged Gaussian-reference, and positive-noise overlap scope.** The reviewer
reconstructed the random-flight-length dependence, stopped-time moment
estimates, covariance calculation, and binary-information comparison. The
unpaid uniform fixed-partition trace remains explicit. This is not a proof
of unsmoothed overlap or the unrestricted target.

## FRAu1. The original component and conditional moment estimates

Subtracting the finitely many receiving-reset jumps from V-V_0 defines the
original component M. Its predictable even jump density remains K, its
symmetric-truncation drift is zero, and it has no continuous covariance.
Neither the reset clock nor the initial tag needs to be independent of its
future integrands. All these variables may remain in its filtration.

At any bounded stopping time S, split original jumps at r/4. The larger-jump
count has conditional expectation at most C Lambda h r^(-sigma). The
smaller compensated sum has conditional quadratic variation at most
C Lambda h r^(2-sigma). Its maximal estimate gives the same tail power.
Evenness removes the finite-annular compensation; no first moment of the
untruncated large jumps is used. Thus FRF2.1 is valid for every r,h, with
the probability also capped at one.

Integrating this capped bound against beta' r^(beta'-1)dr gives
C h^(beta'/sigma) for every beta'<sigma. This is uniform in the history,
tag, and all reset events that may occur during that deterministic-length
interval. Stopping M at the final horizon only improves the bound.

## FRAu2. Random lengths are paid without conditioning incorrectly

At a reset start S, the time L to the next reset capped at T-S has conditional
survival at most exp(-q l). The original M evolution need not be independent
of L. On the dyadic bin l<L<=2l, the maximal area error satisfies
A_S^beta<=(2l)^beta sup_(u<=2l)|M_(S+u)-M_S|^beta.

Applying conditional Holder with beta'>beta gives the factor
P(L>l|F_S)^(1-beta/beta'), while the other factor is bounded by
C l^(beta/sigma) using the deterministic-interval moment. Hence the bin
contribution is exactly bounded by

    C l^(beta(1+1/sigma)) exp[-(1-beta/beta')q l].

For l=2^k/q, the sum over k<0 converges geometrically and the sum over
k>=0 has exponential decay in 2^k. The capped terminal flight's possible
atom is included by the half-open dyadic bins and satisfies the same
survival bound. Therefore the per-flight estimate is
C q^(-beta(1+1/sigma)), with no hidden independence assumption.

At every reset the two velocities are made equal by their common receiving
mark, although their positions retain prior accumulated errors. Summing
the maximal errors over the actual flights bounds the global position
error pathwise. Since beta<1, the beta power is subadditive. Tower property
at each reset start and E[number of starts]=1+qT prove FRF1.1. Initial
velocity moments are indeed unnecessary for this difference estimate.

The allowed interval sigma/(1+sigma)<beta<min(1,sigma) is nonempty. The
stronger condition beta>2sigma/(sigma+2) is also compatible with the upper
bound precisely for all 0<sigma<2. It is equivalent to a/beta>1/2, where
a=beta(1+1/sigma)-1. The stated observation exponents therefore check.

## FRAu3. Free-flight covariance and its initial segment

The genuine marked reset process is Poisson relative to the full filtration,
so its clocks and Gaussian marks have their usual law independently of the
initial tagged variables. The free reference depends only on these and the
initial data. Conditional on the clocks, its noninitial segments have
covariance Q_t Id with Q_t=q sum_(j>=1) ell_j^2.

The age identity including the initial segment is
q sum_(j>=0)ell_j^2=2q integral_0^t A_s ds. For s<=u,

    E[A_u|clock through s]=exp(-q(u-s))A_s+deterministic term,

so the stated covariance is exp(-q(u-s))Var(A_s). Since
E A_s^2<=2/q^2, integrating this covariance bounds the variance of
2q integral A_s by16t/q. Its expectation differs from2t by at most2/q.

The removed initial covariance term q ell_0^2 has second moment at most
24/q^2, because ell_0 is dominated by an exponential rate-q time. Combining
these three estimates gives E|Q_t-2t|^2<=C(t/q+q^(-2)). The zero-reset
event has Q_t=0 and is retained, not deleted from that estimate.

On the good covariance event |Q_t-2t|<=t_0, the variance stays uniformly
positive for t>=t_0, so the Gaussian L1 dependence on covariance is Lipschitz.
The complement is paid by its probability. Cauchy--Schwarz gives the
q^(-1/2) comparison rate. The initial shift V_0 ell_0 is bounded in Gaussian
L1 distance by C min(1,|V_0|ell_0); its beta moment is at most
C M_0 q^(-beta), since the initial variables and reset clock are independent.

These bounds work tag by tag and are uniform in the initial spatial center.
The comparison with the tagged initial position convolved with N(0,2t Id)
therefore holds in total variation, including any singular zero-reset mass.
It is stronger than a weak convergence statement and remains valid after
any further Gaussian convolution by contraction of total variation.

## FRAu4. Actual smoothed overlap and its remaining trace requirement

The actual/free coupling bounds the L1 distance of their tagged spatial
laws after Gaussian convolution of width r by
C r^(-beta) E sup|X-Xbar|^beta. The posterior-variance integrand
ab/(a+b) is Lipschitz for the sum norm, so this is also the Bayes-risk
comparison in FRF4.1. Physical time remains revealed; uniform observation
on any fixed positive-time interval introduces no inverse small-time factor.

For compact initial positions and two positive initial tag masses, adding
an independent Gaussian of covariance between2t_0 Id and(2T+1)Id gives each
tagged density a fixed positive lower bound on the unit spatial ball. Hence
the binary risk has a positive uniform lower bound there. Combining the
actual/free smoothed comparison and the free Gaussian total-variation bound
gives exactly FRF6.1 at r=q^(-kappa), kappa<a/beta. The corrected-coordinate
version additionally uses the separately audited ZNB bound.

This proves an actual positive-noise common-part estimate at a shrinking
observation scale, while keeping every original jump in the actual law.
It does not prove an unsmoothed lower bound. Exact visibility of one fixed
Borel partition separately under each equivalent reset law still permits
loss of that label at q-dependent mesoscopic noise. The missing estimate is
the opposite, vanishing-noisy-risk trace uniformly over those changing laws.
The candidate identifies it correctly and makes no unsupported passage
from equivalence or weak convergence to that trace.
