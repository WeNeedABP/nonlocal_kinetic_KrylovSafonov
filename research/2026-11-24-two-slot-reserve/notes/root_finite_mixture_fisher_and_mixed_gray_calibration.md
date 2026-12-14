# Finite Gaussian mixtures and the mixed-power gray Fisher

Date: 24 November 2026 UTC. Author: `/root`.
Identifier: **FMF38**, version 1.
Status: proved finite-mixture auxiliary estimate; independent audit requested.
This is a calibration of the mixed-power proposal, not a general current
inequality or a new theorem about the original kinetic equation.

## 1. Exact estimate

Let Gamma be a positive definite n by n matrix, let L be an n by d matrix,
and let K_Gamma be the normalized Gaussian with covariance Gamma. Fix
finitely many distinct source points z_i, positive weights w_i, and
nonnegative numbers s_i, for i=1,...,N. Their total weight may be any
finite M. Fix 0<r<1 and set m=2/r. Write

    K_i(y)=K_Gamma(y-z_i),
    P(y)=sum_i w_i K_i(y),
    A(y)=sum_i w_i s_i^m K_i(y),  R=A/P,
    V_r=r(1-r) int P R^r |L^T grad log R|^2 dy.

If all s_i vanish, define V_r=0. Otherwise A and P are strictly positive.
Then the following finite, explicit upper bound holds:

    V_r <= r(1-r) sum_(i,j)
       s_i^2 w_i^r w_j^(1-r)
       |L^T Gamma^(-1)(z_i-z_j)|^2
       exp[-r(1-r)(z_i-z_j)^T Gamma^(-1)(z_i-z_j)/2].       (1)

The diagonal terms are zero. No source stationarity, regularity of a
physical row, or source-receiver symmetry is used. The estimate is
homogeneous of degree one in the mass M.

## 2. Proof

Set A_i=w_i s_i^m K_i, omitting zero components. The colored posterior
rho_i=A_i/A gives the exact score identity

    L^T grad log(A/P)
       =sum_i rho_i L^T grad log(A_i/P).

By the convexity of the squared norm, followed by A>=A_i and r-1<0,

    A^r |L^T grad log(A/P)|^2
       <=sum_i A_i A^(r-1)|L^T grad log(A_i/P)|^2
       <=sum_i A_i^r |L^T grad log(A_i/P)|^2.             (2)

Now use the base posterior theta_j=w_j K_j/P. Since all Gaussian
components have the same covariance,

    L^T grad log(A_i/P)
       =sum_j theta_j L^T Gamma^(-1)(z_i-z_j).

A second application of convexity bounds its squared norm by the
theta-weighted sum of the squared displayed vectors. Moreover,

    P^(1-r) theta_j = w_j K_j P^(-r)
                    <=(w_j K_j)^(1-r).                (3)

Multiplying (2) by P^(1-r), applying (3), and integrating therefore gives

    int P R^r |L^T grad log R|^2
       <=sum_(i,j) s_i^2 w_i^r w_j^(1-r)
          |L^T Gamma^(-1)(z_i-z_j)|^2
          int K_i^r K_j^(1-r).

Completing the square in the Gaussian exponent evaluates the last
integral exactly as

    int K_i^r K_j^(1-r)
       =exp[-r(1-r)(z_i-z_j)^T Gamma^(-1)(z_i-z_j)/2].

Multiplication by r(1-r) proves (1). Every inequality is pointwise
before integration; there is no exchange with a singular jump integral.

## 3. Two-source mixed-power consequence

Take a probability prior on two fixed source points z_0=0 and z_1=a,
where a is nonzero, and Gamma=p I. Let k=p^(-a0), 0<a0<1, and set
r=pk. For sufficiently small p, r<=1/2. Suppose 0<=s_i<=B. Since
w_i^r w_j^(1-r)<=1, (1) implies

    V_(pk) <= C (k/p) B^2 exp(-c k),
    p V_(pk) <= C k B^2 exp(-c k),                    (4)

where c>0 depends only on the fixed displacement, and C also depends
on L. The estimate remains true when one component is identically
zero. We do not require a lower bound on a source weight, so the
rare weight 1/k and common weight 1-1/k are allowed.

For an actual quadratic-envelope source optimum with native amplitudes
b_i, its stationarity equation is

    s_i+(B_i/k)s_i^(m-1)=b_i,   B_i>0.

Hence 0<=s_i<=b_i and (4) applies with B=max_i b_i. In the NPS38
relabeling in which the added gray coordinate has source values

    sqrt(delta^2+epsilon)/sqrt(1+epsilon),
    sqrt(epsilon)/sqrt(1+epsilon),

we may take B^2=(delta^2+epsilon)/(1+epsilon). Thus its gray Fisher
with exponent pk is exponentially small on the k scale, rather than
of order delta^2/p as it is for the equal exponent p. This statement
concerns the actual optimized values because the bound is uniform
over every permissible choice of those values.

If the gray coordinate is instead near one at both source points,
B<=1 and the same exponential conclusion still holds. The original
color with exponent p only receives the weaker bound C B^2/p from
(1), consistent with the established rare-color obstruction.

## 4. Scope and remaining obligation

The separation in (4) is fixed before p tends to zero. For source
separation of order k^(-1/2), the exponential factor is not small.
The finite sum in (1) also does not provide a uniform estimate for
arbitrary priors by atomic approximation: the off-diagonal sum can
grow with the number and clustering of atoms. No such passage is
claimed.

MGC38 independently pays the gray copy for general priors using the
mass-sensitive reverse-Holder estimate MSB38. The present lemma only
explains why the specific added-gray Fisher obstruction from NPS38
does not survive the change of exponent. It does not estimate the
remaining original-color current, any rough-row covariance, or an
actual native temporal history. Those remain separate obligations.

The unrestricted exact Hölder target remains open.
