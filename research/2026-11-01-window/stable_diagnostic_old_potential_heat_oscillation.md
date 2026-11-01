# A bounded old-coefficient heat potential can have logarithmically large variation

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: explicit common-Gaussian-heat diagnostic; independent audit
requested. The construction is spatial and survives the fixed rational
velocity observation. It is not an evolving kinetic law or a target
counterexample. It rules out a particular mass-only variation payment.

## OHO1. Finite spatial priors and a bounded old coefficient

Fix an integer N>=1, a separation parameter L>1 and a=1/8. On the
real spatial line put

    x0=0,  x_i=L^(i-N-1/2) for 1<=i<=N,
    p0=2^(-N),  p_i=2^(i-1-N) for 1<=i<=N,
    mu=sum_(i=0)^N p_i delta_(x_i),  nu=delta_0.

The p_i sum to one and nu<=2^N mu. Define the old coefficient by

    c0=1/2+a,
    c_i=1/2+3(-1)^i a, 1<=i<=N,
    g=sum_i p_i c_i delta_(x_i).

Thus 1/8<=c_i<=7/8. The cluster of indices 0,...,j has mass

    P_j=2^(j-N)

and coefficient average

    cbar_j=1/2+(-1)^j a.                            (OHO1)

Indeed each new atom has the same mass as the previous cluster, so
its average is (cbar_(j-1)+c_j)/2. An affine change of c places it
inside any prescribed nondegenerate positive bounded coefficient
interval, without changing the mechanism.

## OHO2. Actual heat potentials reveal alternating cluster averages

Let G_t have spatial variance t and write m_t=G_t mu, n_t=G_t nu,
g_t=G_t g, c_t=g_t/m_t. Define

    q(t)=integral n_t(x)c_t(x)dx,
    t_j=L^(2(j-N)), 0<=j<=N.                       (OHO2)

For each fixed N and j, as L tends to infinity,

    q(t_j)->cbar_j.                                (OHO3)

To verify this directly, sample X=sqrt(t_j)Z under the n_t density.
The old posterior weights are proportional to

    p_i exp(-(Z-x_i/sqrt(t_j))^2/2).

For i<=j their scaled centers tend to zero, since
`x_i/sqrt(t_j)=L^(i-j-1/2)` for i>=1. For i>j their scaled centers
tend to positive infinity. Thus for every fixed real Z the posterior
coefficient tends to the normalized coefficient average of the inner
cluster, namely cbar_j. It is bounded between 1/8 and 7/8, so dominated
convergence under the standard Gaussian proves OHO3.

Choose L large enough that all N+1 errors in OHO3 are at most a/4.
The smooth function q then obeys

    integral_(t_0)^1 |q'(t)|dt
       >=sum_(j=1)^N |q(t_j)-q(t_(j-1))|
       >=a N=(a/log2)log(2^N).                     (OHO4)

Its values and both masses remain uniformly bounded. This is an
ACTUAL common-heat coefficient quotient, not an arbitrary function
of covariance. It shows that the total variation of the logarithmic
old linear potential cannot be bounded by masses and coefficient
range alone, uniformly over the recent/old cap.

## OHO3. Augmented ratios and near-log powers

At the logarithmic limit, the normalized OCL potential with augmented
numerator m+n and C=1 is

    Q_log(t)=integral (m_t+n_t)(1-c_t)
             =2-integral g-q(t).

It has exactly the same variation as q. Thus augmenting the recent
population by the old one, as in REG/GLA, does not remove OHO4.

For a power exponent p=1+b in (1,2), set

    Q_p(t)=integral (m_t+n_t)^p m_t^(1-p)(1-c_t).

This is the normalized old linear potential Q/a from OCL, with its
power parameter denoted b here to distinguish it from the fixed
oscillation amplitude a=1/8. At the cluster scales, dominated
convergence gives

    Q_p(t_j)->S+A_p(P_j)(1-cbar_j),
    S=integral(1-c)dmu,
    A_p(P)=(1+P)^p P^(1-p)-P.                      (OHO5)

The inner cluster has observed ratio n/m=1/P_j; every separated outer
atom has ratio zero. The domination needed for the limit follows
from the fixed-N cap n/m<=2^N and bounded c. It may equivalently be
checked by sampling each of the finitely many old/new Gaussian
components separately.

Now choose b=c_*/(N log2), with fixed c_*>0 and N large enough that
b<1. Put u=-log P. Then

    A_p(P)=(1+P) exp(b log(1+1/P))-P,
    0<=dA_p/du
       =b exp(b log(1+1/P))
                       -P[exp(b log(1+1/P))-1]
       <=b exp(b log(1+1/P)).                      (OHO6)

The lower bound uses `P log(1+1/P)<=1` and
`exp(z)-1<=z exp(z)`. On P in [2^(-N),1], the exponential is bounded
by a constant depending only on c_*. Consecutive A_p(P_j) therefore
differ by at most C_(c_*)b, while A_p(P_j)>=1. The alternating factor
1-cbar_j changes by 2a at each step. For sufficiently large N the
limits in OHO5 differ consecutively by at least a. Taking L sufficiently
large afterwards proves

    integral_(t_0)^1 |Q_p'(t)|dt>=c N.              (OHO7)

Thus even the capped near-log regime b log(cap)=c_* does not give
a mass-only variation bound for the NORMALIZED old linear potential.
Its unnormalized b Q_p has only an O(bN) lower bound, which is
consistent with the normalization warning in PCH/OCL.

## OHO4. Fixed rational velocity observation and exact limitation

Embed these priors as products on phase space with any common
probability velocity prior eta. Apply the repository's fixed p_R
velocity observation. Then all three densities have the same
velocity factor f_R=p_R*eta. Applying only the displayed spatial
Gaussian heat leaves

    m(x,v)=m_t(x)f_R(v),
    n(x,v)=n_t(x)f_R(v),
    g(x,v)=g_t(x)f_R(v).

Every potential above integrates to the same scalar spatial value
because integral f_R=1. Therefore the construction does not require
velocity features below R, does not contradict rational velocity
score bounds, and is compatible with an additional fixed common
velocity Gaussian if desired.

The example is static. It does not supply an actual chronological
coefficient field/kinetic law, a nonzero physical velocity coefficient
cross term, or a counterexample to a signed scale-difference telescope.
A signed integral of q' still telescopes to its bounded endpoints.
It specifically shows that replacing the required signed geometric
identity by an ABSOLUTE heat-variation bound depending only on masses
and coefficient range cannot work. Any use of the old potential must
retain a genuine cancellation, a favorable sign, or further actual-law
structure.
