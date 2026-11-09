# Independent audit of the ballistic binary Fisher ledger

Date: 2026-11-09 UTC. Auditor: `/root/receiving_trace`.
Source: `../notes/ballistic_binary_fisher_native_fine_face_and_full_ledger.md`.
Exact source blob: `bb782dd31ae58a21c4fd68c99c57ecc4234668ba` (BBF v2).
Verdict: **NO_GAP_FOUND in the stated observation and conditional temporal scope**.

The audit independently reconstructs BBF2, BBF13--19, the constant-heat
sign diagnostic, and BBF25. It does not pay the complete relative outer
term or the color-minus-total Hessian/coefficient remainder, and does
not certify a resolution of the repository target.

## 1. Gaussian score and the fine face

For covariance `2K`, the observation score is `S=-K^(-1)G/2`. The
Gaussian observation is independent of the latent pair `(Z,I)`;
the random posterior loss is not assumed independent of its score.
Conditional differentiation gives

    grad u=u(1-u)(E[S|I=1,O]-E[S|I=0,O]).

Conditional Jensen therefore gives exactly

    F_B<=2 E[W S^T B S],
    W=I(1-u)+(1-I)u,       EW=2rho.

The Gaussian quadratic form has mean
`m_B=tr(BK^(-1))/2`. Its exponential moment at `1/(4m_B)` is at
most `exp(1/2)`, since its nonnegative eigenvalues sum to `m_B`.
Weighted Jensen with density `W/(2rho)` then yields BBF6. Combining
it with the preceding factor two gives a bound no larger than the
constant displayed in BBF2. No moment of Z enters this argument.
The zero-color and zero-matrix cases are harmless by the stated
continuous convention.

For the ballistic covariance, `B<=max(1,b-1)K`; taking the trace in
phase dimension `2d` gives BBF9 with its exact constant. The fine
limit uses a bounded continuous decoder for the limiting vertical
observation. It supplies a limsup, which is all BBF10 requires.
Bounded reverse Fatou and the concavity of `r log(e/r)` justify
integration over a fixed finite physical-time strip. The native
same-law vertical fine-risk estimate is explicitly a premise; no
different observation prior is substituted for it.

## 2. Physical signs and all coefficient terms

At fixed terminal parameter t, `h'=−1` and `D_s'=−E`. Differentiating
`F_DD+a h F_DE+b h^2F_EE` only through these explicit directions and
weights gives

    -(2+a)F_DE-(a+2b)h F_EE.

For `a=-2`, the direction `D_s-hE=L_t.grad` is fixed. Thus the
remaining term is exactly `-2(b-1)h F_EE`, with the factor beta
restored in BBF14. There is no missing mixed contribution.

The derivative of the Gaussian covariance is

    partial_s K=-theta L_s L_s^T-2beta h E E^T.

Convolving the fixed-cutoff full actual tensor therefore gives BBF15,
including its negative spatial diffusion. For a fixed coordinate
matrix B, the first variation of ordinary Fisher is

    Psi_B(p)=-2 tr(B Hess log p)-|grad log p|_B^2.

Applying it to `D_s^2(a_*p)`, integration by parts yields

    -2 int p a_* |H L_s|_B^2
    -2 int p <D_s grad a_*+(D_s log p)grad a_*, H L_s>_B.

This was checked directly, rather than inferred by sign analogy.
The coefficient `-2beta h` in the E direction contributes
`+4beta h int p|H E|_B^2`. The complete outer contribution is the
color-minus-total first variation in BBF18. Together with the
explicit derivative of B, these are exactly BBF19.

The source keeps the conditional domain of this equality: finite
cutoffs/smooth approximations or justified integrability of every
displayed term. In particular, BBF18 is combined before the full-tail
limit; no separately infinite outer Fisher terms are cancelled.
TFC's one-sided single-density estimate is not used for their signed
difference.

## 3. The Hessian sign and the endpoint quantity

For equally weighted Gaussian colors with means `+/-a0`, their
mixture density times binary variance is

    (2pi v)^(-1/2) exp(-(x^2+a0^2)/(2v))
                                  /(4cosh(a0 x/v)).

The change `y=a0 x/v` gives BBF21 exactly. Differentiation of the
integrable `sech(y)` formula gives BBF22. Binary Fisher can indeed
increase under common heat. Consequently the color-minus-total
Hessian bracket in BBF20 cannot be assigned a favorable sign without
an additional estimate.

The negative spatial diffusion contributes `+2beta h F_EE` to convex
binary information. At `b=2` the explicit Fisher derivative cancels
that term in information PLUS Fisher. Its opposite is conditional
Shannon risk MINUS Fisher, as stated. This does not establish a
positive risk-plus-potential argument or a coarse endpoint floor.

## 4. Student scores and the exact shrinking-scale flux

Relative directional scores can be transferred separately to the
fixed Student noises along `L_t` and `hE`. Their bounds pass through
the remaining common convolution, proving BBF24.

For `s_H=(H^2+|w|^2)r_H/[2(k-1)]`, direct differentiation gives
`-grad s_H=w r_H`. With

    r_(h,H)(x)=h^(-d)r_H(x/h),
    s_(h,H)(x)=h^(-d)s_H(x/h),

one has `grad s_(h,H)=-x r_(h,H)/h^2`. Since `h'=−1`,

    partial_s r_(h,H)
      =(1/h)div(x r_(h,H))=-h Delta s_(h,H).

This verifies both the sign and the factor in BBF25's flux statement.
For Gaussian variance `H^2`, `s_H=H^2r_H`, which recovers the
constant `-2beta h` coefficient when `beta=H^2/2`.

The audit raised a finite-measure scope issue in v1: normalization
requires `k>d/2`, and integrability of s_H requires `k>(d+2)/2`.
Version 2 now uses the latter for the finite-measure assertion and
separately states the weaker distributional convention. The v1
source `0056b7d58770f72ad4b4b033277f8afc41756653` is preserved.
The exact v1-to-v2 diff changes only that clarification and its
provenance; all audited algebra is unchanged.

## Remaining obligations

The observation estimate and the explicit physical commutator are
available. A target application must still control the full relative
outer action, the signed Hessian/coefficient difference, and any
Student-flux receiving refit, and must verify a suitable coarse
endpoint inequality with the actual sign of the chosen potential.
This audit supplies none of those missing bounds.
