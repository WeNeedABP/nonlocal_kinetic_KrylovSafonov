# Independent audit of one-hot parameter derivatives and conditional entropies

Date: 24 November 2026 UTC. Auditor: /root/current_transfer.
Audit target: PKD38,
notes/reserve_one_hot_parameter_derivatives_and_noise_entropy.md,
exact blob **9f06ff6f2bf7212fd538c4f03fc50f2335a59066**.
Verdict: **NO_GAP_FOUND** in its stated algebraic and positive-band
parameter-differentiation scopes. No annealing/current closure is audited
or inferred. The entire target and its GEM38 dependency were read.

## 1. Sources and conventions checked

The target uses GEM38,
reserve_one_hot_gap_entropy_and_influence_moments.md,
89dda5e0947580561628fca950defa862ca0d020, and WCM38,
transfer_weighted_carrier_moreau_exact_current_and_law.md,
907571e07a7901c9c772233e6f7481659d82c686. Both were read in full for
this audit. All decisions below are those of the same one-hot Moreau
problem, with actual source s=t0 b, t0=k/(k+1), c=1/t0, m=2/p.
The normalized output ratio R=K(b^m nu_i)/P differs from the actual
ratio by R_o=t0^m R. This distinction is retained in every derivative.
Empty slots can be omitted. A single nonempty tag has Z=0, b=1,
and every displayed entropy/derivative reduces to zero consistently.

## 2. Source tilt and its signed entropy

Stationarity is s+B_o s^(m-1)/k=1. Substituting
B_o=t0^(2-m)B and s=t0 b gives

    B b^(m-1)=k+1-kb,
    a=b^m B=(k+1)b-kb^2=b+k b(1-b).

Thus P1 is exact, including a-1=(1-b)(kb-1). With d=1-b and
GEM's integral d=Z/k, direct integration gives

    int(a-1)=(1-1/k)Z-k int d^2.

The negative part satisfies (1-a)_+<=d. Therefore its integral
is at most Z/k, while the positive-part integral is at most
Z-k int d^2<=Z. This independently proves P2--P3 and the total
absolute-variation bound without requiring pointwise a close to one.

For 0<a<=1, -a log a<=1-a. For 1<=a<=1+k, the derivative of
a log a is at most 1+log(1+k), so

a log a<=[1+log(1+k)](a-1).

These give P4--P5 with their signs intact. The generalized entropy
int(a log a-a+1) is consequently bounded by C Z log(e k).
All these quantities are finite for every finite prior at fixed p,k.
In particular no hidden moment of the source location is used.

## 3. The two conditional entropies are genuinely different

For slot i the tilted joint measure is

    dN_i=nu_i(dz)K(y-z)b_i^m R_i^(p-1)dy.

Its source marginal is a_i nu_i and output marginal is P g_i,
where g_i=R_i^p. At fixed output its reference is the FULL tagged
base posterior, with equal-mass joint measure

    g_i(y)K(y-z)nu(dz)dy.

The density on the active tag is b_i^m/R_i. Thus the conditional
source entropy is exactly

    T_source=E/p+(2/p)int a log b,
    E=sum_i int P g_i(-log g_i).

Its nonnegativity is ordinary conditional relative entropy. Its
second summand is nonpositive; hence 0<=T_source<=E/p.
There is also a direct finiteness check independent of an entropy
subtraction: a<=(k+1)b and sup_(0<b<=1)(-b log b)=1/e imply
int a(-log b)<=C_k M. Also E<=2M/e. The target's truncation
justification is therefore legitimate and does not hide infinity
minus infinity.

For conditional OUTPUT/NOISE entropy, compare N_i instead with
a_i nu_i K. The log density is (p-1)log R_i-log B_i, giving

    D_noise=(1-p)E/p-int a log B.

Since log B=log a-m log b, the exact relation is

    D_noise=T_source-E-int a log a.

This verifies P7--P9 independently, including the entire tag
probability in T_source. From the signed lower bound
int a log a>=-Z/k, and E>=0, one obtains

    D_noise<=T_source+Z/k.

Thus P10 has the correct sign and no additive mass/clock term.
Neither conditional entropy describes a new evolved physical law.

## 4. The power derivative includes the moving exponent

Freeze the original source s, covariance, k and prior when taking
the explicit p derivative. Since m=2/p,

    partial_p K(s^m nu_i)=-(2/p^2)K(s^m log s nu_i).

Consequently the derivative of the power objective is the integral
of P R_o^p times

    log R_o-m E_col[log s].

The logarithmic factors t0 cancel exactly because
s^m/R_o=b^m/R. The output mass factor is t0^2, so the derivative
is -t0^2 T_source. The fidelity term has no explicit p dependence
at fixed k; multiplying by c=1/t0 yields

    -partial_p Q_car=-partial_p Z=t0 T_source.

This verifies P11--P12. In particular a power variation p'<0
has favorable contribution -t0 p' T_source at FIXED covariance.
No sign is assigned here to a simultaneous covariance variation.

The target restricts differentiation to compact tagged supports,
positive color masses, a positive covariance band, and local p,k
ranges bounded away from zero. On source compacts the canonical
active decisions are then bounded away from zero; Gaussian lower
bounds from positive colored mass dominate the backprojections
and their parameter derivatives. Source uniqueness and continuity
allow the usual two-sided envelope comparison, without requiring
a derivative of the minimizing source. These are adequate scoped
hypotheses. No singular-p differentiability theorem is asserted.

## 5. The penalty derivative retains normalization

Write N for the total original power value and L=int(1-s)^2.
Since Q=(1+1/k)(N+kL), explicit differentiation at the optimizer gives

    partial_k Q=L-N/k^2.

Stationarity integrated against s gives N=k int s(1-s). Therefore

    partial_k Z=int(1-s)[1-(1+1/k)s]
               =int(1-s)(1-b).

Using 1-s=1/(k+1)+t0(1-b) proves

    partial_k Z=Z/[k(k+1)]+t0 int(1-b)^2.

The latter square is between zero and int(1-b)=Z/k. Hence
Z/[k(k+1)]<=partial_k Z<=Z/k exactly as P13--P14 state.
Omitting the derivative of c would give a different answer; the
target correctly retains it.

## 6. Scope of the time-dependent statement

P15 is only the chain-rule parameter contribution at fixed actual
prior/covariance, to be added to the independently established
physical, covariance, material and death terms. Its stated distinction
between an actual stopped one-hot carrier and WCM's algebraic carrier
is essential and correct. In the latter, the full native material
and receiving-weight terms remain.

If Gamma=p Sigma, the total covariance derivative has BOTH p Sigma'
and p' Sigma. A decreasing p adds an unfavorable Gaussian term from
the latter; the favorable power derivative does not authorize dropping
it. Likewise the fine endpoint and true receiver-located deaths have
their own costs. The target explicitly leaves those obligations and
the full rough-row entropy comparison open.

No correction is requested. The precise audited outputs are P1--P14
and the conditional chain-rule bookkeeping P15, in the stated scope.
