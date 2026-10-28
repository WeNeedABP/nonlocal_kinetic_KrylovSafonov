# Independent audit of the all-order pair and rank estimates

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** within the stated bounded-jump actual-law scope.

Frozen source: `pair_crossing_all_order_fractional_extension.md`, blob
`53828494c10f47072d2a4bb05b78db0cabd27353`.
This is an addendum to `label_rigidity_pair_rank_estimates_audit.md`.
The auditor read VS1--3 of `velocity_slab.md` and POF2--3 of
`entropy_approximation_poisson_occupation_fourier_sharpening.md` in full
where used. The auditor suggested the two clarifying sentences about
terminal increments and projected outer marks, so this is independent
reconstruction with that disclosed editorial contribution.

## A1. Genuine truncation and the power test

For sigma<=1, VS1 supplies p in [sigma/2,sigma), p<=1, with a positive
full-kernel lower bound for F_a(y)=(a^2+y^2)^(p/2). For sigma>1 the
convex p=1 test gives the corresponding bound. Write epsilon=sigma-p>0.
The stable bounds must be those of the actual relative velocity, namely
the sum of the two independent predictable kernels; the source does this.

The map y to sqrt(a^2+y^2) is 1-Lipschitz, and r to r^p is p-Hoelder,
so |F_a(y+w)-F_a(y)|<=|w|^p. Adding a full stable tail outside R_0 changes
the test generator by at most

    C int_(R_0)^infinity r^(p-1-sigma) dr
      =C R_0^(-epsilon).

Consequently the actual truncated generator is bounded below by
c(a+|y|)^(-epsilon)-C R_0^(-epsilon). This is an operator comparison,
not an unproved realization of a replacement process.

The true martingale identity and POF2's upper-bound-only increment moment
estimate give the slab estimate C_J a^epsilon. The terminal expectation
is paid by |F_a(W_d)-F_a(W_c)|<=|W_d-W_c|^p; it is not paid by the sum of
small-jump absolute p-powers. For fixed a the smooth test has bounded
generator under truncation, and localization followed by the available
moments justifies the identity. The estimate is uniform in the initial
relative velocity and deterministic center.

## A2. Position and rank exponents

The previously audited convex pair-position identity gives
int_J E[1_(|Y|<=r)W^2]<=C_J r. Splitting at |W|=a therefore gives
C_J(a^epsilon+r/a^2); balancing yields position exponent
delta=epsilon/(epsilon+2).

The mollified spatial L2 square is bounded by C r^(delta-1), hence by
C r^(-2/(epsilon+2)). The dyadic negative-Sobolev sum converges for
s>1/(epsilon+2). The momentum version follows by the already checked
velocity-tail truncation, whose squared logarithm does not change the
strict Sobolev threshold.

For the Rice expression the large-velocity contribution is C/a and the
small-velocity contribution is C a^(epsilon+1)/r. Thus its bound is
C r^(-1/(epsilon+2)). Combining time translations of the regularized
rank with the C r^delta CDF error, and choosing
r=h^((epsilon+2)/(epsilon+1)), yields exactly
C h^(epsilon/(epsilon+1)). Tonelli's fractional-seminorm integral then
gives W^(alpha,1) for every alpha<epsilon/(epsilon+1).

## A3. Projection and limitations

In higher dimensions, integrating transverse marks gives a stable lower
bound on a smaller fixed interval and an upper bound everywhere for the
one-dimensional projected kernel. Its outer discrepancy from a full
extension has absolute action at most C r_0^(-epsilon). No support or
sign claim on that discrepancy is required. This verifies the stated
one-direction spatial slab result, without a multidimensional product
estimate.

The result gives positive fractional regularity for every sigma in (0,2),
but all rank exponents remain below one. It does not supply rank absolute
continuity, the Lusin-N property, or the conditional crossing-time trace
required by the immutable-label argument. The source explicitly preserves
that distinction.
