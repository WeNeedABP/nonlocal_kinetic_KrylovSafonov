# Whole review of the superquadratic actual pair moment

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Complete frozen source:
`superquadratic_pair_dispersion_20261025.md`, Git blob
`666ea96f3fb19da777c96b303329f48712413fdc`.

**Verdict: NO_GAP_FOUND for SPD1–SPD4 and the stated limitations.**
The result is the spatially localized time-integrated moment at powers
`2<P<1+sigma` in d1 and sigma>1. It does not assert a P-th endpoint moment
or projected uniform integrability.

## Provenance

I read the whole candidate and independently reconstructed the estimates.
I authored the OPI/FDC antecedents and separately reviewed SVB, so this is a
written whole review with shared mechanism provenance, not a blind review.
The beta>1 extension had also been discussed with the author and another
worker before SPD was frozen. No formal or external expert certification is
implied.

## A1 — Convex odd powers and the collision estimate

Both displayed derivatives of h_epsilon are correct. For beta>1 the positive
half-line is strictly convex. When a jump crosses zero, oddness converts its
centered sum into an increment `h(w+a)-h(w-a)`; convexity makes this at least
`h(2a)-h(0)>2h(a)`. Thus every centered second increment has the asserted
positive sign for positive a, including cross-zero jumps. Oddness handles
negative a.

At epsilon1, differentiation of the symmetric integral at a=0 gives exactly
`int[h'_1(w)-h'_1(0)] |w|^(-1-sigma)dw`, with no missing factor two. The
integrand is positive, quadratic at zero and integrable at infinity. The
same local second-difference and tail estimates justify continuous
differentiation near zero, giving q(a)<=C a on a compact positive interval.
Scaling by |a| for |a|>=epsilon gives the stated inverse-power bound using
uniform Hessians near the scaled base and the beta-growth tail elsewhere.
The sign of each increment permits comparison with the upper constant
coefficient for arbitrary even measurable kernels. No pair symmetry is used.

## A2 — Full-law inverse moments and stopped Dynkin

SVB supplies kappa_0>sigma-1. Since beta>1, the needed exponent sigma-beta
is strictly smaller than sigma-1, so the inverse-moment bound applies at
every ellipticity ratio. The difference process of independent copies has
the required even coefficient between2lambda and2Lambda before every common
stop. This is an actual stopped compensator calculation.

The collision term in the Dynkin identity has the opposite sign from OPI's
concave-power case. SPD3.2 records that reversal correctly and then bounds
its absolute value. The endpoint test grows only like |A|^beta. A Lyapunov
exponent between beta and sigma supplies endpoint uniform integrability
under increasing velocity exits, including their overshoots. For fixed
epsilon the collision integrand is bounded. The transport integrand is
nonnegative, so removing localization is justified without first assuming
an endpoint P moment.

As epsilon decreases, the transport integrand decreases to |A|^(1+beta)
for beta>1. The source uses Fatou, which is sufficient, and explicitly does
not reuse the monotone-increase argument from FDC. Its epsilon1 integral
also supplies a direct dominating integrable function after localization
has been removed. This proves the full-law upper bound at exactly the
claimed exponent range.

## A3 — Surviving-law and conditional-moment interfaces

Applying the pair theorem to the minimum of the two independent killing
stops gives the product of surviving sublaws at each time. The full kernel
is used before stopping and the exit jump is retained at the endpoint. Thus
first-large-jump killing does not invalidate the lower bound, and the
candidate does not assign that lower bound to the truncated retained
operator itself.

The spatial posterior identities are algebraic. Jensen bounds the centered
P moment by the two-independent-posterior P moment; the original-path
formula has the exact additional factor m_delta. The candidate correctly
distinguishes this actual-path density weight from a spatial-Lebesgue
integral or an unweighted global endpoint moment.

For the final local core estimate, on a fixed inner core the bump deficit
is comparable to |V-b|^2/r^2, so the inner variance is bounded by C r^2 d.
Outside that core the probability is at most C d. Holder with exponent
P/2 gives the remaining P-moment term times d^(1-2/P). The positive deficit
power is therefore correct. Its finiteness and observation-weight transfer
are not inferred from an unweighted endpoint moment, which the theorem
does not provide.

## Remaining scope

The proof supplies an additional weighted moment for possible core-entropy
arguments. It does not resolve their Gaussian observation-weight mismatch,
tail-to-core normalization, diagonal smoothing trace or multiscale entry
budget. The exact original Holder problem remains unresolved.
