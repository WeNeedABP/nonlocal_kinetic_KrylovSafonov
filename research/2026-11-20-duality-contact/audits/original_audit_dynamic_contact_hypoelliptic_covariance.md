# Independent audit of HCV35 v2

20 November 2026. Auditor: `/root/original_law`.

Candidate:
`../notes/root_dynamic_contact_current_hypoelliptic_covariance.md`,
exact Git blob `11c8913cf564cec53292e92808da4afb71811d2d`.
The prior circulated blob `0b381d9b4ab1d6142a5dca70928934294604d1e8`
was read in full; the revised fourth-moment justification and static
diagnostics were read against the exact v2 hash before this audit.

## Verdict

**NO_GAP_FOUND in the declared conditional consequence of the COMPLETE
probability current C1.** This audit does not establish the original-row
feedback construction or the complete moment limit in DMT35. Those are
explicit hypotheses here, not consequences of a finite list of moments.

## Reconstructed calculations

1. At a shared mark the genuine measure and its center translate by the
   same vector. Centering therefore cancels their entire common jump.
   In the compensated equation the remaining generator is exactly
   `k_res=k-lambda/2`; it is even and lies between `lambda/2` and
   `Lambda-lambda/2`. The finite-inner-cutoff calculation followed by
   the second-order small-mark bound justifies this identity without
   differentiating the source row.

2. Radial integration gives

       integral_(|w|<R) w_i w_j |w|^(-d-sigma)dw
        =delta_ij |S^(d-1)| R^(2-sigma)/[d(2-sigma)].

   Thus C4 has the correct normalization. Applying the centered
   generator to all quadratic phase monomials yields
   `C'=BC+CB^T+diag(0,Q)`. Duhamel's formula is C6, and integrating
   the constant matrix bounds produces exactly C7. The scalar
   Gramian determinant is `t^4/12`; its Schur complement is `t^3/12`.

3. For the transported directional test
   `U_s=xi.y+[eta+(t-s)xi].u`, its material derivative is zero.
   The paired second and fourth powers leave precisely the even
   terms `a.w` squared and fourth-powered. The coefficient six in
   C8 is correct. The previously computed second moment at age s is
   bounded by `C Lambda R^(2-sigma) integral_0^s|a_r|^2dr`, so its
   contribution to the fourth moment is at most a constant times
   `Lambda^2 R^(4-2sigma) J_t^2`.

4. The v2 approximation
   `f_N(U)=U^4/(1+U^2/N)` increases to `U^4`, has at most quadratic
   growth at each fixed N, and satisfies `|f_N''(U)|<=C U^2`
   uniformly in N. The integral second-difference formula yields
   the claimed majorant
   `C[U^2(a.w)^2+(a.w)^4]`. Smooth outer phase cutoffs can first be
   removed at fixed N by the known second moment and the bounded
   mark range. Monotone convergence then supplies the fourth moment
   needed for the exact C8 calculation. No full stable fourth
   moment is imported.

5. For an affine vector function on `[0,t]`, rescaling to `[0,1]`
   and the positive Gram matrix of `1,s` give
   `sup|a_s|^2<=C J_t/t`. Hence C10 and the ratio
   `M_4/M_2^2<=C(1+R^sigma/t)` follow with the correct power of R.
   Paley--Zygmund gives C12. For an affine offset b, zero mean gives
   the second moment `M_2+b^2`, while
   `E|U-b|^4<=8(M_4+b^4)`. Its ratio remains bounded by the same
   structural multiple of `1+R^sigma/t`, yielding C13 at the stated
   (possibly smaller) threshold `sqrt(M_2/2)`.

6. The uniform-variable diagnostic has covariance
   `C11=a^2/3`, `C12=ab/3`, and
   `C22=b^2/3+4c^2/45`. The displayed inverse parametrization is
   therefore correct for every positive definite two-by-two matrix.
   Its conditional velocity is a function of position. The added
   symmetric Cantor variable has zero covariance with its centered
   square, positive variance in both coordinates, bounded fourth
   moments, and a singular spatial marginal. These correctly
   separate the whole-measure covariance assertion from the missing
   conditional-velocity/spatial-density assertion.

## Scope retained

All statements are on the actual live interval where C1 holds and
refer to the same genuine probability conditional on the common noise.
They are not statements about an average of arbitrary finite-feature
optimizers. The positive original far-receiver F debit stays in DMT;
the covariance calculation itself uses the declared bounded-mark
current. Positive full covariance and directional nonconcentration
do not resolve the MSR conditional-fibre rank obstruction or establish
native communication. No target Holder exponent is proved by HCV35.
