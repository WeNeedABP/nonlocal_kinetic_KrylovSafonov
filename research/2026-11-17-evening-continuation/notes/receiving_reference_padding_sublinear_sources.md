# Positive reference padding pays sublinear observed sources

Date: 2026-11-17 UTC. Author: /root/receiving_exit.
Identifier: **RPS28**, version 1.
Status: written auxiliary regularization and source theorem; independent
audit requested. The unrestricted target and common-flow alignment remain open.

## 1. Exact weighted affinity and the padded same-prior arrays

Fix n=2d, a structural 0<p<1, and a=p/2. Let

    rho(y)=c_m(1+|y|^2)^(-m),       m>n/2,
    w(y)=rho(y)^(1-p).

rho is a fixed smooth positive probability in FREE phase coordinates.
Its logarithmic Hessian has a structural lower bound. The parameter m,
the finite physical-time strip and a fixed covariance upper bound
C<=C_max are part of the declared auxiliary parameters.

For Gaussian observation kernel g_(2C), take actual original colored
priors mu_i, or the live-label priors mu_1=F mu and mu_0=(1-F)mu
of LLS28. In either case mu_0+mu_1=mu and mass(mu)<=1. Define

    P_i=mu_i*g_(2C),        P=P_0+P_1,
    R_C=rho*g_(2C),        T=P+R_C,
    P_i^epsilon=P_i+epsilon T,       0<epsilon<=1.        (RPS1)

This is the literal Gaussian convolution of the positive prior

    mu_i^epsilon=mu_i+epsilon(mu+rho dy).

It is an auxiliary augmentation of the observed arrays, not replacement
of the original physical paths, original row, true exit or original bit.
Its additional reference density and its entire compensating source
are retained below.

Let

    E_epsilon(C)=int w (P_0^epsilon P_1^epsilon)^a dy,
    E_0(C)=int w(P_0P_1)^a dy.                           (RPS2)

The central uniform bound is

    ||partial_(P_i^epsilon) E_epsilon||_infinity
                    <=C epsilon^(a-1),  i=0,1,          (RPS3)

where the derivative means the pointwise color first variation.
It is independent of the observation's minimum covariance eigenvalue.

## 2. Why the reference removes both singularities

For every C<=C_max,

    R_C(y)>=c rho(y),                                   (RPS4)

with c>0 depending only on n,m,C_max. To prove this, if G has covariance
2C, choose a structural radius R such that P(|G|<=R)>=1/2, using its
uniform second moment. On that event,

    rho(y-G)>= [2(1+R^2)]^(-m) rho(y).

This proves RPS4 even if C approaches a singular covariance.

Since P_i<=P<=T,

    epsilon T<=P_i^epsilon<=(1+epsilon)T,
    w T^(p-1)=(rho/T)^(1-p)<=C.                        (RPS5)

The exact first variation is

    g_i^epsilon
       =a w (P_i^epsilon)^(a-1)(P_(1-i)^epsilon)^a.

Use the lower bound in RPS5 for the negative exponent a-1, the upper
bound for the positive exponent a, and the last part of RPS5. This gives

    0<=g_i^epsilon<=C epsilon^(a-1),

proving RPS3. Padding only by epsilon P would bound the posterior
fractions but would leave w P^(p-1) unbounded at small total density.
Padding only by epsilon R_C would leave the opposite color/total
ratio unbounded. Their sum is the reason the bound is uniform.

For reference, the pointwise weighted Hessian obeys

    |w R_ij(P^epsilon)|<=C epsilon^(a-2)/T,
    R(x_0,x_1)=(x_0x_1)^a.                             (RPS6)

For the mixed Hessian entry one obtains epsilon^(2a-2)/T, which
is smaller than the stated bound because 0<a<1 and epsilon<=1.

## 3. Full physical reference compensation

Work in free coordinates and let L_s=(-s Id,Id)^T. The underlying
uncolored law is the conservative full continuation, or a fixed-mass
original initial cohort; no new gray killing is introduced. The actual
full increment-even row q_s(w) lies in its DECLARED interval
[lambda,Lambda]. Here these symbols denote the actual row bounds: for
CPB they are lambda_original/2 and Lambda_original+lambda_original/2.
Any WFD restriction on p uses that actual interval. All are structural
functions of the fixed target tuple.
All retained histories remain in the sender prior.

For each physical mark, use the nominal reference multiplier q_ref=lambda.
The padded observed coefficient numerator is exactly

    N_(i,w)^epsilon
       =N_(i,w)+epsilon[N_(0,w)+N_(1,w)+lambda R_C],
    N_(i,w)=(q_s(.,w)mu_i)*g_(2C).                     (RPS7)

Consequently,

    lambda P_i^epsilon<=N_(i,w)^epsilon<=Lambda P_i^epsilon.

Thus the WFD pointwise algebra applies to these positive arrays with
the SAME structural ellipticity interval. No regularity of q in its
base point or its mark is introduced.

The reference rho is static in free phase coordinates. Its actual
physical derivative is zero. Its NOMINAL original stable generator is

    G_s rho
       =lambda int [rho(.-L_s w)+rho(.+L_s w)-2rho]/2
                                               nu(dw), (RPS8)

where nu(dw)=|w|^(-d-sigma)dw. Therefore each padded color carries the
explicit compensating source

    -epsilon (G_s rho)*g_(2C).                         (RPS9)

It is incorrect to add the reference as if it solved that physical
equation without RPS9.

The full source has a covariance-uniform L1 bound

    ||G_s rho||_1<=C,       0<=s<=H.                    (RPS10)

Indeed rho and its first two derivatives are in L1, so the paired
translation difference has L1 norm at most
C min(|L_s w|^2,1). Its integral against the ENTIRE stable measure
is finite; ||L_s|| is bounded on the strip. Move the translations
onto rho BEFORE Gaussian convolution, then use L1 contraction.
This retains every large receiver and does not require a pointwise
bound for (G_s rho)/rho.

Pairing both sources RPS9 with RPS3 costs at most

    C epsilon^a H.                                    (RPS11)

In physical coordinates the reference is pulled back by free transport,
so its transported weight/time derivative cancels exactly. RPS8--11
are written in free coordinates to keep that convention explicit.

## 4. Exact live-label source payment

For the live-label pair, the original extra sources are the opposite
A and jump product sources in LLS6. Adding epsilon mu to both colors
adds no new live-label source because mu=mu_0+mu_1 and those two
sources cancel exactly. The reference contribution is precisely RPS9.

Apply LLS's exact weak product identity to the padded functional.
Its A contribution is

    E[(O_C^*(g_1^epsilon-g_0^epsilon))(Z_(s-))dA_s],

and its physical jump product source is

    E int D_s(w)
      Delta[O_C^*(g_1^epsilon-g_0^epsilon)](Z_(s-),w)
                                         q_s(w)nu(dw)ds. (RPS12)

The color-gradient difference is bounded by C epsilon^(a-1).
Gaussian back-projection therefore gives its increment bound
C epsilon^(a-1) min(1,kappa_s|w|), with

    kappa_s=||(2C_s)^(-1/2)L_s||.

This is exactly the SAME padded prior and SAME posterior functional,
not a posterior refit after estimating its source.

Put K=int kappa_s^sigma ds and suppose Delta K<=1. With the native
NFI28 hypotheses, RPS11--12 give the complete extra source payment

    C epsilon^a
      +C epsilon^(a-1) Psi_sigma(Delta,K),              (RPS13)

where

    Psi_sigma(Delta,K)=Delta+(Delta K)^(1/sigma),          sigma>1,
      =Delta+Delta K log(e/(Delta K)),                    sigma=1,
      =Delta(1+K),                                      sigma<1.

The rough LLS bound Delta+sqrt(Delta K) can be used instead without
NFI's extra clipped-curvature input. All actual CPB stopping errors
are retained in Delta and removed in their fixed-alpha order.

This proves a positive-power native source payment after choosing
epsilon as a suitable power of alpha. For example, on a declared
family K<=C Z, Z=alpha^(-b), with fixed b<1, let
gamma=1/max(1,sigma). Ignoring the harmless logarithm at sigma=1,
take epsilon=alpha^(gamma(1-b)). Then both terms in RPS13 are
bounded by a fixed logarithmic multiple of

    alpha^(a gamma(1-b)) ->0.                          (RPS14)

There is no hidden inverse Gaussian volume in this estimate.

## 5. OGQ's signed observed-generator residual is now a legal source

Use one fixed OGQ28 v2 mark partition for the ENTIRE declared
observation family. Let tau and epsilon_cell be its two tolerances,
and write rho_sigma(epsilon_cell) for OGQ4, not for the reference
probability rho above. To avoid a notational identification, abbreviate

    e_part=tau+rho_sigma(epsilon_cell).

The actual original law remains q. Its q_hat observed equation has
the literal signed residual. For the two padded colors, the reference
row lambda is represented exactly, while their mu parts have the
same original cell averages. OGQ13 therefore gives

    int sum_i ||E_i^part(s)||_1 ds <= C e_part K.        (RPS15)

The constant absorbs the padded actual mass factor 1+2epsilon.
All cell labels are those declared before the family; none is
reselected after a posterior or width is chosen.

The bounded FIRST variations RPS3 justify the source pairing:

    |int sum_i g_i^epsilon E_i^part|
          <= C epsilon^(a-1) e_part K.                (RPS16)

This upgrades OGQ's L1 residual to an actual sublinear-current
payment. The previous unpadded gradient obstruction is not ignored;
it is removed by the specific positive reference augmentation and
its paid compensator.

For a maximal log width Z>=2, choose

    epsilon=Z^(-u),           u>0,
    epsilon_cell=Z^(-r),      tau=rho_sigma(epsilon_cell),

and put a_sigma=min(1,sigma). If

    r a_sigma >1+u(1-a),                              (RPS17)

then RPS16 tends to zero as Z tends to infinity; at sigma=1 there
is one harmless extra log Z. The reference cost is Z^(-ua).
OGQ's number of cells remains polynomial:

    N<=C Z^(1+rd)

up to the stated logarithmic changes. This is the actual declared
partition complexity, not a fixed-rank theorem for the original q.

With Z=alpha^(-b), the native source also tends to zero whenever

    b < 1/[1+max(1,sigma) u(1-a)],                    (RPS18)

again with the sigma=1 logarithm retained. Thus fixed positive
u,r,b can satisfy all the SOURCE inequalities simultaneously.

No bound here absorbs an arbitrary later prefactor N^m.
If a common-flow construction has such a cost, it must be inserted
into RPS16--18 and checked again. Nor is an unknown finite-rank
regularity theorem's dependence on N supplied by this calculation.

## 6. Endpoint error and actual product-copy scope

Subadditivity of x^a for 0<a<1 gives, with T=P+R_C,

    0<=(P_0+epsilon T)^a(P_1+epsilon T)^a-(P_0P_1)^a
      <=epsilon^a T^a(P_0^a+P_1^a)+epsilon^(2a)T^(2a).

Generalized Holder with exponents a,a,1-p and int rho=1,
mass(T)<=2, mass(P_i)<=1, yields

    0<=E_epsilon-E_0<=C epsilon^a.                   (RPS19)

This is uniform over the whole covariance family. If E_0<=B^a
by WFD11, then

    E_epsilon<=B^a+C epsilon^a.                      (RPS20)

For k separately parameterized copies with k a>=1, all based
on the SAME original one-copy prior and covariances C_j<=C_max,
the ordinary original-color data-processing estimate gives
B_j<=B_max. Hence

    product_j E_(epsilon,j)
       <=C_k(B_max^(ka)+epsilon^(ka))
       <=C_k(B_max+epsilon).                         (RPS21)

This is a pointwise bound at the actual prior and may then be
integrated against its original physical-time/source weights.
It is not a power of an already averaged risk.

If the base colors use live F instead, LLS17 supplies
|B_F-B_I|<=Delta at each coordinate. Then the right side in
RPS21 becomes C_k(B_I,max+Delta+epsilon), where B_I,max is
defined using the SAME original immutable bit and one-copy
prior. This is an endpoint estimate only.

For time-varying live colored priors, coordinate-source product
rules must be written for the UNNORMALIZED positive arrays.
No evolving conditional-copy construction with fixed color
probabilities is assumed. Each factor E_epsilon has a uniform
structural upper bound, so a correctly written sum of coordinate
sources is at most a structural k-dependent multiple of the
one-coordinate payment RPS13 plus RPS16. Any additional
birth/mass normalization terms must remain if such a normalization
is actually introduced.

The coefficient potential
L_w^epsilon=int w sum_i N_i^epsilon R_i(P^epsilon)
still satisfies 0<=L_w^epsilon<=pLambda E_epsilon.
Thus its fine face is bounded by the same padded affinity.
This does not assert that its physical time derivative has no
moving-label term.

## 7. Positive-floor analytic benefit and remaining geometry

The regularization also makes the separated finite-floor physical
currents legal, rather than only their combined extended defect.

The E_epsilon first variations are bounded by RPS3. The potential's
first variations with respect to N_i are bounded by the same order,
and with respect to P_j are bounded by C epsilon^(a-2), using
RPS6 and N_i<=Lambda P_i^epsilon<=C Lambda T.
Thus Gaussian positive-floor L1 bounds on the physical and auxiliary
paired translated arrays control their separate pairings. At a fixed
positive floor the full stable mark integral is finite because
||J_(L,w)P_i||_1 and ||J_(L,w)N_i^w||_1 are bounded by a structural
floor-dependent constant times min(|w|^2,1). This supplies ordinary
finite integrals at that stage, without subtracting infinities.

It does not align the different q_w labels into one common auxiliary
flow. It does not pay covariance-domain sides, unknown Jacobians,
a normalization chosen after source conditioning, or derivatives of
a physically changing row label. Sending the floor to zero still
requires the actual complete integrated ledger and its established
uniform bounds. RPS13--21 pay specified sources and endpoints; they
do not supply the missing global current.

## Sources and version provenance

- LLS28 v2, receiving_live_label_gaussian_source_payment.md,
  blob 12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0.
- NFI28 v1, receiving_near_bit_first_difference_interpolation.md,
  blob 040f8c6b715545b29c935fd4468f87581242210e.
- WFD28 v1, product_weighted_finite_mark_sublinear_current.md,
  blob 545381dd1254d0f655763ce4c9d4eab0ecba59da.
- OGQ28 v2, root_observed_generator_logarithmic_mark_partition.md,
  blob 145d6b46de510e0bc0c8dd5dad341936d9149aab.
  Its signed residual, declared cells, three tolerance regimes and
  actual physical-law scope are used without modification.

The auxiliary reference is explicit, positive, common to both colors
and all Gaussian parameters. Its full physical compensation is paid.
The target problem, actual original law and original source records
remain unchanged.
