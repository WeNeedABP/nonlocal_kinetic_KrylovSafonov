# Warped smooth log-profile probe: observed results and limits

Date: 2026-10-29. Author: /root/coupling.
Status: floating-point diagnostic only. No continuous-generator inequality,
nonexistence theorem, new Holder regime, or target counterexample is inferred.

## Question tested

The fixed-shape and normalized-curvature obstructions require genuinely
changing angular shape at large safe contrast. The new program
`coupling_warped_log_probe.py` therefore searches the LOG criterion directly,
using periodic Fourier profiles after the smooth circle map

    theta -> (2/pi) arctan(warp tan(pi theta/2)+shift).

This permits angular concentration as the warp parameter changes. It avoids
the exponentially thin positive-power endpoint layer by evaluating the finite
ratio log criterion itself. It does not avoid the need for continuum error
bounds and analytic tails before any proof claim.

The program optimizes a linear program for a fixed selected-target and
reflection policy, with auxiliary variables for the adverse positive part.
It then improves the selected target and favorable-reflection sign decisions.
No global optimality of this nonlinear policy iteration is asserted.

## Common settings

All listed runs used sigma=1, lambda=1, N=81 base angular nodes, 10 cosine and
10 sine modes, J=100 logarithmic mark cells, shift=0, coefficient/value bound
30, a small-mark surrogate at 1e-5, and log(mark cutoff)=28. The state grid is
the union of uniform midpoint angles, their inverse-warp image, and zero.
The recorded actual node counts differ because floating-point duplicates are
removed by exact equality only; the code and full nodes are preserved.

`improved_max` is the largest sampled safe generator after the policy update.
A desired strict profile would have this value negative, but sampled negativity
alone does not prove the continuous criterion.

| Output stem | Contrast | Warp | Initial target | Last iteration | improved_max |
| --- | ---: | ---: | ---: | ---: | ---: |
| coupling_warped_log_s1_c2_w01 | 2 | 0.1 | -5 | 5 | 2.5349118130611945 |
| coupling_warped_log_s1_c2_w1 | 2 | 1 | -2 | 5 | 2.267296092177581 |
| coupling_warped_log_s1_c2_w10 | 2 | 10 | -5 | 5 | 2.960556435963628 |
| coupling_warped_log_s1_c101_w1 | 1.01 | 1 | -2 | 5 | -0.13629809034043824 |
| coupling_warped_log_s1_c2_w1_homotopy | 2 | 1 | inherited policy | 11 | 2.264423463733023 |

The last run initializes from the complete saved small-contrast candidate,
then changes contrast directly to two. It is not a continuous contrast sweep.
Iterations 5--11 of that run had identical displayed values; no additional
information is claimed from the repeated iterations.

For each stem, the `.jsonl` file records every actual iteration and settings;
the `.last.json` file contains the final Fourier coefficients, nodes, selected
policy and sampled generator values. The code's `initialize` path and exact
parameters are recorded in the last run's output. The earlier four runs used
the same algorithm before the backward-compatible initialization option was
added.

## Reproduction

From the repository root, for example:

```bash
python research/2026-10-29-window/coupling_warped_log_probe.py \
  --sigma 1 --contrast 2 --N 81 --M 10 --J 100 --warp 0.1 \
  --bound 30 --target -5 --iterations 6 \
  --out coupling_warped_log_s1_c2_w01
```

The remaining parameters are in each output record. Reusing an output stem
appends to its JSONL; use a new stem to preserve a separate run.

## Limitations and decision

The small-contrast negative sample is compatible with the existing proved
small-contrast theorem and adds no new rigorous regime. The contrast-two
positive samples reject only these particular candidates/policy iterations.
They do not exclude unsampled profiles, finer targets, alternative
initializations, different warp maps, or full-row couplings.

Unpaid errors include finite angular collocation, log-mark midpoint quadrature,
the small-mark replacement, omitted large marks, between-node oscillation,
finite selected targets and policy-iteration local optima. The exact endpoint
is not used to assign a finite-cell killing contribution. A potential future
negative candidate still needs an independent evaluator and analytic all-ratio
tail estimates before any certification attempt.

These broad warped probes are now parked. The concrete new analytic evidence
is instead in `coupling_boundary_bump_transport_obstruction.md`: at sigma<=1,
an isolated fixed-shape bump moving into the endpoint cannot repair the
criterion, even if its angular width is arbitrarily small. Reopen numerical
search only with a mechanism changing this specific transport obstruction,
such as interacting layers or full-row controls.
