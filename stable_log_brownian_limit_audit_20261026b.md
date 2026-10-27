# Audit of the compact logarithmic stable-profile limit

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen candidate: `stable_log_profile_brownian_limit_obstruction_20261026b.md`, Git blob b8e90f06981fd21e4164e377092879bcfe505ee6.
Dependencies read: SBC f34420ddc60d1cc5f45b1f0152078efbf5a59341; BLC ea5a7dfa7a730bdd7ee6ba8ab6a8518e2e78b491; LPE ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d.
Verdict: NO_GAP_FOUND in SLC1--5's precise compact-family scope.

The restriction to Y!=0 is sufficient and essential. On a compact set with |Y| bounded below, every receiving rho_n has a uniform positive lower bound. Uniform logarithmic comparability therefore bounds all negative receiving values and controls positive values by logarithms of the two marginal marks. The complete compensated outside action is integrable and vanishes with 2-sigma at each fixed small-mark threshold. The original coordinate compensation is bounded on that finite-rate complement even when its partner mark is tiny; no invalid first-moment estimate is used.

On the both-small square, the previously checked SBC diagonal-variance-loss estimate and Cauchy covariance interval remain unchanged. Local uniform Hessian convergence supplies the common Taylor modulus. Passing the order limit at fixed threshold and then the threshold to zero gives the local Brownian inequality on Y!=0. The limiting endpoint minimum is continuous off the origin, so its extension to Y=0,W!=0 is legitimate. It makes NO assertion of convergence or finiteness of the original nonlocal logarithmic action on that singular receiving slice.

The uniform comparison passes to k log rho_2 with k>0. Scaling both coordinates by sqrt(A) changes rho_2 only up to fixed multiplicative constants, hence changes this logarithmic comparison only by a bounded amount. BLC then gives the stated contradiction.

For the power corollary the inequality direction is correct: the normalized positive-power jump integrand is at least the logarithmic integrand by exp(u)>=1+u, with identical coordinate compensation. The normalized transport agrees exactly. Thus a nonpositive POWER generator implies a nonpositive LOG generator for the same coupling wherever the latter is absolutely defined. This operation occurs before the sigma limit, so no division of a discarded tail error by b_n is involved. Positive b_n may tend to zero arbitrarily fast. The candidate correctly demands normalized errors tend to zero when the power inequality is only approximate.

The conclusion requires the explicit uniform normalized-log comparison and local derivative convergence, which are stronger than ordinary uniform power-cost coercivity when b_n tends to zero. These are assumptions, not consequences of a numerical profile. No fixed-sigma cost, stable coupling, or exact target theorem is excluded.

Provenance: the reviewer proposed the nonsingular-source restriction and limiting-slice extension before the writeup. The author supplied the exact exponential-comparison corollary. This review reconstructs the frozen completed proof after that exchange and does not claim blind independence.
