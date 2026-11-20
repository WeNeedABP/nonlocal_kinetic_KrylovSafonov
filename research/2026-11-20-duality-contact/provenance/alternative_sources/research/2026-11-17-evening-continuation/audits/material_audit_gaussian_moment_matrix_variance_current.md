# Independent audit of the Gaussian moment-matrix variance current

Date: 2026-11-17 UTC. Auditor: `/root/material_time`.
Identifier: **AGMC28**, version 1.
Verdict: **NO_GAP_FOUND in the frozen-label current and exact live-source identities.**

Audited source: `../notes/product_gaussian_moment_matrix_variance_current.md`,
GMC28 v1, exact blob `84384f4090d427bf3c7e03e29db0a94ea8959f01`.
The source was read completely. The matrix congruences, operator
inequalities, constants, finite-shift Fisher comparison, regularization
and forward live-source signs were independently reconstructed. VPC's
complete frozen version was also read to check the orientation change.
No native source absorption or final endpoint estimate is supplied by
this audit.

## 1. Functional and first variations

For the two-by-two moment matrix M, `det M=P^2 V`. Thus
`R=P^(1-2p)det(M)^p=P V^p` is degree one. Concavity follows by
composing the concave determinant square root with the increasing
concave weighted geometric mean having weights `1-2p,2p`.
Differentiation gives

    DR=R[(1-2p) E_00/P+p M^(-1)].

Pairing this matrix with `v(f)v(f)^T` gives exactly GMC3. The two
nonnegative coefficients and the positive inverse show positivity
of the derivative. If f is not constant under the finite measure,
strict positivity of the Gaussian makes M positive definite at
every output. The constant-label case is covered by the explicit
regularization, not by assigning an inverse to a singular matrix.

## 2. Receiving congruence and reverse shift

Let `S=M^(-1/2) M_+ M^(-1/2)`. At the sender,

    R_+ tr(M_+^(-1)N)=R m tr(B S^(-1))
                       =R tr(B exp Z).

The scalar P component similarly gives `R A exp(z_*)`. This proves
GMC6 without commuting B and S. The logarithmic identity GMC5
follows from `log m=a log t+p log det S` and `a+2p=1`.

Writing `C=M^(-1/2)M_+^(1/2)`, S is `C C^T`; the reverse relative
matrix is `C^(-1)(C^(-1))^T`. Its eigenvalues are those of S^(-1),
and both matrices are symmetric positive definite, so they are
orthogonally similar. Hence the reverse Z has the eigenvalues of
-Z. This is sufficient for trace psi, trace Z and the reverse
change of variables. The argument never asserts matrix equality
in a common fixed eigenbasis.

After change of variables, `D_M=integral R tr[psi(Z)+m psi(-Z)]`
and `C_M=integral R(1-m)tr Z`. Applying the scalar GFC Young bound
to each of the TWO eigenvalues gives 8K/eta in GMC10. The factor
4K/eta for the scalar P component remains separate.

## 3. Matrix Gaussian inequalities and physical current

The normalized Gaussian matrix measure defines a unital positive
map Phi on scalar functions. Positivity of the integrated block
matrix `[[r,1],[1,r^(-1)]]` gives
`(Phi r)^(-1)<=Phi(r^(-1))`. Applied also to r+t and integrated
against the logarithm resolvent representation, this proves
`log(Phi r)>=Phi(log r)`. The two Gaussian shifts therefore satisfy
GMC8 in Loewner order. The scalar P version and the trace of GMC8
give `Delta_h^2 log R>=-b_h`, with coefficient exactly one since
a+2p=1. The entropy shift identity then yields `0<=K_h<=b_h E`.

Because A is a Rayleigh quotient of B,
`|tr B-2A|<=Lambda-lambda`; also Abar is a convex combination of
A and the two eigenvalues of B. This proves both bounds in GMC11.
In the linear part of GMC6, adding b_h to the scalar log difference
and b_h Id to the matrix log sum is legal because the coefficients
sum exactly to zero. The positive scalar and Loewner remainders
then give the displayed lower bound before GMC12.

Using GMC10 costs at most

    (p d_0 eta/2)(a D_*+D_M)
       <=(d_0 eta/2)D_h<=lambda D_h/4.

The residual K_h terms are bounded by the stated
`p (3d_0/2)(1+4/eta) b_h E`. This checks the retained reserve
lambda D_h/4 and the exact stated C_small. At d_0=0 the original
linear part vanishes and the stronger exact constant-row identity
holds.

For every large mark, concavity and homogeneity imply
`DR(M_receiver):N_sender>=R(N_sender)`. The normalized difference
is exactly

    A[(det B/A^2)^p-1]-p(tr B-2A).

The bounds `|log(det B/A^2)|<=2 log(Lambda/lambda)` and
`|tr B-2A|<=d_0`, together with `exp(x)>=1+x`, prove the claimed
O(p) bound. Every receiving gain is retained here. Polar integration
of `min(||Gamma^(-1/2)L||^2 |w|^2,1)` is finite for 0<sigma<2,
giving the full stable clock. This does not give the same bound
after killing receivers without charging their literal entropy sink.

## 4. Finite-shift Fisher bridge

The second differential of R in direction partial_h M is

    R[g^2-a g_*^2-p tr(B_h^2)].

After integration by parts this yields precisely the nonnegative
heat current V_h in GMC15. It is the weighted variance of g_*
and the two real eigenvalues of B_h, with weights a,p,p.
Using g_* as a trial center gives the first bound in GMC16.
Since g_* lies between the two eigenvalues, the sum of their
squared distances to g_* is at most their squared difference,
which is at most twice the sum of their squares. This proves
the second bound, including at p=1/2.

The reverse-shift calculation gives `2Q_M=D_M+C_M`.
GMC10 at eta=1 thus gives `pQ_M<=D_h+4pK_h`.
Also `B_h=-Phi(xi)` and the matrix Schwarz inequality
`Phi(xi^2)>=Phi(xi)^2` follows from a positive block integral.
The scalar inequality `cosh xi>=1+xi^2/2` therefore gives

    Q_M>= exp(-b_h/2)/2 integral R tr(B_h^2)
             -2(1-exp(-b_h/2))E.

Combining these two bounds and GMC16 yields the stated finite-shift
defect with coefficient `exp(-b_h/2)/4` in front of V_h.
For b_h<=1, `2(1-exp(-b_h/2))<=b_h`, giving 5p b_h E.
Thus both the Fisher coefficient and defect match DFG's scalar
comparison. GMC28 correctly leaves the full kinetic covariance
integration to DFG's actual clock convention.

## 5. Regularization and integrability

Adding a fixed independent sign of amplitude sqrt(epsilon) to the
frozen label gives exactly `M_epsilon=M+epsilon P E_11`. Its mean
remains u and its variance is V+epsilon. The original row is not
changed and remains independent of the sign, so every source
matrix obeys the same Loewner bounds. Averaging its tangent loss
over that sign gives GMC19, with the subtraction of V rather than
V+epsilon in the square bracket. This detail is correct.

At fixed epsilon the tangent loss and label derivatives are bounded
for f in [0,1]. Their Gaussian backprojections have bounded C2 norms,
which give the full even stable integrable majorant. The endpoint
baseline is epsilon^p times the mass and is explicitly retained.

For the unregularized finite-shift identities, the pair-posterior
estimate in the source is valid. One useful exact relation clarifying
its scope is

    tr Phi(X)=2 E_pair X

when X is a scalar function of one member's Gaussian score and the
pair posterior is normalized with weight `(f-f')^2`. Indeed its
right side is `E X+V^(-1)E[(f-u)^2 X]`, which is the left side by
the explicit inverse of the moment matrix. Consequently the pair
Holder bound in Section 7 controls the normalized matrix-score
traces as well as the scalar score traces. Gaussian polynomials
and fixed exponential shifts have all the required moments under
the original observation noise. No latent phase moment or uniform
nonzero variance is being assumed.

The full unregularized stable statement is therefore correctly
phrased as an extended observation-integrated paired limit. It
does not assert absolute integrability of separately infinite
favorable and adverse pieces after an illegal subtraction.

## 6. Forward live-source signs and exact label expansion

Write m_1=S(F mu), m_2=S(F^2 mu). Relative to a frozen label their
forward additional sources, tested against a backprojection H, are

    m_1: mu(H b_F)+mu Gamma_q(F,H),
    m_2: mu(H[2F b_F+Gamma_q(F,F)])+mu Gamma_q(F^2,H).

The entropy derivatives with respect to these moments are
`-2p h u` and `p h`. Pairing gives exactly GMC20, the negative of
the complete backward convention in VPC13. Both commutators remain.

Expand `Delta(F^2)=2F D_w+D_w^2`. The bracket term at the sender
and the D_w^2 part of its commutator combine to

    p D_w^2 C h(z+h)>=0.

The two remaining commutators combine to

    D_w {C[partial_f ell_y(F(z))](z+h)
                -C[partial_f ell_y(F(z))](z)}.

This reconstructs GMC21 with the sender F(z) held fixed inside
each backprojection. Evaluating the label instead at the receiving
phase would change the identity. Adding the frozen current gives
the exact compensated mark expression
`ell_receiver(F+D)-ell_sender(F)-D partial_f ell_sender(F)`,
while the separate signed drift source remains as written.

The positive square may be useful in a subsequent completion, but
the mixed term and drift have not been bounded uniformly in epsilon.
CPB's stopped population also has true receiving exits; GMC28
correctly says those are additional terms. Its asserted improvement
is the exact Gaussian frozen variance current and the faithful
live-source formula, not a native closure.

## Supporting frozen versions

- GFC28 v1: `2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`.
- DFG28 v1: `6c45f5ef67f64b5b5614a29d4c998a536cff4dde`.
- VPC: `47870297bb9c6b4cdad701c096a51fc21c54a9dc`,
  `../../2026-11-09-signed-current/notes/continuous_label_conditional_variance_power_current.md`.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
