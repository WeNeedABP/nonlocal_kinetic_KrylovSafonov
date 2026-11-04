# Independent audit of BV trace compactness and spatial variation debt

Date: 2026-11-04. Auditor: `/root`.

**Verdict:** BTR and VPD are valid auxiliary results in one spatial dimension, with their stated actual-law hypotheses. They repair the BV representative passage and quantify necessary variation growth. Neither supplies a variation upper bound for the unrestricted equation.

## Exact sources checked

- `counter_bv_actual_trace_compactness.md` (BTR), Git blob `eabcfc945218b8812a267f1b7d43bfd42c47b578`, read completely.
- `counter_faithful_proxy_spatial_variation_debt.md` (VPD), Git blob `148e0ea29ca0fd471d4c6eb249db3a9e9c2660cd`, read completely.
- SPC, `../2026-10-28-continuation/source_spacetime_and_crossing_capacity.md`, `1cff9d0396746aaf247d60ac28aa324ca99ccecb`, read completely during this audit cycle.
- TFS, `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`, `4485189182ba4780faeb435e6d169f94bf32ab90`, read completely during this audit cycle.
- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`, `dff516979027fa63cb85d0d789f7e5fd17514f06`, checked specifically through OLU1.1--2.1 and its retained original-law compactness scope.
- PBT's final source and the root's independent audit are already saved in this directory.

The BV fine property was checked directly in Section 2, item (m), of [Donati, NoDEA 32, 59 (2025)](https://link.springer.com/article/10.1007/s00030-025-01063-5). It states that the approximate-discontinuity set outside the countably rectifiable jump set is `H^(n-1)` null. The spatial-section input is Proposition 2.1(a). No claim in Proposition 2.1(c) is used.

## BTR: trace estimate and representative passage

SPC supplies growth `mu(B(z,r)) <= A r^(1+kappa)` in the two-dimensional time-space plane. Its exponent is not `d+kappa` in arbitrary spatial dimension; BTR correctly restricts the argument to `d=1`.

The fundamental-theorem-of-calculus substitution in BTR5 produces the kernel `C/|z-y|`, with no missing power of the mollification radius. Integrating this kernel against the growth bound gives `C A r^kappa`. Directly integrating the mollifier gives `C A r^(kappa-1)`. Balancing at `r=||g||_1/(|Dg|+||g||_1)` yields

`integral |g^pr| dmu <= C A (|Dg|+||g||_1)^(1-kappa) ||g||_1^kappa`.

The zero function is separate, and the chosen radius is at most one. The approximate-discontinuity exceptional set is sigma-finite `H^1`, which the strict growth exponent annihilates. Bounded mollifications therefore converge to the joint precise representative `mu`-almost everywhere. This justifies the BV extension without choosing a representative adapted to the occupation.

Localization costs only the fixed cutoff variation. For weakly varying tagged occupations, the trace inequality first pays the changing functions in strong Lebesgue `L1`; a fixed mollification then pays weak convergence of the measures. The order of these passages avoids a weak-times-weak product. Passing the actual tag deficit forces the joint precise representative to equal the immutable tag under the limiting actual occupation.

The BV limit need not be Lebesgue-binary. The countable rational-interval range argument still applies: outside one time-null set, a slice whose essential range on a spatial interval lies in `[a,b]` has joint approximate values in that interval wherever they exist. A one-dimensional BV section has an interior continuity point and a nearby interval with range of length below `1/2`. At least one tag is excluded there. Both tagged support statements hold at the *same* deterministic time, giving the contradiction. This is the relevant improvement over assuming a precise trace separately.

## VPD: quantitative support and algebra

TFS supplies the actual tagged phase-ball lower bound `c exp(-C r^(-gamma))`, with `gamma=2 sigma/(2-sigma)`, uniformly over the compact targets and positive deterministic time interval used here. The fixed initial tag is retained; no change of law is involved.

Partitioning a fixed spatial interval into `1+ceil(8 Var m)` subintervals gives one interval of oscillation at most `1/8`. One tag has deficit at least `1/4` throughout it. A phase ball with velocity center zero and spatial radius comparable to the interval length then proves VPD2. The sum of interval variations is at most the full variation, so no factor of the number of cells is lost. Time integration uses a set of measure at least half the time interval on which the variation is at most twice its average. Inverting preserves the full stretched-exponential support loss.

For OLU, the capped-channel estimate plus the actual velocity and count tails gives VPD7. With `n` proportional to `log(2/alpha)` and `R=[alpha(n+1)]^(-1/(1+sigma+beta))`, the first two terms have exponent `theta=beta/(1+sigma+beta)` and the Poisson tail is smaller. Hence the spatial variation must grow at least as `c(log(1/alpha))^((2-sigma)/(2sigma))-C` on every fixed interior rectangle.

The count cutoff records jumps and never stops or survival-normalizes the physical law. The rate is a lower bound on necessary complexity, not an estimate of the true growth rate. Classical continuity suffices for the spatial partition argument; the derivative interpretation is made only when the individual proxy has the stated `W^(1,1)` regularity.

## Remaining obligation

A uniform spacetime BV bound would now suffice to contradict sharp failure in `d=1`, with its actual representative passage proved. VPD additionally excludes uniformly bounded spatial variation or a uniformly bounded number of monotonicity intervals without temporal BV. No such upper bound follows from a small positive Holder exponent alone. Establishing it from the arbitrary increment-even kinetic equation, or replacing it with another quantitative communication argument, remains open.
