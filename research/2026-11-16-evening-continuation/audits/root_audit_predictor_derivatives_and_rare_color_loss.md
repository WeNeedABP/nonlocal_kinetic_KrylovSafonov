# Audit of condition-free predictor derivatives and rare-color first loss

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED within the algebraic scopes below.

Frozen sources read completely:
- SPD26 v1, `../notes/fourier_symmetric_predictor_relative_derivative_bounds.md`,
  `9f91e89ce958d58bcdccc88fe028b9cd2c4577c2`.
- RAL26 v1, `../notes/fourier_rare_color_matrix_first_loss_obstruction.md`,
  `48c224d9e70bb8d3f03d995607106dd1a778e6f5`.

## Relative derivatives

SPD's hypothesis is a quadratic-form bound, hence it gives
`|A_jl|<=L sqrt(m_j m_l)` in any fixed eigenbasis of the total
moment matrix. The Sylvester inverse supplies the additional
denominator `m_j+m_l`. Multiplying a relative derivative of M
by an already controlled derivative of W leaves a sum of factors
`m_b/(m_b+m_l)<=1`; this is the critical step preventing a
condition-number loss. The same calculation applies to the
opposite product. The full multi-index product rule therefore
gives exactly SPD8--9, including its order-zero C0=2.

The basis is fixed only at the evaluation point; no derivative
of an eigenbasis or commutation of matrices is used. The
observation-kernel premise supplies the quadratic-form bound
by positivity under the integral. Constant common diagonal
regularization preserves it. The note correctly avoids a
blanket smoothness claim at a changing-rank singular limit.
Thus the all-order conclusion follows at every stated positive
definite point. It is a derivative theorem conditional on the
exact relative kernel bounds, not a source-current estimate.

## Rare-color obstruction

For RAL's 2 by 2 matrices, direct substitution of the displayed
x_p,y_p,z_p into the two diagonal equations and the off-diagonal
Sylvester equation verifies RAL1. The determinant is
`2A^2 p(1-p)>0`. Their expansions give x_p,y_p=O(p) but
z_p tending to one half. The two common-color errors therefore
have opposing components of size `A sqrt(p)/2`; averaging their
absolute values gives the exact lower bound RAL3 and leading
coefficient RAL4. Normalizing the features changes the loss
scale but not W. The quadratic risk stays of order p, while
the retained Euclidean deviation tends to one quarter.

For the trigonometric variant, the orthonormal-frame reduction
in RAL7 is exact. The leading scalar block stays positive; the
cross block and scalar predictor entry are O(p). After division
by p, the lower-block Sylvester equation has a fixed positive
definite limit. Substitution verifies the displayed Z0. Its
first-column norm and squared trace give precisely RAL9--10:
the first absolute loss is again a nonzero multiple of sqrt(p),
and the Euclidean deviation stays positive.

Both examples have compact velocities, positive definite total
matrices and the optimal bounded symmetric predictor. The
construction of any desired copied posterior at one output
point by dividing atom weights by the positive kernel is also
valid; the homogeneous output mass cancels in the loss ratio.
This does not make those atoms an actual product-born native
population, and the note makes no such claim.

## Conclusion

No gap was found in either finite-dimensional result. A bound
on the first absolute matrix prediction loss by scalar Brier
risk alone is false, for both chart and rotation features.
The negative Euclidean deviation retained in NCM must remain
available in any current estimate. These calibrations do not
invalidate NCM's exact ledger or refute the kinetic target.
