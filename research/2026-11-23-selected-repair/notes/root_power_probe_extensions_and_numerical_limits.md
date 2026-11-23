# Power-current stress tests: rare colors, three sheets, and full baseline source

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **GPE37**.
Status: reproducible FLOATING-POINT DIAGNOSTICS. No native history,
rigorous quadrature enclosure, universal inequality, or PDE counterexample.

## 1. What was varied

These computations extend GPD37's actual Gaussian-prior test. They retain
the exact PCD37 capped two-receiver dual and recompute the optimized entropy
after a covariance addition. They use r=2,c=4,k=2+2/p, rho=0.8 and the full
one-dimensional stable physical and variance measures with matched constants.
Every source lies on its own spatial sheet at velocity zero. The test allows
independent receiving profiles on those sheets; it is instantaneous.

The row can choose the worse of q=1 and q=b at each even mark, with b=1 or 4
and the fixed original delta=0.1. It is an adversarial scalar comparison,
not an assertion about the actual raw optimizer or a future source-feasible
law. Its negative current is therefore not a refutation of that law's
complete-current criterion. The displayed Cp clock also permits a finite
negative remainder; positivity alone is not the required criterion.

Saved matrices:

| Result file in `results/` | Rows | Distinct purpose |
|---|---:|---|
| `root_unequal_power_pair_gaussian_probe.json` | 144 | Unequal fixed heights, rare masses p, and varying rows |
| `root_exponential_rarity_power_probe.json` | 144 | Actual masses with log ratio -L/p, beyond ordinary rare-color tests |
| `root_exponential_rarity_low_height_probe.json` | 144 | Includes feature 0.2 and receiver cap 5, retaining mean-changing branches |
| `root_multi_sheet_power_probe.json` | 72 | Three actual Gaussian sheets, two carrying the same color |
| `root_exponential_rarity_full_base_floor_probe.json` | 144 | Adds the complete fixed 10 U_r baseline resource |
| `root_multi_sheet_full_base_floor_probe.json` | 72 | Same complete baseline on the three-sheet model |

The exponential-rarity matrices use p in {0.02,0.005,0.001}, L in
{0.5,2,8}, squared separation in {1/p,4/p}, sigma in {1,1.8}, and two
height patterns in each matrix. Coefficients are multiplied by their source
mass in logarithmic form before exponentiation. This retains colors whose
ordinary prior mass is below floating-point underflow.

The three-sheet matrices use centers {-D,0,D}, masses {1/4,1/2,1/4},
colors {0,1,0}, p in {0.1,0.02,0.004}, D^2 in {1,1/p}, and three height
patterns. A mixture importance quadrature includes every possible Gaussian
log-ratio slope for the reciprocal colored Euler test. A single own-noise
Gaussian rule would otherwise miss rare posterior contributions.

## 2. A necessary baseline bookkeeping correction in the expanded tests

The optional M in the ORIGINAL GPD code models only an added c-power
receiving Bregman term. It is explicitly a partial resource. An analysis
of the actual augmented functional N+M U_r also has the original paired
source reserve associated with M U_r.

The new `--base-floor 10` calculations include this COMPLETE resource:
at source j add M mu_j u_j^r/U_c to both the sending and receiving base
coefficients. The actual paired price then becomes P_total=r A_total+kB,
and its dual interval is [(1-eta)P_total,(1+eta)P_total]. Thus both the
convex r-power births and their full delta J price are retained. The
literal covariance copy is unchanged. A mathematical use must still pay
the complete derivative of M U_r, with its O(M/H) native ledger.

The fixed baseline removed the observed adverse remainder in the low-height
exponential-rarity matrix. In the three-sheet matrix it reduced the largest
normalized remainder to about 1.04; it did not make every physical current
positive. These finite numbers are observations about the saved matrix,
not bounds uniform in p or the prior.

## 3. Consistency checks and unresolved numerical precision

The consistency driver `root_power_probe_consistency_checks.py` independently
minimizes the original capped scalar objective in two variables at twelve
selected marks. The repeated check agrees with the one-dimensional dual to
about 3.84e-13 in absolute value. This also persists the direct-minimization
check described in GPD, with a new declared quadrature.

For each three-sheet prior it checks the exact identities

    sum_source A_source=(1-p)N,
    sum_source B_source=pN,

and compares the literal small-variance derivative with its exact Fisher
formula. At 200 Gaussian nodes the critical D^2=1/p cases showed relative
errors up to 0.00357 in the colored Euler identity and 0.0152 in the copy
derivative. These are recorded failures of the desired precision, not hidden
or treated as mathematical evidence.

Repeating those identities with 2,048 stable Hermite-normal nodes reduced
the maxima to approximately 3.89e-6 and 1.14e-4 respectively. Results are
saved in `root_power_probe_consistency_checks.json` and
`root_power_probe_consistency_checks_refined.json`. The full three-sheet
physical/copy matrices have NOT all been rerun with that high-order rule.
Their critical-scale values remain provisional. Fixed-D adverse cases did
not account for these maximal identity failures, but no rigorous error
enclosure is supplied for them either.

## 4. Mathematical use and next action

The probes distinguish an actual Gaussian posterior from a freely prescribed
exponential reciprocal profile, expose the role of the full baseline source,
and test more than two atoms. They support choosing concrete analytic cases
to investigate. They do not prove a native complete-current inequality.

The active analytic route is now the unweighted-base sum (UPF/RFL), with a
scaled literal observer, low-feature current/copy localization, and an exact
central power-mean identity. These matrices concern the earlier r=2 object;
they must not be silently cited as tests of a different r=0 functional.

The next diagnostic, if needed to resolve a concrete remaining analytic
risk, should use that exact unweighted objective and retain its same-prior
joint Bregman/Jensen reserve. Full stable tails, source-dependent row choices,
the actual mean-changing branch, and the distinction between instantaneous
tests and an actual native history remain mandatory.
