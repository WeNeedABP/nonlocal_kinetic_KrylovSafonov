# A coherent boundary layer allowed by the scalar Gaussian entropy inequality

Date: 2026-10-30. Author: `/root/matrix_pressure_trace`.
Status: exact scalar counterdiagnostic. It is NOT an actual kinetic law,
an actual Gaussian moment matrix, or a counterexample to the target.

The Gaussian matrix route has a coherent velocity-scale derivative,
which is stronger than the changing-matrix Taylor diagnostic SMT. This
note identifies what its scalar differential inequality alone still
permits, even with one consistent family of power entropies.

## GBL1. The properties being tested

Normalize total mass to one. Write

    R_alpha(r,epsilon)=1-E_alpha(r,epsilon),
    D_epsilon=-partial_epsilon R_alpha>=0,
    A_r=2d alpha E_alpha-r partial_r R_alpha>=0.

The last quantity is the exact nonnegative velocity-heat term in the
Gaussian moment calculation. A typical time-integrated inequality has
the form

    c R_alpha
       <=C alpha+C r^sigma
                     +C r^(1+sigma)sqrt(D_epsilon A_r).     (GBL1)

The examples below are independent of physical time, so any physical
time derivative is zero. In fact they satisfy the stronger inequality
with both displayed additive forcing terms removed, after choosing one
fixed layer-width constant.

## GBL2. One consistent power family

Put `k=2+2sigma`. Choose a fixed `0<a<2d/k`; for example a=d/k.
Fix h>0, and set

    q=epsilon/(h r^k),
    E_alpha=(q/(1+q))^(a alpha),
    R_alpha=1-E_alpha.                                    (GBL2)

For every fixed r,epsilon these are the coherent powers
`E_alpha=exp(-alpha L_*)`, where
`L_*=a log(1+1/q)>=0`. Thus the example does not choose incompatible
scalar values independently for different alpha.

Direct differentiation gives

    D_epsilon=a alpha E_alpha/[h r^k q(1+q)],
    r partial_r R_alpha=a alpha k E_alpha/(1+q),
    A_r=alpha E_alpha[2d-ak/(1+q)]>0.                      (GBL3)

In particular all required monotonicity statements hold, including

    partial_r[r^(2d alpha) E_alpha]
                      =r^(2d alpha-1)A_r>=0.

The transport expression is exactly

    T:=r^(1+sigma)sqrt(D_epsilon A_r)
       =alpha E_alpha sqrt{
             a[2d-ak/(1+q)]/[h q(1+q)]}.                   (GBL4)

It retains the full factor E_alpha in both heat terms.

## GBL3. The transport expression pays the full boundary entropy

Let `L=log(1+1/q)>0`. Since

    [q(1+q)]^(-1/2)=2 sinh(L/2),

and `2d-ak>0`, GBL4 implies

    T>=2 alpha exp(-a alpha L)
                       sqrt[a(2d-ak)/h] sinh(L/2).

Restrict to `0<alpha<=alpha0`, with `a alpha0<=1/4`. Then

    R_alpha/T
       <=sqrt(h) [exp(a alpha L)-1]
                      /[2alpha sqrt(a(2d-ak))sinh(L/2)]
       <=C_(a,d,k) sqrt(h),                               (GBL5)

uniformly over L>0 and all such alpha. To verify the last bound,
use `exp(a alpha L)-1<=a alpha L exp(a alpha L)`.
For 0<L<=1, the denominator sinh(L/2) is comparable to L.
For L>=1, the remaining expression is bounded by a constant times
`L exp(-L/4)`. Both bounds are uniform in alpha.

Consequently, given ANY prescribed positive constants c and C_tr,
one can choose the fixed h sufficiently small that

    c R_alpha<=C_tr r^(1+sigma)sqrt(D_epsilon A_r)          (GBL6)

for every positive r,epsilon and every alpha in the fixed permitted
interval. This proves compatibility with GBL1 without using its
O(alpha) forcing or physical endpoint allowance.

## GBL4. The incompatible limits and exact scope

For every fixed alpha>0 and r>0,

    lim_(epsilon->0) R_alpha(r,epsilon)=1.

For every fixed positive r,epsilon, however,

    lim_(alpha->0) R_alpha(r,epsilon)=0.

The level `R_alpha=theta`, where 0<theta<1, occurs at

    epsilon=h r^k (1-theta)^(1/(a alpha))
                            /[1-(1-theta)^(1/(a alpha))].

This is exponentially thin in 1/alpha. It is precisely the type of
layer that a naive small-power limit can miss. A Young inequality
applied to GBL1 transports heat toward larger epsilon as r increases;
reversing that sign would incorrectly rule out this example.

No claim is made that GBL2 is realizable by Gaussian observations of
one fixed phase prior. Such a realization imposes further matrix and
posterior-mean identities. For example, in one velocity dimension,
an exactly constant posterior variance across all observation centers
forces the corresponding observed log density to be quadratic. The
pure exponential alpha family in GBL2 would impose that constant-
variance condition if it arose from a single nonrandom covariance.
The present calculation therefore tests the scalar entropy inequality
and its stated monotonicity data only.

To close the research route one must use additional actual-law or
Gaussian-matrix structure, an appropriate full-covariance/source
identity, or a stronger multiscale boundary estimate. The coherent
scalar scale derivative and small alpha coefficient alone do not
exclude a positive raw rank-defect mass.
