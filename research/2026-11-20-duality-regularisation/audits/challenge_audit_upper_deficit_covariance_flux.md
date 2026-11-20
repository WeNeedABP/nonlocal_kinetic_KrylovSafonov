# Independent audit of the source-preserving upper-deficit flux

Date: 20 November 2026. Auditor: `/root/native_challenge`.

```
CANDIDATE_VERSION:
  notes/mollification_hellinger_upper_deficit_covariance_flux.md
  Git blob fcbed0f2d43459b60f34b6a3c02eb397e6edaa9a
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent complete-source reconstruction. I authored the imported
  Hellinger local action; that dependency already has a separate-agent
  review. This audit independently checks the NEW deficit-flux synthesis,
  not a second independent proof of my own imported source.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked H1--H15, both exact constants, Gaussian covariance convention,
  source/Fisher accounting, fixed-prior covariance derivatives and boundary
  signs. Did not construct/pay a kinetic covariance-domain family.
VERDICT:
  NO_GAP_FOUND in the stated auxiliary differential/flux inequality.
ISSUES:
  None requiring correction. The upper covariance face is adverse and
  remains unpaid; the source explicitly retains it.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  The upper-deficit sign leaves positive Fisher after the actual source
  current has already consumed part of the original principal matrix.
SOURCE_AND_HYPOTHESIS_CHECKS:
  Complete source read. Complete MHD27 c2e0d07b80642e25a6ac6931f9572e9bb28002da
  fetched and read. Hellinger source e4c6b27... and KW/germ 9bfb591... are
  the exact stated dependencies, already read in full.
```

## 1. Exact imported source fraction and Gaussian common score

HH12 gives H3 with `a_p=1/[8(2p+1)]` before the reference antiheat.
The remainder is exactly `div_D B+B g`: posterior differentiation
gives `D A_i=Cov_i(A,Xi)`, while `g=(s0+s1)/2`. Thus no derivative
of the original latent matrix has been taken.

For actual Gaussian covariance 2C,
`D2 log a_i=-Kappa+Cov_i(Xi)`. Averaging the two log-Hessians proves
`D2 log e>=-Kappa`. Gaussian conditional-score moment bounds first
give finiteness of the Fisher on a positive covariance floor. A smooth
spatial cutoff then justifies
`int e|g|^2=-int e tr(D2 log e)<=tr(Kappa)E`; its boundary term tends
to zero by Cauchy--Schwarz. No latent second moment is needed.

## 2. Covariance divergence and the favorable deficit square

At FIXED latent prior, current height and matrix label, MHD4--5 give

    Div_L M=int e[(1/4)d^T Abar d+(1/2)(div_D B).d],
    M=int e Abar.

Also `Div_L(Lambda E I)=(Lambda/4)int e|d|^2`, since the heat
derivative of Hellinger is its positive Fisher. Subtracting proves H8.
Solving it for `(Q/8)int e(div_D B).d` gives H9 with the factor Q/4
on Div_L N and Q/16 on the NONNEGATIVE deficit quadratic form.

Using M itself would instead subtract Q/16 of the full Abar square.
For p>1/2 this exceeds the imported coefficient a_p, so it cannot
preserve the source-paid Fisher. The candidate's upper-deficit choice
correctly avoids that double spending.

## 3. Constants after the remaining Young inequality

For X=Abar^(1/2)d and Y=Abar^(-1/2)B g,

    (1/8)Y.X>=-(a_p/2)|X|^2-|Y|^2/(128a_p).

The coefficient left from a_p is a_p/2. Since
`int e d^T Abar d>=4lambda I`, it is exactly
`lambda/[4(2p+1)]` times I. Also

    1/(128a_p)=(2p+1)/16,
    B Abar^(-1)B<=(Lambda-lambda)^2 I_d/lambda.

The common-score estimate therefore gives precisely H11's
`C_def=(2p+1)(Lambda-lambda)^2/(16lambda)`. Subtracting the exact
antiheat bQ I and imposing `b<=lambda/[8(2p+1)]` leaves H12's
displayed Fisher coefficient. The posterior-weighted source fraction
eta_p is unchanged. Singular source uses its exact positive BV
increment and has not been converted into a derivative of N.

## 4. Covariance coordinates and boundary signs

The derivative in the symmetric direction
`(L_j L_k^T+L_k L_j^T)/2` has generator D_j D_k. Summing ordered j,k
therefore counts both off-diagonal terms. This agrees with Euclidean
divergence in Frobenius-orthonormal coordinates on symmetric matrices,
so `div_C(L N L^T)=Div_L N` has no missing factor two.

N is positive semidefinite and bounded by `(Lambda-lambda)E I`.
On a strict Loewner interval, the lower outward normal is negative
semidefinite and the upper normal positive semidefinite almost
everywhere. Thus its divergence integral has negative lower flux and
positive upper flux. Moving it from the left of H12 to the right makes
the lower face favorable and the upper face adverse. Its norm bound
is exactly H15 with Q/4.

This is a legal fixed-prior covariance-space identity. It is not a
physical-age derivative or a scalar-amplitude derivative. A changing
matrix label or moving covariance domain would introduce additional
terms. The candidate names these outstanding obligations and does not
claim a strict native rectangle from the plain-risk local remainder.
