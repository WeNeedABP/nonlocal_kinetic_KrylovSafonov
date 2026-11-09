# Independent audit of covariance-domain boundary flux

Date: 2026-11-09 UTC. Auditor: `/root/receiving_trace`.
Source: `../notes/covariance_domain_oblique_boundary_flux.md`.
Exact source blob: `b7ad92029c8732bb23db81b093ee22a2f68f6b43` (CDF).
Verdict: **NO_GAP_FOUND in the stated finite-dimensional geometric scope**.

The audit is conditional on CDF2, exactly as the source states. It
reconstructs its conservation form, rank-face normal, scalar constant
characteristics, and determinant/conditional-covariance weight signs.
It does not independently certify the full kinetic remainder S or
a native trace on oblique covariance faces.

## 1. Conservation and cone normals

On symmetric n-by-n matrices the trace of the linear map
`Theta -> B Theta+Theta B^T` is `(n+1)tr B`. Here `n=2d` and
`tr B=0`, so its covariance divergence vanishes. With `A=L/E`,
the vector density is exactly

    V E=F E-(1/2)i_v L i_v^T.

Thus CDF2 becomes CDF3 by the product rule. The covariance derivative
of A is genuinely present; it cannot be omitted in a pointwise
characteristic equation.

At a smooth PSD rank face, the outward Frobenius unit normal is
`-n n^T` for a unit null vector n. Since `Theta n=0`, both terms in
`n^T F n` vanish. Pairing the remaining term gives precisely
`(1/2)n_v^T L n_v`, with a nonnegative lower bound by ellipticity.
This is outward flux, not inward flux.

For `diag(0,C)` with C positive, the null space is purely spatial.
The full PSD normal cone consists of negative semidefinite matrices
supported on that null space, and every one has zero V E pairing.
The source correctly distinguishes this geometric zero from physical
information loss under a vertical observation.

## 2. Scalar characteristic check

The entries satisfy `a'=2b`, `b'=c`, `c'=-k`; direct differentiation
gives `(ac-b^2)'=-ka`. Integrating these three equations gives CDF9.
For `k<k0`, positivity before time h can be seen explicitly from

    Theta(t)=k0 G_-(h-t)+(k0-k)G_+(t),    0<=t<=h,

where `G_-(r)` and `G_+(r)` are the positive kinetic Gramians with
cross entries respectively `-r^2/2` and `+r^2/2`. At time h the
matrix is positive definite. At `tc=k0 h/k`, its c entry is zero
and its b entry is strictly positive. The first rank exit therefore
lies between h and tc and has a,c positive and b positive.

For `k>k0`, b is strictly negative for every real t because its
quadratic discriminant is negative. The determinant starts positive
and is negative at tc<h. At the first zero, c>0 and
`a=b^2/c>0`. Thus the exit is again oblique, with the stated sign.
The exactly matched k=k0 trajectory reaches the zero corner; no
such matching is available uniformly merely from an ellipticity
interval.

## 3. Vanishing weights

Jacobi's identity gives

    V.grad logdet Theta
       =2tr B-(1/2)tr((Theta^(-1))_vv A).

This is CDF10. Multiplying a conservation equation by W adds
`E V.grad W` on its right side, giving the negative term in CDF11.
When earlier mass is bounded by later mass plus outward flux, the
negative bulk term enters as a positive debit. Its sign cannot be
used as a favorable deletion in that direction of integration.

For `q_c=a-b^2/c`, differentiating gives
`q_c'=-k b^2/c^2` and hence CDF12. A vanishing conditional-variance
weight moves the oblique outflow into an interior singular term;
it does not prove that term is integrable.

## 4. What the zero pure-velocity flux does not say

The source does not claim that a backward characteristic from a
pure-velocity covariance fails to enter the positive cone. Such a
characteristic does enter it immediately under ellipticity. For
example, a constant k and endpoint velocity covariance C give,
at backward elapsed time s,

    a=C s^2+k s^3/3,
    b=-C s-k s^2/2,
    c=C+k s,
    det Theta=C k s^3/3+k^2 s^4/12>0.

The pure-velocity endpoint is a grazing/corner endpoint, with zero
first normal flux. Following a selected backward characteristic
still requires its compressibility term or Jacobian; CDF3 does
not supply a bounded amplification from ellipticity alone. That is
a separate follow-up question, consistent with the source's scope.

All conclusions above concern covariance-parameter geometry. No
new receiving trace, full-tail information bound, or target Hölder
estimate is supplied by this audit.
