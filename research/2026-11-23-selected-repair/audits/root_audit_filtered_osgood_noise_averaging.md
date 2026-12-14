# Independent audit of filtered Osgood noise averaging

Date: 23 November 2026. Auditor: `/root`.
Candidate: `../notes/potential_filtered_overlap_osgood_noise_averaging.md`.
Exact Git blob: `deb1c513c5ee68d50119e7c7a89df67818d9356e`.
Identifier: **FOA37 audit**.
Verdict: **NO_GAP_FOUND in the stated conditional-component estimate.**

I read the complete candidate and re-read the complete PAT37 source
`27ede46d9aedd365c5cbe58ebed36077be8ba077`. The filtered Brier arrays,
actual kernel mass convention, and finite-copy distinction agree with the
complete FBO37 source already read in this window.

The Gaussian reference measure has mass at most one because G<=1. Its
loss multiplier is between zero and one, and its loss mass is exactly
the actual filtered risk. Exponential Jensen on the normalized loss
measure therefore gives a second noise moment bounded by log(C/F).
The subsequent power sigma/2 is concave, so its use of Jensen has the
correct direction. No conditional independence of noise and old decision
has been inserted. The two-slot variant uses exact one-slot marginals,
as in the audited native compression argument.

Under future variance addition the same fixed filtered source populations
undergo common Gaussian convolution, so their Bayes risk increases.
The inverse directional covariance block decreases in the same Poisson
order. The derivative formulas in O3 show that Psi preserves the first
monotonicity and is concave. Negative association, then concavity, prove
O5 with the original sigma/2 logarithmic exponent. Actual-law independence
from the revealed observer is stated and is indispensable here.

For the corrected kernel, pointwise positive-risk comparison gives
F_k<=F_G, while PAT's scalar-envelope association gives the reverse
annealed inequality up to a fixed positive factor. Monotonicity of Psi
allows the upper Gaussian risk to be used before association; its
concavity and Psi(0)=0 justify converting back afterward. This does not
assert monotonicity of the corrected risk itself or of phase-dependent P.

For normalization, the decision remains the same and both the risk and
noise integral acquire exactly 1/m. The upper envelope exp(gamma B),
multiplied by a nonnegative power of the inverse block, remains decreasing
in the Poisson order. EAM and the fixed inverse-covariance moments make
its expectation finite. The actual normalized risk is no smaller than
the unnormalized risk, which justifies the final comparison.

The result only averages an already displayed old-loss score/noise
majorant. It does not bound arbitrary receiving products, and it retains
the complete actual-copy obligation. In particular it does not spend the
physical positive tail once in a scalar minimization and again to pay
the copy. This limited scope is correct and materially useful for the
new filtered-current investigation.
