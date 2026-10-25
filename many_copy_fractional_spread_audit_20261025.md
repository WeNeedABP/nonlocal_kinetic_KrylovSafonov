# Whole review of the many-copy fractional spread barrier

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSION: `many_copy_fractional_spread_20261025.md`, Git blob `9fb26c31feb96c02725feda081ff5aae1e3e4da0`, MFS1--4 in full.

VERDICT: NO_GAP_FOUND for the all-dimensional generator inequality and its fixed-block terminal inverse-moment consequence.

PROVENANCE: The reviewer proposed the negative-power extension and terminal scalar ODE, separately reconstructed the estimates, and read the entire candidate. Shared derivation provenance is explicit; this is not formal certification.

The centered increment in MFS1.2 follows directly from the regularized radii in MLS. At zero angular cosine, integration of q(1+u)^(-q-1) on u in[0,t squared] gives the displayed quadratic lower bound for t<=1; monotonicity gives the constant bound for t>=1. The second derivative in cosine has the stated upper bound because both denominators are at least half of1+t squared. Taylor's factor one half and the chosen c0 squared leave at least half the positive increment at every radius. Counting squared maximal block cosines therefore gives the stated finite number of bad blocks, independent of N and configuration.

For a bad block, the uniform quadratic small-radius bound follows from denominators bounded away from zero when t<=1/2. In the intermediate range the bound by2|1-t|^(-beta) is integrable exactly for beta<1. At t>=3 both inverse powers are below1, so no negative tail remains. Radial stable integration uses sigma<2 at zero and beta<1 at the possible collapse point. The good-annulus constants, finite bad-block loss, and displayed choice of N give the claimed structural positive generator uniformly in epsilon and all dimensions.

For fixed epsilon, the inverse regularized spread is a globally bounded C2 test with bounded full jump generator. Bounded-test Dynkin gives an absolutely continuous expected value; the pointwise inequality and Jensen yield y'<=-c lambda N y^(1+sigma/beta). Integrating this scalar inequality and dropping its nonnegative initial inverse power gives the exact terminal t^(-beta/sigma) bound. Monotone convergence in epsilon is valid and requires no initial or endpoint velocity moment. Predictable coupling of the coefficients is allowed; simultaneous multi-block jumps and additional continuous noise are outside the stated generator class.

The retained-jump version is asserted only where its good annulus remains inside the retained range. The source correctly does not use this local inequality in the global terminal ODE. Likewise a spatially selected block has the correct collision term at each velocity jump but also has rearrangement terms when membership changes. The terminal conclusion is only for fixed blocks; no rank-selected inverse moment, projected density estimate, or Holder estimate is proved.

No correction was requested.
