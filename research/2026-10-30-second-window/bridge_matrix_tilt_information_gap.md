# A bounded posterior tilt does not pay matrix rank entropy by its information cost

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Status: complete diagnostic for a proposed BIE-to-SBC transfer. It is not
an actual kinetic-law counterexample and does not refute the Holder target.

[BIE](bridge_intrinsic_coefficient_energy.md) controls intrinsic derivatives
of a bounded tilt of a Gaussian endpoint by the tilt's actual relative
entropy. [SBC](geometry_exact_source_bregman_cancellation.md) instead
contains the tangent deficit of posterior moment matrices. These two
quantities are not interchangeable, even after integrating a fixed Gaussian
velocity observation and even with bounded velocity support.

## MTI1. A bounded-support family

In one velocity dimension put

    pi_epsilon=(1-epsilon)delta_0
                   +(epsilon/2)(delta_(-1)+delta_1),
    k(0)=1,   k(-1)=k(1)=2,       0<epsilon<1/2.

The normalized tilted law is `pi_epsilon^k=k pi_epsilon/(1+epsilon)`.
Its exact relative entropy is

    Ent(pi_epsilon^k | pi_epsilon)
       =[2epsilon/(1+epsilon)]log 2-log(1+epsilon)
       <=2epsilon log 2.                                  (MTI1)

No unbounded velocity or unbounded coefficient ratio is involved.
The two laws are centered, with variance epsilon and
`2epsilon/(1+epsilon)` respectively. Hence the Gaussian relative entropy
of their moment-matching Gaussians tends to
`(1-log 2)/2>0`, while MTI1 tends to zero.

## MTI2. The discrepancy survives integrated Gaussian observation

Fix a Gaussian variance R^2>0, write g=g_(R^2), and define raw posterior
moment matrices at observation center a by

    M_epsilon(a)=integral (1,u)(1,u)^T g(a-u)pi_epsilon(du),
    N_epsilon(a)=integral (1,u)(1,u)^T g(a-u)k(u)pi_epsilon(du).

They are positive definite for every a. The bound `M<=N<=2M` is exact.
Set

    c(a)=[g(a-1)+g(a+1)]/[2g(a)].

On the compact interval `|a|<=1/2`, c is bounded above and bounded away
from zero by constants depending only on R. Uniformly on that interval,
with m=M_00 and n=N_00,

    m/g(a)=1+O(epsilon),    n/m=1+O(epsilon),
    u_M=O(epsilon),         u_N-u_M=O(epsilon),
    Sigma_M=c(a)epsilon+O(epsilon^2),
    Sigma_N=2c(a)epsilon+O(epsilon^2).                      (MTI2)

These formulas follow by writing the three finite sums; the denominators
are uniformly positive there. In particular

    Sigma_N/Sigma_M ->2,
    (u_N-u_M)^2/Sigma_M ->0

uniformly on the interval.

For any fixed `0<alpha<=1/2`, use SBC's
`f_alpha(M)=M_00^(1-2alpha)det(M)^alpha=m Sigma_M^alpha`.
Its exact tangent formula gives

    D_alpha(M,N)/f_alpha(M)
       =(n/m)[1-alpha+alpha D_B]-(n/m)(Sigma_N/Sigma_M)^alpha,
    D_B=Sigma_N/Sigma_M+(u_N-u_M)^2/Sigma_M.

Consequently the displayed ratio tends uniformly to

    1+alpha-2^alpha>0.                                    (MTI3)

The strict inequality follows from strict concavity of x^alpha at the
two distinct values 1 and 2, or from `2^alpha<1+alpha` for 0<alpha<1.
Also `(1+alpha-2^alpha)/alpha` is bounded away from zero for
`0<alpha<=1/2`. MTI2--3 therefore show, for each fixed alpha and all
sufficiently small epsilon,

    integral_(|a|<=1/2) D_alpha(M_epsilon(a),N_epsilon(a))da
                      >=c_(R,alpha) alpha epsilon^alpha. (MTI4)

Normalization by `R^(-2alpha)` only changes the fixed constant.
On the other hand, the relative entropy of the two observed Gaussian
mixtures is at most MTI1 by common-channel data processing. Even the
relative entropy of the FULL tilted latent law is only O(epsilon).
For every fixed alpha<1, the ratio of the lower bound in MTI4 to that
information cost diverges as epsilon decreases to zero.

## MTI3. Consequence and scope

There is no structural bound of the form

    integrated SBC matrix tangent deficit
           <=C alpha Ent(bounded latent tilt | original latent law)

for arbitrary priors at a fixed Gaussian velocity width. Matching means
and covariances before applying a Gaussian information inequality loses
the rare-variance information exhibited above.

This does not contradict SBC's valid `C alpha f_alpha(M)` bound: here
`f_alpha(M)` itself is of order epsilon^alpha on the relevant centers.
It also does not contradict BIE, whose un-tilted bridge endpoint is
Gaussian. A successful use of BIE in the ordered matrix trace would need
additional control on the actual posterior geometry or a different
potential; Gaussian moment matching is insufficient.
