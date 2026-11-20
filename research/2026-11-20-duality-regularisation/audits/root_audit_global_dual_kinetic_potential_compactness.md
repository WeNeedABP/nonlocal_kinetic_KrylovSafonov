# Independent audit of global dual kinetic potential compactness

Date: 20 November 2026. Reviewer: `/root`.
Candidate: `../notes/mollification_global_dual_kinetic_potential_compactness.md`, KPC34, exact **8389b2011f5979d20aa244dada5a10901b317f41**.

VERDICT: **NO_GAP_FOUND** in the stated constant-reference local strong-L1 compactness and fractional phase-translation estimates. These are estimates for the global dual costate equation with the displayed growth and locally bounded measure source, not for arbitrary original adjoint densities or for the target solution itself.

The complete candidate and current GOC, CHR, TDM, CAT and native height source were read. Hou--Zhang's primary paper <https://arxiv.org/html/2410.18614v2> was reopened by the reviewer on 20 November 2026; Theorem 1.1 (1.14) and Remark 1.6 give the required fixed derivative L1 bounds in the autonomous constant isotropic case. No source-dependent heat-kernel estimate is imported.

## Exact cutoff commutator

Starting with the annular expression [L,chi]u(y)=int[chi(y+w)-chi(y)]u(y+w)ell nu(dw), change y to y-w inside the semigroup integral. Subtract and add p_r(z,y)[chi(y)-chi(y-w)] to obtain exactly K5, including its NEGATIVE p_r Lchi term. For small marks the product of the kernel difference and cutoff difference gives min(1,|w|r^(-1/sigma))|w|. Integrating in polar radius yields 1 for sigma<1, 1+|log r| for sigma=1, and 1+r^(-1+1/sigma) for sigma>1. These are all integrable at lag zero. This avoids the invalid unsmoothed |w| bound when sigma>=1.

Large marks genuinely retain u at the far receiving point. The cutoff difference forces one endpoint into a fixed velocity compact and keeps position compact; the growth bound then costs |w|^beta, integrable precisely because beta<sigma. The u Lchi term is globally integrable for the same reason. Differentiating the smoothed identity uses the available mixed kernel derivatives and gives K8 with the correct kinetic start-velocity factor r grad_x+grad_v.

## Duhamel, compactness and powers

The exact localized distributional equation has a compactly supported finite signed measure B containing chi P and the ordinary transport/time cutoff sources. The cutoff commutator remains the separately smoothed term. The terminal time cutoff and the full constant-reference semigroup justify the backward Duhamel representation; no uncontrolled boundary potential is omitted.

The near-lag measure potential has norm at most epsilon times its total mass. The commutator has the three stated integrable near-lag bounds. For positive lags, finite L1 kernel nets on compact source-time parameters give compactness of bounded measure potentials. Truncating the receiving variable in the commutator costs R^(beta-sigma), uniformly on those lags. Thus the same finite-net argument applies to its bounded source density. Removing the truncation and then the near-lag cutoff proves local strong spacetime L1 compactness, including time translations.

For velocity shifts, split at r=|h|^sigma. For position shifts, split at r=|h|^(sigma/(1+sigma)). Integration against J_sigma gives exactly the candidate's powers and possible logarithms. Every gamma<min(sigma,1) absorbs the endpoint logarithms, and the position exponent is gamma/(1+sigma). The measure potential is no worse. Constants retain the local measure masses, growth and cutoffs; they are independent of the auxiliary upper row only because CHR has already paid those inputs uniformly.

The application to CHR is legitimate: its positive Bellman penalty has local Lebesgue-source mass control from the global reference-potential estimate, and its full receiving extension has the required subcritical growth. The theorem upgrades its weak phase-flat subsequential limit to strong local spacetime L1. Transfer to concentrating actual populations still requires the separate native trace argument, and neither kind of convergence erases the common time level or the nonnegative limiting source defect.

