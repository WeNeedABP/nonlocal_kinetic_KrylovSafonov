# Independent scope audit of MHD27 version 1

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Target: `notes/joint_current_matrix_hellinger_covariance_divergence.md`.
Frozen target blob: `c2e0d07b80642e25a6ac6931f9572e9bb28002da`.
Outcome: **NO_GAP_FOUND at the stated auxiliary matrix/divergence scope.**

I read the whole target and independently reconstructed the physical
matrix current, mixed covariance derivatives, Frobenius divergence,
Gaussian score bound, and signed order-interval faces. I did not replace
the retained divergence by a one-dimensional amplitude derivative.

## Checks that matter to the result

1. The covariance convention is consistent: actual covariance is 2C,
   so differentiating C in `L K L^T` gives generator `K_ij D_iD_j`.
   For i!=j, the symmetric half-direction in the definition of
   `partial^L_ij` indeed gives generator `D_iD_j`. There is no missing
   factor two in the later ordered sum.

2. Differentiating the two Hellinger first variations gives the physical
   flux derivative before the final integration by parts as
   `-(1/4)int h Delta:D^2 log(P_1/P_0)+(1/4)int h d^T D d`.
   Thus copy minus physical has exactly the signs in MHD3.

3. For a fixed matrix entry, common heat of the coefficient-linear
   perspective `int h(A_0,ij+A_1,ij)/2` gives
   `int h[D_ij d_kd_l/4+(d_k D_l Delta_ij+d_l D_k Delta_ij)/4]`.
   Summing k=i,l=j uses symmetry of Delta and gives MHD5. Adding
   one half of it to the physical current cancels the ENTIRE coefficient
   divergence and leaves exactly MHD6, including D/2-Theta.

4. Since `log h=(log P_0+log P_1)/2`, its Gaussian lower Hessian is
   `-(2C)^(-1)`. The cutoff integration by parts therefore bounds
   `int h|L^T grad log h|^2` by `tr(L^T(2C)^(-1)L)H`.
   The stated Young inequality retains `-lambda int h|d|^2/32` and
   gives the displayed `(Lambda-lambda)^2/(2lambda)` clock. The
   conversion to `-(lambda/8)partial^L_Id H` is correct.

5. MHD9 is a valid same-prior integrability bound. For color i,
   Cauchy--Schwarz with the other color gives
   `int sqrt(P_i P_(1-i)) m_i <=sqrt(pi_(1-i) int P_i m_i^2)`.
   Conditional Jensen bounds the last integral by
   `pi_i E|G|^(2q)`. This controls the fixed-floor derivatives without
   latent second moments. Positive bounded coefficient labels introduce
   only the recorded structural constants.

6. In the Euclidean space Sym(n), an orthonormal off-diagonal coordinate
   is `(E_ab+E_ba)/sqrt(2)`. Both its vector-field coordinate and its
   differentiation direction contribute sqrt(2), reproducing the two
   ordered off-diagonal terms in `sum_ij partial^L_ij M_ij`. More generally,
   expanding an orthonormal basis gives
   `div_C(L M L^T)=sum_ij D M_ij[sym(L_i L_j^T)]` exactly. This proves
   MHD10 also when L is rectangular and has rank D<n.

7. The strict Loewner order interval is a bounded convex Lipschitz domain.
   At almost every lower face its outward normal is negative semidefinite;
   at an upper face it is positive semidefinite. Simultaneously active
   lower/upper constraints have independent normals because C_+-C_->0,
   and their intersection is negligible for the surface formula. The
   positive matrix field `L M L^T` therefore gives precisely the lower
   positive and upper negative terms in MHD12. No scalar heat monotonicity
   of M is needed or inferred.

## Scope retained

The actual small-mark label, its scale derivative, the fourth-order
remainder, all marks outside the cutoff, the changing covariance domain,
and the lower boundary surface are explicitly retained in the target.
The trace clock is not erased. The statement does not assert that a
low-rank covariance boundary is a fine observation of all latent phase
coordinates, and does not import an absolute-power estimate for the
unbounded Hellinger first variations. Those distinctions are necessary
for the auxiliary result to be valid.

No repair is requested. The matrix extension is a substantive exact
identity; a compatible full kinetic covariance-domain integration remains
an additional mathematical obligation.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
