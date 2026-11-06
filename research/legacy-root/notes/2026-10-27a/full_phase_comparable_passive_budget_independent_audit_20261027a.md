# Audit of the full-phase comparable-density passive budget

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Frozen candidate: `full_phase_comparable_density_passive_budget_20261027a.md`,
`3ae08deb69254d862a0f7c3bc6887ec38d7f8bb9`.
Verdict: NO_GAP_FOUND in FPC1--FPC7's specified frozen experiment.

The reviewer authored UPL and separately reconstructed CDL. The new
matrix-scale posterior-energy argument in FPC was supplied by its
author. This audit reconstructs that argument and its current estimate.
FPH1--FPH2 were read for the exact wrapped full-phase experiment; the
separate FPH3--FPH6 proof is not being independently certified here,
since FPC proves the needed estimates afresh.

## FPCA1. Gaussian variance comparisons

For matrices B>A, the weighted heat semigroup from A to B is a genuine
Gaussian garbling. Its exact conditional variance debit is E(A)-E(B).
Writing that variance as a double integral over two posterior source
points yields the lower bound by c_rho^2/C_rho times
||g||_2^2-||P_(B-A)g||_2^2. The integral in the observation of the two
Gaussian kernels is the kernel with twice the covariance parameter.

Conditional Jensen, followed by p_B>=c_rho and p_A<=C_rho, bounds
||m_A-m_B||_2^2 by a constant times
||g||_2^2-<g,P_(B-A)g>. The scalar multiplier inequality
1-exp(-r)<=1-exp(-2r) therefore proves FPC2.2 with no density derivatives.

For FPC2.3, the prior at A/2 has the same upper/lower density bounds.
Conditional Gaussian score moments, including the fourth moment needed
for the Hessian, are consequently bounded by fixed multiples of their
unconditioned moments. Differentiation of the posterior quotient gives
the gradient covariance, and then a second-score covariance plus the
product of the logarithmic density gradient and posterior gradient.
Both are controlled by the same conditional color variance. Integrating
it is exactly the debit E(A/2)-E(A). Keeping the unwrapped increment
inside the conditional calculation justifies the torus formulation.

## FPCA2. The separated matrix scales and their exact debit

Congruence by D_h reduces Sigma_(Hh)>=4Sigma_h to
H^(2/sigma)D_H(aC)D_H>=4aC. The lower eigenvalue bound and D_H^2>=I
prove it for the stated H_0. Applying the same assertion one scale
earlier gives Sigma_(h/H_0)<=Sigma_h/4.

These comparisons make e(h) nonnegative. In logarithmic horizon
coordinates its integral is the difference of two translates of the
bounded energy function. The interior cancels exactly, and the two
endpoint limits are V_rho and zero. This proves the precise
2 log(H_0)V_rho total without continuous-h monotonicity.

The debit bounds both jets of m_h and of m_(H_0 h): in particular
Sigma_(h/H_0)<=Sigma_(H_0 h)/2 as well as Sigma_h/2. Matrix inversion
on vertical directions supplies the claimed h^(-1/sigma) factor.
The full L2 difference is paid by FPC2.2. The radial stable seminorm
interpolation and telescoping to the constant limiting mean then have
the summable weights H_0^(-j/2), H_0^(-j), uniformly because H_0>=2.
This reconstructs both FPC4.3 square functions for every 0<sigma<2.

## FPCA3. Coarse horizons and logarithmic covariance dependence

The current identity retains the observation density in a_j and c_j.
The bound p^2<=C_rho p gives the stated covariance L2 estimate. Thus
the full absolute current is bounded before q integration by the exact
negative-square and centered-covariance terms, as in UPL/CDL.

On coarse horizons, q_h=P_(Sigma_h)[rho(F-bar F_rho)] has zero Haar
mean. Fourier spectral decay pays all its vertical derivatives, while
Gaussian derivative L1 bounds pay derivatives of p_h. Quotient
differentiation therefore retains the exponential factor in FPC5.3.

The two cases in the definition of L_0 are valid: if b_0<=1 then
L_0=b_0^(-sigma/2)>=1; if b_0>=1 then
L_0=b_0^(-sigma/(2(1+sigma)))<=1. In either case the lower eigenvalue
for h>=L_0 dominates a fixed positive power of h/L_0. Hence its
exponential makes the remaining dh/h integral finite with no
polynomial condition-number loss.

For the fine-horizon color comparison, a kinetic Fourier frequency
R=max(|l|,|k|^(1/(1+sigma))) obeys

    n^T Sigma_h n
      <=b_1[(hR^sigma)^(2/sigma)
                         +(hR^sigma)^(2(1+sigma)/sigma)].

Splitting at hR^sigma=1 and at the coefficient-dependent threshold
gives only log R, log_+ b_1, and |log b_0|. This independently verifies
the Fourier logarithm in FPC6.2. The Holder comparison has Gaussian
increment size h^(eta/sigma) in both velocity and the kinetic spatial
metric; integrating its minimum with V_rho gives FPC6.3.

Every remaining polynomial copied-covariance factor is an inverse power
of lambda_min(C). The upper eigenvalue and H_0 enter only through
logarithms. SCM's inverse moments and stable trace tail therefore pay
their products by ordinary Holder/Cauchy--Schwarz, without assuming
independence or a finite first trace moment.

## FPCA4. Scope

The estimate covers bounded-comparable measurable FULL PHASE priors in
the wrapped frozen experiment, including arbitrarily rapid oscillations
of the density. It does not periodize the original kinetic transport
problem or assert these density bounds for actual laws. Their failure
to be established uniformly remains a real interface, and no CSO
overlap or unrestricted Holder conclusion is certified by this audit.
