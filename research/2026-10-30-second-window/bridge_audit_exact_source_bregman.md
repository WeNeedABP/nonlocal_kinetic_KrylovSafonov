# Independent audit of the exact matrix source Bregman cancellation

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [SBC](geometry_exact_source_bregman_cancellation.md), Git
blob `22ea8d71e2322a52cef924bef8dbe573bc41dc8e`.
Result: **NO GAP FOUND in the stated finite-annulus identities and bounds.**
The infinite-activity signed difference and ordered spatial face remain open.

## ASB1. The matrix deficit and its exact normalization

For `D=d+1`, `0<alpha<=1/D`, the function

    f(M)=M_00^(1-D alpha) det(M)^alpha

is concave, positive and homogeneous of degree one on positive matrices.
One proof writes it as the increasing concave weighted geometric mean
of the positive linear functional M_00 and the concave function
`det(M)^(1/D)`, with weights `1-D alpha,D alpha`.
Euler's identity gives `Df(M)[M]=f(M)`, and the tangent inequality gives
`D_f(M,N)=Df(M)[N]-f(N)>=0`.

Set `c=N_00/M_00`, `A=M^(-1/2) N M^(-1/2)`. Direct differentiation gives

    D_f(M,N)/f(M)
        =c[1+alpha(tr(A/c)-D)-exp(alpha log det(A/c))].

If `lambda M<=N<=Lambda M`, then c is in the same interval and the
spectrum of A/c is in `[lambda/Lambda,Lambda/lambda]`. The scalar
inequality `exp(z)>=1+z` gives exactly SBC1. It does not discard the
mass-entry cancellation. In particular the upper bound is proportional
to alpha, uniformly in the condition number of M.

## ASB2. Receiver congruence and center integration

For the raw feature `(1,u)`, the velocity receiver `(x,u+w)` changes
that feature by `T_w=[[1,0],[w,I]]`. The Gaussian observation at center
(y,a) becomes the old observation at `(y,a-w)`, even for nonzero
spatial-velocity covariance b. Thus

    G_w(y,a)=T_w N_w(y,a-w) T_w^T

is exact. Both `det T_w=1` and `e_0^T T_w=e_0^T` are essential.
They imply `f(G_w(y,a))=f(N_w(y,a-w))`, and hence equality of their
center integrals. Periodizing only y does not affect the argument.

The derivative Df(M) is a positive linear functional on positive
matrices. The outgoing integral satisfies

    integral Df(M)[N_w] <=Lambda integral f(M)<infinity.

This additionally makes the extended-integral convention in SBC4
unambiguous: the source has an integrable negative part at a fixed w,
while its positive part may be infinite. Adding and subtracting the two
finite integrals of f(G_w) and f(N_w) proves SBC4 directly. No subtraction
of two infinite source integrals is required for one fixed w.

For a finite annulus, its jump mass is finite. Tonelli and the same
negative-part bound justify SBC5, including an infinite positive side.
For a finite differentiated identity one still needs the local physical
and observation regularity stipulated in the source. The normalized
entropy bound `v^(-d alpha) integral f(M)<=mass(mu)` then proves SBC6.
The bound is independent of the ratio `(v-b^2/e)/v` as stated.

## ASB3. Full-gain differentiation

Let the conditional mean/covariance of M be `(u_M,Sigma_M)`, and the
corresponding quantities for B be `(u_B,Sigma_B)`. Block inversion gives

    tr(M^(-1)B)=(B_00/M_00)[1+D_B],
    D_B=tr(Sigma_M^(-1)Sigma_B)
                +(u_B-u_M)^T Sigma_M^(-1)(u_B-u_M).

Therefore

    v^(-d alpha) Df(M)[B]
       =B_00 z[1-d alpha+alpha D_B],
    z=(det Sigma_M/v^d)^alpha.

Apply this to `C=q^(-sigma/2)(B-C0 M)` and change sign from the concave
entropy to its rank defect. This yields SBC7 with exactly the displayed
signs. The integrated scalar identity `integral B_00=C0 mass(mu)` follows
from conservation of the scalar collision. It does not permit replacing
`integral B_00 z` by `C0 integral M_00 z`.

The positive-gain premise is the separately established full Gaussian
matrix gain. This audit does not replace its conditional Schur variance
q by the marginal observation variance v.

## ASB4. Two cautions for subsequent use

First, the negative bound in SBC6 is `C alpha nu(A)`, so it does not
survive removal of the inner annulus cutoff by itself. For an even row,
`N_w=N_-w`, and the signed centered pair can be kept together. A proof
must estimate that pair before integrating its singular stable weight;
neither P nor Q is known separately integrable at zero.

Second, the tangent deficit is not jointly convex in (M,N), and its
common-convolution monotonicity is not supplied by its nonnegativity.
For fixed N it is invariant under M -> cM; a differentiable convex
function on a full positive cone that is homogeneous of degree zero
must be constant, whereas this deficit is generally nonconstant. To see
the convexity statement, Euler differentiation gives
`Hess g(M)[M,.]=-Dg(M)` and `Hess g(M)[M,M]=0`. Positive semidefiniteness
of the Hessian would force its contraction with M to vanish, hence
Dg=0. Thus an ordinary joint-convex heat-potential argument cannot be
inserted without a different potential or an additional identity.

For additional orientation only, the first-order alpha limit is

    lim_(alpha->0) D_f(M,N)/alpha
      =N_00[tr(Sigma_M^(-1)Sigma_N)
          +(u_N-u_M)^T Sigma_M^(-1)(u_N-u_M)-d
          +log(det Sigma_M/det Sigma_N)].

This is twice N_00 times the relative entropy between the Gaussians
with those means and covariances. It is a moment-based quantity. The
underlying conditional velocity laws need not be Gaussian, so the
single-Gaussian bridge identities in BIE cannot be applied to these
arbitrary moment matrices merely by matching their covariances.
