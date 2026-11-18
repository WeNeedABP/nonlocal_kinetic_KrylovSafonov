# Independent audit of GTD28: translation duality and the exact weighted remainder

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Status: **NO_GAP_FOUND**, with the regularization and scope conventions below.

Audited source: `notes/product_gaussian_interval_translation_duality_and_minimax.md`, **GTD28 version 1**, Git blob `da3fd1b359c637835e9a0ed875ad77878966ae4f`.

## 1. Finite common-translation identity

The hinge loss is jointly convex in live labels and decision coordinates. Its subgradient at the old pair is (gamma,-gamma), including the actual KKT slope at a kink. After changing the Gaussian output variable, the two decision increments have zero sum. Their population integrals cancel because the old KKT active masses are equal. This gives GTD3 with its stated sign and without a small-mark expansion.

The receivers may vary arbitrarily with the source. The favorable remainder is integrated over the population; the identity does not assert a sourcewise sign. No physical row is permitted to depend on the Gaussian output.

## 2. Conjugate and smooth Schur consequence

At the old source, b_z is a subgradient of C_z, so the conjugate equality is valid. Taking the independent receiving-label infimum in GTD3 gives GTD4 with the correct inequality direction. For the original hinge loss, minimizers can be chosen inside the compact threshold range; hence the measurable integral infimum can be justified without an unbounded-selection problem. The conjugate is finite at b_z in [0,1]^2, including endpoint slopes.

For a genuinely smooth, jointly convex particle loss with a positive live-label Hessian, the fixed-b conjugate derivative is

    partial_zz C_z^*(b)=-C_zz+C_za (C_aa)^(-1) C_az.

The aggregate conjugate has a maximum at zero translation, so its Hessian is nonpositive. This proves GTD5. As the source states, the regularized particle loss, its true live-label tangent, and its decision KKT derivative must all be used together. Adding a live-label quadratic changes b_z by its genuine derivative; one must not retain the old unregularized b_z. The statement's legitimate-regularization convention includes that change.

At a constrained decision minimum, the decision gradient dotted with a feasible decision displacement is nonnegative. The finite translation identity then gains an additional favorable term, and the aggregate conjugate inequality still follows. No unsmoothed inverse Hessian is justified or claimed.

## 3. Weighted identity and free-row minimax

Inserting an actual source-dependent q before the output change of variables leaves the KKT defect

    -integral [c0(Y+h)-c0(Y)] H_q(Y,w) dY.

The sign and the expression H_q in GTD6 are correct. The old KKT condition cancels H_1, not H_q. Pairing h and -h retains the original stable measure and does not alter this fact.

The complete current's original material contribution is -k d, with k the original comparison row. It cannot be replaced by -q d. Once all favorable original hinge/barrier sources have been retained, the free auxiliary-row optimization gives qhi A_+-qlo A_-. This is an even-mark algebraic optimum. Construction of a smooth, self-consistent actual law is explicitly not supplied.

Writing qhi A_+-qlo A_-=qlo A+(qhi-qlo)A_+ and using the integrated inequality integral A>=integral d gives GTD10. Splitting d into its positive and negative parts and using lambda<=k<=Lambda yields precisely the two displayed coefficients, provided qlo<=lambda.

## 4. Convex transforms and remaining scope

The original-row chain rule GTD11 includes the nonnegative Bregman birth with the correct sign and generator convention. Replacing a transformed coordinate by an arbitrarily assigned original-PDE jet would omit this term. The note correctly avoids that substitution.

These exact identities do not establish a quantitative fractional propagation inequality, an instantaneous arbitrary-contrast current bound, or a native time-integrated correction. FIO28 supplies a distinct instantaneous obstruction consistent with all the identities: unweighted aggregate translation convexity does not control the original coefficient-weighted material term.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
