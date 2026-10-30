# Audit of the smaller-lag relative-power edge recursion

Date: 2026-10-30. Auditor: /root/fractional_flux.
Audited note: age_smaller_lag_relative_power_absorption.md,
Git blob 47b750cb9772db968e6c5e93e914255e8ca267ff.
Verdict: NO_GAP_FOUND in the stated conditional fixed-background scope.

For a common Markov observation, convexity of the relative-power
perspective gives data processing. The input cap is preserved, yielding
H<=M^(p-1) mass(nu) uniformly in every auxiliary covariance.

Taking kappa=theta1/theta0 and c=1/(4 kappa), the covariance inequality
kappa Sigma_(s,s+r)<=Sigma_(s,s+4 kappa r), applied with r=c epsilon,
gives exactly

    theta Sigma_(s,s+c epsilon)
        <=theta0 Sigma_(s,s+epsilon).

Its orientation is correct for the decreasing relative entropy.
Integrating the resulting comparison over amplitude and then enlarging
the nonnegative time interval proves SLR6 with constant
C_V/(theta1-theta0). The populations stay at physical time s.

The recursion is elementary but decisive. Its k-fold remainder is
q^k E_(c^k epsilon), bounded by
q^k (theta1-theta0) M^(p-1) L_T at each fixed cohort age or positive
age strip. Therefore it tends to zero for every q<1 even if the cap
depends badly on that age. The limsup version likewise uses only a
finite fixed-age cap, and the power-growth replacement gives precisely
q c^(-beta)<1.

The fixed-background limiting entropy statement also follows directly
from data processing and weak lower semicontinuity of the convex
perspective. Dominated convergence in physical time and amplitude is
justified by the displayed finite cap. No interchange with age zero
is being used.

The statement correctly requires the background K_s to remain fixed
while lag and amplitude vary. A freely propagated coarse velocity
noise has a lag-dependent direction and is not automatically covered.
For example its Gaussian covariance contribution
R0^2(-r,1) tensor (-r,1) is not ordered at r and c r: the difference of
these two rank-one matrices is indefinite for c different from one.
Adding a much smaller kinetic covariance does not generally fix that
comparison as r tends to zero. Thus the fixed-background premise is
material, not merely notation.

SLR repairs the relative fine-edge comparison once its physical
rectangle and genuine fixed-label telescope have been proved. It does
not establish that rectangle, pay all future-lag source terms, turn a
bare H/r debit into a potential difference, or repair the scale-varying
matrix obstruction SMT.

