# Independent audit of the signed Gaussian fourth-order current remainder

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `../notes/challenge_signed_gaussian_fourth_order_current_remainder.md`.
Exact reviewed blob: **efaab656ec8606be00d63b26099ed3b7bfbefa60**.
Verdict: **NO_GAP_FOUND in the declared signed same-prior scope**.

The reviewer supplied the antecedent one-sided Gaussian pair bound
and discussed provenance with the author. The fourth-order polynomial
minimization and its source-matrix application were independently
reconstructed here. This is not an independent-origin claim.

## Reconstructed load-bearing steps

1. With t=|a|^2 and u=x.a, the exact paired ratio is
   exp(-t/2)cosh(u). The quadratic Taylor term is (u^2-t)/2.
   The lower cosh quartic and exp(-t/2)>=exp(-1/2) for 0<=t<=1
   give R>=-(t/4)u^2+exp(-1/2)u^4/24. Minimizing in y=u^2>=0
   gives -t^2/(64a), a=exp(-1/2)/24, exactly
   -(3 exp(1/2)/8)t^2. The omitted scalar exponential bracket is
   nonnegative. No upper bound on the observed noise is used.

2. Whitening converts this scalar estimate to F5 with the original
   Gaussian density on the right. The complete source-square
   (I-p)^2 is nonnegative, so multiplication preserves the lower
   bound even when it correlates with the Gaussian noise and row.
   No absolute remainder conclusion has been inferred.

3. The factor one half in A_delta makes the integrated quadratic
   term precisely (J A_delta J^T):D_y^2 k. The fourth radial moment
   gives r^(-4)(delta r)^(4-sigma), which is the stated
   delta^(4-sigma) r^(-sigma) scale. Both actual colored matrix
   moments remain in the exact Brier first variation.

4. For every mark outside the declared ball, the incoming square
   is nonnegative and finite after integration because its rate is
   finite. The outgoing part is at most Lambda B times that rate.
   This gives exactly the second delta^(-sigma) term in F9 and
   retains all true receivers. The full constant floor can be split
   first and gives the entire translated posterior Dirichlet form.

5. The velocity-only all-scale corollary uses the SAME posterior
   risk paid by MVC35. It does not supply a full-phase risk bound,
   a favorable sign for the rough finite-matrix current, or control
   of a derivative of a scale-varying source matrix.

No repair is requested. The stated distinction between a signed
lower remainder and an absolute/operator-norm remainder is essential.
