# Independent audit of the sharp striped-copy risk and its averaged logarithmic clock

Date: 2026-11-10 UTC. Reviewer: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the fixed-prior copy-only scope.**

## Exact source

`../notes/sharp_striped_copy_risk_and_averaged_logarithmic_clock.md`,
Git blob `35101249ec073e710316a4dab8e93d6a40a73dcc` (BSA).

The underlying BSP prior is
`70667c890670371f7e117884ddaa0136e7e90630`, audited at
`da499d186eda8796b3dbc90e7ee6ca7487f9dd22`.
I reconstructed the sharper constant and the copy-clock conclusion
independently before reading the final immutable source, then checked
that source's exact statement and limiting order.

## 1. Exact leading risk constant

The tail block mass is
\[
 m_N=C_\kappa\sum_{n\ge N}n^{-\kappa-1}
       ={C_\kappa\over\kappa}N^{-\kappa}(1+O(N^{-1})).
\]
For \(N_+=\lceil z+K\log z\rceil\), BSP's complete cellwise
colored-to-uncolored convolution comparison has error at most
\(Cz^{-K}m_{N_+}\). Coordinatewise monotonicity of the Brier perspective
therefore yields
\(B(e^{-z})\ge m_{N_+}/4-Cz^{-K}m_{N_+}\).
Since \(N_+/z\to1\), this has the claimed leading constant.

For the upper bound, split at \(N_-=\lfloor z-K\log z\rfloor\).
Use prediction 1/2 on the entire tail interval starting at b_(N_-),
and the literal stripe classifier on the head. The tail's loss is exactly
one quarter of its mass unless the noise crosses that single splitting
point. Conditional on a noise shift u, the uniformly distributed X crosses
that point on a set of length at most |u|. Its expected contribution is
therefore O(E|N_tau|)=O(tau). No separate block-edge loss is omitted.

Every head stripe has tau/delta_n<=C z^(-K).
The function r[1+log(1/r)] is increasing for 0<r<=1, so BSP's cell
estimate bounds the entire head error by C z^(-K)log z.
Taking K>kappa+3 makes this o(z^(-kappa)).
The upper bound is consequently
\(m_{N_-}/4+o(z^{-\kappa})\).
Because \(N_-/z\to1\), the two bounds give
\[
 B^I(e^{-z})\sim {C_\kappa\over4\kappa}\,z^{-\kappa}.
\]
Every estimate uses the full Gaussian-product-plus-TBC kernel from BSP.
The sharper result does not rely on replacing that kernel by a stable law.

## 2. Convolution ordering and Stieltjes legality

For tau_2>tau_1, the Gaussian variance difference is nonnegative, and
the integrated TBC driver has an independent increment on (tau_1,tau_2].
Hence the noise law at tau_2 is the noise law at tau_1 convolved with
an independent probability law.

This is a statement about noise LAWS and observation channels. The original
representation tau V with one fixed Gaussian V does not itself have
independent increments, and no such claim is needed. An independent
Gaussian with variance tau_2^2-tau_1^2 constructs the required channel.

Data processing makes immutable Brier risk nondecreasing in tau.
Positive-floor L1 continuity of the Gaussian convolution and weak
continuity of the TBC increments give continuity of the risk.
It is positive at every positive floor under consideration.
Thus log B is a continuous increasing function of tau and defines a
positive Stieltjes measure. No pointwise derivative is required.

For every fixed c>1, endpoint subtraction and the proven asymptotic give
\[
 \int_{e^{-cz}}^{e^{-z}}d\log B^I(\tau)
    =\log{B^I(e^{-z})\over B^I(e^{-cz})}
    =\kappa\log c+o(1).
\]
The reciprocal-log reference clock has integral exactly log c on the
same interval. Thus a coefficient strictly smaller than kappa cannot
upper bound this entire copy-only logarithmic production on all sufficiently
fine such annuli. In particular coefficients at most one are insufficient
for this frozen copy experiment when kappa>1.

## 3. Live-field endpoints and the bounded remainder clock

The same convolution ordering applies to the live-field functional:
E F_alpha is fixed and the second moment of its posterior mean decreases
under independent garbling. Thus B^F_alpha is continuous, positive, and
nondecreasing in tau, so its Stieltjes logarithm is also legal.

For the two power endpoints in BSA13, the sharp immutable risk is
asymptotic to a fixed constant times Z^(-kappa).
Since alpha Z_+^kappa tends to zero, the additive O(alpha)
live-field error is relatively o(1) at BOTH endpoints.
Subtracting their logarithms consequently gives
\[
 \log{B^F_\alpha(e^{-Z_-})\over B^F_\alpha(e^{-Z_+})}
       =\kappa\log(Z_+/Z_-)+o(1).
\]
The error is o(1), not only an error relative to the growing logarithm.
The selected endpoints stay within the native logarithmic range.

Divide the hypothesized positive-measure inequality BSA15 by the
strictly positive continuous risk, and apply the continuous BV chain
rule. Its reciprocal-log term integrates to
kappa_0 log(Z_+/Z_-); its ordinary clock has total mass at most C.
Rearrangement gives BSA16 with the stated
\((\kappa-\kappa_0)(r_1-r_0)\log(1/\alpha)\) term.

The error in this conclusion is the explicitly weighted RELATIVE error
\(\int de_\alpha/B^F_\alpha\). The source does not silently identify
it with an unweighted error mass, or with GAC's different amplification
weight. The lower bound is conditional on the displayed frozen-copy
comparison; it is not a lower bound for a native error on a constructed
physical law.

## 4. Scope

This calculation sharpens the fine-data diagnostic. It does not identify
the copy-only production with the actual kinetic residual, which also
contains reverse physical evolution, heterogeneous senders, source terms,
and their signed common defect. The source still lacks an actual
positive-age physical/source history and the original pointwise PDE.

The normalized modulus, linear fidelity, all velocity moments, bounded
phase-projection densities, and genuine product/copy properties are
retained from BSP. They are insufficient, by themselves, to supply the
missing native current estimate. No counterexample to that estimate on its
actual fixed-horizon family, or to the authoritative target, follows.

Written through the functioning GitHub connector. No numerical verification
or physical-process realization is claimed.
