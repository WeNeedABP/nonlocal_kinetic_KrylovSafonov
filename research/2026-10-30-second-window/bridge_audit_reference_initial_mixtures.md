# Independent audit of arbitrary initial mixtures in the reference rectangle

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [FPM](clock_reference_arbitrary_initial_mixtures.md), Git
blob `ffc9c85fb8f349bbb2c5833331bfa298471b60b8`.
Result: **NO GAP FOUND in the stated extension of GPR/FPR.**

The mixture derivative is exact. Differentiating
`b=(int m_l b_l dpi)/(int m_l dpi)` gives
`grad b=E[grad b_l+(b_l-b)grad log m_l | observation]`.
The two-term square bound and `|b_l-b|<=2` yield the constants 2 and 8
in FPM2. Each Gaussian component has the same covariance T_theta I,
so its score energy is d/T_theta regardless of its mean. This is why
no moment of the initial phase point is required. The mixture density
supremum and Fisher bound in FPM3 are also correct.

Inserting these estimates into the full power heat derivative gives
FPM4. After integration over amplitude, the component quadratic losses
remain genuine nonnegative differences; no invalid Jensen inequality
for potential differences is used. The latent-initial-point score cost
indeed removes the factor delta from the extra Gaussian density term.
That loss is explicitly retained.

Conditioning on an initial phase point leaves GPR's history label
independent of the terminal lag. The point-dependent observation mean
varies with lag, but translation of the observation variable removes it
at each lag; the underlying Gaussian phase coordinates and their bounded
label still satisfy the same rotation-frame calculation. Thus the first
term in FPM5 can be averaged over the initial law after applying the
point-uniform reference bound.

For the extra density term, the FPR current-size/bridge-fraction beta
integral remains unchanged. Its large-lag bound is h^(-1-gamma). The
inequality

    integral_s^T h^(-1-gamma)dh
            <=s^(-gamma)log(T/s)

is valid for gamma>=0 and avoids any divergence in constants as gamma
approaches zero. The final s integral is
`T^(1-gamma)/(1-gamma)^2`. The small-lag bound has the same power
T^(1-gamma). This verifies both the fixed positive-p theorem and its
p=1 limit, including the no-moment initial-law assertion.

The common Gaussian component covariance comes from the actual
CONSTANT-ROW reference evolution after the start. FPM does not infer
such a covariance decomposition for an unrestricted evolving law, and
this audit makes no such extension.
