# A near-logarithmic-endpoint trace on the ordinary bounded-velocity alive population

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete scoped corollary of the inherited capped-source method;
independent audit requested.

The higher-cap principle is already proved in OLU/HCT. The new
application here is to RVC's actual bounded-velocity alive population:
its velocity-tail error vanishes, so one fixed receiver ball and a
slowly growing source cap give a global risk rate arbitrarily close
to `1/log(1/h)`. The proof uses the ORIGINAL unclipped martingale and
its true POSTsource values, including a source that causes death.
It does not silently replace those values by surviving newborns.

## BAT1. Exact hypotheses and observations

Retain the sharp-family original profile `U_alpha`, immutable
initial bit `I`, and original square-integrable martingale

    M_t=U_alpha(t,X_t,V_t),
    E|M_T-I|<=C alpha.                                      (BAT1)

The last estimate includes the original terminal overshoot. The
same-time original spatial envelope is

    |U_alpha(t,x,v)-U_alpha(t,y,v)|
       <=exp(C0 alpha)|x-y|^(alpha/(1+sigma)),                (BAT2)

in the inherited MRP/PST scope. Clipping decreases distance to
the bit and preserves this modulus; it is not declared to be
a martingale.

Let `tau` be a genuine stopping time on this original law,
`H_t=1_(t<tau)`, such that the ordinary alive population has

    |V_t|<=L                 on {H_t=1},                    (BAT3)

for one FIXED `L>=1`. RVC supplies this with `L=2R`. There is
no smallness assumption on the probability of death in the trace
estimate itself. The original path and original martingale continue
after `tau` for the optional postvalue identity.

Consider either of the following observations, with noise independent
of the original history and label:

    Y=X_t+N_a,
    Y=X_t+h V_t+N_a,
       0<a<=C1 h^sigma,       h=exp(-S),                     (BAT4)

where `N_a` is an isotropic stable spatial noise of index `sigma`
and characteristic exponent a fixed structural constant times
`a|xi|^sigma`. The exact spatial kinetic copy is included, since
its stable time is `a=A h^(1+sigma)/(1+sigma)` at fixed amplitude.

Let `rho_H,i(t,y)` be the two alive observed densities and define
their true subprobability Bayes risk

    R_H(t,h,a)=int rho_H,0 rho_H,1/(rho_H,0+rho_H,1) dy.      (BAT5)

Zero-density points contribute zero. This is the risk under the
ordinary alive population, not a claim about the original spatial
posterior's modulus or a moving-age posterior.

Put

    F(S)=log(e+S)/[S log log(e^e+S)].

There are fixed constants and `S0`, depending on `L,T`, the source
and sharp-family data, such that, for small enough `alpha` and
`S>=S0`,

    int_0^T R_H(t,h,a)dt
      <= C_L F(min(S,c_*/alpha))
      <= C_L [F(S)+F(c_*/alpha)].                           (BAT6)

Here `c_*>0` is one fixed structural small constant, and increasing
the constant covers bounded arguments. In particular every
logarithmic power strictly below one is valid, and

    limsup_(alpha->0) int_0^T R_H(t,e^(-S),a)dt
                                     <=C_L F(S).            (BAT7)

The estimate is uniform in the noise amplitude throughout BAT4.

## BAT2. One fixed receiver and the actual alive source clock

Let

    c_L=lambda(2L)^(-d-sigma),
    a_L=c_L |B_L|.

Using the FULL original jump density `K_t(w)`, define the actual
source weight

    omega_t(w)=c_L 1_(|V_(t-)|<=L, |V_(t-)+w|<=L)/K_t(w).

It lies between zero and one. Multiply it by the predictable
alive flag `H_(t-)` and let

    A_t=sum_(source jumps s<=t) H_(s-)omega_s(Delta V_s).

This is simply a weighted functional of the original jump measure;
it may contain infinitely many summable small weights. Its jumps
are at most one and its predictable weighted intensity is at most
`a_L`. Hence, with `B=a_L T`,

    E exp(theta A_T)<=exp[B(exp(theta)-1)]

for every positive `theta`, exactly as in PST/HCT. In particular,
for any integer `n>=B`,

    P(A_T>=n)<=exp(n-B)(B/n)^n <=(eB/n)^n.                  (BAT8)

Cap this actual clock with its predictable past flag:

    A_t^(n)=int_(0,t] 1_(A_(s-)<n)dA_s.

Then `A_T^(n)<=n+1` pathwise. The original martingale optional
postvalue identity gives

    E int |M_s-I|dA_s^(n)
          <=(n+1)E|M_T-I|<=C(n+1)alpha.                    (BAT9)

All dependence on the growing cap is explicitly linear here.
It has not been hidden in an unspecified cap-dependent constant.

Define the deterministic receiver average of the SAME original
profile by

    q_L(t,x)=|B_L|^(-1)int_(B_L) clip_[0,1]U_alpha(t,x,u)du.

Since `I` is binary, averaging absolute error is linear in the
clipped receiving value. Exact compensation, with its true POST
value and the PRE alive/cap flags, therefore gives

    a_L int_0^T E[H_t 1_(A_(t-)<n)|q_L(t,X_t)-I|]dt
                                  <=C(n+1)alpha.           (BAT10)

The alive velocity cutoff is automatic at Lebesgue times by BAT3.
At a source-caused death its incoming flag is still the predictable
alive flag, and its ORIGINAL POSTvalue is retained in BAT9. Such
an event is not required to survive. This is why BAT10 remains
valid without altering the original row or the stopped population.

## BAT3. Classification has no velocity-tail term

Let `theta_S=min(S,c_*/alpha)` and choose

    epsilon=alpha theta_S/[16(1+sigma)].

For fixed sufficiently small `c_*`, this lies in the allowed
small-tolerance range. The near-zero and near-one level sets of
`q_L(t,.)` have spatial separation at least

    r_epsilon >= c exp(-theta_S/4),                        (BAT11)

after fixing the constants in the inherited sharp-envelope
calculation. If one level set is empty, use the other constant
classifier. The same measurable nearest-set classifier as in
PST/HCT is correct whenever the alive source cap is unsaturated,
the receiver error is at most `epsilon`, and the observed spatial
displacement is smaller than a fixed fraction of `r_epsilon`.

For the outgoing observation, `h|V_t|<=hL` on the alive law.
For `S>=S0(L)` this is smaller than `r_epsilon/8`, since
`theta_S<=S`. A fixed subcritical stable moment `0<kappa<sigma`
and `a<=C1 h^sigma` give

    P(|N_a|>r_epsilon/8)
       <=C a^(kappa/sigma) r_epsilon^(-kappa)
       <=C h^(3kappa/4).                                  (BAT12)

The incoming spatial-only observation is easier. Bayes-risk
optimality under the true alive subprobability population, BAT10,
and the separate saturated-clock flag give

    int_0^T R_H(t,h,a)dt
      <= C_L (n+1)/theta_S
                         +T(eB/n)^n+C exp(-cS).             (BAT13)

There is NO velocity-tail term. The saturated-clock and noise
flags are discarded before the tolerance division. Their bounds
do not require independence from the alive state or from the
original immutable bit.

## BAT4. The slowly growing cap and provenance

For large `theta_S`, choose the integer

    n=ceil[C2 log(e+theta_S)/log log(e^e+theta_S)],

with a fixed sufficiently large `C2`. Increase the fixed threshold
so that `n>=B` and `n log(n/(eB))>=2 log(theta_S)`.
Then the Poisson-type tail in BAT13 is at most `theta_S^(-2)`,
while its first term is bounded by `C_L F(theta_S)`. The noise
term is smaller as well. This proves BAT6. The proof for scales
beyond `c_*/alpha` uses the saturated tolerance directly and the
actual displacement estimate; it does not invoke a false
monotonicity for the outgoing shear or a local output window.

The source cap, optional POSTidentity and Chernoff bound are
inherited from OLU/PST/HCT. HCT already improves the trace above
logarithmic exponent one half using actual local velocity moments.
Here the precise scope gain is a GLOBAL alive trace with a fixed
receiver radius, no velocity-tail error, and the explicit growing
cap yielding `F(S)`. It is not a new capped-count principle.

For any fixed `gamma>0`, the numeric dyadic series

    sum_j (2^j)^(1-gamma) F(2^j)

converges. This improves a trace input to any separately proved
critical logarithmic-band estimate. It does NOT supply that
estimate: HCT's two exact remaining obligations are still the
physical score `h^(-1-1/sigma)` versus a critical `1/h` factor,
and the failure to identify conditional velocity information
automatically with a true spatial dyadic decrement. No own-chart
work is substituted for copied-information work here.

## Exact dependencies

- PST, `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
  `3bbea01809952f61915f6758eaa86d7ff5164f93`.
- HCT, `../2026-11-02-evening/root_local_spatial_trace_higher_clock_cap.md`,
  `3ef54b65fbe7918bba6f1510718d269112249297`.
- RVC, `pairing_randomized_fixed_velocity_binary_work.md`,
  `0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64`.

The original full row, original unclipped profile and true physical
source chronology are unchanged throughout.
