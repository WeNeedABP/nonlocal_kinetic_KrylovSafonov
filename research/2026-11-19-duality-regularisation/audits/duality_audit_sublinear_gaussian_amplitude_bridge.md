# Audit: every sublinear Gaussian-amplitude band bound

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

Candidate: `../notes/mollification_sublinear_gaussian_amplitude_bridge.md`, blob `2ca5fc374ea577b8e3f6d1b3c46c62013cb0a367`.

Result: **NO_GAP_FOUND in A1–A21 and their stated fixed-family scope**. This review does not establish that a kinetic current has the required carrier or a coercive lower bound. The reviewer also read and independently audited the complete preceding counterexample note `34969583cbef43867c378adc178389e84dff8402`; the sublinear conclusion is compatible with that counterexample.

## Reconstruction

The convention is consistent throughout: `G_t` has covariance `2t I`, so `V'(t)=-2F(t)`. For a finite prior and a bounded measurable label, every relative amplitude derivative is a conditional Gaussian polynomial score. Differentiating `n_t^2/p_t` gives finite products of such relative scores, with total derivative order equal to the order of differentiation. Conditional and ordinary Hölder inequalities bound each integrated product by a fixed Gaussian moment times the total prior mass. This proves `|V^(k)(t)|<=C_k M t^(-k)` without a moment of the latent prior. The displayed second derivative A8 has the correct square term and signs.

Derivative passage is justified on compact positive amplitude intervals. Tightness of the finite latent prior together with Gaussian polynomial tails gives uniform integrability of the differentiated expressions outside large output balls; on compact output sets the positive smoothed denominator is bounded below. Thus the scalar derivative bounds and their continuity do not require a posterior floor or compact prior support.

For `f(u)=t e^u F(t e^u)`, the exact band identity is `Delta=2 integral f`. The derivative bounds give `||f^(m)||_infinity<=C_m M`. A smooth signed kernel with unit integral and vanishing moments through degree `m-1` exists by the positive-definite moment matrix of a positive bump. Taylor's remainder bounds the approximation error by `C M delta^m`. Nonnegativity of `f`, rather than positivity of the interpolation kernel, bounds its convolution by `C Delta/delta`. Optimization gives the exponent `m/(m+1)`. Since `Delta<=M`, increasing this exponent implies every smaller fixed exponent in `(0,1)`. No uniform bound as the exponent tends to one is claimed.

The ordered covariance extension uses only the normalized derivative bounds A14 to control the Gaussian polynomial-score coefficients at each fixed order. Positivity of `C'` gives the essential nonnegativity of the scalar dissipation. The kinetic Gramian A16 is strictly positive for positive amplitude, its derivative is the stated rank-d matrix, and the anisotropic scaling reduces all normalized derivatives to fixed matrices. A fixed additional positive convolution can indeed be absorbed into the prior. A fixed external parameter measure preserves both the derivative bounds and the band identity after integration; an amplitude-dependent mixing measure would not be covered.

For the dyadic statement, each nonnegative potential drop is counted at most twice, giving total at most `2M`. Hölder yields A17 and, with weights, A18 with exponent `1/(1-beta)` on the weights. In the variable-label extension, both partial derivatives of the homogeneous perspective have absolute value at most one. Total variation contraction of the common observation therefore gives A20 uniformly in amplitude. Comparing the two endpoints of each band costs at most `2 epsilon_j`, and the reference drops telescope, proving A21 with the displayed mass factors.

## Limits retained

The theorem provides a prescribed-amplitude bound by a **sublinear power** of the actual fixed-family band drop. It does not restore the false linear band estimate or conditional-Fisher monotonicity. It yields an `O(N^(1-beta))` upper sum only for genuinely fixed priors/covariance families, or for the explicitly paid integrated total-variation perturbation.

An application still needs the exact current/coefficient carrier, an ordered covariance, a common parameter measure, and the genuine kinetic source/trace ledger. In particular, a sublinear upper sum has no contradictory force without an independently established lower quantity of order `N` or another quantified incompatible lower bound. Bounded binary entropy alone does not supply such a lower bound. The physical-to-operational carrier transfer and changing projection current are not proved by A21.
