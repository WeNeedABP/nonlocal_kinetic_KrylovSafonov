# Genuine product resets give a maximal fidelity estimate for velocity regularizations

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PSM**, version 1.
Status: proved auxiliary estimate, independent audit requested.
This is a maximal estimate over ACTUAL product-reset events. It does not
claim a bound at every stopping time for the instantaneous regularized
field, and does not identify a spatial crossing time with a reset time.

## 1. Same field, same law, and the genuine marked channel

Fix one native classical stage of NGB. Work before the fixed reward
support, on a strip ending at T_1. Let F be the NGB limiting Bellman
envelope and U the NLA harmonic value for the SAME reward and the SAME
full natural baseline. Thus

    0<=U<=F<=1.

The natural ground is g=epsilon_0 r, where
r(v)=c< v >^(-d-sigma), and a_*=int r(v)g(v)dv. The immutable label is
I in {0,1}. All original first-source cohorts and their unchanged
continuations are retained.

Use the genuine original-even channel already reserved in NGB section 6:

    original mark density:
        g(v)[r(v+w)+r(v-w)]dw;
    natural mark density:
        g(v+w)[r(v+w)+r(v-w)]dw.                (PSM1)

Its natural total rate ell_ev(v) is structurally bounded. Its original
coefficient relative to nu(dw)=|w|^(-d-sigma)dw is an even bounded
function a_ev(v,w); write A_ev=sup|a_ev|<infinity. Its product half,
after u=v+w, has density r(u)g(u)du. Consequently it has constant rate
a_* and independent receiving density

    eta(u)=r(u)g(u)/a_* .                       (PSM2)

Let T_k denote the ACTUAL marked product events after the original
birth. The current physical position X is unchanged at an event and
the receiving velocity has law eta conditional on its premark history.
The reflected half in PSM1 is retained in the law and in the estimate
below. No product half is asserted to be increment-even by itself.

## 2. A pointwise conditional future-work bound

The NGB classical approximants F_n satisfy, on the same baseline,

    F_n(t,z)-U(t,z)=E_(t,z) int_t^H J_n(s,Z_s)ds,
    (kappa/2) A_(g,delta_n,R_n) F_n <= J_n+C epsilon_n,

where kappa is the fixed Bellman control margin. The physical law is
not truncated. Local-uniform F_n->F, expanding control annuli, and
Fatou on the joint path/time/mark measure therefore give, from EVERY
starting state and time,

    E_(t,z) int_t^H A_gF(s,Z_s)ds
           <=(2/kappa)[F(t,z)-U(t,z)].          (PSM3)

This retains the actual nonnegative future-work potential F-U, rather
than replacing it by a uniform constant. It is a full receiving-mark
statement. No derivative or classical equation for F is used.

Before T_1 each F_n(t,Z_t) is a bounded nonnegative supermartingale;
its drift is -J_n. Passing its conditional inequality by bounded
convergence shows the same for F(t,Z_t). The harmonic U(t,Z_t) is a
bounded martingale there. For a fixed bit i define

    h_0(t,z)=F(t,z),        h_1(t,z)=1-U(t,z).   (PSM4)

Both are nonnegative supermartingales before T_1, and

    |F-i|<=h_i,       0<=F-U<=h_i,
    E_(t,z)|F(s,Z_s)-i|<=h_i(t,z),  t<=s<=T_1. (PSM5)

The same conditional statements hold after bounded stopping times by
the fixed-stage strong Markov construction and bounded optional
sampling. This is a statement about F and U, not about a regularization
of either field.

## 3. Full even-channel receiving error is paid at its sender

For any f in [0,1] and i in {0,1}, binary affinity gives the EXACT
finite-channel identity

    int Q_ev(v,w)|f(v+w)-i|nu(dw)
      =ell_ev(v)|f(v)-i|+(1-2i)L_(Q_ev)f(v).    (PSM6)

Because a_ev is even BEFORE the natural transform,

    L_(Q_ev)f=(1/2)int a_ev(v,w)D_gf(v,w)nu(dw).

All channel integrals are finite. In particular, with f=F,

    int Q_ev|F(v+w)-i|nu(dw)
         <=C|F(v)-i|+(A_ev/2)A_gF(v).          (PSM7)

The product receiving error is bounded by the left side of PSM7
because it is one nonnegative half of this genuine even channel.
Marked compensation, followed by PSM3--5, therefore proves

    E_(t,z) sum_(t<T_k<=T_1)
             |F(T_k,X_(T_k),V_(T_k))-i|
         <=C h_i(t,z).                         (PSM8)

Here C depends on the structural horizon, channel and control margin,
not on the native index. PSM8 is conditional on a starting state; it
does not require the starting velocity to have a product distribution.
The proof uses the full original sender work and both channel halves;
it does not request an instantaneous curvature trace at a receiver.

## 4. Product receiving averages preserve regularized fidelity

For the Student convolution of VSC/VSR let

    g_l=P_lg,       F_l=P_l(gF)/g_l,       0<l<=L.

Its exact positive binary affinity and symmetry give

    int r(v)g_l(v)|F_l(v)-i|dv
       =int g(w)|F(w)-i|P_lr(w)dw.             (PSM9)

The complete Student convolution estimates g_l comparable to g and
P_lr<=C_Lr yield the conditional product-receiver comparison

    int eta(v)|F_l(t,x,v)-i|dv
           <=C_L int eta(v)|F(t,x,v)-i|dv.     (PSM10)

This is pointwise in (t,x,i). It is therefore available at every
premark product history. The same assertion holds for the EXACT
stable semigroup regularization of SVS,

    g_a=P_ag,       F_a=P_a(gF)/g_a,      0<a<=A,

because P_ar<=exp(CA)r and g_a is uniformly comparable to g. The
constant then depends on A. Neither statement costs a negative power
of the smoothing scale. The zero-scale value can also be included by
continuity or the identity kernel.

Let l_t in (0,L] be any predictable scale rule. In particular the rule
may depend on the premark physical path, the original known label for
the purpose of this estimate, or a fixed artificial horizon. It must
not be selected using the new receiving mark. Applying PSM10
conditionally at each actual product event and then summing proves

    E_(t,z) sum_(t<T_k<=T_1)
         |F_(l_(T_k))(T_k,X_(T_k),V_(T_k))-i|
             <=C_L h_i(t,z).                  (PSM11)

The identical result holds for a predictable stable-semigroup age
a_t in (0,A], including a_t=kappa_ref(T-t). Any predictable
nonnegative event weights bounded by one may be included on the left.
This changes neither the receiver law nor the underlying process.

## 5. A simultaneous maximal estimate on the genuine event skeleton

For every eta_0>0, Markov's inequality applied to PSM11 gives

    P_(t,z)(there is t<T_k<=T_1 with
       |F_(l_(T_k))(T_k,X_(T_k),V_(T_k))-i|>eta_0)
          <=C_L h_i(t,z)/eta_0.               (PSM12)

Equivalently the expected maximum over these actual events, with
empty maximum zero, is at most C_Lh_i(t,z). A problematic event may
be chosen AFTER seeing the receiving mark: the union/max estimate
already includes all actual events. Only the scale rule in PSM11
is required to be premark predictable.

At an arbitrary bounded stopping time tau<=T_1, conditional application
of PSM11--12 to the future events gives the same right side
C_L h_I(tau,Z_tau), or C_Lh_I(tau,Z_tau)/eta_0 for the probability.
This is a conditional bound for FUTURE event samples, not a bound for
|F_l(tau,Z_tau)-I| at tau itself.

For the actual original source cohort, NGB's source estimate for F
and NLA's same-reward estimate for U give

    E h_I(S,Z_S)<=C d_j.

Thus after averaging over the unchanged source the complete postbirth
event sum and its maximum in PSM11--12 are O(d_j), uniformly in the
predictable smoothing rule. The literal initial product event may
also be included: PSM9--10 and the original source fidelity pay it
separately. In particular,

    E max_(original birth and all later product resets)
           |regularized F-I| <=C_L d_j.       (PSM13)

All statements are made at a fixed native stage and then use the same
native limit order as NGB. They introduce no new population or future
reward and suppress no receiving tail.

## 6. Exact remaining stopping-time obligation

PSM supplies an honest simultaneous stopping-face upgrade, but only
on the genuine finite-rate product-event skeleton. It does not imply

    E sup_(S<=t<=T_1)|F_l(t,X_t,V_t)-I|<=C_Ld_j,

nor any corresponding fixed-threshold estimate at every physical
stopping time. A large instantaneous receiver average could, as far
as the present bounds show, last for a short interval containing no
product reset. The pointwise VSC error bound by l^sigma A_gF has no
arbitrary stopping trace, and PSM3 pays a future integral, not that
trace. No such inference is used here.

For a spatial-crossing argument, the next actual task is to couple its
crossing or comparison surface to an admissible event sampling law,
or prove a quantitative dwell/propagation estimate for the same
regularized field between these events. The current note does not
provide that missing statement. The unrestricted target remains open.

## Dependencies

- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`:
  same Bellman field and reward; genuine even/product channels;
  cutoff approximation; conditional future-work identity.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`:
  same harmonic value U, natural process and literal source fidelity.
- VSC v1, `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`, and VSR v1,
  `287c446373a1c18052956a1c3f581ec515f55706`:
  positive Student regularization and complete convolution comparison.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`:
  exact stable-semigroup alternative and its ground comparison.
- VWT v1, `d3409471c116cdc61cd6f310fcf0deee84278c2b`:
  the same literal source convolution identity; no weak transport
  conclusion of VWT is required in PSM.
