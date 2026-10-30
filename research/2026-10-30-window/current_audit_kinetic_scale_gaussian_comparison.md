# Independent audit: the kinetic Gaussian observation scale

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `cutoff_kinetic_scale_gaussian_comparison.md` (SGM), frozen blob
`6980ce4e8cde88f6e69b307609f688544cbc0020`.
Verdict: NO_GAP_FOUND in the actual-law comparison and scoped endpoint
sharpness. The cutoff-uniform tag-modulus obligation remains unproved.

## SGA1. The actual-law cancellation was reconstructed

For the free scalar c-stable reference, the integrated spatial noise
over duration tau has characteristic

    exp[-c c_(d,sigma) tau^(1+sigma)|xi|^sigma/(1+sigma)].

Thus F_tau=q_tau*g_h*phi satisfies
`partial_tau F_tau=c tau^sigma L0 F_tau`. Along ANY existing actual law
with even increment multiplier k_t and the stated kinetic
characteristics, set H_s=X_s+(T-s)V_s. Integration by parts gives
`dH_s=(T-s)dV_s`; the transport disappears pathwise before taking
expectations. This pays the absence of a first velocity moment.

Ito's formula leaves exactly

    (1/2) int_(|w|<=delta) delta_(tau w)^2 F_tau(H_s)
                                      [k_s(w)-c]nu(dw).

The symmetric pairing is legitimate with the ORIGINAL truncation.
Changes caused by expressing the jump in H have odd annular first
moments and therefore zero drift. Large jumps require only bounded
tests and their finite intensity, not a finite first moment.

For fixed h>0, the remaining drift has the deterministic integrable
bound stated below. Consequently the localized martingale is uniformly
integrable: it is the difference of a bounded field and a BV process
with an integrable deterministic envelope. The expectation identity
and endpoint passage are therefore valid. The initial test
`F_T(X0+TV0)` is exactly the conditional scalar terminal expectation,
so arbitrary initial tagged laws cancel without a density or moment
assumption.

## SGA2. Kernel bound and exponent

For the standard scalar stable density, Gaussian subordination gives
an L1 second derivative bound. Indeed the Gaussian derivative norm is
at most C/S and the positive stable subordinator satisfies

    E(1/S)=int_0^infinity exp(-a r^(sigma/2))dr<infinity.

The scale of q_tau is tau^((1+sigma)/sigma). Convolving derivatives
either through q_tau or through g_h proves

    ||D^2 F_tau||_infinity
       <=C min(h^(-2),tau^(-2-2/sigma)) ||phi||_infinity.

The centered Taylor estimate and the truncated stable second moment
then give

    |drift|<=C delta^(2-sigma) tau^2
                         min(h^(-2),tau^(-2-2/sigma)).

The crossover is tau_h=h^(sigma/(1+sigma)). Direct integration gives

    int_0^infinity tau^2 min(h^(-2),tau^(-2-2/sigma))dtau
      =[1/3+sigma/(2-sigma)] h^(-(2-sigma)/(1+sigma)).

This checks the exponent and the horizon-independent constant. The
infinite upper-time integral is finite precisely because sigma<2.
The resulting bounded-test bound implies the asserted total variation
bound, with the harmless factor two for conventions.

## SGA3. Tags, time observation, and conditioning

A separate bounded terminal test can be used for each initially
measurable tag. Multiplying the conditional estimates by tag masses
and summing proves the JOINT observation statement. Integrating these
uniform terminal estimates over an independent prescribed time law
also retains the time coordinate. This is a true spatial-occupation
upper bound and uses no differentiation of the terminal test in time.

The retained-past conditional statement is valid with a legitimate
restart: the conditioning event belongs to the sigma field at that
new start, and the actual jump characteristics are retained afterward.
Conditioning on a future survival or endpoint event would not be
covered by this argument and is not used in SGM's application.

## SGA4. Purely upward endpoint construction

For the proposed multiplier

    k_delta^+=c+epsilon theta((T-t)/delta^sigma)
                         [1+cos psi_delta]rho(w/delta),

the scalar noise plus proposals of rate
`2epsilon theta rho nu` is an exact actual construction. The total
expected proposal count is 2epsilon B. Therefore every bounded path
test differs from the scalar test by at most 4epsilon B.

The scalar backward exponential yields the source factor

    exp(i psi)[1+cos psi]
       =exp(i psi)+(1+exp(2i psi))/2.

Consequently the leading term is -epsilon A_*/2, and the remaining
two terms have total magnitude at most

    (3epsilon/2) A_* (b_delta+4epsilon B).

With epsilon<=1/(48B) and sufficiently small delta so
`b_delta<=1/12`, this is at most epsilon A_*/4. The real terminal
cosine discrepancy is therefore at most -epsilon A_*/4. Gaussian
convolution multiplies it by
`exp[-(h_delta/delta^(1+sigma))^2/2]`, exactly as claimed.

Thus the necessity of a diverging ratio
`h_delta/delta^(1+sigma)` for uniform ENDPOINT convergence is genuine,
including when scalarization only decreases rates. The construction
does not establish a spacetime-occupation lower bound because its
active burst has duration delta^sigma. SGM preserves this distinction.

## SGA5. Exact target scope

The analytic approximation cost is now paid at the kinetic cutoff
scale. An immutable spatial tag is contradicted only if its Gaussian
classification risk also vanishes at a scale larger than that cutoff.
The existing DLS estimate is exponential in delta^(-sigma) and does
not provide such a scale. No tag-retention inference follows merely
from weak convergence of the unsmoothed phase paths.
