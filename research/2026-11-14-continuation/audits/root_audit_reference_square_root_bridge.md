# Root audit of the reference square-root energy and fixed-output bridge

Date: 2026-11-14 UTC. Reviewer: /root.
Source: `../notes/reference_square_root_energy_and_paid_fixed_output_bridge.md`,
exact Git blob `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6` (RBE v1).
Result: **PASS at the stated auxiliary scope.** No terminal reaction or
target closure is inferred. This is a written audit, not formal verification.

I reconstructed the following steps from the complete source.

1. For `psi=sqrt(K_1)`, the inner mark integral is bounded by
   `C<y>^(-d-sigma)`. In the complementary region, the receiving change
   `y'=y-w` gives `1+|y'|<3|w|`, so the second square has the same
   integrable tail. The scaling of the full energy is exactly `a^(-1)`:
   the squared amplitude contributes `a^(-d/sigma)`, the two Lebesgue
   variables contribute `a^(2d/sigma)`, and the mark density contributes
   `a^(-(d+sigma)/sigma)`. Infinite mass of K is not used as finite mass.
2. The small physical marks in E_K use bounded local g ratios and that
   full energy. The large marks use BOTH K convolutions and the actual
   complete natural large rate. In E_B, Delta B is independent of W;
   each of the sending and receiving K convolutions is bounded by Cz
   before the physical marks are integrated. The remaining quantity is
   exactly the original full Gamma_g B, not receiving curvature.
3. `Delta K=(Delta sqrt(K))(sqrt(K')+sqrt(K))` proves the weak FULL-K
   generator-difference bound for an arbitrary bounded test. It does
   not estimate the full-ratio chi-square first. The integrated bound
   with weight one has `log(z_f/z_H)`. With the critical weight z the
   first Cauchy factor costs at most `z_f d_j` and the second at most
   `C z_f`, giving `C z_f sqrt(d_j)`. These are different claims, and
   the source keeps them distinct.
4. At fixed output, `W=(F-X-epsilon Z)/tau` is unchanged by a physical
   velocity jump. Along physical transport, `W'=(W-V)/tau`. The
   derivative of the Jacobian and of K therefore gives
   `dK+y.grad K=(sigma p_a)`, and the moving lower age contributes
   another `p_a`. This verifies the coefficient sigma+1 in RBE17.
5. RKP and a fixed sufficiently large A give ell_0>=-C. H_0 is globally
   bounded on every positive prefix. Consequently the stopped local
   likelihood is bounded above by a finite constant for each fixed
   initial state, so it is a true martingale. Its drift contains the
   full small-mark ratio correction. It is not an original-even
   admissible control and is not described as one.
6. Multiplication of the actual forward measure by H_0 gives the
   conservative Doob generator plus potential ell_0. The factor k(W)
   leaves its velocity row unchanged and contributes exactly
   `y.grad(log k)/tau`; the forward derivative of 1/z is
   `-1/(tau z)`. All three signs in RBE23 agree with this calculation.
7. In the opposite-color product at fixed F, the two latent generators
   act in separate variables. Differentiating the denominator adds
   both `-bar_ell Pi` and `-s Pi/p`. Integrating the potential line
   gives `u^2 int ell n_0+(1-u)^2 int ell n_1`; integrating the source
   line gives the same squared-loss weights on the literal sources.
   The physical dissipation hidden by the fixed-output transformation
   cannot be subtracted again as an additional common-core square.

The future-occupation domination RBE21 follows directly from the
likelihood and its lower potential bound. It is legitimate only with
the displayed H_0 source weighting and terminal test. It supplies no
unweighted bridge occupation estimate, terminal coalescence, W tightness,
or constant fine budget for a correlated child population. The external
terminal potential is still the unresolved signed reaction.
