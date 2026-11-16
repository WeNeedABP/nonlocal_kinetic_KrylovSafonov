# A time-frequency gain for one fixed spatial product carrier

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **FTC26**, version 1.
Status: complete conditional linear-map estimate; independent audit requested.
Dimension one. The spatial source carrier is FIXED in physical time.
An arbitrary moving actual parent measure does not satisfy this premise.

DPF26 uses spatial Frostman information but allows arbitrary time-dependent
spatial source measures. Here a different premise permits a second
averaging step: time Plancherel and a Schur estimate in the transport
frequency. No spatial Frostman exponent is needed. For sigma<1 the
result has a positive spatial Sobolev gain even for an atomic fixed
spatial carrier.

## 1. Exact source and conclusion

Fix 0<sigma<2, a0>0 and a physical source interval [0,H].
Let mu be ONE finite positive spatial measure, independent of time,
and let eta be a bounded probability density on R. In particular
eta belongs to L2. Let

    |a(s,x,v,w)|<=M,      a(s,x,v,w)=a(s,x,v,-w),

with arbitrary measurable dependence on the displayed variables.
Extend a by zero outside [0,H] in s. Keep the literal forcing

    B_s(dx,dv)=mu(dx)eta(v)dv,     0<s<H.

Use DPF26's constant kinetic stable semigroup S_h, with backward
generator v partial_x+a0 L_0 and normalized symbol -|zeta|^sigma.
Define

    F(t,dx)=proj_x int_0^t S_(t-s)^* L_(a_s)^* B_s ds,
    0<t<H.                                             (FTC1)

For a spatial block N<=|k|<2N, N>=2,

    ||P_N F||_(L2((0,H) times R))
       <=C M sqrt(H) mu(1) (||eta||_infinity+||eta||_2)
           N^[(sigma-1)/(2(1+sigma))] sqrt(log(eN)).
                                                          (FTC2)

Constants depend on sigma,a0 and the fixed age partition, not on
derivatives of a, its physical mark complexity, or any physical
mark cutoff.

Consequently, if 0<sigma<1, then for every

    0<=alpha<(1-sigma)/(2(1+sigma)),

F belongs to L2_t H_x^alpha, with its norm bounded by the structural
coefficient in FTC2 and the elementary low-frequency source bound.
At sigma=1 the estimate is only O(sqrt(log N)) per block. At
sigma>1 it has the displayed positive block growth. No endpoint
summation or positive regularity is asserted in those cases.

A source B_s=r(s,x)mu(dx)eta(v)dv with |r|<=R is also allowed,
by absorbing r into the coefficient and replacing M by MR.
This is a FIXED-carrier domination premise, not a conclusion
about actual kinetic source marginals.

## 2. A uniform time-frequency Schur estimate

First fix one spatial point x and one physical mark w. Put

    f_(x,w)(s,v)=a(s,x,v,w)eta(v)1_[0,H](s).

Its time transform satisfies, for almost every v,

    int |fhat_(x,w)(omega,v)|^2 d omega
                             <=C H M^2 eta(v)^2.          (FTC3)

For b>0 and any real shift c, consider a kernel obeying

    |K_(k,b)(lambda)|
       <=C b E_b (1+b|lambda|)^(-L),    L>1,

on N<=|k|<2N, with E_b independent of omega,k,v.
The corresponding operator is

    T_c f(omega,k)=int K_(k,b)(omega+k(v+c))
                              fhat(omega,v)dv.

A row integral in v has bound C E_b/N. After weighted
Cauchy--Schwarz, the column integral in k obeys

    int_(N<=|k|<2N) b(1+b|omega+k(v+c)|)^(-L)dk
                       <=C min(Nb,1/|v+c|).             (FTC4)

At v+c=0 the right side means C Nb. Both frequency signs
are included. Thus, using FTC3,

    ||T_c f||_2^2
       <=C E_b^2 H M^2 N^(-1)
            int eta(v)^2 min(Nb,1/|v+c|)dv.             (FTC5)

The bound is uniform in the shift c. If Nb<=1, the integral
is at most Nb||eta||_2^2. If Nb>1, split at distances
1/(Nb) and 1 from -c. The inner interval contributes at
most 2||eta||_infinity^2, the middle annulus at most
C||eta||_infinity^2 log(Nb), and the exterior at most
||eta||_2^2. Therefore

    ||T_c f||_2
       <=C E_b M sqrt(H)(||eta||_infinity+||eta||_2)
                 L(N,b),

    L(N,b)=sqrt(b),                       Nb<=1,
    L(N,b)=N^(-1/2)sqrt(1+log(Nb)),        Nb>1.         (FTC6)

No regularity of f in time or velocity is used. Crucially,
fhat is the SAME function of (omega,v) while k varies.
That condition will fail for an arbitrary moving spatial source.

## 3. The exact kinetic age kernel and all physical marks

Choose a fixed smooth partition of positive ages by functions
chi(h/b), supported where b/2<=h<=2b. For one age band put

    A_k(h)=chi(h/b)
          exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)],
    K_(k,b)(lambda)=int_0^infinity A_k(h)e^(-i lambda h)dh,
    D=N^sigma b^(1+sigma).

After time Fourier transformation, the exact mark contribution
at a fixed source point has kernel

    (1/2)K_(k,b)(omega+k(v+w))
      +(1/2)K_(k,b)(omega+k(v-w))
                       -K_(k,b)(omega+kv).                 (FTC7)

This follows directly from DPF4's multiplier cos(hkw)-1.
The time transform is legitimate first at finite mark annulus
and one age band; the source is supported in [0,H].

Ordinary integration by parts in h gives, for every fixed L,

    |K_(k,b)(lambda)|
       <=C_L b exp(-cD)(1+b|lambda|)^(-L),

    |partial_lambda^2 K_(k,b)(lambda)|
       <=C_L b^3 exp(-cD)(1+b|lambda|)^(-L).          (FTC8)

To verify uniformity in D, each h derivative of A_k is bounded
in L1 by b^(1-j) times a fixed polynomial in D times exp(-c_0D).
Absorb that polynomial into exp(-cD). The compact smooth age
partition removes all endpoint terms.

For |w|<=1/(Nb), Taylor's formula in lambda in FTC7 and FTC8
give the SAME kernel majorant with an additional factor
C(Nb|w|)^2 and shift c=0. The intermediate shift has b|kw|<=2,
so it changes the polynomial decay bound by a fixed constant.
For |w|>1/(Nb), estimate the three terms separately by FTC6
with shifts c=w,-w,0. All these shift constants are uniform.

Minkowski in the full stable physical mark then costs exactly

    int_(|w|<=1/(Nb)) (Nb|w|)^2 nu_sigma(dw)
       +int_(|w|>1/(Nb)) nu_sigma(dw)
                            =C_sigma (Nb)^sigma.           (FTC9)

Thus the COMPLETE band, at one fixed spatial point, has bound

    C M sqrt(H)(||eta||_infinity+||eta||_2)
          (Nb)^sigma exp(-cD)L(N,b).                     (FTC10)

All physical receiving tails are retained. The row may depend
arbitrarily on w; each fixed-mark estimate precedes Minkowski.

For the fixed spatial measure mu, the exact Fourier contribution
is the integral of these point-source contributions multiplied
by exp(-ikx). That factor is independent of time frequency and
has modulus one. Minkowski in mu multiplies FTC10 by mu(1).
The argument requires no spatial density or Frostman bound.

## 4. Summing the ages

Let b_N=N^(-sigma/(1+sigma)), so N b_N=N^(1/(1+sigma))>1.
For b around b_N, FTC10 has scale

    N^sigma b_N^sigma N^(-1/2)sqrt(log(eN))
       =N^[(sigma-1)/(2(1+sigma))]sqrt(log(eN)).     (FTC11)

For dyadic b between 1/N and b_N, the positive power b^sigma
makes the sum bounded by the same quantity. For b>b_N,
exp[-c(b/b_N)^(1+sigma)] pays the sum, including the mild
logarithm. For b<=1/N, the sum is at most

    C sum (Nb)^sigma sqrt(b)<=C N^(-1/2),

which is no larger than FTC11. This proves FTC2.

The norms may first be taken over all output time after
extending the source by zero. They then bound their restriction
to (0,H). The low-frequency norm on this finite output strip
follows from DPF4's elementary absolute estimate and mu(1)H.
The strict weighted dyadic square sum proves the stated
Sobolev range when sigma<1.

At fixed t,k, DPF4's whole-mark integrand is dominated after
mark integration by C M |hk|^sigma mu(1), and h<=H. Thus
finite mark annuli converge to the full Fourier map.
The estimates are uniform before that passage; Fatou retains
FTC2 and the strict Sobolev bounds. No coefficient derivative
is used to remove the physical cutoff.

## 5. Why a moving native parent is not covered

For a general source mu_s=delta_(X_s), its source phase is
exp[-ikX_s]. The transformed input would be

    fhat_k(omega,v)
       =int exp[-i omega s-ikX_s]a(s,X_s,v,w)eta(v)ds.

It depends on the SAME frequency k that is integrated in the
column Schur bound FTC4. One cannot first integrate k and
then apply FTC3 to a common fhat. A uniform separate
Plancherel bound for each k is insufficient for FTC5.

Even an actual pathwise Lipschitz bound on X_s does not
justify this exchange. A legal extension would need a new
oscillatory estimate using its true source-time geometry,
or a proved fixed-spatial-carrier domination. This note
assumes neither for the native source family.

Similarly, a conditional product reset gives independence
of the RECEIVING velocity at its birth; it does not make
the whole future coefficient independent of that velocity.
No old-prior or actual-propagator replacement is hidden in FTC1.

## Provenance and relation to the existing estimates

- DPF26 v1, 1edf8332b697796585f76f4aadda2016e786e186,
  provides the exact same constant-reference Duhamel formula.
  Its arbitrary moving-source Frostman theorem is a different
  interface and is not superseded by FTC.
- PRA26 v2, c39f0b41e5cdef92b58a28e7cc2cdd0c39217514,
  distinguishes one product birth from actual future chronology.
- PFC v2, 39a3baa2c6322da24ab522acdcb4b3312ed6f5dc,
  uses a different dx-times-singular-velocity mixed carrier.
- PTS26 v1, ffaf5a2850ba3231a2c8ad30ce0dc488b2dbbbaf,
  saturates DPF at beta=1 with time-focused labels. FTC does
  not contradict it: (1-sigma)/(2(1+sigma)) is smaller than
  PTS's excluded threshold 1/(2(1+sigma)).

The new conditional estimate is the time-frequency Schur calculation
FTC3--10 and its fixed-spatial-carrier consequence. It awaits a separate
written review before any checked-status claim.
