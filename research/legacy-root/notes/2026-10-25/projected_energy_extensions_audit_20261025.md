# Whole review of the spacetime and all-dimensional energy extensions

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSIONS: `spacetime_energy_consequence_20261025.md`, Git blob `910cfde18b64633ee688fe8cd6962f9b09be7b7f`; `multidimensional_projected_energy_20261025.md`, Git blob `c8f1de5772f887b6c9055f3a6bb724a530874dc1`. Both files read completely.

VERDICT: NO_GAP_FOUND for SEC1--2 and MPE1--2 and their explicitly stated extensions. Neither is an absolute-continuity or Holder theorem.

PROVENANCE: Separate reconstruction by the root reviewer, using the already-audited MSE input. The reviewer has participated in the surrounding research but did not write these two consequences.

For SEC1 the positive Gaussian representation of the Riesz kernel proves the Fourier energy identity for finite measures by Tonelli and smoothing. Since alpha<1, the isotropic spacetime weight of order1+alpha is bounded above by the purely spatial weight |xi|^(alpha-1). Time Plancherel applies to the bounded measurable Fourier transform of each subprobability slice on the finite time interval. Integrating gives precisely the claimed spacetime energy bound, including for singular slices.

For SEC2 the slope substitution tau=-a xi has Jacobian |xi| and restricts Fourier space to the displayed cone. On that cone 1/|xi| is at most sqrt(1+A squared) times the order1 isotropic Riesz weight. The near-diagonal order1 energy is bounded by order1+alpha energy; its complementary part is bounded by total mass squared. Fubini and the L2 Fourier characterization then give densities for almost every slope and the averaged squared-norm bound. No bound for every slope is asserted.

For MPE, transverse integration of the actual increment density yields the one-dimensional even density with constants c_(d,sigma)lambda and c_(d,sigma)Lambda. Full increment evenness is exactly what is needed to change both the longitudinal and transverse signs. The compensation-convention difference lies in |w|>1, |e dot w|<=1; its absolute first projected moment is finite and its signed value is zero by evenness. Thus there is no hidden projected drift.

The projected process need not be Markov. The actual compensated test identities and independent-copy construction used in MSE suffice, and common stopping is inherited. The scalar constants are uniform in the unit direction. The inequality |e dot D|<=|D| then gives the full spatial alpha-energy directly; the optional spherical integration is also finite because alpha<1. In dimension d+1 the Fourier weight has exponent alpha-d<0, so the same time-Plancherel comparison gives spacetime order1+alpha energy.

No correction was requested. These conclusions require the actual-law scope and moment/initial bounds of MSE. Their positive energy order is much lower than the full spacetime dimension in general; singular continuous measures remain compatible. They use no Kakeya theorem and resolve neither d=2,3 nor any other dimension of the target.
