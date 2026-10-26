# Low-probe energy alone cannot pay removal of fine residual channels

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.
This is a scoped failure test for a proposed extension of ACF. It does
not refute the target, a same-kernel Hölder estimate, or a comparison
using BOTH the low and high actual source paths and their crossing geometry.

Sources read: `finite_time_nonconcentration.md`, FT1--2, frozen
`1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d`, and
`variable_reference_stability.md`, VRS3 and VRS7, current blob
`88f7f8ba2e73634805bc5db12243e4e862e49b84` (VRS1--7's earlier complete
audit is recorded in that source). The positive-shell concentration
adaptation needed below is explicitly justified.

## RPO1. A positive finite-shell concentration family

Fix `0<sigma<2`, a>0, and one sufficiently small fixed eta>0. On the
velocity circle with real increments, set

    L_0 phi=PV integral [phi(v+w)-phi(v)]|w|^(-1-sigma)dw,
    L_n phi=integral_(1/n<=|w|<2/n)
                         [phi(v+w)-phi(v)]|w|^(-1-sigma)dw,
    L_N=a L_0+eta sum_(i=1)^N (1+cos(n_i v)) L_(n_i),

where the integer frequencies are separated so their annuli are
disjoint. Thus the coefficient lies in the SAME interval `[a,a+2eta]`,
and its difference from the additive baseline aL_0 is nonnegative.
For every finite N this difference has finite total rate R_N, although
no uniform bound on R_N is asserted.

The fixed microscopic generator

    M=a L_0+eta(1+cos y)L_1

has a unique smooth invariant probability pi. Writing psi=-cos and
`q(1)=integral_(1<=|w|<2)(1-cos w)|w|^(-1-sigma)dw`, its first Fourier
stationarity identity is

    m:=integral psi dpi
       =eta q(1)/(a c_sigma+eta q(1)) integral cos^2(y) dpi>0.

Existence, smoothness, uniqueness and this positive bias are precisely
the positive-channel microscopic case VRS7.1--2. The strict positivity
also follows directly because a smooth probability density cannot be
supported on the two zeros of cos.

Start every finite-shell process from normalized Haar measure H. Fix a
positive time interval I=[T_-/2,T_-], with T_->0 fixed. VRS3's lifted
spacetime limit, with the explicit positive-channel replacement justified
in VRS7, gives for every fixed old frequency list, as the new n tends to
infinity,

    (v,nv mod2pi)_# [|I|^(-1) integral_I mu_(new,t)dt]
          -> [|I|^(-1) integral_I mu_(old,t)dt] tensor pi.

Its proof still has the same deterministic initial law H: the extra
constant part of the new shell contributes eta L_1 in the microscopic
equation, while its action on every fixed Fourier mode tends to zero.
All old shell rates are fixed in this limit. No independent-phase
assertion for a simultaneous infinite list is made.

Apply FT1's finite-test induction with this pi and psi, choosing each
new integer frequency sufficiently large that all current first and
pair moment errors are at most N^(-2). The same written recursion gives,
for `S_N(v)=N^(-1) sum_i psi(n_i v)` and the averaged final law bar_mu_N,

    integral (S_N-m)^2 dbar_mu_N<=9/N,
    integral S_N^2 dH=1/(2N).                       (RPO1.1)

The second identity uses distinct integer frequencies. Take a smooth
function chi with values in [0,1], equal to one on `(-infinity,m/4]`
and zero on `[m/2,infinity)`, and put `phi_N=chi(S_N)`. Chebyshev gives

    integral phi_N dbar_mu_N<=36/(m^2 N),
    integral (1-phi_N)dH<=8/(m^2 N).                (RPO1.2)

Select `T_N in I` with `integral phi_N dmu_(N,T_N)` no larger than its
time average. Thus all T_N lie in one fixed compact subinterval of
(0,infinity), phi_N is smooth and periodic, and

    E_(H,L_N) phi_N(V_(T_N))<=C/N,
    integral phi_N dH>=1-C/N.                      (RPO1.3)

The only change from FT1 is the positive `(1+cos)` shell; VRS7 proves
the corresponding two-scale interface and RPO1.1--3 repeat FT1's actual
finite moment argument. No new uniform mixing assertion is required.

## RPO2. A classical near-zero observable under the full original law

Let P_t^N be the finite-shell semigroup and set

    g_N(t,v)=P_(T_N-t)^N phi_N(v),   0<=t<=T_N.

Then `0<=g_N<=1` and

    (partial_t+L_N)g_N=0.                           (RPO2.1)

For each N it is a classical smooth periodic observable. One can see
this from the constant stable generator plus its finite collection of
bounded smooth shell perturbations, acting on smooth terminal data;
the source contains the corresponding Fourier-domain regularity/core
construction. There is no regularity assertion uniform in N.

By averaging RPO1.3 over its Haar initial state, choose a deterministic
v_N in the centered period such that

    g_N(0,v_N)<=delta_N:=C/N ->0.                   (RPO2.2)

Along the ACTUAL original L_N trajectory from v_N, g_N(t,V_t) is a
bounded nonnegative martingale. Its square identity therefore gives

    E_N integral_0^(T_N) Gamma_(L_N)(g_N)(t,V_t)dt
       =E_N phi_N(V_(T_N))^2-g_N(0,v_N)^2
       <=g_N(0,v_N)<=delta_N.                      (RPO2.3)

Its maximum also satisfies

    E_N sup_(t<=T_N)g_N(t,V_t)
                   <=delta_N(1+log(1/delta_N)),     (RPO2.4)

for delta_N<1, by the nonnegative martingale maximal bound. Thus the
original initial gap, original total carré energy and original maximum
gap all tend to zero, with identically zero source.

## RPO3. The additive reference still sees an order-one terminal value

Start the additive baseline aL_0 from the SAME v_N. On the circle its
transition density at T_N is bounded by one constant C_I uniformly in
v_N and N, because `T_N in I` stays away from zero. Explicitly its
Fourier series has coefficients `exp(-a c_sigma T_N |k|^sigma)` and is
absolutely uniformly summable; its density relative to H is bounded by
their summable absolute values. Hence RPO1.2 gives

    E_add phi_N(V_(T_N))
       >=1-C_I integral(1-phi_N)dH ->1.             (RPO3.1)

Since `g_N(T_N,v)=phi_N(v)`, this is the additive probe's terminal value
of the VERY SAME classical observable g_N. It is not a comparison of
two unrelated functions or an unexecuted limiting heuristic.

Consequently no bound of the form

    E_add g(T,V_T)
       <=omega(g(0,v), E_original integral Gamma_original(g),
                              E_original sup g, ||source||_infinity),

with omega tending to zero when all four arguments tend to zero, can
hold uniformly over the full kernel class and these fixed positive
horizons. Every original kernel here is additive baseline plus finitely
many NONNEGATIVE residual channels. Their total rates grow with N;
therefore this is consistent with ACF5's explicit `exp(R_res H)` cost.

## RPO4. Scope, real lift, and continuation consequence

Lift the periodic coefficients and g_N to real velocities and set
`X_t=X_0+integral_0^t V_r dr`. The observable is independent of x, so
the kinetic transport term vanishes identically in RPO2.1. The same
martingale and carré identities hold for the literal real process.
Velocity-period rescaling can place the chosen starts in any fixed
interior velocity interval while retaining a fixed stable ellipticity
tuple and fixed positive comparison-time bounds. No velocity torus is
being used as a substitute for the target transport convention.

This is NOT a Hölder counterexample. The kernels are spatially
homogeneous, a proper subclass with a separately proved target-shaped
regularity estimate in this repository. The failure concerns changing
the generator to an additive reference and retaining a terminal payoff.

It also does not supply the HIGH actual source path in the geometric
crossing argument. More specifically, this is a FIXED TERMINAL payoff
obstruction. It does not disprove an estimate averaged over a fixed
launch-time interval with first transverse crossing times and genuine
interior continuation of the same observable. In the example above,
the additive discrepancy may be confined to a shrinking terminal layer;
the fixed-window crossing sampler cannot freely concentrate its launch
mass in that layer.

Thus the LOW probe's near-zero value and original energy, even together
with its whole-path maximum gap and zero source, are insufficient for
an arbitrary terminal-payoff comparison. A successful extension of ACF
must retain additional substantive structure, such as its fixed-window
sampling and interior continuation, or the HIGH path and shared
space-time crossing geometry. Which of those structures is sufficient
remains open here.
