# Independent audit of the feature-scaled original reset clock

Date: 2026-10-26. Auditor: `/root/clock_hessian/general_prior_passive`.
Source read completely: `scaled_original_reset_feature_clock_20261026b.md`, frozen Git object `1963ec3f177499e308a09b9105f713e0a9f36212` (SFC). Supporting JRC `d857d21084d4e31646cac5f35e153e2a8e6352ae` and MRR `1ce481fe745790989402bd066086f72cf08ea47b` were independently reconstructed previously; the latter audit is `moving_resonance_riesz_reset_budget_audit_20261026b.md`.

Verdict: **NO_GAP_FOUND in the stated global, unstopped, fixed-quotient scope.** No repair is required. This audit does not establish the target or permit quotient changes or physical killing.

## A1. Original component and multiplier

With `P=2 pi L epsilon/(n_* T)` the uniform destination-increment density on `[P,2P]`, at rate `gamma=lambda 2^(-1-sigma)P^(-sigma)`, equals `lambda (2P)^(-1-sigma)` and is dominated pointwise by the original stable lower bound. It is a finite component of the original generator. Subtracting it with the compensating finite drift leaves the original evolution unchanged; simply dropping that drift would be incorrect, and SFC explicitly retains it.

The free-frame increment is `(r w/epsilon,-(T-r)w/epsilon)`. Integration over the physical interval of length P gives exactly the stated sinc multiplier, with argument `pi(L/n_*)[theta k-(1-theta)l]`; its center contributes only a unit complex phase. Thus the reset rate in SFC1 has the correct factor `n_*^sigma`, including when `L/n_*<1`.

## A2. Axial products

For the largest active axial digit j, strong lacunarity and `theta in [1/3,2/3]` give `|theta k-(1-theta)l|>=n_j/6`. Multiplying the bound `C n_*^2/(L^2 n_j^2)` by the exact squared coefficient mass `eta^2(1+eta^2)^(j-1)` produces a convergent geometric series: `n_j>=4^(j-1)n_*`, while the numerator growth is at most `1+eta^2`. This proves SFC2 uniformly in digit count and phases. The reset is a Markov contraction, so replacing each actual prior by a delta-close product costs at most delta in each branch and hence 2 delta in the pair distance.

The universal ledger gives `e>=gamma integral(D-D_R)`: full common Markov evolution makes D nonincreasing, so terminal `D>=1-e` implies that lower bound at every earlier time. When `e+q<=1/2`, the integrand is at least 1/2. Therefore `gamma Delta<=2e`. Substituting the physical rate, with a fixed sufficiently large L, gives SFC3 exactly. No premise about residence in a code set is used.

## A3. Arbitrary orientations and refreshes

Put `A=L/n_*`. If `|k+l|>=|z|/10`, the substitution `u=A[(k+l)theta-l]` and the finite whole-line sinc-squared integral yield `C/(A|z|)`. If `|k+l|<|z|/10`, elementary Euclidean geometry gives `|l|>=c|z|` and consequently `|D(theta)|>=c'|z|` on the central interval. Then the bound is `C/(A^2|z|^2)`. Its conversion to `C_c/(A|z|)` is justified because every relevant mode satisfies `|z|>=c n_*`, so `A|z|>=cL>=c`. This lower bound is the essential check when A is less than one.

A largest-digit-j vector mode has norm at least `3|q_j|/4`; its squared coefficient mass is `(eta^2/2)(1+eta^2/2)^(j-1)`. Summing the preceding estimate gives `C eta^2/L`. Restricting each of J fixed-orientation pieces to its time subset cannot increase that nonnegative full-central integral, so summing incurs at most J. Cauchy--Schwarz in time then gives the stated `C eta sqrt(J/L)` average reset distance. Phases do not affect the squared Fourier magnitudes, so arbitrarily varying phases do not incur another count factor.

Taking `L=L_0 J` with fixed large L_0 makes the averaged reset distance small and changes the physical rate by `J^(-sigma)`. Applying the ledger over the complete central interval gives SFC6. Its Delta is indeed `T/3`; the proof does not claim the same averaged bound on an arbitrary shorter selected interval.

## A4. Exact limitations retained

The lower feature bound n_* is one deterministic number valid for all arrays throughout this ledger. Neither the reset size nor its clock is label- or realization-dependent. The process is global and unstopped on one fixed quotient, and all residual original jumps remain. Physical lift-cell information, nonperiodic coefficients, or exits can invalidate that common quotient and are not covered. The J dependence is an upper-bound construction, not a necessary minimal refresh duration.
