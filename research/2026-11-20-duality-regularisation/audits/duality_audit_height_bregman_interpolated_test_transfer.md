# Independent audit of HBT34's tempered posterior-test transfer

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Candidate: `notes/challenge_height_bregman_interpolated_test_transfer.md`,
exact blob **ac689516dd45eeec3d54fef49c1499d058e94a05**.
Verdict: **NO_GAP_FOUND in HBT1--8 within the stated same-prior,
same-channel and single-normalized-mark scope.**

I read the full candidate and independently reconstructed the following
calculation. For beta_i=b_i/a_i and the source posterior pi_i,
Jensen gives `E_pi(m_i/u_i)>=beta_i^(-1/p)`. Writing
`k=sqrt(beta0 beta1)` and `x=(1/2)log(beta1/beta0)` therefore gives

    B/E>=k-(p+1)+p k^(-1/p)cosh(x/p).

The minimizing k is `cosh(x/p)^(p/(p+1))`; this proves the exact lower
bound HBT5 and, in particular, positivity of the pointwise Bregman
density without any integrated cancellation.

The test ratios are precisely `T_0(b)/T_0(a)=exp(x)` and its reciprocal.
Thus `D_theta/E=cosh(theta x)-1`. Convexity of log cosh at zero gives
`cosh(x/(p+1))<=cosh(x/p)^(p/(p+1))`. Applying the power-series bound
`cosh(cz)-1<=c^2(cosh z-1)` then yields

    D_theta<=theta^2(p+1)B,       theta<=1/(p+1),

with exactly the coefficient in HBT6. At the endpoint theta=1/(p+1)
this reduces to `(p+1)D_theta<=B`. Consequently taking a strict
fraction of the admissible theta leaves a strict fraction of the
Bregman reserve, rather than consuming it twice.

The full-test diagnostic also checks. For the displayed one-point
heights, beta0=k/t and beta1=kt, while their common original feature
is `(tk)^(-1)`. Jensen is equality and B/E grows as t^(1/(p+1)),
whereas D_1/E grows as t. These heights are all at least one. Thus a
uniform full posterior-test transfer cannot follow from this forward
Bregman alone.

For HBT7 the scalar power Young identity is valid with any positive
test pair whose product is 1/4. Its two pointwise coefficients satisfy
`(a0 S0)(a1 S1)=E^2/4`, and the shifted power ratios have product one.
AM--GM gives `sum_i a_i S_i c_i>=E`, proving the stated lower bound.
The actual LHG nonnegative remainder can indeed be retained. Applying
HBT6 gives the stronger tunable form

    A_G(T^theta)>=-theta^2(p+1)^2 int B,
                                      theta<=1/(p+1),

for that one normalized mark. In particular theta=1/[2(p+1)] spends
at most one quarter of the forward Bregman in this bound.

The candidate's limitations are essential. A finite Q-band multiplies
this negative bound by that band's rate; it may not be integrated as a
constant against the infinite stable mark rate. An arbitrary S is not
automatically the derivative of the actual entropy, so its time and
channel changes cannot be omitted from a new chain rule. Finally B
compares two height fields under identical centers, priors and
observation. Moving a bridge center, changing the covariance, or
switching a physical carrier to an operational one is not covered.
Those are separate mathematical obligations, accurately retained in
the candidate.
