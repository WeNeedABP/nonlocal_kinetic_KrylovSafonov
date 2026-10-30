# Root reconstruction of covariance identities and the relative fine edge

Date: 2026-10-30. Reviewer: `/root`.
Verdict: **NO_GAP_FOUND in the exact auxiliary scopes below.** These are
written reconstructions, not formal verification or a completed nonlocal
rectangle. The unrestricted target is unchanged.

## Frozen sources

| Source | Git blob |
|---|---|
| age_positive_matrix_covariance_flux.md (MCF) | b3844a31ae324cc2fdeb10d83c509d8337681eea |
| age_hao_zhang_primary_rectangle_reconstruction.md (HPR) | 21d444640e21f14562faea66169944a3793e6160 |
| age_gaussian_relative_amplitude_edge_obstruction.md (GAE) | 42ab57cd09a925123d5afdc2ef280b82f710e8f2 |
| age_smaller_lag_relative_power_absorption.md (SLR) | 47b750cb9772db968e6c5e93e914255e8ca267ff |
| flux_sheared_observation_entropy_limit.md (SOL) | df061798315054df177103b00ae1a394d6923814 |
| flux_fine_scale_rectangle_hardy_debit.md (FHD) | ec46a9ed0df4367cf12839b3b3e9e1679e5eed1c |
| geometry_relative_power_transport_covariance.md (RPC) | 1b684d507c6883a9fd8122feb24be78572ff89f8 |

The full source notes were read. HPR was also checked against the
retrieved primary equations (2.14)--(2.24), with the primary retrieval
identifier recorded in HPR. No inference about the nonlocal target is
imported from a local diffusion theorem.

## 1. Matrix covariance divergence and the actual boundary signs

Using the Gaussian convention covariance 2S, differentiating each
linear old-coefficient potential in a Frobenius-orthonormal basis of
symmetric matrices gives

    div_S Q=2p(p-1) integral H div_v B . grad_v log r
       -p(p-1)^2 integral H(CI-B):grad_v log r tensor grad_v log r.

The completeness relation for the symmetric basis has the factor one
half. Its two terms coincide because B is symmetric, producing exactly
div B rather than twice div B. The constant matrix must remain
C Pi_v: replacing it by the full phase identity would introduce an
unpaid spatial Fisher term.

The flux Q is positive semidefinite. On the lower Loewner boundary its
outward normal is negative semidefinite, so the lower flux is favorable.
On the upper boundary, radial integration from eta I gives

    integral_upper F <= D_mat/(H0-eta) integral_Omega F.

This uses (A-eta I):N=H0-eta on an upper face and Loewner monotonicity
along the ray. Multiple-eigenvalue/corner strata have surface measure
zero; alternatively their normal-cone signs give the same inequality.
The covariance domain is bounded convex, so this is a legitimate
divergence-theorem calculation at positive regularization.

For the kinetic covariance field T=AS+SA^T, its symmetric-space
divergence is (2d+1)tr A=0. The lower-face normal velocity is
-2eta u^T A u, with no fixed sign. Its vanishing follows from the
fixed-age cap, not from positivity of Q. The claimed matrix identity
and boundary estimates check. An average over nonzero covariance is
not the raw corner F(0), and no such identification is licensed.

## 2. The primary local heat rectangle has a real difference telescope

Direct inversion of the 2-by-2 kinetic covariance at s=0 gives entries
12r^(-3), 6r^(-2), and 4r^(-1), with the stated Gaussian convention.
The shear to general s therefore gives the leverage 4/r. The physical
entropy identity retains both the coefficient-gradient term and the
positive ellipticity gap lambda-theta. The heat-potential quadratic
form has the exact cross factor 4(p-1); completing its square leaves
2(2-p)/p times the coefficient-gradient energy.

After amplitude, physical-time, and terminal-time integrations, the
integrand is a DIFFERENCE of one fixed coefficient potential at two
covariances. Loewner comparison bounds it by F(r)-F(8r), and changing
variables in the second integral leaves only

    integral_epsilon^(8epsilon) F(r)dr/r
                  -integral_R^(8R) F(r)dr/r.

The coarse edge has the favorable sign. The fine edge is bounded by
log(8)F(epsilon). Absolute Gaussian comparison pays that fine edge,
and the initial power is integrable when 2d(p-1)<1. All four steps
are retained in HPR. None applies automatically to a changing
small-mark coefficient or a negative-power denominator.

## 3. Relative Gaussian failure and the smaller-lag repair

For the rare/common two-point mixture, substitution of the Gaussian
densities gives exactly

    log odds=(theta^(-1)-1)b-log(1-delta)+sqrt(2b/theta)Z.

At theta=1 the posterior tends to a Bernoulli half-space, while at
every fixed theta>1 it tends to zero. This already proves failure of
the amplitude-averaged comparison by bounded convergence. On the
boundary scale theta=1+z/sqrt(b), the limit is P(sqrt(2)Z>z).
Splitting at a negative log-odds threshold gives a uniform Gaussian
plus exponential tail majorant. Its integral is 1/sqrt(pi), verifying
the stated asymptotic ratio sqrt(pi b)/2.

The phase embedding also checks: in coordinates w=v-Sigma_vx
Sigma_xx^(-1)x, Gaussian x and w noises are independent. Any independent
velocity-only heavy noise acts only on w. Choosing both latent points
with the same w makes that common factor cancel from the relative
power exactly. Velocity heavy tails therefore do not repair the full
phase Gaussian comparison.

SLR uses a different, valid comparison. With c=1/(4kappa), every
theta Sigma_(c epsilon) is below theta0 Sigma_epsilon. Common-channel
data processing then bounds the fine potential by the entropy at the
SMALLER lag. Once an independently proved full physical rectangle
gives E_epsilon<=I+q E_(c epsilon), q<1, the fixed-age cap kills the
iterated remainder q^k E_(c^k epsilon). No cap uniformity in a later
age limit is needed for this step. The source term I and q must still
have the uniformity required by that later limit.

## 4. The background observation must actually be fixed

SOL's two-point prior gives an exact recovery statistic
Y_v+Y_x/tau=V+o_P(1). One event separating the two latent velocities,
together with Holder's inequality and the cap, squeezes the relative
power to its raw value. The lag-zero velocity-only observation has a
strictly smaller value because its posterior lies strictly between
zero and one. Thus narrow convergence and a finite cap do not justify
identifying entropy under the freely sheared observation.

For an approximate identity applied AFTER a fixed common channel,
data processing and perspective lower semicontinuity do give entropy
convergence. SLR states exactly that fixed-background hypothesis.

## 5. What remains a genuine Hardy cost

Solving R_obs^2~tau r^(2-sigma), r=delta R_obs, gives the powers in
FHD3. Substitution makes the Taylor error delta^2/tau, whereas the
available tail estimate remains (p-1)delta^(-(2-sigma))H/tau.
Shrinking delta pays only the first. Polar differentiation of the
actual small-mark covariance gives FHD6, including its sphere factor
one half. A changing label contributes a separate derivative that
is not a heat derivative. Bounding it absolutely gives another H/tau
term; a bounded logarithmic derivative does not make it telescope.

The elementary model F(tau)=tau^(-beta) confirms that such an integral
inequality permits divergence. FHD correctly treats these as limitations
of the available absolute estimates, not a no-go theorem for signed
actual dynamics. Its fixed-velocity-observation UI criterion is valid:
projection to the base preserves a relative power bound, contradicting
recent escape from a compact carrier and narrow return to its positive
source measure.

## 6. The improved transport covariance coefficient

Conditional Jensen bounds the q-th noise moments of each posterior.
Holder followed by the cap gives the two factors M^(2p/q) and
M^(2(p-1)/q), both multiplying H_p^(1-2/q). Using
H_p>=L^p/B^(p-1) gives the stated R^2 h^(-2p/q)H_p bound.
Correlated position and velocity observation noise does not affect
these conditional Jensen arguments. Choosing q>2p is permitted for
the stated noises and improves the age power.

The heat speed obtained by Young's inequality still retains a positive
spatial blur. No source convergence on that trajectory, raw spatial
production estimate, or completed Holder proof follows from RPC alone.
