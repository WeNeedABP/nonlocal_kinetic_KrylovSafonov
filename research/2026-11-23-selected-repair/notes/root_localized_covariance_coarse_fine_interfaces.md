# Coarse and fine interfaces for an ambiguity-local covariance observable

Date: 23 November 2026. Author: `/root`.
Identifier: **LCF37**.
Status: **proved endpoint estimates and conditional closing criterion;
independent audit requested**. The complete current estimate stated as an
extra premise below has not been proved.

## 1. Exact native inputs and the new observable

Use the literal native caps and the exact NCF35 receiving geometry,
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, with its matching audit
`e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`. In particular, for any
opposite active source pair at the same calendar time,

    f_0(z_0)+f_1(z_1)>=b_* log(1/d_0(z_0,z_1))-C_*,
    b_*=c_phi/(2 log2)>0, C_*=2c_phi c_0,              (L1)

where d_0 is NCF's native same-time kinetic metric. Its proof includes
the fixed classical approximation errors and the original cap thresholds.
No new expansion in native alpha is used.

Use one actual source-feasible law mu_t, fixed before the independent
RTO future observer. Let D=min(f_0,f_1), and assume PGC's
`sup_t E D<=M`, with structural M. Fix the common buffer u and choose

    u_0<=L<=H/2,
    c=(H+f_0-f_1)/(2H),
    g_i=(1-(f_i+u)/L)_+^2,
    U=(1-c)(1-g_0)+c g_1.                             (L2)

Here c,U are bounded continuous phase fields in [0,1]. The cutoff-square
has the C1,1/full-jump interpretation described in HEB37. This is a NEW
functional and is not assigned the optimality of an older entropy.

For a positive convolution kernel k of mass m<=1, set p=k*mu and let
pi_y=k(y-z)mu(dz)/p(y) be its actual posterior. Define

    C_k(a,b)=int p(y) Cov_(pi_y)(a,b)dy,
    F_L,H(N,t)=C_(k_N)(c,U).                          (L3)

Both k_N=K_(Sigma_N) and the unnormalized corrected kernel
`k_N=K_(Sigma_N)exp(-gamma P_N)` are allowed. The latter is positive and
at most K_(Sigma_N). No normalization or posterior-law replacement is used.

## 2. Exact comparison with the active-label localized penalty

Let chi=0 on the color-zero active set and chi=1 on the color-one active
set, choosing either value on the common plateau. Then

    |c-chi|=D/(2H),
    U_sharp=(1-chi)(1-g_0)+chi g_1,
    |U-U_sharp|<=D/(2H).                              (L4)

The second inequality uses g_0+g_1<=1, which follows from disjoint cap
activity and L<H. The bounded bilinear covariance identity gives

    |C_k(c,U)-C_k(chi,U_sharp)|<=2m E D/H.             (L5)

Indeed each replacement changes E(ab)-E(a)E(b) by at most twice
the posterior mean absolute replacement error, since all fields are in
[0,1]. Integrating uses the exact marginal mu(dz)k(y-z)dy.

Write the ordered opposite-label posterior measure as

    dPi_01=p(y)dy pi_y(dz_0,chi=0)pi_y(dz_1,chi=1).

Its total mass is the actual binary variance risk J_k. The covariance
pair identity gives the exact formula

    C_k(chi,U_sharp)
      =int [g_0(z_0)+g_1(z_1)-1]dPi_01.               (L6)

Only posterior ambiguity is charged. In particular a region whose
posterior has one color contributes zero regardless of its gray height.
Equation L6 is an identity for this observable, not an asserted payment
of its complete time current.

## 3. The positive coarse value is retained

Since `1-(1-h/L)_+^2<=2h/L` for h>=0, the two submarginals of Pi_01
give

    C_k(chi,U_sharp)>=J_k-(2m/L)(E D+u).

Therefore

    F_L,H(N,t)>=J_k-(2m/L)(E D+u)-2m E D/H.           (L7)

At the native two-anchor entrance, the two active colors have fixed
positive masses and their normalized anchors lie in a structural compact.
The original coarse Gaussian risk has a structural positive average.
For the corrected kernel, the pointwise kernel comparison by
exp(-gamma sup P) and intersection with a bounded-potential event gives
the same conclusion; PAT37 gives a stronger relative comparison if used.
The dependence on fixed observer intensity and gamma is retained.

Consequently, for sufficiently large L and H, the annealed initial value
is at least one fixed c_0>0. The genuine future-buffer cost is O(u_0/L).
The native classical entrance errors are chosen after H and L, exactly
as in NCF. No covariance is retuned after choosing the law.

## 4. A uniform superalgebraic fine leakage estimate

If the integrand in L6 is positive, both g_i are positive. Moreover
`g_i<=1-(f_i+u)/L` on that active set, so

    g_0(z_0)+g_1(z_1)>1
                 implies f_0(z_0)+f_1(z_1)+2u<L.

Equation L1 then forces

    d_0(z_0,z_1)>=r_L,
    r_L=exp(-(L+C_*)/b_*).                            (L8)

The positive part of the integrand is at most one. Its negative part is
retained when defining F, but can be dropped for this upper bound.

Let tau=T-t in (0,1]. In the physical same-time chart, the actual capped
future covariance obeys the exact CFC bounds

    r_v^2=tau^(2/sigma)Q_N,
    r_x^2<=tau^(2+2/sigma)Q_N,

where the rescaled scalar Q_N has all fixed positive exponential moments.
For the actual two-slot posterior noises
`N_i=Sigma_N^(-1/2)(y-z_i)`, the one-slot marginals and k_N<=K_(Sigma_N)
give, conditional on N,

    int exp(c[|N_0|^2+|N_1|^2])dPi<=C_c, 0<c<1/4.    (L9)

No independence of the posterior noises is used: Cauchy--Schwarz and
their individual Gaussian marginal bounds suffice. Including Q_N and
averaging the observer gives a finite exponential moment for
`S=Q_N+|N_0|^2+|N_1|^2` under this possibly subprobability two-slot measure.

The velocity and position covariance bounds give

    d_0(z_0,z_1)<=C tau^(1/sigma)(1+S).                (L10)

For example the velocity difference is bounded by
tau^(1/sigma)sqrt(Q_N)(|N_0|+|N_1|); the snowflaked position difference
has the same tau factor and the smaller power 1/(1+sigma) of that
product. Both are bounded by C tau^(1/sigma)(1+S).
Markov's inequality with L9 and L8 proves

    E_N [C_(k_N)(chi,U_sharp)]
                   <=C exp(-c r_L tau^(-1/sigma)).      (L11)

All constants except the explicit r_L are independent of L,H, native
alpha and the classical stage. Combining L5 and L11 gives

    Fbar_L,H(t)<=2M/H+C exp(-c exp(-C_1 L)tau^(-1/sigma)),
    C_1=1/b_*.                                        (L12)

Fixed constants in r_L are absorbed into c. This is the fine upper bound
for the literal corrected or Gaussian posterior, not for an independent
physical pair. At each fixed L the second term is smaller than every
fixed power of tau.

## 5. Polynomial fine ages and a precise conditional closure

The following is a criterion, not a current theorem. Suppose one can
construct the candidate on the same actual law, with uniform finite
gamma,m>=0 and delta>0, such that on its positive coarse-to-fine interval

    dFbar >= -gamma Fbar/(T-t)dt
                -C H^(-delta)(log H)^b (T-t)^(-m)nu_H(dt), (L13)

where nu_H is nonnegative with total mass at most one. A finite sum of
such errors has the same criterion after taking the weakest delta and
largest exponent. Every remaining physical source and actual copy term
must be included in L13 before it can be invoked.

Choose fixed a>0 and ell>0 satisfying

    a gamma<1,
    a(gamma+m)<delta,
    ell<a/(sigma C_1).                                (L14)

Then take L=ell log H and the declared fine age tau_H=H^(-a).
For large H, u_0<=L<=H/2. L12 gives a fine value O(H^-1) plus
`C exp(-c H^(a/sigma-C_1 ell))`. Multiplying L13 by its exact
integrating factor yields, if positivity lasts to that fine time,

    c_0 <= C H^(-1+a gamma)
           +C H^(a gamma) exp(-c H^(a/sigma-C_1 ell))
           +C H^(-delta+a(gamma+m))(log H)^b,           (L15)

which tends to zero and contradicts the coarse bound. If a first zero
occurs earlier, its integrating-factor inequality gives the contradiction
without the nonnegative fine upper term. The fixed coarse age contributes
only a structural factor. Thus ANY genuine uniform current estimate of
the displayed form would close these interfaces.

Unlike the earlier globally subtracted gray functional, the fine error
in L12 is O(H^-1), while its coarse loss is only O(1/L). HEB37 pays the
phase-approximation material and full field products by O(log H/H).
ACP/PMI pay mixed kernel products containing Delta c by a small power
of H on this polynomial fine strip. The localized feature/kernel mixed
product and the signed finite-copy adaptation still require a proof.

## 6. Actual-law and status cautions

The fields c,U are functions of phase, so the first variation
`(c-r_c)(U-r_U)` is bounded and has the usual positive-band posterior
continuity. This is compatible with SLO's abstract objective assumptions.
An actual application must nevertheless fix this objective, terminal and
cutoff before constructing its new optimizer.

Optimizing the immutable-label idealization instead would introduce the
conditional tag distribution at a source; its weak continuity is not
automatic and is not inferred here. L4--L6 use the active label only as
an endpoint comparison, with exact O(1/H) error. The current must be
computed for the smooth phase fields in L2.

These endpoint and conditional statements neither prove L13 nor resolve
the unrestricted kinetic Holder target. They give a more local candidate
whose error scale is compatible with an actual complete-current estimate.
