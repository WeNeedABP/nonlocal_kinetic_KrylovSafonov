# The smoothed native union: actual all-order source law, averaged gaps and color retention

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **SMU32**, version 1.
Status: native auxiliary construction and fixed-metric retention;
independent audit requested. The common-mass comparison is still open.

## 1. Frozen inputs and exact native fields

Use the complete ZBU32 native construction at
`13364903477669cc33c67f721b252a011b191c57`, independently audited at
`8cdb95cbcb92dc3cb72bc585b2434829d8358900`. It supplies nonnegative
classical fields

    h_i,j(t,z)=[i+(1-2i)W_j(t,z)+G_i(t,z)+E_j(z)]/alpha,
    i=0,1,

with the SAME original row k_j in [lambda,Lambda], subcritical
receiving growth, exact own-anchor birth `h_i,j(0,z_i)<=2delta_j/alpha`,
and source rate A_j as in ZBU7. Its full original receivers and cutoff
corrections remain prescribed globally. At fixed alpha, j tends to
infinity before alpha tends to zero; A_j tends to a structural upper
bound C_0, while delta_j/alpha tends to zero.

Let

    U_i=inf_(y,c)[h_i,j(t,y,c)+Q_t(x,v;y,c)],
    U=min(U_0,U_1),
    Q_t=|x-y-(t-T_*)(v-c)|^2/(2delta)+b|v-c|^2.

Here U is the compatible envelope, not the original sharp field in
ZBU's notation. Original sharp-modulus and barrier constants are exactly
those of ZBU. Fix any stable order `0<sigma<2`.

The smoothing input is SCM32,
`alternative_semiconcave_uniform_mollification_source.md`, blob
`b4c68977385d1d6a635f03053c869feba41cf9d7`, read in full. Its new
full-tail Jensen estimate is not reproved as a new claim here. The
present note checks its native source/law premise and the original-
contact gap and color interface. The later entropy consequence is
SDE32, `1a0d1f018dca1e6deb955d016ff10a3530c8b92e`.

Use the compatible translations and fixed metric mollifier

    tau_e(t,x,v)=(t,x+e_x+(t-T_*)e_v,v+e_v),
    |e|_Q^2=|e_x|^2/(2delta)+b|e_v|^2,
    rho_eta>=0, int rho_eta=1, supp rho_eta subset {|e|_Q<=eta}.

Define the common smoothed union and the separate smoothed envelopes

    V=int U composed with tau_e rho_eta(e)de,
    V_i=int U_i composed with tau_e rho_eta(e)de.       (SMU1)

In general V need not equal min(V_0,V_1). Section 5 proves the exact
equality needed on the low-height region, rather than assuming it.

## 2. The pure envelope source required by SCM is valid

At a phase/time differentiability point of U, every true active contact
(i,y,c) has the same material derivative `TU=T h_i,j(t,y,c)`. Write

    a_w=delta_w^2 U,
    delta_w^2 h_i,j=a_w+G_w+G_(-w),     G_w>=0,
    m=(Lambda+lambda)/2,      r_*=Lambda/2.

The complete original same-penalty gaps are those of UGL. The scalar
inequality for the minimizing row is

    [(m-r_*sign(a_w))-k_j]a_w<=-(lambda/2)|a_w|.

Combining this with the ORIGINAL h_i,j source, and retaining the
negative original receiving-gap term, gives

    TU+P^-U+(lambda/8)A_(h_i,j)+(lambda/8)A_U<=A_j,
    P^-U=(1/2)int [m a_w-r_*|a_w|]nu(dw).             (SMU2)

Indeed the collision margin gives `(lambda/4)A_U` and
`(lambda/2)int(G_w+G_-w)nu`; these dominate the two displayed
curvature terms because `A_h<=A_U+int(G_w+G_-w)nu`.

Choose a Borel true contact minimizing A_h among the compact active
contact set, and let

    ell=(lambda/8)min_active A_h,
    Res=ell+(lambda/8)A_U.                            (SMU3)

At the fixed classical stage, U is locally Lipschitz in time and phase,
its active contacts stay in compact sets, and A_h is continuous there
by original classical regularity and subcritical tails. Thus ell is
nonnegative and lower semicontinuous. The full A_U is lower
semicontinuous by increasing finite-annulus integrals. Semiconcavity
gives a locally finite phase Hessian measure; its standard twice-
integrated difference bound gives `||delta_w^2U||_(L1(K))<=C_K|w|^2`
on small marks. Full subcritical tails give local integrability on
large marks. Therefore A_U, P^-U and Res are locally integrable in
phase, locally uniformly on compact time strips, as required by SCM.

Consequently (SMU2) with Res holds almost everywhere on the all-contact-
valid source region, in exactly SCM11's sense. It does not assign a
finite pointwise operator at a singular concave corner. Averaging gives
the source valid at every phase for almost every physical time; the
exceptional physical times have zero dt occupation. All these facts
are established at the fixed classical stage before any native limit.

## 3. All translated contacts remain valid in the growing native box

Fix delta<=1, b>=1, eta<=1, the focus and a finite future buffer. The
Euclidean displacement of tau_e on this strip is bounded by a fixed
constant depending on these parameters. On the center construction
box `|x|,|v|<3R_j/4`, the translated centers remain inside, say,
`|x|,|v|<13R_j/16` for all sufficiently large j.

At those translated centers the zero-penalty competitor has size at
most `C_alpha(1+R_j^(2alpha))`. Every true contact of U there therefore
has metric penalty at most that value, and hence lies at Euclidean
distance `C_alpha R_j^alpha` from its translated center. Since alpha<1,
this is smaller than R_j/16 for large j. EVERY translated true contact
over the construction cutoff is consequently inside the original
source-valid box `|y|,|c|<R_j`. This verifies the whole contact set,
not only the contact chosen in (SMU3).

The translated small-power growth remains subcritical. V is smooth in
phase and continuous in time; its local Hessian bounds follow directly
from its compact phase convolution, or quantitatively from SDE4.
All literal velocity receivers are retained, including those outside
the approximation box.

## 4. The actual smoothed source law and its honest exit

Choose fixed `sigma<kappa<2`, epsilon>0, and the common full selector

    q_V=m-r_* delta_w^2V/
             sqrt((delta_w^2V)^2+epsilon^2 min(|w|^kappa,1)^2).

SCM's full-tail estimate and (SMU2)-(SMU3) give

    TV+L_(q_V)V+overline(Res)
       <=A_j+C_epsilon+C_eta(V+eta^2)^theta,
    overline(Res)=int Res composed with tau_e rho_eta(e)de,
    beta_eta=min(sigma,1-sigma/2),
    theta=(2-sigma-beta_eta)/2 in (0,1),
    C_eta=C_(d,sigma)r_* (A_Q^*)^(sigma/2)eta^beta_eta,
    C_epsilon=(r_* epsilon |S^(d-1)|/2)
                                      [1/(kappa-sigma)+1/sigma]. (SMU4)

Here `A_Q^*=sup_t[b+(t-T_*)^2/(2delta)]`. The averaged residue is
still evaluated on the ORIGINAL translated true contacts.

There is an actual full law carrying (SMU4) before its honest exit
tau_j from `|x|,|v|<R_j/2`, with physical X'=V_velocity. For precision,
construct it with the UGL slowing cutoff chi, equal to one near that
box, compactly supported in the translated all-contact-valid region,
and with a strict future physical-time buffer. Multiply the ENTIRE
physical generator by chi, including the time clock and transport.
Delete only an inner symmetric velocity annulus initially.

At finite annulus, ordinary free-flight/jump construction is available.
The source inequality is valid at all phases for almost every physical
time. V is locally absolutely continuous in that time and smooth in
phase, so its free-flight chain rule uses precisely TV. A deterministic
time-null exceptional set contributes zero after the increasing physical
clock; where the clock is frozen, the entire source is multiplied by
zero. The removed inner collision of the smooth V costs only
`C_K r_small^(2-sigma)` at the fixed stage.

The upper-row maximal and spare-moment bounds are uniform in this inner
cutoff. They give tightness, no added Brownian part, and uniform
integrability of subcritical literal receiver values at bounded stops.
The full generator is continuous on smooth compact tests because
q_V is continuous in time and phase for each nonzero mark and bounded
by the fixed stable row. The limit has the exact full compensator.

In the conditional source inequalities, the nonnegative averaged
residue passes by lower semicontinuity/Fatou. The positive source
`C_eta(V+eta^2)^theta` is continuous and has smaller growth than V,
so the spare moment gives its required uniform integrability. The
same nonnegative scalar Bihari estimate as SCM17 bounds its accumulated
expectation. Monotone class then supplies the conditional source
supermartingale. It is of class D: V at stops is uniformly integrable,
the positive source integral is integrable, and the nonnegative residue
has finite expected terminal integral. Only AFTER this construction
take the honest source-domain exit.

Put y0_j=E V(0,Z_0), a_j=A_j+C_epsilon, and

    B_j(T)=[(y0_j+eta^2+a_j T)^(1-theta)
                         +(1-theta)C_eta T]^(1/(1-theta)),
    W_j(T)=y0_j+a_j T+C_eta T B_j(T)^theta.             (SMU5)

Then for every bounded stop theta_stop<=T wedge tau_j,

    E V(theta_stop,Z_theta_stop)
      +E int_0^theta_stop overline(Res)dt<=W_j(T).      (SMU6)

The bound follows from the conditional source with its ACTUAL integral
source, using `E V(t wedge tau_j)+eta^2<=B_j(T)` and concavity. It
retains the literal overshoot at a velocity exit. Continue by midpoint
from that actual exit phase when a full-horizon law is needed.

The original upper-row maximal estimate gives
`P(tau_j<=T)<=C R_j^(-beta_mom)->0`. The true exit height also tends
to zero in mean at fixed alpha. The proof is the ZBU/NUI growth split:
the compact compatible shifts add only a fixed displacement, while
the cutoff contribution is `C_alpha M_j` and the other terms grow as
`C_alpha(1+|Z|^(2alpha))`. The spare beta_mom moment gives the same
negative powers `R_j^(alpha-beta_mom)` and
`R_j^(2alpha-beta_mom)`, with 2alpha<beta_mom. No exit map is passed
through a weak limit and no receiving height is replaced by zero.

## 5. One color across every averaging offset on a low sublevel

Fix a height H>eta^2 and put

    H_tilde=(sqrt(H)+2eta)^2,
    H_hat=(sqrt(H)+3eta)^2.                            (SMU7)

If V(t,z)<=H, then for EVERY offset in the support of rho_eta,

    U(tau_e z)<=H_tilde.                              (SMU8)

Indeed any two shifted square roots differ by at most 2eta; the
reverse L2 triangle inequality against the averaging measure gives
`sqrt(U(tau_e z))<=sqrt(V(t,z))+2eta`.

Every original contact at tau_e z has field value and penalty at most
H_tilde. Viewed from the unshifted center z, its metric distance is
at most `sqrt(H_tilde)+eta=sqrt(H)+3eta`; thus its penalty from z is
at most H_hat. Choose the original fixed metric so that

    D_(H_hat)=2sqrt(H_hat/b)
       +[2sqrt(2delta H_hat)+2S sqrt(H_hat/b)]^(1/(1+sigma))
       <=e^(-L),

    gamma_*:=L-2H_hat-2c_0-C_B e^(-L)>0.              (SMU9)

Any two of these original contacts, even over different offsets, then
have kinetic separation at most e^(-L). They lie inside the R_j box
for large j, so the nonconstant cutoffs vanish in comparisons and
the unit sharp modulus and original barrier derivative apply.

The ZBU complementary-field algebra consequently forbids two such
contacts of opposite colors: each field value is at most H_hat,
whereas comparing opposite fields would force

    0 >= gamma_(alpha,j)
       :=[2e^(-c_0 alpha)-1-e^(-alpha L)-2delta_j]/alpha
                             -2H_hat-C_B e^(-L)>0     (SMU10)

for small enough alpha and then large enough j. This argument uses
the fields and penalty bounds, not a claim that the contacts minimize
the unshifted envelope. Hence ALL shifted true contacts have one
common color whenever V<=H.

For that color i, `U(tau_e z)=U_i(tau_e z)` for every offset, so

    V(t,z)=V_i(t,z)<=H.                               (SMU11)

Moreover at most one of V_0,V_1 can be <=H at a center. If both were,
apply the same square-root argument separately to U_0 and U_1; their
shifted contacts satisfy the same H_tilde/H_hat bounds and yield
the same contradiction. The two V_i are continuous. Thus (SMU11)
defines a Borel low-color decoder whose continuous change would
require a high-height crossing; low ties are impossible.

## 6. The full averaged receiver gap pays actual low-to-low flips

At each translated sender select the same Borel original contact that
defines ell in (SMU3), and let G_e(t,z,w) be its complete original
same-penalty receiver gap against `U(tau_e(z+(0,w)))`. Set

    Gbar(t,z,w)=int G_e(t,z,w)rho_eta(e)de>=0.          (SMU12)

The exact receiver identity at each offset gives

    int Gbar(t,z,w)nu(dw)
       <=(1/2)int [A_(h_contact_e)+A_U(tau_e z)]rho_eta(e)de.

Compensate with the ACTUAL q_V row and use (SMU6). Since
`q_V<=q_+=Lambda+lambda/2`,

    E sum_(0<s<=T wedge tau_j) Gbar(s,Z_(s-),Delta V_s)
       <=C_gap W_j(T),    C_gap=4q_+/lambda.           (SMU13)

This is the existing averaged source reserve; it is not a new budget.
One may view the integral as an independent auxiliary offset at each
evaluation, but no actual mark, contact tag or receiving point is
changed in (SMU12).

Suppose an actual jump occurs strictly before tau_j, has V-envelope
height <=H at both ends, and changes the low color. Both centers are
then live in the source box. At every SAME offset e, the selected prejump
contact has the old color, every postjump contact the new one, and
their penalties from the translated postjump center are at most
H_tilde. The literal shifted prejump original receiver keeps its
prejump penalty. ZBU's complete gap calculation therefore gives

    G_e(t,z,w)>=gamma_(alpha,j)                       (SMU14)

for every offset, using H_hat as the harmless larger height bound.
In particular Gbar has the same lower bound. The average has not
weakened the cost of an actual low-to-low flip strictly before exit.
No such lower bound is asserted for the exit jump: its receiving
contact can leave the original sharp-modulus/cutoff comparison region.
The literal exit gap remains in the nonnegative sum (SMU13).

The nonnegative source supermartingale stopped at the first height
hit gives probability at most W_j(T)/H, by (SMU6). Birth at the own
tagged anchor is correct: the fixed original own-anchor competitor
gives for every offset

    U_I(0,tau_e z_I)<=2delta_j/alpha+|e|_Q^2,
    V_I(0,z_I)<=2delta_j/alpha+eta^2.                  (SMU15)

For large j this is below H. Since at most one V_i is low, (SMU11)
forces the initial low color to be I. There is no separate constant
initial mismatch term. Combining (SMU13)-(SMU15),

    P(high height by T wedge tau_j or low-color flip at s<=T, s<tau_j)
       <=W_j(T)/H+C_gap W_j(T)/gamma_(alpha,j).        (SMU16)

Add only the actual domain-exit probability for a full-horizon retained
bit. The limit of gamma_(alpha,j) in the prescribed order is gamma_*.
The retained bit is the common low ACTIVE color of all shifted contacts.
It is not asserted to equal the raw sharp profile at the center.

## 7. Original work, source scale and the all-order entropy consequence

At every selected translated original contact,

    A_Wj<=alpha A_h+C alpha+C M_j R_j^(-sigma),
    |T W_j|<=h_j+(Lambda/2)A_Wj.

Averaging these SAME contacts and using (SMU6) proves

    E int_0^(T wedge tau_j) int
       [A_Wj+|T W_j|](t,Y_(e,t),C_(e,t))rho_eta(e)de dt
                       <=C alpha[W_j(T)+T]+o_j(1).   (SMU17)

This is original absolute curvature/material work at an averaged
true-contact law. It is not work at the unshifted center or on an
unpaid contact-image distribution.

Here is a concrete parameter order keeping the source bounded. Choose
H>=1 and L with `L>2(H+1)+2c_0+C_B e^(-L)`, then fix a metric satisfying
`D_(H+1)<=e^(-L)`. Only afterward choose eta so that

    (sqrt(H)+3eta)^2<=H+1,
    eta^2<=T,            C_eta<=1.                   (SMU18)

All choices are fixed before alpha and j. The first can be ensured by
`eta<=1/[12(1+sqrt H)]`; the last by a fixed multiple of
`(A_Q^*)^[-sigma/(2beta_eta)]`, with its displayed structural constant.
For T<=1 and fixed epsilon,kappa, (SMU5) then gives

    limsup_j W_j(T)<=C_(sigma,tuple,epsilon,kappa) T,  (SMU19)

uniformly in small alpha, H,L and the chosen metric. Indeed the birth
term is at most eta^2+o_j, a_j is uniformly bounded, and in B_j(T)
the additional term C_eta T is at most a fixed multiple of T^(1-theta).
The nonlinear averaged source is therefore paid without a new height
cutoff or a metric-dependent source rate.

SDE32 now applies to THIS constructed law, so its actual phase-time
occupation has a critical square-Dini budget and LlogL bound for every
sigma<2. With the metric chosen comparably to the ZBU thresholds and
eta comparably to the minimum thresholds in (SMU18),

    log A_Q^*=O_sigma(L+log(2+H)),
    log(1/eta)=O_(sigma,tuple)(L+log(2+H)+log(1/T)).

Thus SDE13 yields a full physical-time critical budget of order

    T C_(sigma,tuple,epsilon,kappa)
                    [1+L+log(2+H)+log(1/T)].          (SMU20)

This is still a logarithmic metric cost, now available for every fixed
stable order. The actual initial eta^2 cost and the full regularizer
source are included. The EAD entropy constant retains its own horizon
and moment dependence; (SMU20) is not a horizon-independent endpoint
kernel bound.

## 8. Remaining quantitative obligation

The construction gives one actual common state row, full original
receiving tails, original work averaged on true contacts, genuine
source/exit control, all-order phase-time uniform integrability, and
constant-accuracy active-color retention at fixed metric. It does not
prove that two retained populations have a common original-contact
component of mass exceeding (SMU16).

In particular, phase-time absolute continuity is not automatically a
uniform common component, and the raw sharp field at the center is
not a fixed-metric approximation of the retained active color. The
existing source/error certificate remains O(T/H+T/gamma_*), while
communication and any contact-image transfer retain their metric,
time and smoothing dependencies. The next action is to compare those
quantities on this exact all-order law. The unrestricted target remains
open.
