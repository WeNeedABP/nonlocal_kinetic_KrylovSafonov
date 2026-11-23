# Actual-prior large-Fisher relaxed-current diagnostic

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **LGD37**.
Status: reproducible floating-point diagnostic, not a mathematical proof.

## 1. Exact experiment and preserved artifacts

The calculation tests GBF's independently receiving-height-relaxed current
on one actual finite Gaussian prior, at observation variance one. Source
locations are x_j/sqrt(p), original masses are proportional to
exp(-lambda_j/p), and the colored feature is exp(-b_j/p). The base and
colored posterior, old Euler source weights, every shifted backprojection,
and Fisher all come from that same prior. No posterior is refitted to an
auxiliary high/low subset.

The physical mark W is Gaussian with variance 1/p. The reported ratio is
`E Bcal(W)/V`, where V is the actual directional covariance Fisher. The
receiver is independently relaxed as in GBF; this is not the full native
source-feasible or selected rough-row current.

Exact Git blobs of the reproducible artifacts are:

| Artifact | Blob |
|---|---|
| `../code/challenge_relaxed_large_fisher_probe.py` | `1a0580660a94cc23d33b10b4dbd107d2efc8c096` |
| Imported `../code/root_unweighted_gaussian_current_probe.py` | `3b0897e2ab3ba35ba392e61b79d32d6032944fa7` |
| `../results/challenge_relaxed_large_fisher_quick.json` | `0696ca0fd5c740f13fa1429caabc0c48b21534c2` |
| `../results/challenge_relaxed_large_fisher_refined.json` | `53d0b40128983a28d9c9cdcfc18712886b7e3730` |
| `../results/challenge_relaxed_large_fisher_mixed.json` | `33cbc2614834a1f46e607d695442f009cc3c8a48` |

The helper module was not changed. The environment used Python 3.12.14,
NumPy 2.3.5, and SciPy 1.17.0. No random sampling is used.

## 2. Numerical safeguards and limitations

The source/output integrations split at every Gaussian-mixture crossing
and at offsets `0, +/-1, +/-4, +/-12` divided by the crossing's slope
difference. This explicitly resolves the narrow critical Gaussian
transition layers that a plain crossing split can miss. Shifted
backprojections use a mixture importance proposal containing every
possible asymptotic base-minus-colored slope. Its own mixture crossings
receive the same layer treatment.

The old backprojection is computed independently in two ways: from its
exact old Euler source identity and from the shifted Gaussian importance
integration. The largest displayed log discrepancy is approximately
2.85e-14. This is a useful consistency check, not a certified quadrature
error bound. Gaussian tails are numerically truncated and no interval
arithmetic or rigorous remainder estimate is asserted.

The quick and refined runs double the inner order from 20 to 40 and the
outer order from 8 to 16 for two repeated cases. At p=.02, the rare-pair
ratio changes by about 1.23e-6; the small fixed-pair ratio changes by about
5.05e-11. The asymmetric/four-level cases have only the recorded order24,
outer-order10 run; they are not claimed to share the refinement bound.

## 3. Results

Representative completed rows are below; the JSON files contain all
input costs, positions, quadrature settings, values, and checks.

| Prior | p | Fisher V | Gaussian current | Current / Fisher |
|---|---:|---:|---:|---:|
| Rare pair, refined | .02 | .2209422635 | .2102867877 | .9517725780 |
| Rare pair, refined | .005 | .2225800030 | .2286462336 | 1.0272541584 |
| Fixed pair, quick | .02 | .1999861903 | .1508486594 | .7542953802 |
| Small fixed pair, refined | .02 | .0049472908 | .0018771751 | .3794349620 |
| Small fixed pair, refined | .005 | .0135991116 | .0053027105 | .3899306547 |
| Asymmetric three levels | .02 | .3752569810 | .2089664676 | .5568623056 |
| Four source/feature levels | .02 | .4313445140 | .2892892519 | .6706686708 |

The rare and mixed examples have order-one Fisher at the tested small p,
so they exercise a different regime from GRD's small-amplitude modes,
whose entire Fisher can be O(p). These finite tests did not reveal a
defect-aware relaxed-current obstruction. They do not establish a uniform
lower constant over all priors.

## 4. Commands and later theoretical status

Run from the repository root:

```bash
python research/2026-11-23-selected-repair/code/challenge_relaxed_large_fisher_probe.py --output research/2026-11-23-selected-repair/results/challenge_relaxed_large_fisher_quick.json --order 20 --outer-order 8 --p .1 .02 --case rare_pair fixed_pair small_fixed_pair
python research/2026-11-23-selected-repair/code/challenge_relaxed_large_fisher_probe.py --output research/2026-11-23-selected-repair/results/challenge_relaxed_large_fisher_refined.json --order 40 --outer-order 16 --p .02 .005 --case rare_pair small_fixed_pair
python research/2026-11-23-selected-repair/code/challenge_relaxed_large_fisher_probe.py --output research/2026-11-23-selected-repair/results/challenge_relaxed_large_fisher_mixed.json --order 24 --outer-order 10 --p .1 .02 --case asymmetric_three four_levels
```

The subsequent BRH37 theorem, exact
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, with audit
`b86170073b4fb72033fa2e21451333051ef418ba`, supplies a rigorous uniform
defective comparison for arbitrary finite priors at broad Gaussian mark
variance b/p with b>=4. These diagnostics use b=1, so their numerical
ratios are not an evaluation of BRH's stated constant. The proof, not
these finite tests, resolves the general defective relaxed reserve.
The actual selected rough-row and native-history obligations remain
separate, as recorded in RCD37.
