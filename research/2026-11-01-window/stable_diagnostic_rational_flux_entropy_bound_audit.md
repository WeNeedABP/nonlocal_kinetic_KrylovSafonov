# Independent audit of the fixed-R positive-lag current bound

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `stable_diagnostic_rational_flux_entropy_bound.md`, Git blob
`b398641709a68d134c809395361ffdca0c0aadc4`.
Verdict: **NO_GAP_FOUND** in RFE1--6, with the explicitly retained
positive-observation covariance and zero-lag debt.

The rational observation has radial tail exponent three in every
dimension and second moment d R^2. Under the old-posterior lift of
the normalized new output, its density relative to the old latent/noise
joint law is `(M/N)r(Y)<=B`. Integrating the capped tail
`min(1,C B(R/t)^3)` proves the squared-noise bound R^2 B^(2/3).
Under the true new joint law the independent observation noise keeps
its original second moment. Conditional Jensen on the exact same
output therefore proves RFE3 for the relative rational-noise flux.
Only the observed ratio cap is needed for this posterior-lift step.

Absorbing the rational noise into the common latent measures leaves
the Gaussian score calculation unchanged. GRF bounds the spatial
relative score by the SAME normalized observed entropy D. The
regularized gradient is its contraction by r/(1+r). Cauchy--Schwarz
therefore gives RFE4 with the displayed powers of N and B.

The normalization identity is exact: `N(1+D)=N+H+N log(M/N)`.
The scalar inequality H<=F+N and the maximum
`N log(M/N)<=M/e` give RFE5. Substitution gives N^(1/6) in RFE6;
squaring its prefactor in Young's inequality gives N^(1/3), M^(2/3),
and h K^(2/3), exactly as in RFE7. No small-N logarithm is lost.

For PWT physical weights, the future clock is independent of their
current masses. DGI's inverse spatial moment is therefore factored
legitimately after averaging. The full-clock inverse estimate, not
the finite-cutoff event of a singular Gram, is used. Adding the base
spatial Gaussian only decreases the inverse quadratic form. Past
labels may be retained only with the stated future independence;
the final mass average is paid by weighted arithmetic--geometric
mean. The threshold ell>=c h^(4/(3p)), p=2+2/sigma, is the exact
condition making h^(1/3)ell^(-p) at most a constant times 1/h.

Thus the arbitrary-epsilon entropy coefficient is proved for a
positive future-observation lag with fixed rational R. The remaining
inverse-covariance term is genuinely nonintegrable at lag zero.
Neither a physical diagonal estimate nor cancellation of the
tilted-minus-vertical heat losses follows from this audit.
