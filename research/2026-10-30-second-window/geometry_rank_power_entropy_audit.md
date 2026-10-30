# Independent algebraic check of the small-power rank entropy

Date: 2026-10-30. Auditor: `/root/clock_replica_regularization`.
Status: the displayed Hessian, source coercivity and ordered raw-measure
limit are proved. No uniform joint heat/power limit is asserted.

This is an independent reconstruction of the formulas communicated by
`/root/matrix_pressure_trace` for the compact projective moment matrix.
It complements the temperature-rank defect CTR; it does not replace
the actual matrix balance or its endpoint checks.

## RPA1. Rank-sensitive homogeneous entropy

For a positive definite D-by-D matrix M, write t=tr M and choose
`0<alpha<1/D`. Define

    g_alpha(M)=D^(D alpha)t^(1-D alpha)det(M)^alpha,
    Phi_alpha(M)=t-g_alpha(M).

The determinant inequality `D det(M)^(1/D)<=tr M` gives

    0<=Phi_alpha(M)<=tr M.

The function g_alpha is concave, homogeneous of degree one and
Loewner increasing: it is a positive weighted geometric mean of
trace and the determinant root. Therefore Phi_alpha is convex and
homogeneous. It extends continuously to positive semidefinite M,
with g_alpha=0 at every rank-deficient nonzero matrix. Pointwise,

    lim_(alpha down to 0) Phi_alpha(M)
        =(tr M)1_(rank M<D).                            (RPA1)

This limit detects rank-deficient mass; it is not the limit obtained
by first making an arbitrary heat-smoothed matrix positive definite
and then sending alpha to zero.

## RPA2. Exact Hessian and its small relative-flux factor

For a symmetric direction J put

    q=(tr J)/t,
    J_0=J-qM,
    K_0=M^(-1/2)J_0M^(-1/2).

Homogeneity gives `D^2g_alpha[M,J]=0`, so subtracting qM does not
change the Hessian. Since tr J_0=0, direct logarithmic
differentiation gives the EXACT identity

    D^2Phi_alpha(M)[J,J]
      =-D^2g_alpha(M)[J,J]
      =alpha g_alpha(M)
                      [tr(K_0^2)-alpha(tr K_0)^2].     (RPA2)

In particular it is nonnegative for alpha<=1/D. If
`-cM<=J<=cM`, then |q|<=c and `||K_0||_op<=2c`; hence

    0<=D^2Phi_alpha[J,J]
                         <=4D c^2 alpha g_alpha(M).    (RPA3)

The right side is `alpha g_alpha=alpha(t-Phi_alpha)`, which is
stronger than replacing it by alpha t. For several compact projective
fluxes, sum this estimate over the relative bounds for each J_i.

Thus the true transport entropy production admits Hessian
Cauchy--Schwarz with a small factor alpha. It does not follow merely
from the small value of an entropy current.

## RPA3. Exact source formula and coercivity

Normalize the eigenvalues by `x_i=lambda_i/t`, so `sum_i x_i=1`,
and put

    L=-log(D^D product_i x_i)>=0,
    z=exp(-alpha L)=g_alpha/t,
    S=sum_i 1/x_i.

For any positive source matrix A,

    D Phi_alpha(M)[A]
       =(1-z+D alpha z)tr A-alpha g_alpha tr(M^(-1)A).
                                                               (RPA4)

Assume `a_0 b I<=A<=a_1 b I`, with positive fixed a_0,a_1 and b>=0.
There are constants c,C depending only on D,a_0,a_1 such that, for
`0<alpha<=1/(2D)`,

    D Phi_alpha[A]<=C alpha b-c alpha b z S.             (RPA5)

Here is the exact comparison needed for this estimate. Choose an
index attaining `x_max>=1/D`. AM--GM over the remaining D-1
reciprocals gives

    S>=D(D-1) exp(L/(D-1)).                             (RPA6)

Since `1-z<=alpha L` and alpha<=1/(2D),

    zS>=c_D exp(c_D' L),
    c_D'=1/(D-1)-1/(2D)>0.

In RPA4 its positive terms are bounded by C b alpha(L+1). For large
L, the exponential lower bound absorbs them into half the negative
term; on a bounded L interval they cost only C alpha b. This proves
RPA5 without assuming that the positive-source and loss constants
are initially comparable enough for direct absorption.

The same exponential comparison proves

    alpha zS>=c_D[(1-z)+alpha].                         (RPA7)

Thus the source reduces the rank defect, up to a controlled O(alpha)
mass error. If b>=c_0 tr M, RPA5--7 yield a negative multiple of
Phi_alpha, after adjusting the O(alpha)b term. A scalar loss
`-C_0 M` contributes the FAVORABLE exact term

    D Phi_alpha[-C_0 M]=-C_0 Phi_alpha

by homogeneity. This sign differs from the corresponding negative
temperature-defect entropy and must be retained.

## RPA4. The ordered heat limit is valid even for singular matrix measures

Let M=A m be a finite positive semidefinite matrix-valued measure on
base space, with `m=tr M` and `tr A=1` m-almost everywhere. Under a
common probability convolution kernel at scale epsilon,

    M_epsilon=m_epsilon A_epsilon,
    A_epsilon(y)=E[A(Z)|Z+noise_epsilon=y].

For fixed alpha>0, convexity and Jensen give

    integral Phi_alpha(M_epsilon)dy
                              <=integral Phi_alpha(A)dm.

The reverse limiting inequality follows from the same conditional
description. Approximate the bounded measurable matrix A in L1(m)
by a bounded continuous matrix field. The continuous field changes
little under a noise tending to zero, while conditional expectation
contracts L1. Consequently
`A_epsilon(Z+noise_epsilon)-A(Z)` tends to zero in L1 of the joint
law. The function Phi_alpha is bounded and uniformly continuous on
the compact set of positive semidefinite trace-one matrices.
Therefore

    lim_(epsilon down to 0) integral Phi_alpha(M_epsilon)dy
                              =integral Phi_alpha(A)dm. (RPA8)

No base density is assumed. Dominated convergence in alpha AFTER
RPA8 gives

    lim_(alpha down to 0) lim_(epsilon down to 0)
                  integral Phi_alpha(M_epsilon)dy
                 =m({rank A<D}).                        (RPA9)

The order of these limits is material.

## RPA5. Explicit exponentially thin entropy boundary layer

Even very regular-looking matrix mixing can make RPA8 nonuniform in
alpha. In one base dimension take the static positive matrix measure

    M=diag(1,0) delta_0+I_2 1_[-2,2](x)dx.

It is realizable as a compact-velocity moment measure: use an atom
at (x,v)=(0,0), and a background with equal velocities +1 and -1
on the spatial interval. This is a static diagnostic, not an actual
positive-noise kinetic law.

For Gaussian base heat of variance 2epsilon, the matrix at x=0 has
eigenvalues

    lambda_1=(4pi epsilon)^(-1/2)+1+o(1),
    lambda_2=1+o(1).

Its normalized determinant factor is of order epsilon^(1/2), so

    Phi_alpha(M_epsilon(0))/tr M_epsilon(0)
            =1-[C epsilon^(1/2)(1+o(1))]^alpha.          (RPA10)

For each fixed alpha>0 this tends to one as epsilon decreases.
Along any fixed-power choice epsilon=alpha^p, p>0, it instead tends
to zero as alpha decreases. To make the ratio close to one requires
an epsilon exponentially small on the scale 1/alpha. Thus the small
Hessian factor in RPA3 does not automatically pay the heat dissipation
at a radius that also resolves the raw rank defect.

## RPA6. What has and has not been paid

The entropy is rank sensitive, its Hessian has the genuine small
factor alpha, the compact-source reaction has the favorable sign
and coercivity in RPA5, and the raw-measure limit RPA8 is rigorous
at each fixed alpha. Those are positive algebraic and measure-level
facts.

A full argument still needs the physical-time/base-heat/velocity-scale
rectangle that uses them in the required order. RPA10 rules out an
automatic interchange based only on the small Hessian coefficient.
No singular-part restriction of the original matrix PDE, uniform
normal-current trace, or source-relative uniform integrability is
inferred here.
