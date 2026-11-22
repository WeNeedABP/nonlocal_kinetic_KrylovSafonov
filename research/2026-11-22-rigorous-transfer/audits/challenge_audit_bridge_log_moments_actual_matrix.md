# Independent reconstruction of BGM35

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Source: `../notes/communication_bridge_log_moments_and_actual_matrix_current.md`.
Exact source Git blob: **1395299fe9e70fc8db22846c780d4999981b1d20**.
Verdict: **NO_GAP_FOUND within the actual inserted-carrier scope**.

I read the complete source, reopened revised NBA35
**37cadb0d85c5a75baa0c101d703c6028cf8c5f70**, and checked the exact
NBM duration normalization against its original bridge construction.
I contributed the earlier NBM normalization idea; this audit is an
independent reconstruction of the new moment/current deductions, not
a claim of independent origin of every dependency.

## 1. Higher log moments on the actual varying bridge family

For a=A*u and fraction s, the normalized bridge mixture has density
`(1-beta)u^(-beta)du ds` and bounded q/bar_q tilt. After adding the
independent Gaussian, removing the tilt in a nonnegative upper bound
leaves variance `A(us+theta)`. The chosen decoder variance
`3(1+theta_max)A` is at least three times that variance.

The unequal reverse OU calculation starts from
`p0=1-2*rho^2>=1/2` and ends at exponent -1. Its inverse-moment
exponent 1/p0 is at most 2. Since the source average is at most one,
enlarging the exponent to 2 is favorable. The radius and small-q
linear gain in (B6)--(B7) are correct. The zero input-variance case
follows directly, and positive regularization handles zero values.

The true posterior power-loss comparison is used with ONE decoder
before integrating the whole bridge mixture. For each fixed u,s,theta,
the source radius is a fixed bounded multiple of sqrt(A), bounded
away from zero. The Gaussian source log-moment estimate and
nonnegative Fubini therefore give (B4), including theta=0. No
differentiation of the cutoff-dependent prior is used.

## 2. Independent extra noise and all derivative orders

At each fixed A, the normalized bridge occupation is one finite prior.
GLM's pointwise-scale comparison needs no pure-label hypothesis for
that prior; it bounds the ORIGINAL extra-noise moment by the true
wider-Gaussian log moment. Thus (B8) is valid before integrating A,
even though the bridge prior changes with A. The exact-classifier
hypothesis has already entered through the original-source proof of
(B4), not through an assertion that bridge-interior labels are pure.

The Gaussian radius is sqrt(theta*A). Quotient calculus therefore
produces factors A^(-m/2), and the squared estimates A^(-m).
These are exactly balanced by (B10)--(B12). The matrix labels may
depend on A and retained bridge information; no A derivative or
derivative of a latent coefficient is taken. A singular unchanged
base causes no difficulty after disintegration. The de Bruijn check
at fixed A has coefficient A/2 and is correctly distinguished from
differentiation in A.

## 3. Actual matrix and clock factors

In NBI's notation Y_s is the DIMENSIONLESS SDR bridge, while the
physical displacement is sqrt(a)*Y_s. Its bracket per unit fraction
is a times the SDR matrix. Giving it duration a/bar_q therefore
makes its actual bracket per unit added time bar_q times that
dimensionless SDR matrix. Hence L_A=B_lat/2 in (B13) is the correct
actual generator matrix, with structural ellipticity bounds. The
incoming source, row, variance and current bridge state are legitimate
latent variables in the observed matrix moments.

The GCS finite-matrix entropy identity applies to these exact observed
matrix moments on this same carrier. Its reversed mean matrix supplies
the positive Fisher part; coefficient-gradient and density-score
terms are precisely those paid by (B12) with m=1. Multiplication by
the raw clock factor zeta_A, proportional to A^(1-beta), gives (B14)
with the stated dA/A weight. The positive reserve has not been
substituted away by that estimate.

For each actual bridge, duration times generator matrix equals
`(a/bar_q)*(bar_q*tau/2)=a*tau/2` per unit fraction. Its Dynkin
integral is therefore the actual endpoint minus source value.
Multiplying by the original marked-jump intensity recovers q*g_a
and then precisely nu_A. This verifies (B15), including its factor
one half, all true terminal receivers, and the unchanged original
source. Even pairing handles small marks; the finite inserted clock
and square-integrable local increment justify the limit.

The theorem pays an actual inserted-diffusion current. It does not
assign its carrier to the physical transport Y, and NBM's additional
pressure divergence remains present. No horizontal observer or
physical-clock interchange is inferred.
