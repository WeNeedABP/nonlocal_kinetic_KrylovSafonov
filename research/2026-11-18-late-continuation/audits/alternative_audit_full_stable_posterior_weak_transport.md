# Independent audit of the actual moving-posterior weak transport bound

Date: 18 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: RWT31 v3, `notes/root_full_stable_posterior_weak_transport.md`,
Git blob `6e7ac0164355263ec1f7467ffa4e264466315ad6`.
The complete v1 was read and reconstructed, followed by the complete
v1-to-v2 and v2-to-v3 diffs. The two repairs are recorded below.

**Verdict: NO_GAP_FOUND in the corrected v3 at its stated same-law weak
transport scope.** This is not a signed-current closure or a complete
solution of the target problem.

## Source interface and reconstruction

The complete RWT candidate was read. The complete exact RSD31 v2
`7b16e55cb77dec90364c72eb79e4cc06d76b359c`, NFC31 v1
`56d129073524b79e267918b34ce2af341689fe97`, EMB31 v1
`fccaa59496b2f27bb6c799f25835a34772820041`, and FSO31 v3
`886f185b8dce8a461e410146edb7e2fae466f03c` interfaces were read and
reconstructed in this window. The original common law, original-bit
posterior, full stable observer, and fixed true velocity stop are
retained throughout.

1. The two extracted finite Poisson marks have a positive joint
   density after the `(w_0,w_1)->(s_0w_0+s_1w_1,w_0+w_1)` map.
   The two age intervals keep its determinant away from zero and
   its inverse bounded. Their product density gives the exponent
   `p=2(d+sigma)`, and convolution with a compact positive-mass piece
   of the independent remainder preserves that lower bound. Scaling
   yields exactly `A=(1+1/sigma)p-Q=d+2sigma+2`, with
   `Q=d(1+2/sigma)`. No transition density of the rough physical law
   is imported.

2. The actual observer tail is `C r R^(-sigma)`, by its large-mark
   rate and compensated small-mark quadratic moment. The physical
   injection `(rw,w)` has scaled size `|w|r^(-1/sigma)`. For marks
   below that unit size, FSO's inherited relative derivative and
   translation bounds keep the outer kernel mass factor. Intermediate
   translated centers remain inside a fixed fraction of the output
   radius. Large marks use total kernel mass. These three regions
   give `integral_outer |L_D K_r|<=C R^(-sigma)`, including the full
   shape derivative. The first-increment outer estimate likewise
   retains `r R^(-sigma) min(1,|w|r^(-1/sigma))`.

3. The population cross retains the actual receiver h'. Its L1 and
   supremum estimates follow by Cauchy with denominator h+h', using
   `(h'-h)^2/(h+h')<=C h Phi(h'/h)` and h+h'<=2. The squared kernel
   first-increment norm integrates to C/r. On the outer output set,
   the two mark regions instead give
   `C[R^(-sigma)sqrt(r p_*)+R^(-sigma/2)sqrt(p_*)]`.
   This is the genuine improvement that removes an otherwise
   divergent observation-age logarithm.

4. On a fixed output compact the A part of the posterior quotient
   costs `C r^(-A-Q-1)e_*`. For the receiving cross, the factor
   `min(1,C r^(-A-Q)e_*)`, Cauchy in time, and
   `min(1,a)^2<=a` give exactly
   `C sqrt(theta alpha r_f^(-A-Q-1))`. Positive source and true
   removal measures cost their own total mass, with no compact
   inverse-density loss. The elementary posterior mixture formula
   verifies the finite secant bound at positive source or removal
   atoms; the larger pre/post mass times the posterior change is
   at most the added or removed mass.

5. The decoder has no velocity jump, so the product identity has
   exactly the stated h-phi cross and no e-jump term. With u frozen,
   actual transport cancels differentiation of the free chart, leaving
   a kernel generator difference of L1 norm C/r. The moving u part
   is precisely the quotient variation already bounded. The scalar
   inequality `|(s-1)d|<=2 Phi(s)+d^2/2`, |d|<=1, follows by direct
   one-variable maximization; both signs have the stated bound.
   Normalizing by a FIXED bound on the input tests makes its source
   and square payments uniform in the native parameters.

6. A deterministic good base is selected from the actual integrated
   decoder error. The terminal horizon average is the actual change
   of variable t=T-r_f and pays those boundary errors directly.
   The fixed-exit and expanding-box receivers are retained with their
   actual h values. The parameter order is valid: fix M, output R,
   and positive theta, then choose a polynomial floor with
   `sigma K(A+Q+1)<1`, take the classical limit first and alpha next.
   The remaining source/tail/exit payments can be made small in the
   declared subsequent choice. No absolute material variation of g
   is bounded by this procedure.

## Repairs identified during independent reconstruction

- Version 1 used an absolutely continuous source notation throughout.
  The inherited positive fold-corner work must be retained as a
  positive finite-variation source measure if it survives the source
  passage. Version 2, `2b95949af710698ea8db4eefb2e1c02129f22b98`,
  makes this explicit. Its total mass is still O(theta), and the
  positive-source secants above pay it without a density assumption.
- The scalar cross should use a fixed normalization such as
  `2(1+max_i||b_i||_infinity)`, not the possibly very small norm of
  the actual backprojected test phi. Kernel derivative estimates
  are uniform in the former input bound, not automatically in the
  latter cancellation-dependent norm. This replacement leaves every
  rate and conclusion unchanged. Version 3 makes this fixed-input
  normalization explicit and correctly describes source/removal
  secants as paid by their added or removed mass.

## Scope

The resulting bound concerns the signed material derivative tested
against the ACTUAL moving immutable-bit posterior. It is stronger
than a frozen smooth test and weaker than absolute Tg work. It does
not assign the original row to a new law, replace the posterior by
one formed from g, or supply a sign for the spatial coefficient
covariance. That history-integrated sign remains unproved.
