# Independent audit of the temporal Gaussian Fisher calculation

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.
Source: `../notes/temporal_gaussian_fisher_commutator_and_fine_face.md`.
Frozen source blob: `6fdd85f463629c88adff51386fee6708c09c94bf`.
Verdict: **NO_GAP_FOUND in the explicitly smooth/integrable temporal
identities, one-sided outer-source bound, and frozen-prior calibration**.

No temporally integrated strict gain, spatial Krylov bound, or target
Hölder estimate is audited as a proved conclusion: the source claims
none of them.

## 1. Variations and moving directions

For fixed commuting directions `A,B`, differentiating
`I_AB=int P f_A f_B`, with `f=log P`, and integrating the two
derivative variations by parts gives

    delta I_AB=int(-2f_AB-f_A f_B)delta P.

The analogous calculation for `int P^p f_Af_B` gives

    int P^(p-1)(-2f_AB-p f_Af_B)delta P.

Thus TFC7 and TFC9 have the correct factors. In particular, the
Shannon identity cannot be reused unchanged at `p>1`.

Applying the first variation to `D^2(aP)` and integrating by parts
gives the two coefficient terms
`D partial_A a+(partial_A a)f_D` and its `B` counterpart in TFC8.
As a direct scalar check when `A=B=D`, the result is

    -2int Pa(f_DD)^2
       -2int P(a_DD+a_D f_D)f_DD.

Expanding `P_t/P=a_DD+2a_D f_D+a(f_DD+f_D^2)` in the first
variation yields the same expression; the apparent remaining cubic
score terms sum to the integral of `-(P a f_D^3)_D` and vanish
under the stated integration hypotheses.

The moving direction is `partial_sD_s=-E`. It therefore contributes
`-2I_DE`, `-I_EE`, and zero to the three entries. The constant
negative spatial diffusion contributes the positive Hessian terms
shown in TFC5. For the original mixed operator `-2beta ED_s`, its
contribution to the velocity Fisher derivative is exactly
`4beta int P H_DD H_DE`. These signs agree with the covariance
convention in GFT/GDT.

The derivatives of the effective quotient `a=N/P-theta` are real
terms. The source does not claim them as derivatives of the original
measurable row and does not erase them from the temporal calculation.

## 2. Full outer source: only the stated upper bound is used

For a Gaussian convolution of covariance `2K`,
`D^2log P>=-(2K)^(-1)`. If the Fisher matrix `B` is positive
semidefinite, this proves

    Psi_B=-2tr(BD^2log P)-|grad log P|_B^2
           <=tr(BK^(-1))=:C_B.

Integration by parts gives `int P Psi_B=I_B>=0`. Hence
`int P(Psi_B)_-<=C_B` for a probability density. A bounded finite
outer row has incoming mass at most `L m_R`, so its incoming
contribution is at most `L m_R C_B`; the adverse outgoing part is
at most another `L m_R C_B`. This proves TFC13.

The estimate remains a one-sided bound if the negative incoming
integral is infinite. It does not prove absolute integrability of
an individual mixed Fisher source. The source explicitly retains
this distinction. The velocity leverage bound is uniform in age;
one with a fixed positive spatial component need not be.

## 3. Product-birth Gaussian calibration

Adding the product birth covariance `2b` in velocity to GDT's
observation covariance gives exactly TFC15. For a Gaussian of
covariance `2S`, its normalized `P^p` measure has covariance `2S/p`.
Since its score is `-(1/2)S^(-1)z`, this yields

    int P^p score tensor score
       =[int P^p/(2p)]S^(-1).

The ratio of velocity and spatial Fisher integrals in a two-by-two
block is therefore `S_yy/S_vv`, proving TFC17. Multiplying by the
fixed physical velocity and spatial coefficients gives a ratio
`lambda_0 h/(beta+b)+O(h^2)`, which tends to zero. The claimed
uniformity on compact admissible parameter sets follows directly
from the displayed rational expression.

The independent pointwise matrix check is also exact. At small age,
the `E,E` entry of
`kappa partial_hK+delta L_sL_s^T-cEE^T` equals
`(kappa-1)c+O(h)`. For a fixed `kappa<1` it is negative, regardless
of the additional positive velocity coefficient. This excludes only
the proposed instantaneous quadratic-form comparison.

The source correctly keeps this as a frozen product-birth calibration.
It does not claim that such a singular spatial prior is the law of
one actual elliptic kinetic process at every positive physical time.
Thus no conclusion against a temporal gain is drawn from this test.

## 4. Supported continuation point

The mixed temporal Fisher derivative contains the desired
`-I_EE` commutator, but the effective spatial coefficient derivatives,
the positive spatial Hessian terms, and the full outer-source
integrability qualification remain. A valid positive Fisher matrix
argument must handle those terms on the same actual law.

The frozen source accurately isolates this obligation. The present
audit supplies no additional estimate that closes it.
