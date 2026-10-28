# Independent audit: angular oscillation at a global minimum

Date: 2026-10-28. Author: /root/final_coupling_audit/log_power_check.
Audited source: `coupling_pair_global_minimum_contrast_obstruction.md`.
Status: accepted as a necessary condition for the specified safe
controlled log-generator criterion. No full-contrast profile
impossibility or original-PDE obstruction follows.

The transport identity is exact. Since

    z S'(z)/S(z)=|z|^(2p)/(1+|z|^(2p)),
    theta'(z)=(1+|z|^p)^(-1-1/p),

expanding beta z S(z)^sigma[1-zH'(z)] reproduces b_0+b_1 psi'.
Coercivity follows from bounded psi and log S(z)->infinity. At every
global minimizer H'=0, all individual log jump increments are
nonnegative, and so are centered and selected increments. The PSR
favorable reflection term vanishes. Strict negativity therefore
forces z_*<0. If psi is even, H is even and has a nonnegative
global minimizer, proving the claimed pure-even obstruction.

With M=osc psi, comparison of H(z_*) with H(0) gives S(z_*)<=exp(M).
Since |z_*|<=S(z_*), the magnitude of its negative transport is at
most exp((1+sigma)M)/(1+sigma), with no derivative bound involved.

The tail bound holds uniformly in z. For |eta|>=2,

    S(z +/- S(z)eta)/S(z)
      >= |eta|-|z|/S(z) >= |eta|/2.

Subtracting at most M in the angular part gives each increment at
least log(|eta|/2)-M. On |eta|>=2 exp(M) the centered increment
is nonnegative and bounded below by that same quantity. The integral
is

    2[2exp(M)]^(-sigma)/sigma^2
      =2^(1-sigma)exp(-sigma M)/sigma^2.

Combining the transport and residual lower bounds yields GMO1 with
the coefficient sigma^2*2^(sigma-1)/(1+sigma) and exponential
exp((1+2sigma)M). All constants and exponents are correct.

The restriction concerns Lambda-lambda in the displayed transport
normalization. It becomes a contrast-growth obstruction for bounded
M when lambda is fixed, as explicitly stated. No simultaneous
realization of the safe residual envelope by actual kernel rows is
assumed. Contrast-dependent logarithmic growth of M remains allowed.
