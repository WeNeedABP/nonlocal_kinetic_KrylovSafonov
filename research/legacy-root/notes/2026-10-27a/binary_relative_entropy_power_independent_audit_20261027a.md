# Independent algebra review of the binary power perspective

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Candidate: `binary_relative_entropy_power_probe_20261027a.md`, frozen
blob `098a23785ddeead9acd97cc3840f346f53a105fc`.
Verdict: **NO_GAP_FOUND** in BRE1--BRE3 and its stated scoped conclusion.
The reviewer read the complete candidate and independently reconstructed
the collision identity and the example. This review does not separately
audit the external local-density paper cited in the candidate.

## Perspective identity and normalization

Differentiating `p Phi(q/p)` gives coefficients `Phi(b)-b Phi'(b)`
against p_t and `Phi'(b)` against q_t. Moving the incoming translation
to those coefficients produces

`pa [Phi(b')-Phi(b)-(b'-b)Phi'(b)] = -pa D_Phi(b,b')`.

The covariance coefficient gives exactly
`pc[Phi'(b')-Phi'(b)]`. This checks the orientation of the nonsymmetric
Bregman divergence without source--receiver symmetry. For an even
increment kernel the covariance coefficient is even in the increment,
so its centered-difference form justifies the small-increment integral.

The normalized binary power has curvature
`b^(p-2)+(1-b)^(p-2)` and central value `kappa_p=2^(3-p)`.
The finite nondegenerate limit at p=1 applies to both terms of the
identity; unnormalizing multiplies both by the same factor.

## Explicit signed example

The Fourier identity
`cos(2v)sin(v)=(sin(3v)-sin(v))/2` gives exactly the two sine
coefficients of c_h in BRE3.1 after Gaussian convolution and subtraction
of the product of the two smoothed factors. The fundamental coefficient
is `-delta A(1-exp(-4h))/2`.

The unweighted Haar increment square is `1-cos(w)`. Multiplying by
cos(2v) before averaging gives `(1-cos(w))cos(w)/2`. Finally,

`(1-cos w)cos w = (1-cos(2w))/2-(1-cos w)`

has stable integral `J_sigma[2^(sigma-1)-1]`. These identities reproduce
BRE3.2. Applying `L_0 sin(v)=-J_sigma sin(v)` to the covariance term,
and using Haar orthogonality of the third harmonic, gives the positive
coefficient `kappa_p delta A^2 J_sigma(1-exp(-4h))/4` in BRE3.3.

Symmetry of the binary perspective about one half makes the curvature
error `O(epsilon^2)` uniformly for `1<=p<=3/2`. The Bregman remainder
is therefore `O(epsilon^4) min(|w|^2,1)` before Levy integration.
The derivative remainder has C2 norm `O(epsilon^3)`; applying the
centered stable operator and multiplying by `c_h=O(epsilon)` gives
the same order in the covariance. Thus the uniform errors, positive
ratio in BRE3.4, and fixed-small-epsilon conclusion are justified.

This rules out only the proposed coefficient-uniform `O(p-1)`
absorption of this normalized binary covariance term, including an
additional bounded fixed mass term with that vanishing factor.
It proves no failure of the target Holder estimate and does not rule
out a different signed functional or an additional compensating term.
