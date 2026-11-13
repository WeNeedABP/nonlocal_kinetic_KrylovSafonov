# Pure-recent Bellman fidelity is uniform in source age

Date: 2026-11-13. Author: /root/smooth_baseline.
Version: PRS v2, frozen candidate. Independent audit requested.
Revision: PRS10 explicitly restricts log(c_R)>=1; PRS5 enumerates the
baseline work functionals to which its moment argument applies.
Scope: same-field, same-law estimates for an unseeded recent-source
population. No observation trace or spatial modulus of the Bellman field
is inferred.

## PRS1. Exact sources and notation

Inputs read and used:

- FRT v1, blob 8043f6a74c4fccd4a6772301cd2063ccba6fdb4a;
  independent audit 75b5f55542dac243f7bc6762fdd3461a4db3e6e0.
- BPF v1, blob 8e762cf83639c06a399b61a1e9e24fbe2ea8870d;
  root audit 229b7839342fb999dec1801cc9a063be715a6069.
- UBR v1, blob 4eb56152a329ef4909724bda8c24642ce5ac19d4;
  root audit 8077c5b73d46bb2a0d9459d2914cac5e0b10b8d5.
- PBA v1, blob 6ed9e7cb2d2a43adc05cb9915f2e22f5b4267abf;
  root audit 5e3a0135536c8441a4e756b5c2dbe9563107a50e.

Fix the native smooth baseline, the SAME V_n, and the pre-reward interval
[0,T1]. On this interval 0<=V_n<=1, the reward vanishes, and the hidden
initial bit I is unchanged. Put

    d_n=D+epsilon_n+delta_n^d,
    E_n=sup_(0<=t<=T1)|V_n(t,Z_t)-I| <=1.                            (PRS1)

For the PBA random-start family, replace the lower endpoint by its
observed initial birth S0<=T0<T1. No field or decoder is refitted.

All product/reset events below are actual marked events of the indicated
law. Their full receivers and later continuations are retained.
A pure-recent population has no seeded initial component.

## PRS2. Final-count weighted maximal fidelity on the native law

Use FRT's fixed gamma>1, even channel count N_H, and actual
strict-interior row b_gamma. FRT gives, on [0,T1],

    drift_b V_n <=a_n:=C epsilon_n+omega_b(delta_n),
    E_b |V_n(0,Z0)-I|+E_b|V_n(T1,Z_T1)-I|<=C d_n.                    (PRS2)

Here a_n T1<=C d_n and omega_b(delta)=O(delta^d).
The process V_n+a_n(T1-t) is a nonnegative supermartingale.
The process 1-V_n+a_n t is a nonnegative submartingale.
Multiply the first by 1-I and the second by I; these factors are
measurable at time zero.

Ville's inequality for the first process and Doob's nonnegative
submartingale maximal inequality for the second give

    P_b(E_n>u)<=C min(1,d_n/u),                 0<u<=1.               (PRS3)

This is not obtained by differentiating the field at its maximum.
It uses the actual changed law and FRT's endpoint/upper-drift estimates.

FRT's exact FINAL-count likelihood then gives

    E_0 gamma^(N_H) 1_(E_n>u)
       <=C min(1,d_n/u).                                            (PRS4)

The uniform constant for the first branch follows also from the
bounded-intensity count exponential. Integrating the tail gives

    E_0 gamma^(N_H) E_n^p <= C p/(p-1) d_n,            p>1,
    E_0 gamma^(N_H) E_n
       <=C d_n[1+log_+(1/d_n)].                                    (PRS5)

In particular counted squared sup fidelity is LINEAR in d_n.
Replacing the supremum of expectations by an expectation of the
supremum without this argument would not be legitimate.

## PRS3. The unseeded recent product population: no source-age loss

For the original genuine product half, define its pure-recent
population at physical time t by

    nu_h^prod(t)
       =E_0 sum_(product S<=t) h^(-1)e^(-(t-S)/h)
                                      delta_(Z_t,I),    h>0.        (PRS6)

Its source is the actual g(v)r(y) channel of FRT/PBA; its mass is
not normalized to one. The birth coordinate S may be retained.
The estimates below hold on that larger space and after forgetting
it. Restricting to a predictable pre-jump birth gate only decreases
the displayed nonnegative bounds.

Tonelli and the elementary kernel-mass inequality give, for p>=1,

    int_0^T1 int |V_n(t,z)-i|^p dnu_h^prod(t)dt
      =E_0 sum_(product S<=T1)
           int_S^T1 e^(-(t-S)/h)|V_n(t,Z_t)-I|^p dt/h
      <=E_0 N_H E_n^p.                                             (PRS7)

The exponential integrates to at most one BEFORE the birth sum is
bounded. Hence PRS5 proves, UNIFORMLY FOR EVERY h>0,

    int_0^T1 int |V_n-i|^p dnu_h^prod dt<=C_p d_n,      p>1,
    int_0^T1 int |V_n-i| dnu_h^prod dt
                   <=C d_n[1+log_+(1/d_n)].                         (PRS8)

There is no d_n/h in these estimates. The underlying full path law,
the marked product source, and the field V_n are unchanged.

These are latent live-field fidelities. They do not assert that V_n
is measurable with respect to a spatial or ballistic observation.
Attaching one common independent observation kernel preserves the
integrated latent error, so a separately proved live-field/posterior
replacement inequality may use PRS8 with its own explicit score.

## PRS4. The uncapped high-rate source has the same h-uniform property

Now use the actual PBA product-born baseline P_B, observed initial
birth S0, and the uncapped FCD/UBR law Q_(B,R). Its reset rate is

    lambda_R=a_*R^2,
    a_R=a_*R^(-sigma),       c_R=R^(2+sigma).

The pre-reward baseline maximal argument has no positive-drift
error (its V_n drift is -J_n). PBA's initial and terminal fidelity
therefore gives

    E_(P_B) [sup_(S0<=t<=T1)|V_n(t,Z_t)-I|]^p
                       <=C p/(p-1) d_n,       p>1.                  (PRS9)

Let M_H be the number of these NEW broad resets from S0 to H.
This is not the old FRT channel count. Conditional on S0=s, it is
Poisson of mean a_R(H-s) before acceleration and
lambda_R(H-s) afterward. The full mixture over S0 need not be
Poisson.

Let Z_R=dQ_(B,R)/dP_B be the exact composed ground-state and
acceleration density. Its ground-state factor is bounded uniformly.
For log(c_R)>=1, put

    ell_R=1+log(c_R),       q_R=ell_R/(ell_R-1),

the Poisson exponential calculation, now retaining M_H, gives

    [ E_(P_B)(Z_R M_H)^(q_R) ]^(1/q_R)
                   <=C_H(1+R^2)exp(C_H R^2).                       (PRS10)

Indeed the acceleration q_R-moment tilts the conditional count
mean to a_R(H-S0)c_R^(q_R)=e lambda_R(H-S0). For 1<=q_R<=2 its
q_R-moment root is at most C(1+lambda_R H). All constants are
uniform in S0<=T0. PRS10 is asserted only for log(c_R)>=1.
For a fixed smaller R one may instead use one fixed Holder pair,
with its corresponding (different) native small-error exponent;
no bound uniform for the displayed q_R as R downarrow 1 is claimed.

Define the normalized pure-recent phase population of the ACTUAL
constant-rate broad source by

    nu_(R,h)(t)
      =E_(Q_(B,R)) sum_(broad reset S<=t)
          [e^(-(t-S)/h)/(lambda_R h)] delta_(Z_t,I).                 (PRS11)

The sum starts after S0. Retain S0, and the recent birth S if
required by the chosen current. Its phase source before adding any
observation kernel is exactly the current spatial marginal times
eta_R, with the factor (birth-minus-population)/h. No incoming
velocity weight remains.

Apply PRS7 with the factor 1/lambda_R, then Holder with PRS9--10.
For every fixed p>=1, and log(c_R)>=1,

    int_0^T1 int |V_n-i|^p dnu_(R,h)(t)dt
       <= C_p exp(C_H R^2) d_n^(1/ell_R),             EVERY h>0.    (PRS12)

The (1+R^2) count factor in PRS10 cancels against lambda_R.
For p=1 the work exponent ell_R is already >1, so PRS9 applies;
no additional logarithmic loss in d_n is necessary here.
The source-age cancellation is exact, not a high-count
lambda_R h>>1 approximation.

Thus any slow UBR diagonal

    R^2 log R=o(log(1/d_n))

makes both absolute and squared recent live-field errors vanish,
uniformly in h, including recent ages much smaller than 1/lambda_R.
This may be combined with a separately justified TGL-type error
C tau^(-1) int|V_n-I| on its EXACT observation prior. Such a
combination must still pay the tau factor and all other current
terms; PRS supplies no copied fine face for V_n.

## PRS5. What DOES transfer uniformly for work

Let k_n(t,z)>=0 be J_n, the truncated absolute-curvature density,
or the OLD baseline predictable jump-energy density Gamma_q V_n.
The corresponding full-limit absolute curvature is included after
the prescribed fixed-law Fatou passage. Put
K_n=int_0^H k_n(t,Z_t)dt. These are the densities whose baseline
moments are provided by BPF/PBA and used below. The same pathwise
argument may be written for the OLD optional jump-square additive
functional, using UBR's proved moments rather than a density.
No moment or conditional-potential statement for the accelerated
predictable density Gamma_new V_n is inferred here from UBR's
first-moment compensation identity alone.

A genuinely h-uniform consequence concerns a CUMULATIVE or FUTURE
work observable.

For each actual birth S define

    K_n[S,t]=int_S^t k_n(r,Z_r)dr,
    K_n[t,H]=int_t^H k_n(r,Z_r)dr.

Either quantity is at most K_n[S,H] when t>=S. Therefore

    E sum_S int_S^H e^(-(t-S)/h) K_n[S,t]dt/h
       <= E N_H K_n,

and the same inequality holds with K_n[t,H] in the integrand.     (PRS13)

For FRT's native count, its final-count work estimates make the
right side O(d_n) for J_n and truncated curvature, and O(D) for
the corresponding full-limit curvature. For the PBA/UBR broad
count, PRS10 and BPF's ell_R-th integrated-work moment give

    (1/lambda_R) E_(Q_(B,R)) M_H K_n
       <=C ell_R exp(C_H R^2)d_n^(1/ell_R).                          (PRS14)

Thus these age-integrated work POTENTIALS are uniform in h as
well. If U_k(t,z)=E_(t,z)int_t^H k_n(r,Z_r)dr under the appropriate
unchanged Markov continuation, conditional expectation converts
the future-work version into an actual phase-observable estimate.
The count/age weight at t is measurable at t; later events remain
inside the conditional future. No new occupation is substituted.

By contrast, for an INSTANTANEOUS work density the direct pathwise
bound is only

    E sum_S int_S^H e^(-(t-S)/h) k_n(t,Z_t)dt/h
                          <= h^(-1) E N_H K_n.                     (PRS15)

The exponential's total mass does not remove h here, because the
density itself can concentrate near a birth. Its integral is not
a pointwise upper bound for the density.

## PRS6. A precise counterdiagnostic to the false instantaneous-work step

This is an auxiliary Markov example, not an admissible kinetic
target counterexample.

Let N be a unit-rate Poisson process on [0,1]. Its age process A_t
increases at speed one and resets to zero at each event; start
at A_0=1. For 0<epsilon<1/2 put

    k_epsilon(A)=1_(A<epsilon),     K_epsilon=int_0^1 k_epsilon(A_t)dt.

Pathwise K_epsilon<=epsilon N_1. Thus E K_epsilon<=epsilon, and
all its fixed moments are <=C_p epsilon. From any starting age,
its conditional future expectation is at most 2epsilon.
In particular it has the same type of bounded-potential and
small-all-moments package used in the kernel-mass argument.

Take h=epsilon and the pure-recent weight
L_h(t)=sum_(S<=t)e^(-(t-S)/h)/h. Its last-event term alone gives,
for t>=epsilon,

    E[L_epsilon(t) k_epsilon(A_t)]
       >=int_0^epsilon epsilon^(-1)e^(-a/epsilon)e^(-a)da
       =[1-e^(-(1+epsilon))]/(1+epsilon).                            (PRS16)

Hence E int_0^1 L_epsilon k_epsilon stays bounded below by a
positive constant, although E K_epsilon->0 and all the stated
potential/moment bounds hold. Even the initial bounded potential
U(t,a)=E_(t,a)int_t^1 k_epsilon(A_r)dr is <=2epsilon.

The example only disproves the inference that kernel mass plus
integrated-work moments automatically yields an h-uniform
instantaneous-work bound. It does not disprove a stronger estimate
using the full kinetic common-profile structure. PRS13 and the
live-field supremum estimates remain valid.

## PRS7. Cutoff passage and the remaining current term

For fixed native index and fixed actual law, V_n converges locally
uniformly to V_infinity. Every path has bounded cadlag phase range
on the compact interval; hence the path sup difference tends to
zero. The recent live-field comparison is dominated by the final
count times that sup difference, not by 1/h. Finite count moments
give convergence uniformly over h>0 in PRS7/12. Thus the same
h-uniform near-bit bounds hold for the SAME V_infinity, after the
prescribed fixed-law Bellman cutoff passage.

For work, retain the distinction in PRS13--15 and apply the
appropriate fixed-law Fatou argument. Do not use uniform
sup-fidelity convergence to identify a derivative of V_infinity.

The sharp small-exponent spatial/time modulus in the older native
trace belongs to the original W-derived decoder. It has NOT
been proved for this Bellman V_n or V_infinity. PRS is usable for
live-field/posterior current replacement; it does not move that
modulus to a new field or establish its own noisy trace.

In the proposed pure-recent current, the literal
birth/death-source term and the remaining signed transport or
coefficient term must still be evaluated on the same observation
prior. PRS removes an unnecessary 1/h from bounded near-bit errors
and pays work potentials; it does not automatically sign or bound
the instantaneous source/death derivative.
