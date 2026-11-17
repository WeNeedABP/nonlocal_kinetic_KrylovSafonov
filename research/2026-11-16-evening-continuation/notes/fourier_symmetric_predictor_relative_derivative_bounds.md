# Symmetric Bayes predictors have condition-free relative derivative bounds

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **SPD26**, version 1.
Status: complete finite-dimensional auxiliary estimate; independent audit
required. The relative derivative premise on an observation kernel is
explicit and must be proved for the kernel actually used.

## 1. Statement and relation to SMB26

Let y range over an open subset of R^p. Let M0(y),M1(y) be C^k
positive semidefinite real n by n matrix fields, with M=M0+M1
positive definite at every y. Let W(y) be SMB26's symmetric
Bayes predictor:

    M W+W M=2M1,    0<=W<=I.

For each multi-index alpha with 1<=|alpha|<=k, assume the
QUADRATIC-FORM relative bound

    |z^T (D^alpha M_i)(y) z|
          <= L_alpha z^T M_i(y)z
                  for all z, y, i=0,1.                  (SPD1)

Then, for each such alpha,

    ||D^alpha W(y)||_op <= C_(n,alpha,{L_beta})          (SPD2)

uniformly in y, independently of the smallest eigenvalue and
condition number of M(y). The constants are polynomial expressions
in the finitely many L_beta with 1<=|beta|<=|alpha|, with harmless
dimension and multi-index coefficients.

An analogous bound holds for mixed derivatives in any parameters
for which SPD1 is available. No derivative of an eigenbasis is
part of the proof.

## 2. A relative entry estimate

Fix one point y and diagonalize M at that point, writing
M=diag(m_1,...,m_n) with m_j>0. This basis is held FIXED while
evaluating all derivatives of the original matrix identities.

If A=A^T and |z^T A z|<=L z^T M z, then
||M^(-1/2) A M^(-1/2)||_op<=L. Consequently

    |A_jl|<=L sqrt(m_j m_l).                             (SPD3)

The same conclusion for D^alpha M_i follows from SPD1 and M_i<=M.
For the sum D^alpha M, its bound is also L_alpha M, because the
two nonnegative quadratic forms add.

Since 0<=M1<=M, SMB26's Sylvester formula gives

    |W_jl|=|2(M1)_jl/(m_j+m_l)|
              <=2 sqrt(m_j m_l)/(m_j+m_l).              (SPD4)

Thus it is useful to retain the damped entry shape
sqrt(m_j m_l)/(m_j+m_l), rather than only ||W||<=1.

## 3. First derivatives

Differentiate the Sylvester identity in a coordinate y_a:

    M (D_aW)+(D_aW)M
           =2D_aM1-(D_aM)W-W(D_aM).                    (SPD5)

By SPD3--4, the first product has entries bounded by

    |[(D_aM)W]_jl|
      <=2L_a sqrt(m_j m_l)
                       sum_b m_b/(m_b+m_l)
      <=2n L_a sqrt(m_j m_l).

The other product has the same bound, and the first term on the
right of SPD5 costs at most 2L_a sqrt(m_j m_l). Therefore

    |(D_aW)_jl|
      <=(2+4n)L_a sqrt(m_j m_l)/(m_j+m_l)
      <=(1+2n)L_a.                                     (SPD6)

The operator norm is at most n times the maximal entry. This
proves SPD2 at first order and, more importantly, preserves the
damped entry shape needed for induction.

## 4. Higher derivatives

Suppose that for all beta with |beta|<|alpha| one has

    |(D^beta W)_jl|
          <=C_beta sqrt(m_j m_l)/(m_j+m_l),             (SPD7)

where C_0=2 is supplied by SPD4. Differentiating the original
Sylvester equation with the ordinary multi-index product rule gives

    M D^alpha W+(D^alpha W)M
      =2D^alpha M1
       -sum_(0<gamma<=alpha) binom(alpha,gamma)
          [(D^gamma M)(D^(alpha-gamma)W)
            +(D^(alpha-gamma)W)(D^gamma M)].            (SPD8)

Each product in the sum has entries at most

    n L_gamma C_(alpha-gamma) sqrt(m_j m_l),

by the same calculation as in SPD6. Thus SPD7 holds also for
alpha, with the explicit recursive choice

    C_alpha
      =2 L_alpha
       +2n sum_(0<gamma<=alpha) binom(alpha,gamma)
                         L_gamma C_(alpha-gamma).      (SPD9)

Dividing by m_j+m_l gives the next damped bound. Since
sqrt(m_jm_l)/(m_j+m_l)<=1/2, the finite-dimensional operator
bound SPD2 follows with n C_alpha/2.

All calculations use the fixed basis at one evaluation point.
There is no assumption that M and its derivatives commute.

## 5. A positive observation kernel supplies the matrix premise

Suppose, for fixed finite positive colored measures mu_i and a
measurable positive semidefinite feature matrix G(z), that

    M_i(y)=int G(z) k(y-F(z)) mu_i(dz).                 (SPD10)

Assume k>0 is C^k and satisfies the GLOBAL RELATIVE derivative bound

    |D^alpha k(u)|<=L_alpha k(u).                       (SPD11)

Assume the displayed matrix integrals are finite; for example a
bounded feature and finite measures suffice. Then differentiation
under the integral is legitimate by SPD11, and for every zeta,

    |zeta^T D^alpha M_i(y) zeta|
      <=L_alpha int zeta^T G(z)zeta k(y-F(z))mu_i(dz)
      =L_alpha zeta^T M_i(y)zeta.

Thus SPD1 follows exactly, without conditional moment normalization
or an inverse-Gram estimate.

For a scale family with
|D^alpha k_tau|<=C_alpha a_tau^(-|alpha|)k_tau,
the recursion gives
||D^alpha W||<=C'_(n,alpha) a_tau^(-|alpha|).
A polynomial lower bound for k_tau and a separate unweighted
derivative upper bound do NOT by themselves give SPD11; the
relative estimate must be checked for the exact kernel.

Positive definite M can be enforced by the same common diagonal
regularization as SMB26 when working with an arbitrary degenerate
family. Because that regularization is constant in y, it preserves
SPD1, and SPD2 is uniform in its positive size. The derivative bounds
then pass to any smooth positive-definite limit; no blanket smoothness
claim is made at a genuinely changing-rank zero of the unregularized
matrix.

## 6. Exact scope

This estimate addresses derivative legality and condition numbers.
It does not bound a physical collision current, give a favorable
source sign, or imply that the natural coefficient can be factored
through the finite feature vector.

It is based on SMB26 v1,
`fourier_symmetric_matrix_bayes_predictor_and_cone_risk.md`,
Git blob `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`.
SMB's separate audit is
`../audits/root_audit_symmetric_bayes_and_natural_chart.md`,
Git blob `6d0d27e52a4400d2f29f46812db2ae289ba50e20`.
The present derivative proof is an additional result and is not
covered merely by that audit of earlier bytes.

No unconditional relative derivative theorem for the TBC kernel
is asserted here. That is the next exact kernel check if SPD is
needed in the native matrix-risk ledger.
