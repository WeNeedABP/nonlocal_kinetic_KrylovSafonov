# Fixed-geometry exponential parameter: a nonzero certificate floor

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: elementary parameter-certificate calculation, not a lower bound on the true error or an obstruction to the target.

The complete exponential-feature mirror source `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd` and its separate-decay refinement `29561c7492246309cfb9f762a4009d031cbb0b58` were read and independently audited at `fdf5c9c861bac195f4f5e011285cffe66cef44ff` and `19e8001fe2e3526ebfc16f1505f60cef52d84d5a`. The following calculation records a limitation of optimizing only the native exponential parameter while leaving observation geometry fixed.

Fix a positive Gaussian amplitude b, a positive physical/source horizon, a coarse lag `R=exp(-sigma z_0)`, and the declared source/coarse constants. Let tau>0 be the exponential feature parameter. The displayed error upper certificates retain:

- a genuine source/bracket contribution proportional to tau;
- a feature-history contribution of the form
  `B exp[-(b_0 z_0-c_floor)tau](1+tau z_0)/tau`;
- a positive noise-tail certificate independent of tau;
- and the separately paid coherent-feature replacement and boundary terms.

The first bullet is a premise of this calculation: the coefficient is positive and fixed. It is not asserted for a different source-free construction.

Write `A>0` for the source coefficient, `B>0` for the retained feature-history coefficient, `d=b_0z_0-c_floor>0`, and `D>=0` for the fixed noise-tail certificate. After dropping positive terms, the numerical total upper certificate is at least

    E_cert(tau)>=A tau+B exp(-d tau)/tau+D.                 (F1)

This inequality concerns the VALUE OF THE CHOSEN UPPER CERTIFICATE. It is not an inequality from below for the unknown true error.

For `0<tau<=1/d`, one has `exp(-d tau)>=exp(-1)`, and therefore

    A tau+B exp(-d tau)/tau>=2 sqrt(A B/e).

For `tau>=1/d`, the source term alone is at least A/d. Consequently

    inf_(tau>0) E_cert(tau)
       >=D+min{A/d, 2sqrt(A B/e)}>0.                         (F2)

The feature part tends to infinity as tau decreases to zero. The source part tends to infinity as tau increases without bound. Raising tau also cannot improve the noise exponent, which is capped by the finite-moment range of the normalized full mark measure.

If a coarse lower certificate is `B_coarse exp(-tau H_coarse)`, its actual tau dependence must be kept in the comparison. Formula F2 does not show that a strict inequality is impossible for every finite tau: the constants may or may not allow one. It shows that no limit of tau at FIXED geometry automatically makes these displayed upper errors vanish. A proof must exhibit the strict inequality with its genuine constants or replace one of the retained estimates.

The separate small-lag diagnostic proves why sending R to zero with the remaining parameters fixed is also not a free repair. Neither diagnostic rules out a coupled parameter construction, a receiving-relative improvement, or a paid use of the positive original Fisher term. Those remain concrete research options rather than conclusions of the present calculation.
