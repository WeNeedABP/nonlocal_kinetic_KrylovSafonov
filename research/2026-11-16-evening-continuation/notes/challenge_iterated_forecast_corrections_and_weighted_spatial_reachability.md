# Iterated forecast corrections give weighted polynomial spatial reachability

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **IFC**, version 1.
Status: auxiliary actual-law theorem; author checked; independent audit requested.

The one-jump argument AJS has endpoint velocities of order a negative
power of the target radius. Its Student endpoint weight therefore costs
an additional radius power. Here corrections at geometrically shrinking
remaining ages keep the entire successful velocity path in one fixed
compact. Their product probability costs only an arbitrarily small
extra exponent beyond the unweighted AJS exponent.

This is a reachability theorem for an EXISTING law. No density, common
unblurred measure, limiting measurable-row construction, or target
Holder estimate is asserted.

## IFC1. Statement and exact law assumptions

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, finite R0,Ry, and
0<a<=b<infinity. Let (X,V) be a conservative kinetic semimartingale on
[0,b] satisfying X_t=X_0+integral_0^t V_s ds. Its cadlag velocity has
no continuous martingale part, zero symmetric-truncation drift, and
physical jump compensator

    q_t(w)|w|^(-d-sigma) dw dt,
    lambda<=q_t(w)<=Lambda,        q_t(w)=q_t(-w).

The coefficient may depend predictably on the complete retained past.
No Markov property or coefficient regularity is needed. Conditional
statements below allow an arbitrary initial sigma field.

For every delta>0 there are constants c_delta,r_delta,R_delta>0,
depending only on the displayed parameters and delta, with the
following property. On |X_0|+|V_0|<=R0, for every deterministic T in
[a,b], every |y|<=Ry and every 0<r<=r_delta, one original-law event
E=E(T,y,r) satisfies

    P(E | F_0) >= c_delta r^(d+sigma+delta),          (IFC1)

    |X_T-y|<r,
    sup_(0<=t<=T)|V_t|<=R_delta,
    sup_(0<=t<=T)|X_t|<=R0+b R_delta              on E. (IFC2)

In particular, for a nonnegative Borel ground g with
g_*(R)=inf_(|v|<=R)g(v)>0 at every finite R,

    E[g(V_T)1_(|X_T-y|<r) | F_0]
       >= c_delta g_*(R_delta) r^(d+sigma+delta).    (IFC3)

The exponent in IFC3 does not involve the decay exponent of g.
The constants can deteriorate severely as delta tends to zero.
No claim with exactly exponent d+sigma is made.

The semimartingale assumptions must hold throughout the possibly
large FIXED compact in IFC2, or globally as stated. IFC is not a
confinement result within the target equation's unit velocity ball.

## IFC2. The full-row conditional maximal input

For every stopping time S, every future duration u, and every L>0,

    P(sup_(S<=t<=S+u)|V_t-V_S|>L | F_S)
                    <=min(1,C Lambda u L^(-sigma)). (IFC4)

The same bound applies to a stopped future duration at most u.
Split actual marks at L/4. The conditional expected number of
larger marks is at most C Lambda u L^(-sigma). The compensated
smaller-mark martingale has conditional quadratic variation at
most C Lambda u L^(2-sigma), so the L2 maximal inequality gives
the same probability bound. Symmetric annulus compensation is
zero by increment evenness. No unweighted full-tail first moment
is used, including when sigma<=1.

This is AJS5, reproduced because it is the only stochastic upper
estimate needed below. All original jumps remain in the process.

## IFC3. Forecast coordinate and one correction stage

Fix the eventual target (T,y). Write

    Y_t=X_t+(T-t)V_t-y,
    p=1+1/sigma,
    E_*=(d+sigma)p=d+sigma+d/sigma+1.               (IFC5)

The deterministic transport cancels in this coordinate:

    Y_t-Y_s=integral_(s,t] (T-u)dV_u.             (IFC6)

For M_u=V_u-V_s and s<=t<T, integration by parts gives

    Y_t-Y_s=(T-t)M_t+integral_s^t M_u du.

Consequently, if T-s=h,

    sup_(s<=t<=s+h)|Y_t-Y_s|
                      <= h sup_(s<=t<=s+h)|M_t|, (IFC7)

with the natural terminal interpretation at T.

Choose once and for all constants B_0,B_1>=1 such that IFC4 gives

    P(sup_(s<=t<=s+h)|V_t-V_s|>B_0 h^(1/sigma)
                                            |F_s)<=1/8,
    P(sup_(tau<=t<=tau+rho h)|V_t-V_tau|
              >B_1(rho h)^(1/sigma)|F_tau)<=1/8, (IFC8)

for every permitted h, rho, and stopping time tau. Choose A large
enough that

    A>2+2B_1,
    |X_0+T V_0-y|<=A T^p

on the initial compact and all T in [a,b]. All these constants are
independent of the contraction parameter rho below.

Assume at a stage start s=T-h that

    |Y_s|<=A h^p.                                  (IFC9)

Fix any 0<rho<=1/4. The correction window is

    W_h=[T-2rho h,T-rho h],

and the next stage starts at s'=T-rho h. Until the FIRST selected
jump or the first departure of V from
B_(B_0 h^(1/sigma))(V_s), use the predictable original pre-jump
state. On this gate, IFC7 implies

    |Y_(t-)|<=(A+B_0)h^p.

For t in W_h, define the centered physical mark and receiving radius

    w_*(t)=-Y_(t-)/(T-t),
    zeta=(rho h)^(1/sigma).                        (IFC10)

Every w in B_zeta(w_*) obeys

    |w|<=C_0 rho^(-1)h^(1/sigma),
    C_0=A+B_0+1,

uniformly for 0<rho<=1/4. Hence its original physical jump density
is at least

    lambda C_0^(-d-sigma)
       rho^(d+sigma) h^(-d/sigma-1).

Choose a constant j_0>0 no larger than that structural coefficient,
and label the finite subchannel

    J_t(dw)=j_0 rho^(d+sigma) h^(-d/sigma-1)
       1_(t in W_h) 1_(live predictable gate)
       1_(|w-w_*(t)|<zeta) dw.                     (IFC11)

One may add independent marks to the original jump measure to
perform this predictable thinning. IFC11 merely labels existing
jumps. It is dominated by the original compensator, does not
alter the physical row, and need not itself be even. Its rate
while the gate is live is the constant

    qbar=j_0 |B_1| rho^(E_*-1)/h.                  (IFC12)

Including balls that contain w=0 is harmless: IFC11 is a finite
measure dominated by the original infinite-activity measure,
and the singleton zero has zero Lebesgue measure.

Decrease j_0 once, if needed, so qbar|W_h|<=1/8 for all rho<=1/4.
Let tau be the first selected time; selecting is stopped after
tau. At every deterministic t in W_h, the chance that the gate
has died through a previous velocity departure is at most 1/8
by IFC8. The chance of a previous selected jump is at most
qbar|W_h|<=1/8 by compensation. Therefore

    P(live gate at t | F_s)>=3/4.

The selected count is at most one. Stopped compensation gives

    P(tau in W_h | F_s)
       =E[integral_(W_h) qbar 1_live dt | F_s]
       >=(3/4) j_0 |B_1| rho^(E_*).                (IFC13)

A selected jump may itself cause velocity departure; that jump
is counted, since the gate uses the PRE-jump state. Simultaneous
exit is therefore not discarded. No future survival event was
inserted into the compensator.

At tau the selected mark cancels the entire pre-jump forecast
up to its receiving radius:

    |Y_tau|=(T-tau)|w-w_*(tau)|
                       <=2(rho h)^p.              (IFC14)

Conditional on the complete receiving history F_tau, IFC8 gives
probability at least 7/8 that

    sup_(tau<=t<=s')|V_t-V_tau|
                              <=B_1(rho h)^(1/sigma). (IFC15)

Indeed s'-tau<=rho h. By integration by parts with
T-tau<=2rho h, the change of Y after tau and before s' is at most
2B_1(rho h)^p. Thus IFC14--15 and the choice of A give

    |Y_(s')|<A(rho h)^p.                            (IFC16)

On the same successful stage,

    sup_(s<=t<=s')|V_t-V_s|
                        <=C_1 rho^(-1)h^(1/sigma), (IFC17)

where C_1 depends on A,B_0,B_1 but not on rho or h. Before tau
use the live-gate bound, at tau use the displayed mark bound,
and afterwards use IFC15.

Combining IFC13 and the conditional 7/8 success probability,
there is one c_*>0 independent of rho,h and the stage history
such that

    P(IFC16 and IFC17 | F_s)
                         >=c_* rho^(E_*).         (IFC18)

Take c_*<=1. This is a lower bound for an event inside the
unaltered original law. It does not require a conditional
density of a future endpoint.

## IFC4. Iterate a finite number of actual corrections

Fix rho in (0,1/4]. Set

    h_n=T rho^n,       s_n=T-h_n.

Starting from IFC9 at n=0, perform the finite sequence of stages
from s_n to s_(n+1). Each stage's selected channel is adapted to
the observed past and the current forecast. The tower property
and IFC18 give

    P(all first N stages succeed | F_0)
                           >=(c_*rho^(E_*))^N.    (IFC19)

On that event, summing IFC17 yields the radius-INDEPENDENT bound

    sup_(0<=t<=s_N)|V_t|
       <=R0+C_1 rho^(-1) T^(1/sigma)
                                  sum_(n=0)^(N-1)rho^(n/sigma)
       <=R0+C_1 rho^(-1)b^(1/sigma)/(1-rho^(1/sigma)).
                                                        (IFC20)

Only finitely many selected channels are used for each r.
There is no accumulation-time process construction.

Now leave the original process entirely unchanged on [s_N,T].
By IFC4, choose a structural B_2 such that with conditional
probability at least 7/8,

    sup_(s_N<=t<=T)|V_t-V_(s_N)|<=B_2 h_N^(1/sigma).

Since |Y_(s_N)|<=A h_N^p and Y_T=X_T-y, IFC7 gives

    |X_T-y|<=(A+B_2)h_N^p.                         (IFC21)

To guarantee a strict target ball, choose N as the least
nonnegative integer for which

    C_f T^p rho^(Np)<=r,        C_f=2(A+B_2).       (IFC22)

Then IFC21 is at most r/2. The final tail adds at most
B_2 b^(1/sigma) to the fixed velocity bound IFC20. This defines
R_rho, independent of r. The spatial bound follows from X'=V.

For sufficiently small r, the least-integer relation IFC22 gives

    (c_*rho^(E_*))^N
        >=c_*rho^(E_*) [r/(C_f T^p)]^kappa_rho,

    kappa_rho
        =E_*/p+log(1/c_*)/[p log(1/rho)]
        =d+sigma+log(1/c_*)/[p log(1/rho)].         (IFC23)

Choose rho=rho(delta) so small that kappa_rho<=d+sigma+delta.
Since r<=1, IFC19--23 imply IFC1 with a structural c_delta.
Equations IFC2--3 follow from the retained successful event and
the positive ground minimum on its fixed velocity compact.

## IFC5. Consequence for the SAME native weighted spatial populations

Suppose actual colored first-product births have positive masses
on a fixed compact phase set and a common compact birth-time strip.
Continue those very fibers with the original full row. Restricting
the true initial receivers to a fixed compact preserves a positive
amount of each product color. Let observation times lie in a common
strip whose ages from every retained birth belong to [a,b].

Write the actual endpoint-grounded colored spatial measures as

    mu_(i,t)(dx)=integral g(v) M_(i,t)(dx,dv),    i=0,1.

Applying IFC3 to every retained original birth fiber and integrating
gives, for every target y in a fixed compact and all small r,

    mu_(i,t)(B_r(y))>=c_delta r^(d+sigma+delta).    (IFC24)

The constants absorb the positive retained birth masses. This is
precisely the original-law endpoint-grounded population, not the
law after conditioning on success and not a new posterior.

Let k_epsilon(x)=epsilon^(-d)k(x/epsilon) be any probability
density satisfying k(z)>=k_*>0 on B_(1/2). Its convolutions obey

    (k_epsilon*mu_(i,t))(y)
       >=k_*epsilon^(-d)mu_(i,t)(B_(epsilon/2)(y))
       >=c'_delta epsilon^(sigma+delta).          (IFC25)

On a fixed compact observation ball K with positive volume,

    integral_K min(k_epsilon*mu_(0,t),
                    k_epsilon*mu_(1,t))dy
       >=c'_delta |K| epsilon^(sigma+delta).       (IFC26)

This noisy overlap lower bound is dimension-independent in its
radius exponent. In d=1 with native Student m=1+sigma it improves
AJS4's one-jump noisy exponent 2sigma to every exponent sigma+delta.
For general d, it removes AJS4's additional Student-ground exponent
and the geometric d cancels against the convolution normalization.

The same conclusion holds after integration over a fixed common
observation-time strip. It does NOT imply an overlap floor as
epsilon tends to zero: the right side vanishes.

## IFC6. An unavoidable actual noisy spatial debit

For any common measurable decoder theta(t,x) in [0,1], define its
actual endpoint-grounded original and blurred squared errors by

    E_0=sum_i integral_J integral |theta(t,x)-i|^2 mu_(i,t)(dx)dt,

    E_epsilon=sum_i integral_J integral integral
       |theta(t,x+epsilon z)-i|^2 k(z)dz mu_(i,t)(dx)dt.

The two blurred color densities in IFC25 enter E_epsilon. For
nonnegative numbers a,b and u in [0,1],

    a u^2+b(1-u)^2>=ab/(a+b)>=min(a,b)/2,

with the zero-mass convention. Thus IFC26 implies

    E_epsilon>=c_delta epsilon^(sigma+delta).      (IFC27)

This holds even if the decoder is chosen optimally after blurring.
For the SAME decoder define the actual squared increment

    D_epsilon=sum_i integral_J integral integral
       |theta(t,x+epsilon z)-theta(t,x)|^2
                                  k(z)dz mu_(i,t)(dx)dt.

The elementary square inequality gives E_epsilon<=2E_0+2D_epsilon,
and hence

    D_epsilon>=(c_delta/2)epsilon^(sigma+delta)-E_0. (IFC28)

For a native sequence with original fidelity E_0 tending to zero,
at every fixed epsilon the actual noisy spatial increment retains
the positive lower bound in IFC28 after the native passage.

This is a necessary debit, not a new upper bound. The current
unresolved native obligation is to use the genuine repeated
sources and actual velocity-curvature work to control this SAME
D_epsilon. The sharp alpha/(1+sigma) modulus and STB's unweighted
logarithmic-scale fine budget alone do not beat IFC28. The original
classical Holder target remains unresolved.

## Source bindings and provenance

- AJS v1:
  `challenge_adaptive_one_jump_polynomial_spatial_reachability.md`,
  git blob `c7761ef94efc1f0a1952a82d8d8e441931441966`.
  Its exact full-row maximal and adaptive first-mark interfaces are
  reused and reproved here. Matching independent audit:
  `../audits/native_audit_adaptive_one_jump_spatial_reachability.md`,
  `b0a30a3c1d00b4090c2d5929433e40a31970e75e`.
- Native compact true-source and endpoint-grounded scope:
  NCM, `../../2026-11-15-continuation/notes/native_compact_color_mass_and_the_actual_output_bridge_cost.md`,
  especially NCM1--4; its full original descendants are not killed
  at later exits.
- NLA v2:
  `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- STB v2:
  `../../2026-11-13-continuation/notes/spacetime_birth_classifier_and_constant_moving_recent_fine_budget.md`,
  read for its exact sharp modulus, same-law fidelity, and scale
  integration scope; no STB current bound is assumed.

This note's new point is the forecast-correction cascade with a
radius-independent velocity compact, followed by the exact same-law
noisy-overlap/debit consequence. Fixed research deadline:
17 November 2026, 05:39:07 UTC.
