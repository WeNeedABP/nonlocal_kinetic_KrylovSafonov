# Exponential rectangle weights leave one necessary observed-velocity current

Date: 2026-11-02. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
This note removes the three unpaid conditional-information faces from the
RFX closing obligation up to an arbitrarily small, explicitly retained final
face. It does NOT bound the remaining covariance current or resolve the
target theorem.

Dependencies: MRP1 on any chosen finite physical horizon; EPM preserving
the exact original profile martingale and initial joint law; SFC's exact
immutable-label directed balance; PST5's uniform spatial-only copied trace;
and RFX1--6, independently audited at blob
`b5ab7ea32a6d505d45cdd6a0d871b6562f59e5a6` by the trace agent.
The RFX7 bounded-feature extension is not needed. The primary copy density
and its positivity are those of the additive reflected stable copy only.

## EWR1. Fixed-law notation and the exact weighted boundary functional

Use the spatially reflected MRP convention X'=V. The immutable label I is
binary. All expectations and observations refer to ONE original full-row
law, and all copy noises below are independent additive copies with the
same fixed amplitude A>0. Let

    E_Z(t,h)=integral q_Z(t,h)^2/p_Z(t,h),
    E_X(t,h)=integral q_X(t,h)^2/p_X(t,h),
    J(t,h)=E_Z(t,h)-E_X(t,h)>=0,
    r_Z(t,h)=E I-E_Z(t,h),
    r_X(t,h)=E I-E_X(t,h).

Thus 0<=J<=r_X<=1/4 and 0<=r_Z<=r_X. The spatial observation is exactly
the spatial coordinate of the joint phase observation. These are full-law
quantities, without conditioning on survival.

Fix a>0, 0<h0<H and a finite T>0, and put

    w(t,h)=exp[-a(t+h)],       D=partial_t-partial_h.

The decisive elementary identity is D w=0. Define the FOUR actual faces

    B_w(f)= exp(-aT) integral_(h0)^H exp(-ah) f(T,h)dh
             - integral_(h0)^H exp(-ah) f(0,h)dh
             + exp(-ah0) integral_0^T exp(-at) f(t,h0)dt
             - exp(-aH) integral_0^T exp(-at) f(t,H)dt.
                                                               (EWR1.1)

Distributional integration by parts gives

    integral_rectangle w Df = B_w(f).                 (EWR1.2)

There is no interior derivative of the weight. For the immutable label,
SFC therefore gives the exact identity

    integral_rectangle w T_(k-A)^I=B_w(E_Z)=-B_w(r_Z). (EWR1.3)

The last equality uses B_w(constant)=0. Every formula in this note is first
used at h0>0. No absolute integrability at h=0 is asserted or needed.

## EWR2. The remaining J faces have a favorable weighted disposition

Since J>=0, its initial-time face and its upper-horizon face in EWR1.1
are nonpositive. The terminal-time face is bounded by

    exp(-aT) integral_(h0)^H exp(-ah) J(T,h)dh
                         <=exp(-aT)/(4a).            (EWR2.1)

For a sharp profile family indexed by alpha decreasing to zero, fix p>0
and choose h0=h_alpha=alpha^p. PST5, with this FIXED physical T, gives

    epsilon_alpha(T):=integral_0^T r_X(t,h_alpha)dt
       <=C_(T,p)[(log(1/alpha))^(-1/2)+sqrt(alpha)] ->0. (EWR2.2)

Increasing the constant covers the exact fixed lower logarithmic threshold
in PST5. Consequently

    B_w(J)<=exp(-aT)/(4a)+epsilon_alpha(T).            (EWR2.3)

This is an upper bound on the complete four-face expression. It has not
discarded a positive face or identified a terminal posterior with a birth
trace. The final-time term remains explicitly present and is made small
later by choosing one sufficiently large, but FINITE, T.

## EWR3. The actual velocity exit costs no negative power of h0

Use RFX's actual strict crossing tau_R=inf{t:|V_t|>R}, with R above the
common bounded initial velocity support. Let

    delta_R=P(tau_R<=T)<=C T R^(-sigma),
    E_X^R=the unnormalized surviving spatial information,
    Q_R=p_X^R Cov(I,O_v | O_x,t<tau_R),
    W_R(t,h)=2 integral grad b_X^R dot Q_R.

The observations in Q_R use the full joint additive copy. Its conditional
first velocity moment exists at every fixed observed position even when
sigma<=1; this is RFX1--3, not an unconditioned velocity-moment assumption.
RFX gives, including the exact removal-segment contribution at every time
atom of the genuine exit measure,

    D E_X^R=W_R+Exit_R.

The weighted total variation of the exit contribution on the rectangle is
at most delta_R/a: integrate exp(-ah) over h and exp(-at) against the true
exit measure. Static deletion gives

    |F_R(t,h)|<=delta_R,   F_R:=E_X-E_X^R,   F_R(0,h)=0.

Thus |B_w(F_R)|<=3 delta_R/a, by bounding its terminal-time and two
copied-horizon faces separately. Combining E_Z=E_X^R+J+F_R proves

    integral_rectangle w T_(k-A)^I
       =integral_rectangle w W_R+B_w(J)+Err_R,
    |Err_R|<=4 delta_R/a.                            (EWR3.1)

This estimate is uniform in h0>0. It retains the killed law only as an
unnormalized test population of the unchanged original process. Neither
the actual large jumps nor the velocity overshoot at exit is removed from
the original law, and no first moment of that overshoot has been inserted.

## EWR4. A uniform positive initial copied-risk block

Assume balanced initial tags P(I=0)=P(I=1)=1/2 and that the two conditional
initial phase laws pi_0,pi_1 are supported in a common fixed compact K.
These assumptions hold for the normalized raw two-anchor initialization,
and also for the bounded fixed-receiver initialization used by DSC. They
are preserved by EPM. No separation or density of pi_i is required here.

Fix 0<h1<h2<=H and a bounded output phase ball B of positive volume.
The positive continuous additive-copy density satisfies

    m:=inf{k_h(z-z0): h in [h1,h2], z in closure(B), z0 in K}>0.

Write p_i(h,z)=integral k_h(z-z0)pi_i(dz0). Then p_i>=m on B, and the
balanced binary copied-risk density at t=0 is exactly

    p_0 p_1/[2(p_0+p_1)] >= m/4  on B.

Therefore the structural constants

    c0=|B|m/4>0,
    kappa0=c0 integral_(h1)^(h2) exp(-ah)dh>0          (EWR4.1)

satisfy, for every alpha and every h0<h1,

    integral_(h0)^H exp(-ah)r_Z(0,h)dh>=kappa0.       (EWR4.2)

The constants depend on the fixed copy, block and initial support, but not
on alpha or on any regularity of the original row.

Use EWR1.3 and keep the upper-horizon risk face, which has favorable sign.
The terminal risk face costs at most exp(-aT)/(4a), while r_Z<=r_X and
PST pay the lower face. Thus

    integral_rectangle w T_(k-A)^I
       >=kappa0-exp(-aT)/(4a)-epsilon_alpha(T).       (EWR4.3)

This lower bound is a consequence of the genuine initial overlap caused
by the INDEPENDENT copy. It is not an assertion that the two actual
physical colored laws overlap.

## EWR5. The single current that any sharp failure family must sustain

Combine EWR2.3, EWR3.1 and EWR4.3. On the exact same original law,

    integral_[0,T]x[h_alpha,H] exp[-a(t+h)] W_R(t,h)dt dh
       >= kappa0-exp(-aT)/(2a)-4 delta_R/a
                                                -2 epsilon_alpha(T).
                                                               (EWR5.1)

The order of choices is material:

1. Fix the structural additive copy, a>0, initial compact K and copied
   block [h1,h2] inside (0,H]; these fix kappa0>0.
2. Choose ONE finite T so exp(-aT)/(2a)<=kappa0/4. MRP1 is explicitly
   available on every chosen finite horizon. All subsequent profile and
   PST constants may depend on this T; no infinite-time realization is used.
3. Choose ONE finite R, above the initial threshold, so
   4 C T R^(-sigma)/a<=kappa0/4.
4. Let alpha decrease to zero with h_alpha=alpha^p<h1.

Then any such sharp failure family necessarily satisfies

    liminf_(alpha->0) integral_[0,T]x[h_alpha,H]
                 exp[-a(t+h)] W_R(t,h)dt dh >=kappa0/2>0. (EWR5.2)

All original full-row, exact-profile and immutable-label requirements
remain in force. For example, an upper bound tending to zero for THIS
weighted combined covariance current, uniform on the sharp family with
the fixed choices above, would contradict EWR5.2 and close this particular
communication obstruction. No such upper bound is proved here.

The current's exact finite-hidden-coordinate form is

    Q_R=p_X^R Cov(I,V+c_h X | X+G_h^x,t<tau_R),
    c_h=(sigma+1)/(sigma h).

PST controls the copied binary risk, but differentiating it or bounding
this current absolutely at h=0 is not licensed by that trace. RFX's local
moment interpolation still deteriorates as h decreases. The remaining
mathematical task is a favorable estimate or cancellation for the displayed
weighted covariance current that uses the ORIGINAL velocity dynamics.
An estimate for a freely chosen frozen law, a generic bounded spatial
transport field, or an unsupported state trace would not discharge it.

This note makes no new claim about ILE's already established whole SIGNED
immutable-label replacement. The finite-positive-horizon identities above
use I directly. An additional passage to an absolute microscopic statement
for the original clipped profile must still use the precise NBM/FMC/ILE
interfaces already saved in the repository.

## EWR6. The audited local-moment extension removes the exit test entirely

LVM1--4, `trace_actual_local_velocity_moments.md` at blob
`48a07781a46209de2e88237f7ed6ebb6e9072e5c`, was subsequently independently
audited by the copy agent (`copy_audit_actual_local_velocity_moments.md`,
blob `64ddf4312f52035cec167519f99a7e0999ead245`). It supplies a locally
integrable actual spatial flux and observed first velocity moment for
EVERY 0<sigma<2, by a time-collapsed superlinear moment. This is sufficient
for the following stronger, exact version of the reduction.

Let Q=N^1-b_X N be the FULL-law observed-velocity covariance flux and
let chi_Qout be a smooth spatial output cutoff. Define the weighted
current on each positive-h rectangle by the prescribed signed limit

    W_w(h0,H)=lim_(Qout->infinity) integral_[0,T]x[h0,H]
             integral 2 w(t,h) chi_Qout(y) grad b_X dot Q dy dt dh.

LVM proves that this limit exists, that the spatial entropy-flux boundary
vanishes at rate C Qout^(1/q-1) uniformly in 0<h<=H for some q>1, and that

    W_w(h0,H)=B_w(E_X),
    integral_rectangle w T_(k-A)^I=W_w(h0,H)+B_w(J). (EWR6.1)

There is NO exit or deletion error. Repeat EWR2 and EWR4 to obtain

    W_w(h_alpha,H)
       >=kappa0-exp(-aT)/(2a)-2 epsilon_alpha(T).     (EWR6.2)

Choose the same fixed structural copy block, then ONE finite T with
exp(-aT)/(2a)<=kappa0/2, and then let alpha decrease to zero. This gives

    liminf_(alpha->0) W_w(h_alpha,H)>=kappa0/2>0.     (EWR6.3)

No velocity radius is needed in this strengthened statement. The signed
spatial-cutoff limit is taken first at h_alpha>0, as specified above;
global absolute integrability of the covariance integrand is not claimed.
EWR1--5 remain valid as the separately audited killed-population version.
The unresolved task is now a favorable estimate of this FULL original-law
weighted current that uses the actual symmetric velocity dynamics.
