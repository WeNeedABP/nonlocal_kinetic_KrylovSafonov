# Power-perspective collision diagnostics

These are exploratory floating-point computations in d=1. They do not
prove a generator inequality or give a classical counterexample to the
target. The later analytic polynomial-tail obstruction and forecast
coercivity theorems have separate proofs and audits; they do not depend
on these numerical signs.

## Exact reduction and numerical approximations

For a prior whose spatial coordinate is one point, the kinetic Gaussian
ratio and the original velocity-jump variation reduce to one velocity
variable. The code evaluates the exact common-source test

`U=W S_epsilon[q(f/(Jf))^(q-1)-(q-1)J(f/(Jf))^q]`.

At every source it chooses the admissible even row with upper coefficient
on positive second differences and lower coefficient on negative ones.
It reports these two contributions separately. FFT convolutions use a
large periodic interval. Cubic interpolation and logarithmic mark
quadrature evaluate the stable generator, with explicit small-core and
outer-tail receipts. The omitted far receiver test is approximated by
its zero limit; this is appropriate only for the Gaussian-tailed priors
used here, and is not a rigorous tail enclosure.

For a continuous Gaussian original velocity prior, original-source
integration uses Gauss--Hermite quadrature. A first extended run failed
because clipping a negative FFT roundoff tail to an artificial tiny
number produced overflow in the ratio. That run produced no result
file. The retained implementation repairs the tail with a positive
Gaussian--Gamma quadrature for Jf. Its quadrature order and the number
of replaced grid values are reported in each subsequent record.

## Runs and interpretation

- `power_mixture_initial.json`: 60 point/equal-two-atom probes at
  sigma=.6,1,1.4,1.8; q=1.02,1.1,1.4; epsilon=.12; contrast10;
  separations0,1,3,8,20 in epsilon units. Every reported worst-row
  collision was negative. This early exploratory output predates
  the later tail-repair and box-edge diagnostics and is retained
  as historical numerical evidence, not as a certified sign test.
- `power_mixture_extended.json`: 144 asymmetric-two-atom and Gaussian
  prior probes, with contrast10. All worst-row totals were negative,
  but some sources had positive curvature contributions. In particular
  broad Gaussian priors showed that a larger fixed contrast can make
  the total positive.
- `power_mixture_refinement_and_tiny_atoms.json`: 12 decisive Gaussian
  refinements at contrast100 and 48 contamination probes with an atom
  of mass `exp(-C/(q-1))` at distance `epsilon/sqrt(q-1)`.
  The refined Gaussian signs remain positive after doubling the
  spatial grid, doubling Hermite/Gamma quadrature orders, and then
  doubling the box while retaining grid spacing. This is numerical
  support for a failed collision-only ansatz, not a rigorous error
  bound. The separately proved Cauchy-prior obstruction is stronger.

For sigma1.8, epsilon.12, Gaussian prior standard deviation.5,
the final box/grid refinements gave the following values for the
collision multiplied by epsilon^sigma:

| q | Negative part | Positive part | Worst total, contrast100 |
|---|---:|---:|---:|
|1.4|-.01600217883|.0006181171992|.04580954110|
|1.1|-.00714531163|.0001786613900|.01072082737|
|1.02|-.00266215385|.0000368182637|.00101967252|

The contrast10 scan alone therefore did not establish universal
collision monotonicity. No additional parameter sweep was needed once
the exact polynomial-tail argument identified the mathematical
obstruction and the forecast average supplied a different mechanism.

Summary JSON files omit per-source quadrature rows, retain all aggregate
values and run parameters, and identify their complete raw file by Git
blob hash. Complete raw rows are preserved in the corresponding deterministic `.json.gz` files; decompression recovers the exact raw bytes and hash. `__pycache__` is
an intermediate runtime product and is not part of the deliverable.

## Reproduction

From this directory, using Python with NumPy and SciPy:

```bash
python power_mixture_collision_probe.py --output power_mixture_initial_rerun.json
python power_mixture_extended_probe.py --output power_mixture_extended_rerun.json
python power_mixture_refinement_probe.py --output power_mixture_refinement_rerun.json
```

The first rerun includes the subsequently added positive-tail repair
and diagnostic fields; byte identity with the historical initial JSON
is not claimed. The meaningful refined signs and their limits are
the ones described above. The environment used NumPy2.3.5 and SciPy1.17.0.
