# Scoped audit of CFE35 v2

20 November 2026. Auditor: `/root/envelope`.

Candidate: `notes/original_cofactor_label_entropy_and_face_transfer.md`, exact Git blob `38e3c64482220bb167a226d5a15e11b014f23846`.
The original version, blob `bce40bd8cf009918c6b928096fe1afe71fe46867`, is retained at `provenance/original_versions/original_cofactor_label_entropy_bce40bd8.md`.

**Outcome: NO_GAP_FOUND in v2's expressly stated scope.** An overbroad finite-stage full-phase regularity premise in v1 was identified by this auditor and is repaired in v2. The target provides classical derivatives in time/position and second derivatives in velocity, not an automatic position Hessian. V2 now imposes full-phase C2 as an additional auxiliary hypothesis precisely where the pointwise cofactor contact/noncontact decomposition uses it.

## Verified steps

1. At a plateau contact all ordinary physical derivatives of the label vanish. A changed receiver has a fixed positive original-value increment, so its label increment and squared increment are bounded by a constant times the squared original increment. This proves the full-tail original-row estimate (C2). It is used only on carriers with the same original union birth budget.

2. The point mass at a genuine contact is an optimal primal representation, so parameter differentiation gives the selected mean label equal to the actual label there. H1 locality yields zero ordinary Lebesgue gradient on the contact set. Under the additional full-phase C2 hypothesis, translating an entire compact active representation proves local semiconcavity, and convexity gives local C1,1. A noncontact point lies in a nontrivial affine segment, so its a.e. Hessian has a null direction. This proves the conditional pointwise decomposition. V2 correctly does not infer a singular cofactor gradient trace from ordinary Lebesgue locality.

3. The Piola parameter identity (C5), the unweighted identity (C6), and the weighted identity (C7) were expanded independently. In (C7), differentiating the weight produces exactly

       delta^2 b [mu Yb-A grad R dot grad b].

   This term is real and is retained with the stated sign. The source constant is independent of the label parameter.

4. The normal entropy identity (C8) follows by parameter integration by parts and `D Phi_eta=-delta D ell`. Its boundary term is present for every nonconstant parameter cutoff. A concave binary entropy does not remove that term.

5. The two-endpoint face integration is exact. With face coordinate `theta`, affine `R(theta)`, and a smooth physical test `f`,

       integral_0^1 R f''
        =R_1 f'_1-R_0 f'_0-(R_1-R_0)(f_1-f_0).

   A true plateau extension has zero endpoint derivatives; the affine mean-label extension has different endpoint derivatives. For binary entropy the former gives zero, while the latter gives the nonzero endpoint supply. Agreement of label values at the canonical atoms is therefore insufficient for equality of the face entropy current.

6. The explicit convex spatial gap example has zero Monge--Ampere density in its filled face but a positive spatial cofactor there. Gaussian observation of its two endpoint mass components is exponentially small at the midpoint, while the observed face matrix is bounded below. The displayed exponential growth of the matrix-to-mass quadratic cost and exponential decrease of Bayes risk are consistent. This is a current/carrier diagnostic, not a native complementary counterexample to the target.

## Exact retained limitation

V2's C2 phase premise can be supplied only by a separately justified approximation if one wants the auxiliary pointwise decomposition for native stages. Even then a limit may retain singular matrix or off-contact face contributions. The note correctly keeps those defects and does not claim that plateau derivative vanishing eliminates the regularized cofactor entropy current.
