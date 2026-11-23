# Unweighted Gaussian, actual-knapsack, and receiving-level diagnostics

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **UGD37**.
Status: floating-point diagnostics and numerical consistency checks.
No general inequality, native history, or target theorem is proved here.

## 1. Exact mathematical object and numerical scope

These calculations use the unweighted base `P=K mu`, colored slots
`a_i=K(u_i^k mu)`, fixed c and `k=c/p`. The same finite Gaussian
prior determines all old Euler tests. Atoms occupy distinct spatial
sheets at zero physical velocity; their scalar sufficient Gaussian
means are the listed centers, with physical-shift projection rho=0.8.
The original true receiving cap is always one. Opposite-color births
are zero on these particular sheets; they have not been subtracted
from a general current.

The physical stable measure is normalized consistently with
`int(1-cos(w xi))nu_sigma(dw)=|xi|^sigma`. Its logarithmic mark
quadrature is supplemented by a quadratic small-mark core and a
constant far-tail asymptote. These are floating-point approximations,
not certified remainder bounds. The actual local Gaussian Fisher is
computed directly and checked against a covariance finite difference.

The static source law is never claimed to be a native selected history.
Receiver profiles are chosen first; only then is the full raw coefficient
optimized under one scalar curvature budget at each source. A positive
sample value does not establish a uniform lower bound or a global
optimization over all possible receiver profiles.

## 2. Reproducible source versions

The main unweighted model is
`../code/root_unweighted_gaussian_current_probe.py`,
`3b0897e2ab3ba35ba392e61b79d32d6032944fa7`.
Its initial version `18b134adde77ba58aa8e94cf53efc9bf70a40b39`
is preserved in `versions/`. The later version evaluates an uncapped
colored cost by its exact derivative equation instead of subtracting
astronomically large logarithms, and handles underflowed source mass
explicitly. It does not alter the mathematical objective.

The boundary-layer variant
`../code/root_unweighted_gaussian_current_resolved.py`,
`f5b8a9fe289b8bd2c41cbcafe2e2902ee237d118`, retains the original
module and inserts knots at each Gaussian-mixture crossing plus
`+/-{1,4,12}/|slope difference|`. This resolves narrow posterior
derivative transitions as source separation increases.

The following files record distinct experiments:

| Experiment | Code | Material result |
|---|---|---|
| Actual unweighted Euler/Fisher checks and arbitrary paired rows | `root_unweighted_gaussian_current_probe.py` | `root_unweighted_gaussian_checks.json`, `root_unweighted_gaussian_current_quick.json` |
| Arbitrary rough-row scaling | `root_unweighted_rough_tail_probe.py` | `root_unweighted_rough_tail_scaling.json` |
| One full raw scalar knapsack after adverse receivers | `root_unweighted_actual_knapsack_probe.py` | `root_unweighted_actual_knapsack.json` |
| Separate full-Euler receiving levels with true cap clipping | `root_unweighted_level_receiver_probe.py` | `root_unweighted_level_receivers.json` |
| Rare gray source at fixed native-size mass | `root_unweighted_rare_level_probe.py` | `root_unweighted_rare_level.json` |
| Maximum paired mean on the full raw level | `root_unweighted_paired_level_probe.py` | `root_unweighted_paired_levels.json` |
| Independent scalar/LP checks and targeted refinement | `root_unweighted_probe_consistency_checks.py` | `root_unweighted_probe_checks_refined.json`, `root_unweighted_level_refinement_comparison.json` |

Code paths in the table are under `../code/`; result paths are under
`../results/`. The containing SOURCE_INDEX gives their exact Git hashes.

## 3. Actual optimization and retained source terms

The knapsack uses the FULL raw coefficient A, including the passive
base. Its curvature is `d=-sum(s_++s_--2)` in source-rescaled units,
and its price pi is rescaled inversely so every product pi*d is the
literal original material product. The worst permitted source level is

    c_min=-Q_0 N_-+2 kappa_h J_full.

The controlled grid is the declared annulus. Its exterior tail stays
in the constant background, contributes to the full J term, and gets
no invented raw control gain. In the level variants the quadratic
core is explicitly represented as an additional controlled aggregate
node; its curvature enters both the background and J. This finite-grid
convention is stated in each result and is not a limit theorem.

The complete source/physical value is evaluated as

    constant completed background+delta*pi*J_full
                                  +pi*c_min+V(c_min),

and checked against the alternative formula using selected completed
up/down excess and exact material slack. The full raw dual is also
checked. The original parameter-dependent copy is not replaced by a
frozen positive Euler current; these tests compare the resulting
physical value with the separately computed local Fisher.

## 4. Supported numerical observations

The initial unweighted Euler identities agree to `4.7e-10` relative
error on their stated matrix; the covariance/Fisher finite difference
agrees to `8.5e-8`. Eight independent direct two-variable minimizations
agree with the pure-power paired dual to `2.5e-16` absolute error.
Sixteen independent linear-program solves agree with the finite-grid
fractional knapsack to `2.2e-14`. These checks test implementation
identities, not a universal mathematical inequality.

Arbitrary rough rows can create a loss larger than Cp. At fixed
three-sheet separation and sigma=1, the measured negative current
divided by pN grows from 0.755 at p=.02 to 3.192 at p=.00002.
URC37 supplies an independent rigorous logarithmic example; it does
not rely on these numerical values.

For the same adverse receiving-profile family, imposing the one-source
actual raw knapsack removes that growing loss in the tested sequence:
the largest negative value divided by pN is approximately 0.317.
The separate-level and maximum-paired-level profiles also have small
Cp-sized negative values at fixed separation. A rare-gray-source
matrix includes larger constants at p=.002; those sampled values do
not show a growing p->0 loss. None of these observations proves a
uniform Cp estimate or excludes a worse receiving profile.

## 5. Precision limitation that remains visible

The first split-at-crossing Gaussian rule was insufficient for some
wide-separation second derivatives. For p=.00002 and separation
`D=1/sqrt(p)`, doubling Gaussian nodes and mark nodes changed the
separate-level current by up to eight percent. The unrefined values,
the refined values, and the comparison are all preserved. Their
large positive magnitudes are not quantitative reserve evidence.

The resolved rule explicitly adds the natural transition scales.
At that same D, its order-32 and order-64 source moments and derivatives
agree much more closely; the maximum-paired-level matrix has colored
Euler relative errors at most `4.4e-10`. Full numerical rigor would
still require certified core, tail, interpolation and rounding bounds.
No such certificate is claimed. Fixed-separation selected values in
the targeted refinement were stable to about `7e-5` relative error.

The next decisive object is RME37's common-multiplier receiving-mean
envelope, which minimizes over a larger actual scalar class. It keeps
the same source, cap and tail conventions and must itself be checked
against a recovered raw knapsack. These diagnostics motivate that
concrete test; the proof still needs the selected Gaussian reserve,
negative raw repair and complete literal-copy allocation.
