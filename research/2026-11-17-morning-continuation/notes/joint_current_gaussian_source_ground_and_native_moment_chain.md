# A Gaussian source and ground preserve native fidelity and give logarithmic posterior moments

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: GSN27, version 1.
Status: complete forward-law, source, martingale-reward, and moment chain;
independent audit requested. This is a DECLARED new auxiliary family,
rebuilt from the original row and its true first source. It is not the
earlier Student natural law. The global classical-adjoint construction
and the old linear affine drift clock are not transplanted.

## 1. Original row, genuine even channel, and exact first birth

Fix D>=1, `0<sigma<2`, and `p0=D+sigma`. Start from the SAME original
conservative common family with kinetic transport and full increment-even
row

    L_q F(v)=(1/2)integral delta_w^2 F(v)
                              q(t,X,v,w)|w|^(-D-sigma)dw,
    lambda<=q(t,X,v,w)=q(t,X,v,-w)<=Lambda.               (GSN1)

For the native application q is GSM's all-mark classical row at fixed
alpha and classical index j. The proofs of the uniform estimates below
use only the displayed bounds and evenness. The original immutable bit,
original folded profile, true exits, and original common continuation
remain the ones in NLA/FPC.

Fix `a>0` once and let

    r(v)=c_(D,a) exp(-a|v|^2),       integral r=1,
    g(v)=kappa r(v),                 kappa>0.             (GSN2)

Choose the fixed amplitude kappa sufficiently small that

    g(v)[r(v+w)+r(v-w)] <=lambda |w|^(-D-sigma)           (GSN3)

with whatever fixed fraction of the lower row is reserved for other
existing channels. This is possible uniformly in v,w: both products
`r(v)r(v+w)` and `r(v)r(v-w)` are bounded by a fixed constant times
`exp(-a|w|^2/2)`, and `|w|^(D+sigma)exp(-a|w|^2/2)` is bounded.
The even channel in GSN3 contains the genuine product half

    J(v,dv')=g(v)r(v')dv'.                                (GSN4)

Its original total rate is g(v), bounded above and bounded below on
each fixed compact sender ball. Mark this channel and select its ACTUAL
FIRST event S on the declared birth strip, with NLA's same predictable
box/gray gate. An exit-causing receiving jump is retained. A discarded
first event is not replaced by a later event. Compensation gives

    P(S in ds,X_S in dx,I=i,V_S in dv)
       =mu_i(ds,dx) r(v)dv,                              (GSN5)

where mu includes the first-event indicator and the incoming factor g.
The receiver is independent of the full incoming record, including I.

The positive source masses are obtained by the same explicit FPC7
argument with this new hazard. For a fixed R, let
`g_R=min_(|v|<=R)g(v)>0`. On a strip of length Delta,

    mu_i(ds,R^D)/ds
       >=g_R pi_i[1-epsilon-g_max Delta-o_native(1)],    (GSN6)

provided the original conditional velocity tail outside R is at most
epsilon and the predictable gate fails with the displayed native error.
Here `P(S<s|I=i)<=g_max Delta` follows from the original count
compensator. Choose R and then Delta structurally as in FPC/NLA.
Both color masses therefore remain positive at almost every source
time. The source total mass is normalized ONCE, retaining the true S
record and the original relative color weights. No individual small
fiber is divided out in a native error estimate.

## 2. One-sided potential and the conservative full Gaussian law

Put `H_g=L_qg/g`. Original evenness and the exact Gaussian identity give

    delta_w^2 g(v)/g(v)
       =2[exp(-a|w|^2)cosh(2a v.w)-1]
       >=-2[1-exp(-a|w|^2)].

Consequently

    H_g(t,X,v)>=-C_(D,sigma,a,Lambda).                    (GSN7)

The potential is locally bounded uniformly in (t,X), but is unbounded
above as |v| grows. For a fixed original initial state the process

    M_(s,t)=g(V_t)/g(V_s)
                   exp[-integral_s^t H_g(r,X_r,V_r)dr]   (GSN8)

is a true martingale on every fixed finite horizon. The stopped product
formula gives a local martingale, and
`M_(s,t)<=g_max exp(CH)/g(V_s)` gives boundedness for that fixed start.
Original cadlag paths are bounded on each compact time interval, so the
locally bounded potential has a finite path integral. This is exactly
the LOWER-potential argument of FGT; no upper bound on H_g is used.

It defines a conservative common transformed family with unchanged
kinetic paths, full jump kernel

    Q^g(t,X,v,dw)=q(t,X,v,w)g(v+w)/g(v) |w|^(-D-sigma)dw. (GSN9)

Its compensated small-mark drift is the actual

    b_small^g=int_(|w|<=1) w q(t,X,v,w)
                          [g(v+w)/g(v)-1]nu(dw).        (GSN10)

It is locally finite, not asserted uniformly bounded in v. The ratio
in GSN9 is neither even nor globally stable-comparable. Its large-mark
rate is unbounded at large v. None of these terms is removed.

The new receiver and rate are

    a_*=integral r(v)g(v)dv,
    eta(v)=r(v)g(v)/a_*=r(v)^2/integral r^2.             (GSN11)

The product half GSN4 becomes EXACTLY `a_* eta(dv')`, a constant-rate
reset on the same transformed process. The transformed source is
`mu_i(ds,dx)eta(v)dv`, with its same source mass and S record.
Relative to the original product-born full continuation, its entire
prefix density through any bounded stopping time tau<=S+H is

    Z_tau^g=g(V_tau)/a_*
                   exp[-integral_S^tau H_g(r,Z_r)dr]
       <=(g_max/a_*)exp(CH).                            (GSN12)

This retains the true endpoint g, including exit overshoots. It preserves
upper bounds on every specified nonnegative original full-path
functional and marked-jump sum. In particular each finite-cutoff jump
count has finite expectation under the Gaussian law, even though its
rate is not pointwise uniformly bounded. The integrable-count OPRT
extension in FGT therefore applies to its own posterior/receiving trace.

Only this FORWARD change is proved here. A reciprocal change for an
arbitrary independently supplied weak natural law requires its own
local-to-global argument; an exponential moment greater than a is not
available merely from the following estimates.

## 3. Critical exponential endpoint, path, and full occupation bounds

Let

    W_a(v)=exp(a|v|^2)=g_max/g(v).

The critical exponent a is legal: `g W_a` is constant, so the exact
full generator is

    L_(Q^g)W_a=-H_g W_a.                                (GSN13)

All large receiving marks are integrable in this identity: their
positive W_a factor cancels g at the receiving endpoint, leaving the
finite original large-mark mass. Exponents b>a instead have infinite
positive large-jump generator at every fixed sender.

Retaining the endpoint in GSN12 gives, for EVERY bounded stopping time,

    E^g_eta W_a(V_tau)<=C_H.                            (GSN14)

This is uniform in the true birth coordinates and in the original row.
At the first exit from {|V|<R}, the actual receiving velocity has
`W_a>=exp(a R^2)`, including its overshoot. Therefore

    P^g_eta(sup_(S<=t<=S+H)|V_t|>=R)<=C_H exp(-a R^2),
    E^g_eta exp(b sup_(S<=t<=S+H)|V_t|^2)<=C_(H,b),
                                      every 0<b<a.     (GSN15)

No reverse likelihood or path-density assumption is used. The second
inequality follows by integrating the first tail bound. It is not
claimed at the critical path exponent b=a.

For a full restoring occupation estimate, retain large marks landing
in a fixed bounded receiving ball. The small-mark negative part is
bounded below by `-C g(v)` by the Gaussian second-difference formula;
all large outgoing losses have the same bound. Thus

    L_qg(v)>=c <v>^(-p0)-C g(v)                         (GSN16)

after adjusting constants on a compact velocity set. Equations
GSN13 and GSN16 imply

    L_(Q^g)W_a(v)
       <=C-c exp(2a|v|^2)<v>^(-p0).                    (GSN17)

Indeed the intervening positive term is only `C exp(a|v|^2)`, which
is absorbed by the displayed negative term outside a fixed ball.
Stopped Dynkin, GSN14 for its actual exit endpoint, and Fatou yield

    E^g_eta integral_S^(S+H)
             exp(2a|V_t|^2)<V_t>^(-p0)dt <=C(H+1).     (GSN18)

The constant here is independent of H in the displayed linear bound.
The initial eta has finite W_a moment. This is an occupation estimate,
not an endpoint exponential moment of order 2a.

The subcritical direct Foster statement also holds. For `0<b<a`,
the Gaussian `g exp(b|v|^2)` has an original centered-generator bound
`|L_q(g exp(b|v|^2))|<=C_b<v>^(-p0)`. Split |w| at |v|/2:
the nearby paired Taylor part is exponentially small, and the far
receiving gain uses its finite Gaussian integral times |v|^(-p0).
Together with GSN16 this gives

    L_(Q^g) exp(b|v|^2)
       <=C_b-c_b exp((a+b)|v|^2)<v>^(-p0).              (GSN19)

GSN13--18 cover the critical exponent separately and more sharply.

For completeness the full quadratic velocity jump rate satisfies

    Gamma_(Q^g)(V)(v)
       :=int |w|^2 Q^g(v,dw)
       <=C exp(a|v|^2)<v>^(2-p0).                     (GSN20)

To verify this, multiply by g(v), set y=v+w on the far region
|w|>|v|/2, and integrate `|y-v|^(2-p0)g(y)`. If p0>=2 use
`|y-v|^(2-p0)<=C|v|^(2-p0)` there; otherwise use
`C(|v|^(2-p0)+|y|^(2-p0))`. The nearby integral is exponentially
small times `|v|^(2-sigma)`. All Gaussian receiving moments are finite.
The right side of GSN20 is bounded by a constant times the integrand
in GSN18 plus one. Hence the COMPLETE quadratic jump bracket is
integrable on every product-start physical horizon, in every D,sigma.

The full velocity drift has the bound

    |L_(Q^g)V(v)|<=C exp(a|v|^2)<v>^(1-p0).             (GSN21)

Use `g L_(Q^g)V=L_q(gV)-V L_qg`, or its paired full-mark form.
The same Gaussian-tail splitting bounds each original generator.
It follows from GSN18 that its time-integrated L^r moment is finite
for every `1<=r<2`. A uniform pointwise-in-time L^r drift bound for
all r>1, or a globally bounded canonical drift, is not asserted.

## 4. Full bounded-test currents have an actual-law expectation bound

For every F in Cb2(V), the exact conjugation identity gives

    g L_(Q^g)F=L_q(gF)-F L_qg.

The original even bounded row has the usual full Cb2 test bound, and
g with its first two derivatives is bounded. Therefore

    sup_(t,X,v) g(v)|L_(Q^g)F(t,X,v)|
          <=C ||F||_(Cb2).                              (GSN22)

Here other variables can be parameters with a uniform Cb2(V) norm.
Keeping the endpoint g in GSN12 proves for actual product-start
Gaussian cohorts

    sup_(S<=t<=S+H) E^g|L_(Q^g)F(t,X_t,V_t)|
          <=C_H ||F||_(Cb2).                            (GSN23)

This is an EXPECTATION bound, not a pointwise bound for the natural
generator. It is exactly enough for the bounded rational-test collision
term in DPC/IPC, multiplied by a bounded spatial primitive, and for
ORT's bounded transport inverse. All large receiving marks are retained.
It is not the sector estimate needed for the old affine drift clock.

## 5. Birth-anchored observation moments become logarithmic

Take any observed dimension m<=D, a fixed orthogonal projection P, a
Student exponent beta>m, and

    Y=PX_t+epsilon Z_m,
    k_epsilon(z)=c epsilon^(beta-m)
                              (epsilon^2+|z|^2)^(-beta/2).

The Gaussian velocity ground has NOT changed this observation kernel.
Let the original finite birth measure `mu(ds,dx,di)` be arbitrary.
For each true record `(s,x,i)`, set
`M=1+sup_(s<=r<=s+H)|V_r|` and `D_t=P(X_t-x)`. Then `|D_t|<=H M`.
GSN15 gives a fixed c>0 such that

    E_(s,x,i)[exp(c|V_t|^2)<D_t>^beta]<=C,             (GSN24)

uniformly in the true record. It also gives a fixed R_H with
`P_(s,x,i)(|D_t|<=R_H)>=1/2`.

Use BAM's SAME anchored Student comparison, before mixing records:

    E_a[exp(c|V_t|^2) k_epsilon(y-PX_t)]
          <=C epsilon^(-m) k_1(y-Px),
    E_a[k_epsilon(y-PX_t)]
          >=c_0 epsilon^(beta-m) k_1(y-Px).             (GSN25)

For each original color integrate both inequalities against its same
birth measure and only THEN divide. The identical positive anchor
integral cancels. This yields, at every output y,

    E_i[exp(c|V_t|^2)|Y=y]<=C epsilon^(-beta),
    E_i[|V_t|^q|Y=y]
          <=C_q [1+log(1/epsilon)]^(q/2),   every q>0.  (GSN26)

For the second assertion use the conditional tail
`P_i(|V|>R|Y)<=min(1,C epsilon^(-beta)exp(-cR^2))`
and integrate at `R^2~1+log(1/epsilon)`. The same proof works for a
path-supremum moment after reducing c in GSN24. No restriction such
as `beta+q<D+2sigma` is needed for these Gaussian-law statements.

The true birth anchor is only conditioned on inside the proof. It is
not newly revealed to the observation. Existing S-disintegrations may
be retained, or the source may be mixed first; both use the same
positive comparison before quotient. No compact birth-position
hypothesis or high birth-position moment is inserted.

## 6. Native original profile, decoder, and counted fidelity are rebuilt

At fixed alpha and j, rerun NLA2 for the Gaussian even channel GSN3.
The counted folded-product identity uses only the bounded ORIGINAL
product intensity, actual receiving values, and the original clipped
profile f_j. Its gray overshoot estimate, count moments, and box error
therefore give, on the new genuine first-source cohort,

    E_original integral (1+N_t) int J(V_t,dy)
                       |f_j(t,X_t,y)-I|dt
                            <=C alpha+o_j(1).           (GSN27)

This is the same nonnegative actual first-event restriction of the
original path estimate, with multiplicity at most one. All later
physical jumps are retained. Constants change structurally with the
fixed Gaussian profile; no fixed-j derivative norm enters GSN27.

Define the NEW decoder with the NEW true receiver,

    theta_j^G(t,x)=int eta(v) f_j(t,x,v)dv.

Since eta(v)<=C r(v), the exact binary receiving bound is

    g(v)|theta_j^G(t,x)-I|
       <=C int J(v,dy)|f_j(t,x,y)-I|.                   (GSN28)

Use GSN12 with its endpoint g BEFORE applying GSN28. The original
counted receiving error GSN27 then pays the pre-exit part linearly.
For the post-gray part, the same bounded full-prefix density and
NLA's counted gray probability give `C alpha+o_j(1)`; the box part
is o_j(1). Consequently on the COMPLETE new Gaussian law,

    E^g integral_S^H (1+N_t)|theta_j^G(t,X_t)-I|dt
                           <=C alpha+o_j(1).           (GSN29)

This uses only the lower potential bound, bounded g, and the common
normalizer a_*. The unbounded positive potential does not reverse
the inequality: it appears with a negative sign in GSN12.

The original normalized cylindrical profile, if used, is averaged
against the Gaussian projected receiver to define theta_alpha^G.
Its same-time spatial modulus is unchanged by a probability average.
CND's spacetime bound with prefactor `1+C alpha` also survives:
the required logarithmic/power moment of the projected receiver is
finite for every fixed small alpha range. Compact classical convergence
passes to this decoder by Gaussian receiving tails and the original
source-position tightness. No Student projected-law identity is used.
The native fine-window argument thus applies to this family's own
immutable-bit observations using theta_alpha^G. The old Student
posterior or normalized risk is not reused.

## 7. Same-law bounded reward, exact martingale, and retained regularity gate

Smooth the new theta_j^G by a positive mollifier at the fixed classical
stage, with uniform error epsilon_j, values in [0,1], and bounded
fixed-j derivatives. The original GSM profile is globally uniformly
continuous at fixed j, so this is legitimate without a receiver cutoff.
Choose the SAME future reward clock a_rwd>=0 with support in (T1,T2),
`integral a_rwd=1`, and set on the NEW full Gaussian process

    Y_j^G=integral a_rwd(t) theta_tilde_j^G(t,X_t)dt,
    U_j^G(t,z)=E^g_(t,z) integral_t^H
                            a_rwd(r)theta_tilde_j^G(r,X_r)dr.

This is a bounded Borel Markov reward, with `0<=U_j^G<=1`. Before T1,

    U_j^G(t,Z_t)=E^g[Y_j^G|F_t],
    |U_j^G(t,Z_t)-I|=E^g[|Y_j^G-I||F_t].               (GSN30)

No old harmonic field is evaluated under a new law. From GSN29 and
the deterministic reset compensator, with
`d_j=C alpha+o_j(1)+C epsilon_j`,

    E^g[(1+N_H)|Y_j^G-I|]<=C d_j.                      (GSN31)

Exactly as in NLA's conditional-expectation proof, every adapted
nonnegative weight whose time integral is bounded by C(1+N_H) then
has linearly small live absolute/squared error. This includes the
literal seeded recent exponential weight, uniformly in its age h.
At genuine reset times optional conditioning and compensation give
the complete actual receiver error with eta. The bounded martingale's
quadratic variation is paid by C d_j; its actual physical jump squares
are included with their full receiving trace.

This proves the probabilistic reward/fidelity chain. NLA4's particular
GLOBAL Cb-infinity flow construction cannot be copied: Gaussian log
derivatives and large-jump rates are unbounded. This note therefore
does NOT assert a global classical version of U_j^G merely from NLA4.
Any later identity requiring classical derivatives of U_j^G must
prove local regularity/approximation for this new law or use a fully
justified martingale formulation. Immutable-bit copied moments and
bounded deterministic tests above do not need that additional step.

Likewise, for a general Borel Markov reward, a physical jump trace is
understood through the actual bounded martingale/receiving version;
one must not identify an arbitrary pointwise representative at an
exceptional receiving point. This is the same trace distinction as
OPRT/FGT. No continuous martingale component is silently discarded.

## 8. The gain and the new physical cost must be kept together

GSN26 replaces polynomial conditional velocity moment factors by
logarithms in the SAME algebraic binary pressure split whenever its
other premises hold. For example, the purely algebraic PJD/PJF split
would read

    Pcal <=C [1+log(1/epsilon)] R
       +(C/c_reset)[1+log(1/epsilon)]^2 J,

with the NEW Gaussian reset covariance and the NEW full feature work J.
This is an algebraic conditional-moment consequence, not a transplant
of the preceding Student physical risk clock.

Indeed the Gaussian full velocity drift is exponentially large.
In the admissible constant original row, as |v|=R grows,

    |L_(Q^g)V| ~ C exp(aR^2) R^(1-p0),
    Gamma_(Q^g)(V) ~ C exp(aR^2) R^(2-p0).

Their ratio `|L_(Q^g)V|^2/Gamma_(Q^g)(V)` therefore grows like
`exp(aR^2)R^(-p0)`. The old uniform affine force payment
`C_I<=C_L R-J/2` cannot be inferred by the old pointwise sector proof.
The complete signed drift/current and feature work must be rebuilt
together if that affine route is used. Faster posterior moments alone
have not paid this new force term.

GSN23 is sufficient for the fixed bounded-test/primitive route, and
GSN26 genuinely strengthens its pointwise posterior score constants.
The integrated IPC route can additionally use the elementary Gaussian
Orlicz estimate `E[d|V|]<=C(E d)sqrt(log(C/(E d)))` for `0<=d<=2`,
obtained by a velocity-tail split and GSN14. It still retains its
actual coarsened observation, scale factor, and low-frequency face.

No positive Student-noise boundary value, general Borel graph exclusion,
native communication theorem, or target Holder resolution follows from
this note. The new forward family and source interface are concrete;
classical-adjoint regularity, reciprocal realization when needed, and
the complete physical current are kept as separate obligations.

## Exact source checks

Read completely: NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`;
FGT v2, `fae39520f1f63fe17a4e092914784ccfa9e8b9be`; GSR,
`3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`; FPC,
`df7c59b45683c4dee3b570780eceb1469e283adc`; and GMO,
`168205caa00d62c97fa820a40b997721b621bdc2`. GMO's old drift-moment
obstruction uses the receiver r_Student*g_Gaussian; its explicit
Section 6 reopening condition is met here by changing the declared
original receiver to the Gaussian r before the first source is built.
BAM27 v1 (`411ff2a60d1f636cd59959d7b51bb281222bd43a`) supplies the
anchor/mix-before-quotient pattern, reconstructed in GSN24--26.
NPD27 v1 (`bc0f8c53b73aa4bf24ce5bed02b9bdc8ee67abbe`) identifies the
posterior time-score application. All Gaussian estimates and changes
to the source/reward hypotheses are explicitly derived above.
