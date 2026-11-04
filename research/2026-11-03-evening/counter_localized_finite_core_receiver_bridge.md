# Localizing the finite-core receiver bridge before the classical limit

Date: 2026-11-04. Author: /root/counterexample.
Status: complete stopped classical interface; independent audit requested.
Abbreviation: LFR.

The continuous MRP limit is not differentiated here. Work instead with
the actual smooth realizations supplied BEFORE its compactness limit,
stop their sign-controlled laws at the valid equation cylinder, retain
the true post-exit value, and then choose the approximation index after
the fixed core radius. The proof uses the tagwise sign law directly.
No common-feedback Markovization or equality of killed marginals is
needed for the final quiet-slab communication component.

## LFR1. The exact classical realization input and order of choices

Fix a normalized continuous ancient sharp profile U_alpha and one
0<beta<min(1,sigma), with alpha<=beta/8. Fix a finite horizon [0,T_+]
and a nondegenerate terminal interval [T_-,T_+] with T_->0.
Use MRP2's globally smooth bounded realizations, after the same time
shift and spatial reflection used to put transport in the convention
T=partial_t+v dot grad_x. Denote them by W_n. Their expanding equation
cylinders have phase radius L_n tending to infinity. The exact input is

    |W_n-U_alpha|<=2/n       on [0,T_+] x {|x|,|v|<=L_n},
    ||W_n||_infinity<=C(1+L_n)^alpha,
    T W_n+L_(k_n)W_n=g_n    on a neighborhood of that cylinder,
    lambda<=k_n<=Lambda,      k_n(w)=k_n(-w),
    ||g_n||_infinity<=C L_n^(alpha-sigma).                (LFR1)

Every receiving velocity in the equation is the TRUE globally defined
W_n value. MRP2 explicitly includes the changed far tail in its residual.
No Holder modulus for W_n is assumed. The uniform original two-anchor
range envelope belongs to U_alpha, as in AHB, and supplies the estimates
below together with (LFR1).

The initial tagged law is MRP's fixed compact two-anchor receiving law,
with balanced immutable I. Constants may depend on the fixed horizon,
that compact set, beta and the structural parameters; they are uniform
over the controls and over alpha in the displayed small range.

First fix 0<r<=1. Its receiver scale and quiet-slab length will be fixed
functions of r. Only afterward choose n large enough that the classical
cylinder contains those fixed scales and the explicit errors are small.

## LFR2. Literal tagwise finite-core law and the true exit ledger

Put l=lambda/2 and u=Lambda+l. Inside the valid cylinder choose exactly
FCS's tagwise row: l on |w|<=r; on |w|>r choose l if
e_I delta_w^2 W_n>=0 and u otherwise, where e_I=1-2I.
Outside the cylinder extend the row by the deterministic baseline l.
It is a literal additive baseline plus a finite nonnegative perturbation
on |w|>r, with one common potential proposal rate

    M_r=C_(d,sigma) Lambda r^(-sigma).

The accepted feedback may depend on I. The baseline and potential clock
are independent, and the complete row retains the same fixed upper
stable bound everywhere. Let Q_(n,r) be this actual conservative law,
and let tau_n be its first exit from {|x|,|v|<L_n}.

All source calculations stop at tau_n. At a jump exit the stopped field
is W_n(tau_n,Z_(tau_n)), at the TRUE POST-jump phase, not at the incoming
phase and not at a cemetery value. The spatial boundary is still inside
the larger original source domain because (LFR1) holds in a neighborhood.

The upper-stable maximal estimate, uniformly over these laws, gives

    E sup_(t<=T_+) (1+|Z_t|)^beta<=C,
    P(tau_n<=T_+)<=C L_n^(-beta).                       (LFR2)

Before exit, (LFR1) and the AHB range envelope pay the expected maximal
overshoot by C alpha+2/n. At exit, the global bound for W_n pays the
additional contribution by C L_n^(alpha-beta). Hence, with

    eps_n=n^(-1)+L_n^(alpha-beta),

the true stopped range and initial errors are <=C(alpha+eps_n).
The corresponding UI assertion follows from 2alpha<beta: the squared
global-bound contribution on exits is C L_n^(2alpha-beta)->0, while
the before-exit part has the AHB maximal moment bound. Thus no exit
value is silently removed when using the stopped raw martingale formula.

## LFR3. Own-law source, fidelity, and coarse curvature

Define at original valid sources

    R_(n,r)^I=(1/2)integral_(|w|<=r)
                    (l-k_n)e_I delta_w^2 W_n nu(dw),

    H_(n,r)=E_(Q_(n,r)) integral_0^(T_+ wedge tau_n)
                                      (e_I g_n+R_(n,r)^I)_+dt.
                                                               (LFR3)

The same extreme-row algebra as FCS gives, before exit,

    T(I+e_I W_n)+L_(a_I)(I+e_I W_n)
                  =e_I g_n+R_(n,r)^I-a_(n,r)^I,
    a_(n,r)^I>=(lambda/4)integral_(|w|>r)
                                      |delta_w^2 W_n|nu(dw).

Retain the positive drift in an increasing clock and place both
the negative core response and a_(n,r)^I in the decreasing clock.
The true stopped range estimate in LFR2 then proves, on Q_(n,r) itself,

    sup_(t<=T_+) E|clip W_n(t wedge tau_n,Z_(t wedge tau_n))-I|
                         <=C(alpha+eps_n+H_(n,r)),

    E integral_0^(T_+ wedge tau_n) integral_(|w|>r)
                                  |delta_w^2 W_n|nu(dw)dt
                         <=C(alpha+eps_n+H_(n,r)).      (LFR4)

For each fixed n, the classical localizations justify the source formula;
the increasing-clock argument and the paid true endpoint remove them.
The alive fidelity is no larger than the first nonnegative stopped
deficit in (LFR4). No tagged marginal replacement is used.

If desired isolate only the adverse core part

    K_(n,r)=E integral_0^(T_+ wedge tau_n) (R_(n,r)^I)_+dt.

Then H_(n,r)<=K_(n,r)+C T_+ L_n^(alpha-sigma), so the small true
classical residual can be separated explicitly at the end.

## LFR4. Actual receiving tails before exit

For fixed R>=1 use FSR's finite kernel and spatial proxy,

    J_R(w)=j_0(R+|w|)^(-d-sigma),
    a_R(v)=(1+|v|/R)^(-d-sigma),
    m_(n,R)(t,x)=|B_R|^(-1)integral_(B_R) clip W_n(t,x,y)dy.

The deterministic even-pair inequality and receiver comparison are
unchanged. They are integrated only at alive actual sources. The coarse
part is paid by (LFR4), and the core costs C(r/R)^d after normalization.

Here is an explicit check of the TRUE far receiving error for W_n.
On the event |V_t|<=L_n/2 and marks |w|<=L_n/2, the receiver remains
in the approximation region, since the source spatial position is
inside the cylinder. Thus its range error is bounded by that of
U_alpha plus 2/n. On the complementary set, the global bound of
W_n and the upper-stable moment give

    C(1+L_n)^alpha [q_R P(|V_t|>L_n/2)
                              +integral_(|w|>L_n/2)J_R(w)dw]
       <=C[R^(-sigma)L_n^(alpha-beta)+L_n^(alpha-sigma)]

after increasing constants and integrating over the fixed horizon.
The tail integral uses J_R<=C nu; for n large all relevant radii
are >=1. The actual U_alpha receiver overshoot has FSR4's full bound
C alpha R^(alpha-sigma)[1+log(2+R)]. After multiplication by R^sigma,
it is <=C alpha R^sigma, uniformly for alpha<=sigma/4.

For |w|<=r, the same split with |V|<=L_n/2 and L_n>=2r bounds the
local receiver overshoots. Its finite volume factor r^d R^(-d-sigma)
is retained. Consequently, for n sufficiently large at the fixed r,R,

    E integral_0^(T_+) 1_(t<tau_n)a_R(V_t)
                         |m_(n,R)(t,X_t)-I|dt
       <=C[R^sigma(alpha+H_(n,r))+(r/R)^d]+E_(n,R),     (LFR5)

    E_(n,R)<=C R^sigma
                [n^(-1)+L_n^(alpha-beta)+L_n^(alpha-sigma)].

Every error in this line tends to zero for fixed alpha,r,R as n
increases. In particular the true receiver tail has not been replaced
by a favorable exterior extension.

## LFR5. Communication survives localization without a tiny-mass subtraction

The final quiet-slab argument applies directly to the TWO tagwise
finite-feedback laws because they have the SAME deterministic additive
baseline and the same dominating potential proposal clock. On an
interval with no potential proposal, their different accepted feedbacks
do not act. A common feedback row is unnecessary for that event.

Fix s_r=c_0/(1+M_r), with c_0 fitting the fixed positive terminal buffer.
Uniform upper-stable moments supply a fixed incoming compact phase set
K such that each tag puts mass at least 3/4 there at every deterministic
time T-s_r. By (LFR2), for n sufficiently large,

    P(Z_(T-s_r) in K, tau_n>T-s_r | I=i)>=1/2          (LFR6)

uniformly over T in [T_-,T_+]. This loss is paid BEFORE multiplication
by the rare one-jump event, not subtracted afterward from its mass.

Conditional on such an actually alive history, require no POTENTIAL
proposal during the final slab. Its probability is >=exp(-c_0) and it
does not bias the independent additive baseline. Use OJC1's selected
annular jump, but retain the whole-path remainder event
sup|R_v|<=1/s_r. The inverse-mark argument gives the same common
spatial density c s_r^(1+sigma) on a fixed ball D.

On the entire successful slab, not just at its endpoint,

    |V|<=C/s_r,       |X|<=C,

where the constants depend only on K and the fixed annulus geometry.
Choose n so large that L_n exceeds these bounds, with a fixed strict
margin. Then EVERY path in this component stays alive throughout
the final slab. There is no subsequent exit subtraction of size
C L_n^(-beta) against the tiny communication mass s_r^(1+sigma).

Set R_r=K_*/s_r with a fixed sufficiently large K_*. The endpoint
velocity weight a_(R_r) is bounded below by a structural constant
on the component. For every common Borel spatial F(T,.) in [0,1],

    E[1_(T<tau_n)a_(R_r)(V_T)|F(T,X_T)-I|]
                                  >=c s_r^(1+sigma)   (LFR7)

for every deterministic T in the fixed terminal interval. This is a
common SPATIAL submeasure with its actual bounded-speed support;
full-phase overlap in higher dimensions is not asserted.

Take F=m_(n,R_r), integrate over that terminal interval, and compare
with the time-integrated upper estimate (LFR5). It follows that

    R_r^sigma(alpha+H_(n,r))+(r/R_r)^d+E_(n,R_r)
                                      >=c s_r^(1+sigma). (LFR8)

## LFR6. The localized gate and the exact remaining obligation

For sufficiently small fixed r, s_r is comparable to r^sigma and
R_r to r^(-sigma). If d>sigma, the finite hole term is absorbed
exactly as in FSR. Dividing by R_r^sigma gives

    alpha+H_(n,r)
       >=c r^(sigma+2sigma^2)
          -C[n^(-1)+L_n^(alpha-beta)+L_n^(alpha-sigma)]  (LFR9)

for all sufficiently large n after that fixed r. The same conclusion
holds with K_(n,r) in place of H_(n,r), after increasing the coefficient
of the already displayed L_n^(alpha-sigma) residual term.

This applies in every d>=2 since sigma<2. In d=1 the independently
proved full-phase one-jump stopping-source gate is stronger; no
improvement over that exponent is claimed here.

The order is explicit: select alpha and r, set the deterministic
receiver/quiet-slab scales, then take n large enough for the domain
containment and true source/exit/tail errors. Thus the route no longer
requires the continuous MRP limit itself to satisfy a classical
equation. It still requires a NEW estimate for the positive core
response under THESE newly constructed prelimit sign laws. Their
original TSC or MRP precursor budgets cannot be substituted for it.

No uniform such core estimate has been proved. The exact unrestricted
Holder target remains unresolved.

## Exact sources and novelty boundary

- MRP2--3, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25: complete smooth realization,
  full receiving-tail residual, global bound, true post-exit value,
  and uniform upper-stable moment argument. The indicated sections
  were reread for this proof.
- FCS, defect_finite_core_sign_control_source_gate.md,
  2a9c626655b5929c81a4107d760de85779d94f20: extreme-row source algebra.
- FSR, counter_finite_core_spatial_receiver_bridge.md,
  64fa3897c768e0f3b510e820bf6ec303ba5f4a6a: finite receiver pairing,
  core-hole normalization, scaled true range error, and time integration.
- OJC, defect_one_jump_common_feedback_spatial_overlap.md,
  666f7db8ca258d4d48e317c5272a918585fd1b8a: additive final-slab
  spatial submeasure. LFR5 explicitly verifies why different tagwise
  finite feedbacks are harmless on the same no-potential-proposal event.

The new localization step pays incoming exits before the rare-event
probability and keeps the entire successful final slab inside the
classical cylinder. It does not assume a negligible exit probability
relative to the communication mass or discard a true post-jump exit.
