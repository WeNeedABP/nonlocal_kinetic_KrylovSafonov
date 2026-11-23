# Audit of the powered-cap birth and critical tail calculation

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Source: `../notes/potential_powered_cap_birth_and_critical_tail.md`.
Exact source blob: `19b3f8da587b0c9e429a73f05d03e23330bc9adc`.
Identifier: audit of **CBA37**.
Verdict: **NO_GAP_FOUND in the exact scalar allocation and full-stable critical-tail calculation**.

## Provenance and scope

I supplied the exponential receiving-profile observation and its
sigma<1 growing-birth interpretation during development; CBA credits
that input. I independently checked the full frozen proof, especially
the all-order integral, exact source weight, and two-power allocation.
This is verification of the complete statement, not independent
origination of the shared scalar formula.

I also audited RCS v2 (`bb6cfd60892f497892e3409d4776427992725733`).
CBA cites its preserved v1; the center profile and amplified-price
identities used by CBA are unchanged by RCS's source-weight wording
and parameter-order clarifications.

## Exact scalar and receiving identities

At fixed effective v=u^alpha and theta=v'/v, direct substitution gives
`D_alpha=v[theta-1-alpha(theta^(1/alpha)-1)]`. Differentiating in
alpha proves the claimed monotonicity, and alpha=2 gives the square
`(sqrt(theta)-1)^2`. The limits at theta=0 and alpha tending to
infinity are correctly separated.

The material coefficient `pi_v=2v^(m-1)B` makes its weighted birth
exactly `2v^mB d_alpha(theta)`. The source weight is the original
amplified Euler mass, with no unweighted rare-source substitution.

The equality C5 follows from
`P_u-P_v=pi_v[Delta v-alpha u^(alpha-1)Delta u]`.
For C6, the two separate relaxed minimizations have exponents m and
m alpha after setting y=x^(1/alpha). Their exact minimum is
`(r_exp-1)[1-r^(-1/(r_exp-1))]` for the corresponding exponent
r_exp. The coefficients q-rho and rho are nonnegative under VSL.
The passive base term remains untouched, and the one source birth
is not spent a second time. The monotonicity of
`s[1-r^(-1/s)]` has the correct direction for both r>1 and r<1.

## Literal profile and all stable marks

Holding v fixed while taking u=v^(1/alpha), c=2alpha preserves the
old colored feature v^(2/p) and hence the original observer and raw
tests. The actual center profile has the stated limiting ratio and
the global logarithmic Lipschitz majorant. Since D_alpha(r u,u) is
decreasing in r on [0,1], this gives the pointwise birth majorant
F_alpha. Its quadratic bound follows by integrating
`exp(-s/alpha)-exp(-s)<=s(1-1/alpha)`; its bounded tail is alpha-1.
Thus its full stable integral is dominated for every 0<sigma<2.

Integration by parts has vanishing boundaries at both zero and infinity.
The positive representation

    exp(-s/alpha)-exp(-s)=int_(1/alpha)^1 s exp(-rs)dr

allows Tonelli and gives exactly
`Gamma(2-sigma)/sigma * int_(1/alpha)^1 r^(sigma-2)dr`.
The displayed sigma!=1 formula and the log(alpha) limit at sigma=1
follow directly. No divergent individual Laplace integral is subtracted.

The factor in C11 is correct: the paired half-measure and two receivers
reduce to the full even stable integral, whose positive half contributes
`2 c_sigma v (d rho_G/2)^sigma`. The old amplified source identity
is `mu_center pi_v v ->2 I_rare`, so the complete retained source
coefficient is exactly the factor four in C13.

## What the comparison establishes

For sigma<1, the birth grows as alpha^(1-sigma) while the old effective
objective, original posterior, and fixed outer coefficients are held
unchanged. For sigma=1 it grows logarithmically; above one it tends to
the stated finite value. The separate RCS J_v cusp cannot be discarded
at sigma>=1 even though this chain-birth combination is integrable.

The tiny outer level perturbation has a quadratic birth; its full
stable size and even its multiplication by the large shadow remain
negligible at fixed alpha. The center is the genuine additional
resource. Choosing alpha after a fixed contrast is a different parameter
order from RCS's choice of adverse contrast after c, as the note states.

No complete recalibration for VSL, general row-covariance payment,
native-history contradiction, or target theorem follows from C13 alone.
The actual source constraint, reference row, full receiving consistency,
and fixed native exterior remain required.
