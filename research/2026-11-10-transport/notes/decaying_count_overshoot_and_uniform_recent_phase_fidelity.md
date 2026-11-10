# Decaying counts give uniform recent phase fidelity

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **DCF**. Status: new auxiliary theorem; independent audit
requested. It improves recent PHASE fidelity. It does not establish uniform
recent spatial fidelity, a literal birth-normal trace, or a closing current.

This note was completed after the execution environment became unavailable
at the observed 2026-11-10 09:57:24 UTC. It is preserved directly as a GitHub
blob. All arguments below concern the same original classical CPB laws and
their specified ground-state transforms; no computation or new local test is
claimed after that boundary.

## 1. Exact setting and statement

Fix the original CPB classical prelimits W_j, their common even laws q_j,
the immutable binary tag I, the fixed physical horizon T with its original
future buffer, and the original true exits tau_j from the radius-R_j box.
All source jumps that cause an exit retain their actual receiving values.
Use the original product birth required by GSR/FGT, with a fixed beta moment,
where

    0 < beta < min(1,sigma),       0 < alpha <= beta/8.

Let f_j=clip_[0,1]W_j and set

    F_t=f_j(t cap tau_j,Z_(t cap tau_j)),
    G_t=|F_t-I|,
    H_t=min(W_j(t cap tau_j,Z_(t cap tau_j)),
            1-W_j(t cap tau_j,Z_(t cap tau_j))),
    o_j(t)=dist(W_j(t cap tau_j,Z_(t cap tau_j)),[0,1]).

The symbol o_j(t) is the instantaneous stopped overshoot, not the maximum
over the prebirth path. CPB gives H=H_0+M^H-K+int a_j, with K continuous
increasing, dK>=c A_W dt before exit, a_j=h_j+O(alpha^2), h_j->0, and
d|B|<=C dK+h_jdt for the old raw drift. CBRF gives the two old clipping
clocks and the old clipped drift B^F.

Choose the natural receiver r(v)=c_m<v>^(-m), m=d+sigma, and a fixed
bounded positive g dominated by a sufficiently small multiple of r.
Reserve the genuine even channel g(v)[r(y)+r(2v-y)]dy and mark its
product part J(v,dy)=g(v)r(y)dy. Natural g=epsilon r is allowed.
A fixed fast Student g=c<v>^(-M), M>m, is also allowed.

Let N^tau count these actual product events through the old exit,
including an event that causes that exit. For 0<ell<=1 put

    A_ell(t)=sum_(S<=t cap tau_j) exp[-(t-S)/ell].

Thus dA_ell=-A_ell dt/ell+dN^tau, even after the old exit. The count
decays afterward; neither the field nor the process is restarted.

There are C_T independent of ell, alpha, and j, and errors eps_j(alpha)->0
at each fixed alpha, such that

    sup_(t<=T) E[A_ell(t)o_j(t)]
                            <=C_T ell[alpha+eps_j(alpha)],       (DCF1)

    E int A_ell dK
    +E int A_ell d|B|
    +E int A_ell dC0+E int A_ell dC1
    +E int A_ell d|B^F|
                            <=C_T[alpha+eps_j(alpha)],           (DCF2)

    E int_0^T A_ell(t)G_t dt
                            <=C_T ell[alpha+eps_j(alpha)].       (DCF3)

All pre-exit raw/clipped curvature and |T W_j| terms weighted by A_ell
are also bounded by the right side of DCF2. The old exit and full
receiving tails are part of these statements.

Under the corresponding product-start g-transform, let N now be the
full, un-stopped marked reset count. Its rate is the fixed constant
a=int r g, its receiver is eta=rg/a, and its true recent weight is

    L_ell(t)=exp(-t/ell)
            +(a ell)^(-1)sum_(S<=t)exp[-(t-S)/ell].

Then the recent PHASE population has the uniform integrated fidelity

    E^g int_0^T L_ell(t)|f_j(t,Z_t)-I|dt
                            <=C_T[alpha+eps_j(alpha)]            (DCF4)

for every 0<ell<=1, in the prescribed native order. The error in DCF4
can be chosen uniform in ell. This improves a count-Cauchy estimate for
phase fidelity. A spatial estimator is treated separately in Section 6.

## 2. Source-conditioned instantaneous overshoot

AHB3's pointwise two-anchor range envelope implies, on a fixed strip,

    dist(U_alpha(t,x,v),[0,1])
       <=C_T alpha(1+log R(t,x,v))R(t,x,v)^alpha,

where R(t,x,v)<=C_T[1+|x|^(1/(1+sigma))+|v|]. For alpha<=beta/8,
this is bounded by C_(T,beta) alpha[1+|x|^beta+|v|^beta].
The logarithm is absorbed into a fixed smaller positive power, not into
an alpha-dependent constant.

AHB2's upper-row velocity increment estimate and X'=V give, uniformly in
the original classical index and in every postbirth state (s,x,y),

    E_(s,x,y) sup_(s<=u<=T)
                [1+|X_u|^beta+|V_u|^beta]
       <=C_T[1+|x|^beta+|y|^beta].                           (DCF5)

In particular the probability of leaving the radius-R_j box before T,
with immediate exit when the initial state is outside it, is at most

    C_T R_j^(-beta)[1+|x|^beta+|y|^beta].                    (DCF6)

These estimates need only the original even upper row and its kinematics.
No conditioning on the absence of a later jump is used.

Before exit W_j differs from U_alpha by at most delta_j. At and after
a true exit its stopped value is bounded by the global classical cutoff
bound C_T(1+R_j)^alpha. Consequently, for t>=s, the conditional expected
instantaneous stopped overshoot of a future started at (s,x,y) satisfies

    E_(s,x,y) o_j(t)
       <=C_T[alpha+R_j^(alpha-beta)]
                         [1+|x|^beta+|y|^beta]+delta_j.      (DCF7)

The exit in this formula is the first exit of that future from the same
original box; it equals s if the receiving state already lies outside.
Formula DCF7 includes all source-caused and later overshoots. It is not
an estimate of a maximum which remembers the path before s.

Apply the strong Markov property after each actual designated source
event, and only then the marked compensator. Equivalently, replace the
future overshoot by the measurable conditional expectation in DCF7 before
using the compensator. This gives

    E[A_ell(t)o_j(t)]
      = E int_0^(t cap tau_j) exp[-(t-s)/ell] g(V_(s-))
             int r(y) R_(s,t,j)(X_s,y)dy ds,                (DCF8)

where R_(s,t,j) is that conditional stopped future expectation. The
predictable pre-exit indicator includes a designated exiting jump. Since
the incoming original law has a uniform beta moment, g is bounded, and
int |y|^beta r(y)dy is finite, DCF7 bounds the unweighted integrand in
DCF8 by C_T[alpha+delta_j+R_j^(alpha-beta)]. Finally

    int_0^t exp[-(t-s)/ell]ds <= ell.

This proves DCF1 with errors uniform in ell. Every future is the actual
common continuation of its actual postsource state. The argument does
not put a future path event directly inside an incoming compensator.

## 3. Folded and clipping products with true age death

The stopped product A_ell H has, after bounded localization, the exact
expectation identity

    E[A_ell(T)H_T]+E int A_ell dK
        +ell^(-1)E int_0^T A_ell H_t dt
      =E int_0^(T cap tau_j) A_ell a_j dt
        +E int_0^(T cap tau_j) int J(V_t,dy)H_y dt.          (DCF9)

At a selected jump the product terms combine to its actual receiving
height H_y. The source term is bounded above by the original unweighted
receiving bit error from CFL/CWF5, because H_y<=|f_y-I| for either tag,
also outside the raw interval. It is O(alpha)+o_j(1).

The negative parts of the terminal and age-death heights are bounded by
o_j(T) and o_j(t). DCF1 therefore pays their contributions by
C_T[alpha+eps_j], without a factor ell^(-1). Also E A_ell(t)<=g_max ell,
so the a_j term is harmless. This proves the first part of DCF2, and
the old raw variation/curvature/transport bounds follow from CPB.

For p0(u)=u^- and p1(u)=(u-1)^+, the same product rule gives

    E int A_ell dCk
      =E[A_ell(T)p_k(W_T)]
         +ell^(-1)E int A_ell p_k(W_t)dt
         -E int A_ell p_k'(W_(t-))dB
         -E int_0^(T cap tau_j) int J(V_t,dy)p_k(W_y)dt.     (DCF10)

The last term is subtracted and nonnegative. The first two terms are
paid by DCF1 since p_k(W_t)<=o_j(t), and the third by the just-proved
old raw variation bound. This proves the clipping-clock part of DCF2.
The CBRF paired-remainder identity then pays A_ell-weighted A_f.
Finally dB^F=clip'(W_-)dB+dC0-dC1 pays the old clipped variation.

For the product formulas one may first stop when the count and clocks
reach fixed levels. At fixed j the raw field is bounded; the receiving
integrals are finite. Nonnegative clock terms pass by Fatou, and the
overshoot majorants above give the required terminal and death bounds.
No uniform classical derivative norm is used.

## 4. Affine binary loss supplies the extra factor ell

The stopped loss G_t=|F_t-I| is affine in F_t. Its product identity is

    E[A_ell(T)G_T]+ell^(-1)E int_0^T A_ell G_tdt
      =E int_0^T A_ell(1-2I)dB^F
         +E int_0^(T cap tau_j) int J(V_t,dy)|f_y-I|dt.      (DCF11)

The right side is at most C_T[alpha+eps_j], by DCF2 and the original
receiving deficit. Both terms on the left are nonnegative. Discarding
only the terminal term proves DCF3.

The sign of the age-death term is essential. Replacing A_ell by the
total count and dividing afterward by ell would not give this result.

## 5. Actual ground-state transfer and the full recent cohort

For the natural g-transform, GSR's product-start density is bounded on
the fixed horizon. For a fixed fast g, the same statement follows from
FGT's lower potential bound and product-start normalization. Therefore
DCF3 transfers as the same nonnegative stopped path functional.

Before exit the full and stopped source counts coincide. To replace the
stopped field by the un-stopped phase estimator and include postexit
source events, the error is bounded by

    int_0^T [exp(-t/ell)
       +(a ell)^(-1)sum_(S<=t)exp[-(t-S)/ell]]
                                  1_(tau_j<=t)dt.

Pathwise, the count part is at most N_T/a, because each exponential age
kernel has integrated mass at most ell. Thus its expectation is bounded
by C_T sqrt(e_j), using the fixed count second moment and the bounded
whole-path density. The seed error is at most T P^g(tau_j<=T).
This exit replacement is uniform in ell and does not restart a stopped
process. The receiving value of an exiting source was already included
in DCF9--11.

The seed term of the actual recent weight is paid by the ordinary
unweighted phase fidelity. Dividing the transferred DCF3 by the fixed
a ell and adding that seed proves DCF4. In particular the recent
ordinary PHASE Bayes risk, integrated over time and the original observed
birth coordinates, is O(alpha), uniformly in its source age.

The exact source representation also retains uniform recent velocity
P-moments for every P<=M when g is the fixed fast Student, and for the
corresponding natural endpoint range when g is natural. Each descendant
starts from eta and uses the full actual continuation; FGT's product-start
moment bound is uniform over its spatial birth point and its age<=T.

## 6. What is still missing for a spatial trace

The original A_ell-weighted even receiving identity gives only

    E int A_ell int K_even(V_t,dy)|f_y-I|dt
       <=C E int A_ell G_tdt+C E int A_ell A_fdt
       <=C_T[alpha+eps_j].                                 (DCF12)

Its first term has the extra ell from DCF3; its curvature term presently
does not. Endpoint cancellation for theta(t,x)=int eta(y)f(t,x,y)dy
therefore gives only

    E^g int_0^T L_ell(t)|theta(t,X_t)-I|dt
                 <=C_T alpha/ell+o_j(1)                    (DCF13)

at each fixed ell, after its actual exit errors are retained. It does not
give a uniform-in-ell spatial O(alpha) estimate. CWF's uniform spatial
claim remains valid for the smaller ordinary/recent MIXTURE, separately.

Thus DCF4 supplies a uniform fine face for full-phase copies satisfying
the original normalized phase modulus and a uniform displacement-moment
hypothesis: the same nearest-level-set argument then yields C/z on its
native range. It does not by itself supply such a face for a scalar
spatial observation or for X+tau V, which discard velocity information.
No common conditional covariance lower bound or new source refit is
inferred from uniform phase fidelity.

The new executable obligation is precise: either improve the curvature/
receiving term in DCF12 by an extra source-age factor, or use DCF4 in a
full-phase current while retaining the actual immigration source and its
optimal-prior action. The generic first-order source-action obstruction
is not removed by this theorem.

## 7. Fast-weight extension of the count argument

The original CWF count products use only bounded g, domination of the
even channel, the original unweighted receiving deficit, and original
upper-row moments. They therefore hold for any fixed fast Student g
as above. The post-transform transfer and endpoint cancellation use only
the bounded product-start density and fixed g_max/a; they do not use a
global upper potential bound. Accordingly CWF's ordinary/recent mixture
has uniform linear spatial fidelity and old curvature payment also on
the fixed fast-weight law, with any fixed moment order p<M.

This does not declare its full transformed large-mark rate bounded:
FGT's unbounded rate, full compensated drift, and integrable-count trace
requirements remain in force. The actual changed-field drift and bracket
must be taken from NCJ or proved separately; the old compensators in
DCF2 are not silently reinterpreted as new ones.

Exact evidence:

- CPB: 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- AHB: research/2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  1f03dfed40ed048469ae409ca9921d6bc36be82c, read completely for its
  pointwise envelope and all-birth original upper-row increment proof.
- CBRF: 6f50d7b5b3974bedba713b407994f87787f7adf0.
- CFL: 78b977763852b4f062973019e640907d09d831bd.
- CWF: 41e902b8db9f8a77f6255e2abbb16c97e4156c9e, with independent
  audit c069203ce56402fc11bf375d545d49fe03fa2772.
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- FGT: fae39520f1f63fe17a4e092914784ccfa9e8b9be.
- SRC: 0902b10295b966c4f4f785e91f00b5370c97144e.
- BCM: 207d3b3f9874271190e66aa64703f9c5b06465f9, read completely
  to retain its full postarrival/death source and to avoid claiming that
  a small cohort mass removes its first-order source action.
