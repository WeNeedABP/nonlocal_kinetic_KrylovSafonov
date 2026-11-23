# Independent audit of the Gaussian affine transport correction

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Target: `../notes/contact_gaussian_conditional_mean_and_affine_transport_pressure.md`, exact Git blob **a698f11c3f9836a0a4c04195da3e13e52880efaf**.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** The full source was read. No horizontal-current or target conclusion follows from this audit.

## 1. Projection and differentiation

At the same Gaussian receiving posterior, A=V-m has conditional mean zero, Sigma=E[A A^T], and c=E[(I-p)A]. Orthogonal projection of I-p onto the span of A gives b=Sigma^{-1}c, E[e]=E[eA]=0, and R=U-c^T Sigma^{-1}c. The Gaussian conditional score is A/r^2, so D_y m=Sigma/r^2 and c=r^2 D_y p. The source correctly separates this monotonicity from a lower covariance bound. The pseudoinverse statement concerns only projection, not differentiability of singular parametrizations.

## 2. Physical transport signs

For partial_t mu_i+div_x(V mu_i)=0 and the current scalar predictor p, envelope differentiation gives B'=int mu g V dot D_x[(I-p)^2]=-2 int u c dot D_x p. For the current affine predictor F=p+b dot A, the same calculation gives R'=-2 int mu g e V dot D_x F. Both E[e]=0 and E[eA]=0 remove the derivatives of p and m, and the remaining term is -2 int u E[e A_j A_k] partial_(x_j)b_k. Thus A7--A9 have the displayed signs and index convention.

Differentiating E[eA]=0 with respect to y_j removes the derivatives of p and m by the same normal equations and leaves Sigma partial_(y_j)b=r^{-2}E[e A A_j]. Since H is symmetric, substitution gives exactly A12. This is a mixed form, not a sign-definite one. The separately audited SAP35 smooth shear example tests that limitation without importing an original PDE into its snapshot.

## 3. Vertical projection estimate

For each j, Bessel's inequality in conditional L2 applied to e A_j gives (E[e A A_j])^T Sigma^{-1} E[e A A_j] <= E[e^2 A_j^2]. Summing j and using |A|<=2R_v proves A13. The r^{-4} factor in A14 follows from A10, and multiplying by r^{4-sigma} gives exactly the all-scale Brier weight r^{-sigma}. No horizontal derivative or inverse-covariance norm is controlled by this argument.

## 4. Full receiving tails and scope

For the two atoms (-1,0),(1,1), the affine regression predictor is identically (V+1)/2 for every Gaussian output. It has zero source risk but receiver error -w/2 under an immutable-label velocity jump. Integration of its squared error gives one quarter of the full second jump moment, which diverges for every sigma<2. The warning A15 is therefore literal. A true exit removal may cancel it only at the combined weak-identity level; the source does not assign finite separate values to the divergent terms.

The Gaussian all-scale estimates apply on the original retained base and to occupation measures with the stated integrability. They do not provide arbitrary-time traces. All identities are initially within the declared smooth, compact, positive-covariance setting; the note expressly conditions its extensions on the displayed terms being integrable. No repair was requested.
