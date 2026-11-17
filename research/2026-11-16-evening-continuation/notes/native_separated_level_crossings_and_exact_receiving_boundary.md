# Separated-level crossings: paid large marks and the exact receiving boundary

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **SLB26**, version 1.
Status: complete auxiliary reduction and snapshot calibration;
independent audit requested. The instantaneous small-mark source
crossing bound remains OPEN.

NSM and RGT rule out overstrong fresh receiving-energy estimates,
including a fixed smooth gray transform. Their fine pairs do not
necessarily cross two separated values. This note tests that stricter
quantity on the actual native law. Its large physical marks are paid
directly by source fidelity. Its complete ordinary/counted occupation
and newborn-age measure are also paid. The age-zero, arbitrarily
small-mark source density is the precise remaining obligation.

## 1. The same source and a fixed value gap

Fix 0<a<b<1 and put Delta=b-a. On NLA's same actual pre-reward strip,
let U be the bounded harmonic future field, I the original immutable
bit, and

    B_i(t,dx,dv)=m_i(t,dx)eta(v)dv,
    eta=g^2/Z,       g(v)=c<v>^(-m),       m=d+sigma,
    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v).                    (SLB1)

The original full row has the fixed upper/lower bounds and increment
evenness. All tails and canonical natural drift conventions are kept.
Define the nonnegative separated crossing indicator

    K_(a,b)(u,u')=1_{min(u,u')<=a, max(u,u')>=b}.         (SLB2)

Its integral against the physical jump measure has no cancellation or
PV convention: it is a nonnegative jump count rate. At each native
smooth stage it is finite, because bounded velocity derivatives and
the fixed value gap exclude sufficiently small marks at that stage.
No uniform exclusion radius is assumed.

Let epsilon_B(t)=E_(B_t)|U-I|. NLA supplies
int epsilon_B(t)dt<=C delta, as well as the ordinary and actual
reset-counted terminal fidelity of the same future reward.

## 2. Every mark above a positive physical cutoff is paid

For 0<r<=1, the full Student convolution estimate gives

    sup_v int_(|w|>r) Q(t,x,v,w)nu(dw)<=C r^(-sigma).   (SLB3)

The receiving adjoint obeys the SAME domination after integration
against eta:

    int eta(v) int_(|w|>r) Q(t,x,v,w) f(v+w)nu(dw)dv
                        <=C r^(-sigma) int eta(u)f(u)du

for every nonnegative f. To check it, set u=v+w and use q<=Lambda.
The receiving coefficient divided by eta(u) is bounded by

    Lambda int_(|w|>r) g(u-w)/g(u)nu(dw).

This is bounded by C r^(-sigma). On r<|w|<=1 the relative Student
ratio is bounded. On |w|>1 split the convolution into
|w|<=|u|/2 and its complement; integrability and the common tail
exponent d+sigma give a constant times g(u). Bounded u is handled
directly. This proves the estimate for the COMPLETE large tail.
It does not assert endpoint reversibility or replace q(u-w,w) by
q(u,-w).

For either I=0 or I=1,

    K_(a,b)(u,u')
       <=[|u-I|+|u'-I|]/min(b,1-a).                    (SLB4)

Indeed a crossing has an endpoint at least b if I=0, and an endpoint
at most a if I=1. Apply SLB3 to the sender error and its receiving
adjoint bound to the receiver error. This proves the literal-source
estimate

    BOX:
    E_(B_t) int_(|w|>r) Q K_(a,b)(U,U')nu(dw)
                           <=C_(a,b) r^(-sigma)epsilon_B(t).
                                                               (SLB5)

In particular the time-integrated source cost is at most
C_(a,b) delta r^(-sigma). Taking r=delta^theta with
0<theta<1/sigma makes this vanish. Every exit-causing receiver is
included. The estimate is uniform over the physical source position
and hence retains its actual parent marginal.

Thus any unbounded separated-level source obstruction would have to
concentrate on physical marks tending to zero faster than a paid
cutoff. Compactness of the receiver velocity alone is not a proof
that this remaining contribution is small; Section 5 calibrates that
distinction without claiming an actual harmonic counterexample.

## 3. A smooth convex hinge detects every separated crossing

Let t_*=(a+b)/2. Choose a smooth nondecreasing function beta with
0<=beta<=1, beta=0 below t_*-Delta/8, beta=1 above
t_*+Delta/8, and define on [0,1]

    Phi_0(s)=int_0^s beta(r)dr,
    Phi_1(s)=Phi_0(s)-s+1-Phi_0(1).                    (SLB6)

Both functions are convex, nonnegative, 1-Lipschitz, and vanish
at their respective bit: Phi_0(0)=Phi_1(1)=0. Moreover

    Phi_I(s)<=|s-I|,       0<=s<=1.

They differ by an affine function, so their jump Bregman remainders
coincide:

    J_*(u,u')=Phi_i(u')-Phi_i(u)-Phi_i'(u)(u'-u)>=0.
                                                               (SLB7)

Below the transition Phi_0 is zero; above it Phi_0(s)=s-t_eff
for a t_eff in [t_*-Delta/8,t_*+Delta/8]. An upward separated
crossing has J_*=u'-t_eff>=3Delta/8. A downward separated crossing
has J_*=t_eff-u'>=3Delta/8. Hence, conservatively,

    BOX: J_*(u,u')>=(Delta/4)K_(a,b)(u,u').              (SLB8)

This uses a fixed smooth convex function, so no singular Tanaka
derivative or threshold-level local-time convention is needed.
It is a Bregman crossing detector, not Gamma of a gray cutoff.

## 4. Complete actual occupation and newborn-age budgets

Let Y be the SAME future spatial time-average reward. On the whole
finite horizon use its full conditional martingale

    M_t=E[Y|F_t]=R_t+U(t,Z_t),

where R_t is the already accumulated spatial reward and is zero
before the reward strip. The actual jump of M equals the jump of U.
On the pre-reward strip M=U. Conditional on the original I, smooth
convex Ito/Dynkin gives the nonnegative drift

    Jcal_t=int Q J_*(M_t,M_t+Delta_w U)nu(dw).

There is no Brownian term in the native pure-jump process. All
compensated small marks are included through the convex chain rule.
The ordinary endpoint identity and Phi_I<=|.-I| give

    E int Jcal_t dt
       =E[Phi_I(Y)-Phi_I(M_0)]<=E|Y-I|<=C delta.        (SLB9)

Let N_t count genuine later constant-rate product resets, starting
at zero after the initial product birth. The count-times-Phi product
uses the TRUE receiving Phi value at a reset. Therefore

    E[N_H Phi_I(Y)]
      =E int N_(t-) Jcal_t dt
        +a_* E int int eta(v)
                    Phi_I(R_t+U(t,X_t,v))dv dt.        (SLB10)

The second term is nonnegative. Consequently NLA's counted terminal
fidelity gives E int(1+N_t)Jcal_t dt<=C delta. This formula retains
the accumulated reward after its start; it does not apply a harmonic
identity to the forced remaining field by itself.

On the pre-reward strip SLB8 now yields

    E int(1+N_t)int Q K_(a,b)(U,U')nu(dw)dt
                                      <=C delta/Delta. (SLB11)

The analogous terminal-count version follows from the deterministic
count compensator, as in NLA. These are complete actual-path budgets.

There is also a precise newborn-age statement. Select true reset
times R in an earlier source strip such that R+Delta_t remains
strictly before the reward strip, with one fixed Delta_t>0. Let
0<=G_R<=1 be a prescribed predictable gate at the reset; no future
path is used, and the gate does not select its receiver. Define

    A_J(u)=E sum_R G_R int Q(R+u,Z_(R+u),w)
              J_*(U(R+u,Z_(R+u)),U(R+u,Z_(R+u)+(0,w)))nu(dw).

Conditional Dynkin after each ACTUAL receiving reset gives

    int_0^h A_J(u)du
      =E sum_R G_R[Phi_I(U(R+h,Z_(R+h)))-Phi_I(U(R,Z_R))]
      <=E[N_H|Y-I|]<=C delta,       0<h<=Delta_t.       (SLB12)

For the upper bound, conditional Jensen gives
Phi_I(U(R+h))<=E[Phi_I(Y)|F_(R+h)], and the initial Phi is
nonnegative. All futures are the unchanged actual futures of the
same parent path; no independent reference continuation is inserted.

Replacing J_* by K_(a,b) in A_J defines A_K. SLB8 implies

    int_0^Delta_t A_K(u)du<=C delta/Delta.              (SLB13)

At u=0 its literal reset compensation is the fresh receiving rate

    A_K(0)=a_* E int gate(t) int eta(v) int Q(t,X_t,v,w)
                              K_(a,b)(U,U')nu(dw)dv dt. (SLB14)

SLB13 bounds a positive AGE MEASURE. It does not bound the boundary
density SLB14. At each fixed smooth stage that boundary value is
well-defined; no uniform continuity or trace theorem in age has
been established. An exponential age average costs at most
C delta/(Delta h), exactly the same kind of actual recent budget
as in BAT/CMH/JHT. This observation does not remove the factor 1/h
from an instantaneous fresh source.

## 5. Compact smooth snapshot calibration of the remaining gap

The following construction is NOT a harmonic field, a future reward,
or a target counterexample. It only prevents an algebraic conclusion
from source fidelity and compact receiver velocities alone.

Keep the original constant row q=1 and its natural Student ground.
Fix a smooth bump chi, equal to one on B_1 and supported in B_2.
For delta_N=2^(-N), choose epsilon_N=2^(-kN) with
k>max(1/d,1/sigma). Inside one fixed compact cube choose

    n_N=floor(c delta_N epsilon_N^(-d))

centers separated by 10 epsilon_N. Such a packing exists for one
fixed small c because delta_N tends to zero. Put

    u_N(v)=sum_(j=1)^(n_N) chi((v-v_j)/epsilon_N),
    I=0.

The supports are disjoint, so 0<=u_N<=1 and
int eta(v)u_N(v)dv<=C delta_N. Every velocity in a core ball
B_(epsilon_N)(v_j) has value one, while every point in the annulus
3epsilon_N<|v'-v_j|<4epsilon_N has value zero and meets no other
bump. These pairs cross every fixed 0<a<b<1. Their physical mark
lengths lie between 2epsilon_N and 5epsilon_N, and both endpoints
remain in one fixed velocity compact, where the ground ratios and
eta are bounded above and below.

Each core/annulus pair integral is therefore at least
c epsilon_N^(d-sigma). Summing yields

    int eta(v)int Q(v,w)K_(a,b)(u_N(v),u_N(v+w))nu(dw)dv
       >=c delta_N epsilon_N^(-sigma)
       =c 2^((k sigma-1)N) ->infinity.                 (SLB15)

All this cost is at physical marks tending to zero. The construction
is consistent with SLB5, whose fixed-cutoff contribution is paid.
Its missing actual future-harmonic equation is substantial: a static
unit-height bump has a large generator at its maximum, and no bounded
transport or fixed-gap native field realizing these profiles has
been supplied. This elementary calibration is not presented as a
new dynamical obstruction or as a replacement for RGT.

## 6. Exact remaining task and provenance

The narrowed question is whether the full native future chronology
and two-color coarse structure can pay the small-mark part of SLB14,
or its signed combination with the already retained physical forms.
The result would have to use more than compact velocities, a fixed
smooth transform, or unweighted source fidelity. The positive
newborn-age crossing budget does not by itself provide its trace.

Sources and scope checks:

- NLA, **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**, supplies the
  actual future reward, true resets, ordinary/count fidelity and
  Student full-rate bounds used here;
- BAT26, **8d6da52bcd740099d1f77f54789e406553136dbf**, already separates
  the complete positive receiving-age bracket measure from its age-zero
  trace; SLB12--14 are its smooth convex crossing specialization;
- NSM26, **d1f525f036e9748beae35ca0737cdaa502488983**, establishes the
  actual time-average/full-martingale chronology for its one-color
  energy diagnostic;
- RGT26, **afec2527e8471fb27d532a8d132757bf1a0653e4**, excludes a full
  smooth-gray energy payment but explicitly leaves separated levels open;
- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  retains actual gray exits and jumps that skip the gray band in the
  original folded-clock construction. It is not an instantaneous
  receiving-crossing bound and is not used as one here.

The new role of this note is the literal full-tail cutoff payment,
the exact two-color affine-complement hinge detector, and a precise
description of the remaining source boundary. It does not settle
JSG's signed source gate or the unrestricted Holder problem.
