# Audit of the nonlocal small-channel absolute-power potential

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_nonlocal_absolute_power_small_channel.md`, blob
`4bcf96808a8248fb26cc21c6cdfcb02328091011`.
Verdict: PASS for NSP1--9 in PMP's stated full-row setting.
No age telescope, complement payment, or spatial occupation theorem
is supplied by these formulas.

The Gaussian interpolation is valid for every finite prior. If
Q<=S/4, the inverse of S+Q is at least (4/5)S^{-1}, whereas
the convex exponent in g_S^{1-gamma/2}g_(2S)^{gamma/2} is
(1-gamma/4)S^{-1}<=3S^{-1}/4. The normalization factor
2^{D gamma/4} is uniformly bounded near gamma=1. Applying
Holder under the same prior measure gives the displayed
pointwise interpolation and hence the integrated quadratic
perspective bound. Gaussian L^gamma contraction indeed
compares the coarser entropy with the same fine entropy.

PMP's positive receiving matrix is bounded above and below by
one common scalar Gaussian mixture. Its covariance parameter
after embedding is (uQ/2)LL^T, with Q<=R^2, consistent
with the convention hat g_S=exp(-xi^T S xi). Thus the
small-covariance condition and the resulting lower posterior
matrix bound are correct. A pointwise upper bound for the
posterior ratio is not needed: its quadratic absolute-power
potential is finite by the interpolation just proved.

At frozen cutoff R, the common auxiliary heat equation for
numerator and denominator gives the HPR quadratic-perspective
dissipation. Its square completion has coefficient
2(2-gamma)/gamma, so it pays the full gradient of B_R.
Positive approximations and integrated-in-theta limits handle
any unbounded posterior ratio; the finite potential supplies
the appropriate envelope.

The stable-scaled covariance calculation also checks. At s=0
the displayed block determinant gives the bottom-right Schur
complement h^kappa/[2(kappa+1)]. Therefore
L_s^T Sigma^{-1}L_s=2(kappa+1)h^{-kappa}, exactly as stated.
The condition theta>=4(kappa+1)delta^2 follows from the
embedded covariance bound. Since the positive physical small
channel is of order delta^{2-sigma}h^{kappa-1}, a nonempty
temperature interval exists for small delta.

The physical decomposition at R(h) adds no cutoff derivative
to partial_s mu: it is simply the exact generator identity
evaluated at that cutoff. The coefficient-gradient error after
Young has size (gamma-1)h^{kappa-1}|D_s B_R|^2; comparing
that direction with Sigma gives the 1/h factor and the frozen
auxiliary-potential derivative. All constants can be chosen
bounded as gamma decreases to one.

The limitations in NSP4 are real. The derivative of the
potential in theta freezes R; an integral in h changes R.
Unnormalized monotonicity of PMP's kernel does not identify
that expression with one monotone age potential. The finite
large-Gaussian-variance channel is still part of the physical
generator and has rate comparable to 1/h at this cutoff.
Finally, a current physical-velocity rational observation
introduces RDG's spatial transport current, while a fixed
terminal-shear observation changes the edge being measured.
None of those terms is paid by NSP1--9. PMP's full-row bounds
also cannot be applied unchanged after GMS removes all large
actual increments.
