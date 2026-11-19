# Independent audit: constant-upper exponential comparison and Doob source budget

Date: 2026-11-19. Reviewer: `/root/regularisation_challenge`.

Candidate read completely: `../notes/duality_upper_reference_exponential_doob_source.md`, initially frozen as `f2d57fdc3e8c976b72c15dfe0a9a53351f9bd692`. A directional-BV clarification requested during review gives current blob `f703ca48fd31206e10fc6d41f8283c43878b4954`; the original is preserved in `../versions/duality_upper_reference_exponential_doob_source_f2d57fd.md`. The clarification changes no formula.

**Verdict: NO_GAP_FOUND in D1–D22 under the stated fixed-stage hypotheses.** This does not establish the native parameter gate or unrestricted theorem.

## Paired defect and source

I reconstructed both signs of D4. For D<=0, the Pucci contribution is u m, so Jensen leaves u(exp(-m)-1+m)>=0. For D>0 the lower bound is f(m)=u(exp(-m)-1)+ell m. Its minimum occurs at m=log(u/ell) and equals -(u-ell-ell log(u/ell)). The elementary linear bound f>=-(u-ell)m and the upper semiconcavity bound m<=kappa K|w|^2 give D7. Splitting the full radial integral at sqrt(B/A) gives exactly the coefficient in D8; the paired factor one half has already entered D4 and must not be inserted again.

The Taylor order B_Delta comparable to Delta^2/u at small contrast is correct. Multiplying the original source inequality by -kappa and adding the paired exponential defect gives D10 with both the original nonnegative reserve and the negative source charge retained.

## Distributional and actual-law passage

The hypotheses guarantee BV of the gradient on each jump fiber, not automatically in every phase direction. In coordinates (Y-cV,V), fiberwise semiconcavity, the global Lipschitz bound, and Fubini give the needed local L1 estimate for delta_(J_cw)^2 W. The smooth exponential composition has the same fiberwise BV property. This proves local integrability of all displayed fractional terms and the distributional chain calculation. The amended Section3 records precisely this argument.

Full forecast phase convolution commutes with the constant reference generator. Time-AC Dynkin with the time-only exceptional set, positive-time reference densities, uniform convergence of the bounded Lipschitz field, and nonnegative Fatou give the submartingale inequalities from a point entrance and after bounded restarts. The original reserve is not replaced by the reserve of a newly selected row.

For the bounded positive submartingale H, its predictable compensator is continuous in the reference Poisson filtration, and its martingale part has no continuous martingale component. The integrating-factor density D=H exp(-integral dA/H_-)/H0 is a positive local martingale with the deterministic upper bound D15, hence a true martingale. Its jump ratio is h'/h. The transformed row is generally asymmetric; the small-mark drift integral is absolutely convergent by the fixed-stage Lipschitz bound and sigma<2. The note correctly retains this drift and does not invoke an even-row theorem for the new law.

## Entropy, stopping, and two-colour comparison

On an honest stopped sigma-field, the density is D_theta. The bound on D log D proves entropy integrability; the logarithmic identity then proves integrability of C_theta under Q. The reserve inequality dA>=kappa R H dt gives D19 with source, reserve, height, and forward entropy on exactly the same transformed law. The note correctly distinguishes stopped entropy from a full-time continuation.

For nonnegative W0+W1>=H_gap, convexity at a fixed sum gives exp(-kappa W0)+exp(-kappa W1)<=1+exp(-kappa H_gap). Splitting the two explicit constant-reference endpoint laws into a common submeasure and two positive remainders proves D21. Combining it with the separately proved reference Laplace lower bounds yields D22. No parameter choice is inferred from this sufficient condition, and the arbitrary-contrast source and geometry obligations remain explicit.
