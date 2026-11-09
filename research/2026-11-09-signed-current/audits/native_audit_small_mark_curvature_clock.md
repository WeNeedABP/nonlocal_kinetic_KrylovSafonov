# Independent audit of the small-mark curvature clock

Date: 2026-11-09 UTC. Reviewer: /root/native_regularization.
Candidate: ../notes/small_mark_curvature_integrable_native_clock.md.
Exact candidate blob: cfa35efb35cb2bd9cf0f04cd5743da497d917488.
Verdict: **NO GAP FOUND within the stated auxiliary scope.**

## Material inspected

The candidate was read in full, together with complete CBR
(research/2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md,
5dd3b3572b229db29b7b87e036d95964a0d24507), SFC
(research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md,
e408d5a447d86aa2e26fb8b807dcd2c12fbe1967), and VSW
(research/2026-11-08-endpoint-communication/notes/vanishing_weight_student_native_ledger.md,
83abcf0a852fb2d5de3db0c0ee7b8052f577771f).
The inherited genuine-copy relative-score theorem is an explicit input,
not independently reproved by this audit.

## Reconstruction

1. Let each positive copied colored density satisfy the stated relative
   first and second vertical derivative bounds at scale rho. Further
   convolution by a common independent probability in velocity preserves
   both bounds by positivity: differentiate the original copied density
   under the convolution and integrate its pointwise bound. The additional
   Student radius H does not replace rho in this argument. No prior is
   changed.

2. For the log odds L=log(p1/p0), the first derivative is bounded by
   2 A1/rho and the second by 2(A2+A1 squared)/rho squared. The logistic
   identities give Hessian b bounded by C b(1-b)/rho squared.
   The identity grad log[b(1-b)]=(1-2b)grad L bounds relative translation
   of the ambiguity along both receiving segments. Thus the symmetric
   second difference at |w|<=rho is bounded by
   C b(1-b)|w| squared/rho squared. This step does not use a lower bound
   on b or 1-b.

3. In the exact paired integrand the row covariance is
   b(1-b) delta k, and delta k is uniformly bounded. The residual square
   is nonpositive because the algebraic reference A_* lies strictly below
   the physical lower row bound. Dropping only that square gives the
   positive-part estimate C[b(1-b)] squared |w| squared/rho squared.
   Integration over |w|<=H contributes precisely
   |S^(d-1)| H^(2-sigma)/(2-sigma).

4. The one-time Bernoulli completion has conditional success probability
   F_t given the entire latent record. It preserves both the posterior
   E[F_t|O] and its covariance with the attached row. Its Bayes risk is
   r_j+E F_t(1-F_t). No assertion that this auxiliary bit is an immutable
   physical tag enters the calculation.

5. For H=epsilon_0 tau^(1/sigma)log(e/tau)^(-p), the current multiplier is
   C epsilon_0^(2-sigma)/
   [tau log(e/tau)^(p(2-sigma))]. It is integrable exactly when
   p(2-sigma)>1. Requiring also p sigma>1 is compatible at every fixed
   0<sigma<2. The native a_F term is multiplied by this finite clock,
   so normalization at eta=alpha^theta costs O(alpha^(1-theta)).
   The fine-copy floor is retained until after the fixed-law identity.

6. The remaining physical marks |w|>H have finite rate C H^(-sigma)
   at every positive floor, and a window c H^sigma has bounded expected
   mark count. The candidate correctly does not infer an adaptive-history
   derivative or score bound from this counting fact. The displayed
   h/tau squared integrability is only a parameter check, expressly not
   a proved error estimate.

## Scope

The result pays the entire small-mark positive current on the original
unchanged law using an integrable clock. It leaves the finite-channel
large-mark signed current, both moving history faces, adaptive conditioning
and receiving-prior refits open. Neither common-row regularity nor a target
Hölder theorem follows. The candidate clearly preserves those exclusions.

