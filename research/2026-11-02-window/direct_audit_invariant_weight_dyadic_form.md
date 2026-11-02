# Audit of the bounded-adjoint-weight dyadic form estimate

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `current_invariant_weight_dyadic_form.md`, blob
`a0d9b9fb6d8b16c3e723e1af2b45b839e0a61666`.
Verdict: **NO_GAP_FOUND** under its precise global velocity hypotheses.
The compensated frequency argument was reconstructed independently in
parallel before comparison with this written source; this audit then
checked the frozen details and scope.

The row-even second-difference formula gives
||omega L f_k||_2<=C Lambda omega_+ 2^(2sk)||f_k||_2
by Minkowski and the two Fourier bounds for a dyadic block. This uses
only the pointwise stable upper bound. It does not assume the
coefficient preserves frequency support.

The product rule and the distributional identity L^*omega=g0 give
exactly IWS4. Extension from compact tests to Schwartz products is
legitimate: their paired second differences are integrable in L1,
with small-mark bound r^2||D^2 g||_1 and large-mark bound 4||g||_1.
This also checks the sign and coefficient of the quadratic identity.

For j>=k, the normalized form bound is 2^(-s(j-k)). For j<k, reversing
the two smooth blocks using IWS4 leaves a two-first-difference cross
term. Splitting its radial integral at 2^-k and 2^-j gives exactly
2^(2sj) below order one, (1+k-j)2^j at order one, and
2^(j+(2s-1)k) above order one. Division by 2^(s(j+k)) gives the three
summable frequency-gap sequences in IWS13. The critical logarithmic
factor is retained.

The bounded g0 term is harmless with the INHOMOGENEOUS partition:
Cauchy--Schwarz with the summable sequence 2^-sk bounds the sum of
all dyadic L2 norms by the H^s norm. This point would require separate
care in a homogeneous partition extending to arbitrarily negative
indices, but the source explicitly uses k>=0.

The final l2 convolution argument yields the claimed H^s x H^s bound.
For Schwartz inputs, finite frequency sums also converge in H^2, so
the even-row integral converges directly in L2; the form extension
therefore agrees with that original operator. No circular definition
of the smooth operator is involved.

The source correctly distinguishes bounded DISTRIBUTIONAL adjoint
defect from a principal-value formula or uniform hard-cutoff
cancellation. The proof needs the full product identity only. It
provides the full form and energy gates, but does not by itself make
truncated approximants invariant, construct a kinetic evolution, or
produce the extra fixed weight for the target's arbitrary rows.
