# Independent audit of the monomial endpoint transfer

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/monomial_minimum_endpoint_transfer_and_constant_gate.md`,
Git blob `80f3cf15137f7752bf8904da876eb90bc2a4e544` (MET v2).
Verdict: **NO_GAP_FOUND in MET1--15 in their stated auxiliary and
conditional scopes**. This is a written independent reconstruction,
not formal verification or a target theorem.

## Reconstructed pair inequality

MET3 is exact for either ordering of each colored density. The
independent endpoint choices do not destroy the interval
`ell<=A_i^*<=L`. Along the density segment, Cauchy--Schwarz gives
`|M sum a_i A_i^*s_i|<=p L S`; hence MET4 retains the complete
nonnegative symmetric concavity gap with coefficient `ell-pL`.

I checked the global ratio bound rather than assuming comparability
of the endpoint densities. The expression in MET6 is exact. For
`K>=2` and `p<=1/2`, write `r=1/p>=2`: the function
`K^r+K^(1-r)` is increasing in r, and
`K^2+K^(-1)-1-K>=K^2/4`. Thus the claimed large-ratio lower
bound holds. The numerator is at most `(9/4)p K^2`. Reversing
endpoints gives exactly `h_i(1/x)=-h_i(x)/K` and the needed
factor K in the small-ratio regime.

In the middle regime, the pointwise square-root estimate is valid
separately for `x_i>=1` and `x_i<=1`. CTJ9 with the constant input
of weight `1-p` gives

    sum a_i(sqrt(x_i)-sqrt(K))^2
        <=1-p+sum a_i x_i-K.

The right side is the one-sided monomial gap and is bounded by the
symmetric gap. Since `min(1,K)>=1/2`, the constant is less than
`2(sqrt(2)+1)^2<12`. Young's inequality then gives exactly
`6/(ell-pL)` in MET2a, with half the original density payment
retained. These constants require no hidden lower density ratio.

## Endpoint path and concave correction

The two oblique increments add to the requested vertical increment.
For the first edge, the endpoint minimum is bounded by its initial
weight; for the second it is bounded by its final weight. Reversing
the second edge and changing its endpoint variable supplies the
ordinary source weight of that edge. Stable scaling gives
`|c_j|^sigma`. No intermediate receiving-prior comparison is used.
The requirement of the same label in the two edges is essential and
is explicitly retained by MET.

I reconstructed CTJ13--14 from the frozen CTJ source
`fc1c2b70cc772bb32d4d8de868738af9bc837bd2`. Its Hessian bound pays
both `M^2` times the monomial gap and the segment label derivative.
On the ratio box `[1/2,2]^2`, the derivative of the interpolated
label has the stated lower bound; integrating with weight `1-s`
proves the local version of MET10. Outside that box the normalized
monomial gap has a strictly positive infimum: it diverges at
infinity and stays positive at any finite boundary with a zero
coordinate. This pays the bounded endpoint label difference.
Thus MET10--11 are global statements, including arbitrarily
different endpoint densities.

For a common symmetric translation generator, the integrated
concavity gap has the sign used in MET12. The source explicitly
restricts this unweighted passage to a setting where all integrals
exist (or a finite periodic domain). It does not insert an
uncontrolled full-space weight. The color-weight normalization in
the definition of the label energy is consistent throughout.

## Conditional current and precise frontier

Substituting MET12 in the assumed MET13 gives MET14 with the stated
sign. Expanding `Q_C=C R-V` cancels the arbitrary concavity constant
C exactly and leaves

    S=(m_*-K C_b) E+K int V.

Thus increasing C alone does not make S positive. The sufficient
gate `m_*>K C_b` is correctly retained; the source does not assert
it for arbitrary contrast. This is a useful sharpening of the
remaining obligation: the shifted-prior problem in this pair/path
calculation is repaired, while the complete signed-current constant,
the full kinetic geometry, and the independent infinite-mark labels
remain unclosed.

This audit does not independently re-prove the historical RF
restricted theorem. MET's algebraic conclusions do not depend on
treating that historical theorem as new evidence. No unrestricted
Hölder estimate follows from the audited note as written.
