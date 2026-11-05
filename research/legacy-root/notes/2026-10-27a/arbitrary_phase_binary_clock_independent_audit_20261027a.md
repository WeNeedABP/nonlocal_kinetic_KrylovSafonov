# Independent reconstruction of the arbitrary-phase binary clock bound

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Candidate: `arbitrary_phase_binary_clock_bound_20261027a.md`, frozen
blob `95b50583ea127d988977468f96264ce5605df4ee`.
Verdict: **NO_GAP_FOUND** in APB1--APB6 within its stated map/covariance
class. The complete candidate was read and its new moment was derived
independently. This is not an audit of an all-kernel representation.

The fixed-covariance logistic estimate combines a centered Taylor
bound `C q |beta_v|^2` with the correct-sign classification loss.
Odd Lipschitz Gaussian images have the stated centered subgaussian
bound; no lower Lipschitz constant is used. Splitting at
`q=D/|beta_v|^2` reproduces the minimum in APB2.4.

For APB3, the product of the fractional-power and inverse-power
Laplace formulas has prefactor
`alpha/[Gamma(alpha)Gamma(1-alpha)]`. Setting `s=rt` leaves `dt/t`.
The stable joint Laplace integral then contributes
`alpha^(-1) log[G(r)/G(0)]`, exactly the constant in APB3.2.
The normalized affine quadratic has a uniform positive integral,
so G(0) is uniformly positive. Near its possible single affine zero,
splitting at distance sqrt(r) gives respectively
`r^(alpha+1/2)`, `r log(e/r)`, and r. Each is integrable against
`r^(-1-alpha)dr`. The large-r logarithm is integrable as well.

Direct inversion of C gives `beta_v/D=N/W`; the positive-measure
Cauchy--Schwarz bound is `|N|^2<=M_2 W`. Thus the critical ratio
moment controls the large-separation part without a positive moment
of a clock condition number. Two separated clock intervals supply
all negative moments of lambda_min(C), proving the small-separation
part. The covariance's tensor product with I_d leaves both arguments
valid in the explicitly allowed dimensions.

Finally `q=h^(1/alpha)k` gives `dh nu(dq)=c_alpha(dh/h)k^(-1-alpha)dk`.
The transformed phase separation has logarithmic slope between
`1/(2alpha)` and `1+1/(2alpha)`. Integrating the two power regimes
therefore gives the stated finite bound, using only one-h marginal
scaling. The mixed first-variation identity in APB6 is exact and
remains unpaid; the pair result does not extend to arbitrary priors
with a structural constant.
