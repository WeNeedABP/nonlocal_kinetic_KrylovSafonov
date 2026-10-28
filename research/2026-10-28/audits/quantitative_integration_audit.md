# Integration audit of the four extension manuscript parts

27 October 2026. Read `ext_front.tex`, `ext_kernels.tex`, `ext_nonlinear.tex`, and `ext_quantitative.tex`. This audit concerns the current assembled claims, not the still-developing frozen singular stable Liouville theorem.

## Mathematical conclusion

No substantive proof defect was found in the current near-local moment theorem, nonlinear/lower-order consequences, explicit counterexamples, transport change of coordinates, sharp original-order estimate, or all-order locally elliptic hybrid theorem. The needed finite-seminorm/pointwise-versus-essential distinctions are retained. The hybrid statements do not imply uniformity as the local ellipticity `ell` tends to zero.

### r0 is correctly handled

The moment theorem keeps `r0` as structural data. It does not silently normalize it to one. Under a selected velocity scale r, the raw receiving measure becomes `nu'(E)=r^sigma nu(rE)` and

`C_(sigma,nu')(eta)=r^(sigma-2) C_(sigma,nu)(r eta)`.

Thus the lower bound is precisely `a eta^(2-sigma) I` when `r eta<=r0`, as used. Since r tends to zero, every fixed contact radius is eventually admissible. There is no missing factor of r0 or `(2-sigma)`.

### Compensation is mathematically correct but its boundary convention differs

The moment theorem uses full compensation and requires sigma>1, which guarantees the far first moment. The hybrid theorem uses the standard unit-ball cutoff and is meaningful at all sigma>0. The nonlinear section correctly computes `L_cut=L_full+d_tail·Dv`, and the transport-coordinate drift has the correct sign and subtracts the transformed tail first moment if rewritten with cutoff compensation.

For singular measures, however, the kernel part assigns the sphere `|w|=1` to the compensated region (`<=1`), while the nonlinear and hybrid parts assign it to the uncompensated tail (`<1`). Each convention works, but an assembled manuscript should choose one. Recommend `<1` throughout, with `d_tail=delta integral_(|w|>=1) w nu(dw)`. The direct old-variable rescaling correction in the kernel part must then use `r<=|w|<1` rather than `r<|w|<=1`. Its bound is unchanged.

## Definite integration corrections

1. `ext_nonlinear.tex` references `ker:main` three times. The actual theorem label is `ker:theorem`.
2. `C^alpha_{ell,sigma}` appears in the kernel estimate and source-scaling example but is never defined. Use the already defined notation `C^alpha(d_sigma;...)`, or explicitly introduce the alias. The subscript ell risks confusion with local ellipticity elsewhere.
3. Before invoking the local input with parameters `(a,4J)`, state `0<a<=4J`, or explicitly assume the admissible measure class is nonempty. Nonemptiness already implies this restriction by the upper covariance bound; it should be reflected in the abstract theorem's parameter statement.
4. Typesetting commas introduced instead of products/spaces:
   - Kernel infinite-dyadic covariance numerator `\delta,2^{-N\delta}` should be `\delta\,2^{-N\delta}`.
   - Nonlinear cutoff integral `\bigr],\nu(dw)` should be `\bigr]\,\nu(dw)`.
   - Nonlinear sphere integral `|\theta_1|,d\theta` should use `\,d\theta`.
5. For a single notation throughout, consider using `mathscr L`/`mathfrak M` also in the nonlinear section; it currently introduces aliases `mathcal L`/`mathcal M`. This is not a mathematical error because the aliases are explicitly introduced.

## Checks with no correction required

- The fully compensated measure scaling is exactly homogeneous. The unit-ball correction has the stated sign and size.
- The biLipschitz velocity change preserves the stable upper/lower densities with the stated safe powers `L^(2d+2)`; its additional drift is correctly bounded by a small-jump quadratic remainder and an integrable far first moment. Including the transport speed on the bounded base velocity region is necessary and already done.
- The positive lower-order jump extension handles `tau<=alpha` through the selected scale; it does not incorrectly require a finite global alpha-moment.
- The skew principal-value example remains even below an N-dependent radius, so each principal value exists; its uniform estimate fails because that radius is not structural.
- The spatial-drift example cancels the relevant transport component exactly wherever the velocity cutoff is nonzero. Both amplitude and source stay bounded independently of the spatial frequency.
- The source bump gives the stated necessary `p>Q_sigma/sigma` and exponent upper bounds. It is correctly not presented as a sufficient Lp theorem.
- The sharp delta loss and its complex-wave counterexample are correct, including the extra delta source weight.
- The all-order hybrid upper covariance bound `4J` remains valid over all sigma in (0,2); the exact dyadic coefficient is `2(2-sigma)/(2^(2-sigma)-1)<3`.
- The hybrid compensation gradient vanishes at every order limit, including one, and the refined tail estimate permits alpha independent of sigma_min.
- The sigma-down-to-zero counterexample uses the correct far increment cutoff eight for centers in B3 and a profile constant outside B5.
- The full-order hybrid repairs control precisely the `1/sigma` far-mass obstruction. The small-jump/uniform-far-rate version has the needed uniform bound on `b^alpha integral_(cb)^1 rho^(-1-sigma) d rho` for `sigma<=alpha/2`.

## Presentation precision

The kernel theorem explicitly requires classical regularity on a neighborhood of the intermediate box. Preserve that convention for the hybrid theorem or state that it is applied below strictly interior top caps and then exhausted. This is already the intended convention of the front section; no uniform derivative estimate is needed.

The front section's metric discussion currently fixes q>1. If a later fixed-order perturbation theorem allows sigma<=1, it should explicitly add the uniform compact-order quasi-distance statement and use the classical finiteness exponent `min(1,sigma)` with an alpha strictly below it. The current near-local and d2 hybrid claims need no change.
