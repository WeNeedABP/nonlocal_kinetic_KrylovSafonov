# Independent audit of the growing-gray-penalty closing criterion

Date: 22 November 2026.
Reviewer: /root/proof_challenge.
Source: GRC36, exact Git blob
**5482042dcea4c52d92d187dd908da3e384df8b86**.
Complete dependencies read: JLD35
**10ec603e4bd4e66118188500458521dd586da1cd**, RTO35
**b892602da21bb595d11a16dc13a3cc885e57455c**, and CFC35
**9b4d41fb047eb8281481c3d0de39505b6f4ad87a**.
Verdict: **NO_GAP_FOUND in this CONDITIONAL parameter-selection and
first-zero implication. G2 remains an unproved premise.**

## Uniform coarse entrance and random fine strip

The intensity c_R stays between a/2 and a. Coupling these Poisson
fields by thinning puts every intermediate covariance between
the lower- and upper-intensity covariances. The lower covariance
is almost surely positive definite and the upper one finite.
Therefore one compact positive covariance band has probability
bounded below uniformly in R. For the complete terminal band,
the own-time cap covariance is monotone in T; the lower covariance
at T_0 and upper covariance at T_1 give the same uniform event.
On that event the normalized native two-anchor Gaussian gap has
a fixed positive lower bound. The permitted stage choice makes
the entrance gray cost O(R/H), and the future-buffer cost is
also O(R/H). Thus R/H tending to zero preserves the coarse face.

JLD's exact threshold satisfies L comparable to H/R for large R.
Its native logarithmic height separation therefore gives
d_(H,R)>=c exp(-C H/R), with constants independent of the
displayed H,R sequence. The shifted negative buffer term is at
least c R/H. CFC's first covariance moment is uniform for
c_R in [a/2,a], and conditional Gaussian second moments give
the error C d_(H,R)^-2 tau^(2/sigma).
Making this at most half the negative term yields exactly the
sufficient age
c exp(-C_2 H/R)(R/H)^(sigma/2).
No deterministic Gaussian exponential tail has been substituted
for the random covariance mixture.

## First-zero measure argument

Continuity, the positive entrance and the strictly negative strip
supply a first zero t_* with t_*<=T-tau_(H,R), for sufficiently
large H so that the strip lies inside the time interval.
The hypothesized measure inequality is used only while F>0.

Multiplication by w(t)=(T-t)^(-gamma) cancels the relative term:
w'=gamma(T-t)^(-gamma-1). Integrating up to any s<t_* and then
taking the limit gives G3. If the measure has an atom at t_*,
including it on the right only enlarges the permitted debit;
continuity of F makes no unaccounted jump necessary.
The same product-rule argument works for the stated continuous
local-BV version. The total measure mass C_0 and tau>=tau_(H,R)
give the second inequality in G3.

There is no integration through a terminal singularity and hence
no gamma<1 requirement in this argument.

## Parameter arithmetic and exact remaining hypothesis

With R=H/(k log H), all fixed JCL/NFR thresholds eventually hold,
R tends to infinity, and R/H tends to zero. The negative-strip
lower bound becomes
c H^(-C_2 k)(k log H)^(-sigma/2).
Consequently G3 has right side bounded by
C H^(-1+C_2 k(gamma+q))(k log H)^(sigma(gamma+q)/2).
Choosing C_2 k(gamma+q)<1/2 makes it tend to zero.
When gamma+q=0 the conclusion follows directly from H^-1.
The positive coarse left side remains uniformly separated from zero.

The order H, then R(H), then the classical/finite implementation
stage is legal. The premise must have a genuinely R-independent
C/H prefactor, bounded measure mass, and finite R-independent
gamma and q. Replacing that prefactor by R/H, allowing a growing
relative clock, or using an unshifted-gauge estimate does not
establish the stated contradiction.

Thus this is a valid concrete closing criterion and parameter
regime. It supplies no estimate of the actual selected excess
current and no target resolution.

This audit was preserved through the GitHub blob API during the
execution-environment outage, without a local save or ref update.
