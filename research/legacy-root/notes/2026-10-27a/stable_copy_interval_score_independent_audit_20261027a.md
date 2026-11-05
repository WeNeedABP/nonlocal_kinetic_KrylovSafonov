# Independent audit of interval extraction and bounded band scores

Date: 2026-10-27. Reviewer: `/root/physical_winners`.

CANDIDATE_VERSION: `stable_copy_interval_score_source_check_20261027a.md`,
Git blob `b9622a2d549f9a27696336b54724d206522d3da1`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction with shared
research context. The reviewer and author had independently identified the
bounded-band-score question; the author supplied the source and extraction
proof. The reviewer read the entire candidate, SCP and OSC statements, and
opened the cited primary source directly. This is not a blind review.

SCOPE_CHECKED_AND_NOT_CHECKED: the additive heat-kernel theorem application,
interval scaling/shear, nonnegative Lévy-component extraction for SCP and
OSC, convolution transfer of pointwise estimates, and the exact posterior
derivative consequence ISS6. No actual kinetic Hölder theorem or entropy
endpoint implication was checked.

VERDICT: NO_GAP_FOUND.

## 1. Primary-source contract

I opened Haojie Hou and Xicheng Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, arXiv:2410.18614v2 (4 December 2024),
https://arxiv.org/html/2410.18614v2 . The checked locations are assumption
(1.4), the law (1.10), the scaling definition (1.11), Theorem 1.1's
profile (1.12), lower bound (1.13), derivative bound (1.14), and Remark
1.3. For the constant isotropic multiplier, these give the exact relative
first and second derivative bounds stated in ISS1. The paper's remark
about a future time-dependent extension is not being used. The source
is applied to a known additive component, not to arbitrary state-dependent
coefficients from the target problem.

## 2. Profile comparison and sheared interval

For `g(x,v)=inf_(0<=s<=1)|x-sv|`, the triangle inequality gives
`|g(z+e)-g(z)|<=sqrt(2)|e|`. Both factors in the density profile therefore
have polynomial shift ratios. The sum of the two nonnegative powers is
`(1+beta)+(beta-1)=2beta`, with beta=d+sigma>1. Thus the claimed likelihood
ratio follows directly from the two-sided profile, and dividing the
source's derivative estimates by its lower bound gives bounded scores.

For the interval `[u_1h,u_2h]`, put `ell=(u_2-u_1)h`. The characteristic
exponent of the free kinetic stable pair at time ell is the integral of
`|eta+r xi|^sigma` over r in [0,ell]. A simultaneous spatial/velocity
amplitude dilation and the shear by `u_1 h v` produce exactly the target
interval. Inverting this shear when differentiating introduces
`u_1 h grad_x`; because the spatial derivative scale is h to the power
`-1-1/sigma`, this term has the claimed vertical scale h to the power
`-1/sigma`. The same verification applies to second derivatives.

## 3. Component subtraction is genuinely nonnegative

For SCP in one coordinate plane, set r=x/v. The Jacobian is
`dx=|v|dr`, so its Lévy density becomes the slope representation

    a(r/h) dr |v|^(-1-sigma)dv.

The dyadic-band coefficient is `a(u)-a(2u)`. On any fixed compact
interval lying in u>1 it is strictly positive, because a is strictly
decreasing there. Its minimum on such an interval is a fixed positive
constant. Subtracting the corresponding constant-weight kinetic interval
leaves a nonnegative Lévy measure. The independent remainder is a genuine
infinitely divisible law. It need not have a density or a moment.

For OSC, a is constant on [0,1] and decreases strictly on (1,2). Its band
coefficient is uniformly positive on a fixed closed interval inside
(3/4,1), while its full copy contains an interval inside (0,1). The same
argument works after spatial reflection and after the stated isotropic
directional average in any d. In SCP's product construction it is applied
in each of the d coordinate planes. Thus no atom on an individual slope
has been incorrectly extracted from an absolutely continuous slope law:
the extracted component uses an interval of slopes throughout.

Convolution with the remainder preserves inequalities of the form
`|D q|<=Cq` and `q(z+e)<=C(e)q(z)` by positivity. For product bands,
squaring and summing the coordinate logarithmic gradients gives the
full vertical score with a structural dimension factor. This proves the
pointwise band estimate without requiring positive angular density in
every direction.

## 4. Exact information derivative debit

The channel decomposition `G_h=G_(h/2)+B_h` in distribution is valid
because the band Lévy measure is nonnegative. With
`A=m_(h/2)(Y)` and `O=Y+B_h`, conditional expectation gives
`E[A|O]=m_h(O)` and the variance decrement is
`e(h)=E|A-m_h(O)|^2`.

Differentiate the convolution quotient. The centering by m_h gives

    grad_v m_h(O)=E[(A-m_h(O)) grad_v log b_h(B_h)|O].

Conditional Cauchy--Schwarz and the POINTWISE band score bound imply
`|grad_v m_h(O)|^2<=C h^(-2/sigma) E[(A-m_h(O))^2|O]`.
Integration gives ISS6.1 with e(h), not its square root. This step is
valid for arbitrary priors, including singular ones; it neither assumes
posterior likelihood ratios are uniformly bounded in the hidden state
nor suppresses rare output events.

The stronger score is therefore available for the subsequent VPP
positive-current calculation. That calculation and all actual-law
endpoint work remain separate proofs.
