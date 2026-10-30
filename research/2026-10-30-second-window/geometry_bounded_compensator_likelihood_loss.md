# A bounded compensator does not pay an unbounded likelihood at sharp order

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: exact auxiliary count-model diagnostic. It is not a kinetic
law or a counterexample to the authoritative Holder problem.

This tests the proposal to replace FPS's bounded likelihood barriers
by high moments or exponential tails of the tagged compensator. Even
a PATHWISE bounded compensator, with every exponential moment increment
of order alpha, does not preserve its O(alpha) expectation under one
fixed finite-rate likelihood with all finite moments.

## BCL1. A fixed-rate family with exact endpoint normalization

Let N be a counting process on [0,1]. The original rate is k=1,
the tagged reference rate is l=1/2, and the comparison rate is m=2.
For an integer threshold K tending to infinity, put

    u_K(t,n)=P(Poisson(1-t)>=K-n),
    epsilon_K=P(Poisson(1)>=K),
    alpha_K=epsilon_K/(1-epsilon_K),
    U_K(t,n)=(u_K(t,n)-epsilon_K)/(1-epsilon_K).

Start the low branch at n=0. Then U_K(0,0)=0, and its full range
is [-alpha_K,1] under EVERY counting path. The original rate-one
law makes U_K(t,N_t) a bounded martingale. Write

    Delta U_K(t,n)=U_K(t,n+1)-U_K(t,n)>=0.

The original backward equation is partial_t U_K=-Delta U_K.
The high branch can be adjoined with any fixed positive mass, starting
at n=K with U identically one. It contributes zero to all calculations.

## BCL2. The reference compensator is bounded and exponentially integrable

Under the reference rate l=1/2,

    U_K(t,N_t)=M_t-A_t,
    A_t=(1/2)integral_0^t Delta U_K(r,N_r)dr.

For all sufficiently large K, Delta U_K<=1/(1-epsilon_K)<=2, so

    0<=A_1<=1 PATHWISE.

Taking the endpoint expectation gives

    E_l A_1
       =[epsilon_K-P(Poisson(1/2)>=K)]/(1-epsilon_K)
       <=alpha_K.

The ratio of the two Poisson tails tends to zero, hence
E_l A_1 is asymptotic to alpha_K. Consequently, for every c>0,

    E_l[exp(c A_1)-1]<=(exp(c)-1)E_l A_1=O_c(alpha_K),
    E_l A_1^p<=E_l A_1<=alpha_K, p>=1.                  (BCL1)

These bounds are stronger than a uniform exponential-tail estimate.

## BCL3. A fixed likelihood still amplifies the sharp cost without bound

The change from rate l=1/2 to rate m=2 has terminal likelihood

    Z_1=exp(-3/2)4^(N_1)

under the reference law. It is independent of K and has all finite
moments. Under the comparison rate,

    E_m U_K(1,N_1)
       =[P(Poisson(2)>=K)-epsilon_K]/(1-epsilon_K).

Since the comparison drift of U is (m-k)Delta U=Delta U,

    E_m A_1=(1/2)E_m U_K(1,N_1).

Therefore

    E_m A_1/alpha_K
       =(1/2)[P(Poisson(2)>=K)/P(Poisson(1)>=K)-1]
       ~exp(-1)2^(K-1) ->infinity.                     (BCL2)

The Poisson asymptotic used here is elementary: for fixed c>0,
the tail beyond K equals exp(-c)c^K/K! times 1+O_c(1/K), because
successive summand ratios are at most c/(K+1).

Thus even BCL1 plus a fixed likelihood with all finite moments does
not imply E_l[Z_1 A_1]<=C alpha_K with C independent of K. A Holder
inequality can lose only a small power if its exponent varies, but
that is not the exact O(alpha) budget needed by the fixed-noise sharp
classifier. Stopping the likelihood at a fixed barrier supplies the
missing L-infinity bound; removing that stop requires new joint
information about the likelihood and the compensator.

## Scope

The model records both signs of a mark as the same counter increment,
so it does not satisfy physical kinetic increment geometry or the
complete ancient sharp spatial modulus. It establishes only that
stronger compensator moments, by themselves, cannot justify the
suggested sharp-order likelihood transfer. FPS's fixed-family
construction remains valid because it keeps its likelihood barriers
fixed before alpha tends to zero.
