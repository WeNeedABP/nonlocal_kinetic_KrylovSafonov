# A genuine product-born adapter for the Bellman and uncapped-reset packages

Date: 2026-11-13. Author: /root/smooth_baseline.
Version: PBA v1, frozen candidate. Independent audit requested.
Scope: realizes the initial-product premise from the actual native law,
with a preserved birth-time coordinate, positive color masses, and the
same global Bellman field. It supplies no spatial communication theorem.

## PBA1. Exact sources and fixed geometry

Read in full and used:

- FRT v1, notes/fixed_bellman_finite_rate_laws_and_counted_sources.md,
  blob 8043f6a74c4fccd4a6772301cd2063ccba6fdb4a.
- FRT independent audit, including its literal-birth Section 7,
  blob 75b5f55542dac243f7bc6762fdd3461a4db3e6e0.
- BPF v1, notes/bounded_bellman_potentials_and_finite_channel_law_transfer.md,
  blob 8e762cf83639c06a399b61a1e9e24fbe2ea8870d;
  root audit 229b7839342fb999dec1801cc9a063be715a6069.
- GSM v2, blob 56bc611c05c4d75045a0b37a1f0ff2e354fced1a;
  root audit e3d268529c3fbc7d441cb5040415586d7461d2a2.
- FCD, blob f6bc228d23bce4e0fa99d8f04cefd983bed4ee21;
  root audit 54db9418f005626bd46e9f07f3b27fa17269260d.
- UBR v1, notes/uncapped_broad_reset_bellman_work_and_actual_jump_bracket.md,
  blob 4eb56152a329ef4909724bda8c24642ce5ac19d4.
  Its independent audit is separate; the adapter below proves its own
  source and native-budget statements before using any UBR conclusion.

Fix the original smooth all-mark GSM baseline q_*, the common hidden
initial bit I, the full continued marked law P_0, and the same classical
Bellman values V_n. Keep

    0<T0<T1<T2<H,

with reward a(t)theta(t,x) supported in (T1,T2), int a=1, and
A(t)=int_t^H a. Thus A(s)=1 and all reward lies in the future of
every birth s<=T0. Physical time is never rescaled.

Write

    Y=int_0^H a(t)theta(t,X_t)dt,
    J_n>=0,        C_n=int_(|w|>=delta_n)|delta_w^2 V_n|nu(dw),
    d_n=D+epsilon_n+delta_n^d,

where D is the native spatial reward error from IRB/GSM.
The harmless delta_n^d term below comes from the fixed finite
Student receiving channel, not from a Hessian of V_n.

Reserve FRT's genuine even channel and its product half:

    j(v,w)dw=g(v)[r(v+w)+r(v-w)]dw,
    r(v)=c_m<v>^(-d-sigma),        g(v)=c r(v),
    K_prod(v,dy)=g(v)r(y)dy.                                      (PBA1)

N_t counts both halves of this ACTUAL channel; product events are
a marked subset. All later physical jumps remain in the path.

## PBA2. A predictable birth gate that preserves the full receiver

Let tau_box be the specified original true first exit from the
native box, using the globally continued path. If it is not useful
to restrict the birth to that box one may omit this gate; no future
survival conditioning is ever imposed.

Choose structural finite R_x,R_v below and use the predictable gate

    B_s=1_(s<=T0) 1_(s<=tau_box)
           1_(|X_(s-)|<=R_x, |V_(s-)|<=R_v).                       (PBA2)

The time interval indicator [0,tau_box] is left-continuous and
adapted, hence predictable. Its value at an exit-causing jump is
one. Accordingly a selected product jump which ITSELF leaves the
box is INCLUDED, with its full receiving velocity. Replacing
s<=tau_box by a postjump receiver-inside condition would destroy
the product factorization and is not done here.

Since X is continuous, X_(s-)=X_s. The compact restriction concerns
only the sender. The receiver y ranges over ALL R^d; neither
|y|<=R_v nor future survival is required.

Define the actual colored birth measures

    zeta_i(ds,dx)
      =E_0[1_(I=i) B_s g(V_(s-)) delta_(X_s)(dx)]ds,
    Sigma_i(ds,dx,dy)=zeta_i(ds,dx) r(y)dy.                          (PBA3)

The occurrence of 1_(s<=T0) in B_s simply restricts these measures
to [0,T0]. Predictable marking and Campbell's formula prove PBA3.
The velocity factor r is independent of (s,x,i), even though
zeta_i contains the sender history and may be singular in x.

## PBA3. Structural mass and positive colors at the SAME birth time

The native start has color probabilities at least p_*>0, compact
initial positions (or the corresponding fixed tightness bound),
and a fixed positive velocity moment. The uniform stable upper
row gives tightness of sup_(s<=T0)|V_s|, independently of the
individual phase derivatives. Also
sup|X_s|<=|X_0|+T0 sup|V_s|. GSM retains the original true-exit
error; first choose the native scale/classical stage so that

    P_0(tau_box<=T0)<=p_*/8.                                      (PBA4)

Choose R_v and then R_x so that the probability of leaving either
sender compact during [0,T0] is at most p_*/8 for each. These radii
depend only on the fixed native moment/support parameters and p_*.
For example the stable maximal estimate followed by integration
gives the usual uniform positive-moment bound; no first moment of
the full stable tail is presumed.

Let G be the event that neither compact restriction fails and
tau_box>T0. Then P(G^c)<=3p_*/8 and, for each i,

    P(I=i,G)>=p_*/2.

Put g_min=inf_(|v|<=R_v)g(v)>0 and g_max=sup g.
The time marginal of zeta_i has a measurable density m_i(s), with

    m_i(s)>=c_*:=g_min p_*/2,
    m_0(s)+m_1(s)<=g_max,                for a.e. s in [0,T0].       (PBA5)

These are bounds at the SAME birth time, not just aggregate color
masses. In particular

    M:=sum_i Sigma_i(1)=int_0^T0[m_0(s)+m_1(s)]ds
    satisfies 2c_*T0<=M<=g_max T0.                                 (PBA6)

Normalize only by this structurally positive TOTAL mass:

    B_i(ds,dx,dy)=M^(-1) zeta_i(ds,dx) r(y)dy.                       (PBA7)

This is a probability law for (S,X_S,V_S,I). Conditional on
(S,X_S,I), the velocity has exactly the fixed density r.
The birth-time density is bounded above and below on [0,T0].
For a.e. s, conditional tag probabilities are at least
c_*/g_max, and the two conditional spatial birth laws are supported
in B_(R_x).

No statement says the color-conditioned spatial laws are equal.
Nor is both-color mass asserted after additionally conditioning
on the exact birth position x. The birth TIME S is retained as
an observed coordinate in subsequent comparisons; exposing x as
an additional immutable observation would require its own
nontrivial-color-fiber premise.

If a separate gray-stop birth restriction is desired, it must be
written separately with the predictable interval [0,tau_gray],
including its exit jump. Its probability cost is GSM's paid gray
cost, not the original box-exit error. It is unnecessary for the
construction just given.

## PBA4. The actual descendant probability law

From each state (s,x,y,i) sampled by PBA7, continue the SAME full
baseline q_* from its postjump phase (x,y) at physical time s.
Retain the tag i and the birth coordinate s. Denote this random-start
probability law by P_B.

This is exactly the normalized positive mixture of the actual
futures following the selected product events. More precisely,
for every nonnegative functional F of the receiving state and
its full future,

    E_(P_B) F
       = M^(-1) E_0 sum_(product S<=T0) B_S
                              F(S,(Z_t)_(S<=t<=H),I).              (PBA8)

At a genuine marked event, the fixed smooth baseline is strong
Markov. The pre-jump gate does not condition on the future.
Thus the conditional continuation in PBA8 is q_* itself, not a
law conditioned on no later reset or on no exit. Every later
product/reflected event and every residual jump is retained.

The baseline is common to the tags. One may regard (S,t,Z_t) as
the augmented time-inhomogeneous state. Its generator never
inspects I. Formula PBA8 intentionally counts multiple sources;
there is no first-source-only replacement.

## PBA5. Counted J and reward errors on the genuine source family

Use the fixed gamma>1 from FRT11, so
b_gamma=(gamma-1)a_ch is a strict-interior, tag-blind control.
Its uniformly omitted small-mark mass is O(delta_n^d).
FRT5 and J_n<=eta C_n/2 give

    E_(b_gamma) int_0^H J_n dt <=C d_n.                             (PBA9)

FRT1 gives E_(b_gamma)|Y-I|<=D. The exact final-count likelihood
FRT13, followed by N_H<=C_gamma gamma^(N_H), therefore yields

    E_0 N_H int_0^H J_n dt <=C d_n,
    E_0 N_H |Y-I| <=C D.                                           (PBA10)

These are expectations of full path functionals; the final count
is not inserted as a predictable coefficient in a product rule.

For a birth S<=T0, all reward lies after S. Consequently the
future reward Y_S=int_S^H a theta equals Y on its actual parent
path. By PBA8 and nonnegativity,

    E_(P_B) int_S^H J_n(t,Z_t)dt <=C d_n,
    E_(P_B) |Y_S-I|
      =E_(P_B) int_S^H a(t)|theta(t,X_t)-I|dt <=C D.                  (PBA11)

Only the total normalizer M in PBA6 was used; no small conditional
color or birth-time error was divided out.

## PBA6. Initial receiver fidelity, energy, and all BPF moments

For every receiving state at time s, the SAME global Bellman
equation and terminal value zero give

    V_n(s,x,y)
       =E_(s,x,y) [Y_s+int_s^H J_n(t,Z_t)dt].                        (PBA12)

Since 0<=V_n<=A and A(s)=1 for s<=T0, bit affinity gives

    E_(P_B)|V_n(S,Z_S)-I|
       <= E_(P_B)|Y_S-I|
                   +E_(P_B)int_S^H J_n dt
       <=C d_n.                                                    (PBA13)

For I=0 this follows by adding the two nonnegative terms in
PBA12. For I=1, 1-V_n=E(1-Y_s)-E int J_n is at most
E(1-Y_s), and is nonnegative. This proof pays the literal
receiving value through the exact backward identity. It does
not infer a generic instantaneous source-curvature trace.
It is consistent with the independent direct receiving proof
in Section 7 of the FRT audit.

All global conditional future potentials from BPF survive
unchanged: from every (s,z), expected future J_n is <=1,
expected future truncated C_n is bounded structurally, and
expected future baseline jump energy is <=2. These facts concern
the fixed generator and V_n, not the original initial law.

On P_B put Y_t^V=V_n(t,Z_t)-A(t)I, for S<=t<=H.
Its drift is -J_n+a(I-theta), and its terminal value is zero.
The bounded square identity and PBA11 therefore give

    E_(P_B) int_S^H G_q* V_n dt <=C d_n.                             (PBA14)

The scalar Hamiltonian bound gives E_(P_B)int_S^H C_n dt<=C d_n.
BPF's ordered-integral argument now gives, for every p>=2,

    (E_(P_B) K^p)^(1/p)<=C p d_n^(1/p),                             (PBA15)

for K=int_S^H J_n, int_S^H C_n, or int_S^H G_q* V_n.
The optional jump-square functional has the same moment bound
by UBR's bounded-jump potential argument, or by that argument
repeated from the random starting time. The conditional potential
bound at all stopping times is uniform in S.

Finally, BPF's martingale/variation proof on [S,H] gives

    E_(P_B) sup_(S<=t<=H)|V_n(t,Z_t)-A(t)I|^2 <=C d_n.               (PBA16)

Thus P_B supplies the FULL BPF input with initial velocity r,
genuine positive source mass, the same reward, and the same
function V_n. A new Bellman solution is not substituted.

After fixing the native stage and this source family, local-uniform
V_n convergence and same-law Fatou give the corresponding full-mark
curvature, receiving fidelity, and jump-square statements for
V_infinity. No limiting classical transport derivative is inferred.

## PBA7. True original exits and receiver chronology

A selected birth may itself be the true exit jump; its receiving
value and complete tail remain in PBA7--PBA13. Its future is globally
continued under q_*.

If a later calculation also needs a small original exit probability
on P_B, retain that as a separate path observable. On a parent path
selected before or at tau_box, the postbirth first exit (including
an immediate exit at S) agrees with the original true exit. Hence

    P_B(postbirth original exit by H)
       <= M^(-1) E_0 N_H 1_(tau_box<=H)
       <= C P_(b_gamma)(tau_box<=H).                               (PBA17)

The last inequality is FRT13. GSM's original exit estimate applies
on this actual strict-interior b_gamma law. If only the baseline
exit estimate is available in another application, a separate
count-moment/Holder estimate must be retained instead. PBA17
does not invent a new-law exit bound from an old one.

Receiver tails must not be removed to make PBA17 look automatic.
Nor does a later finite-channel acceleration redefine tau_box:
it remains the same specified full-path true first-exit event,
to be transferred by its actual likelihood if required.

## PBA8. FCD/UBR now start from an actual product source

Apply FCD's dilated ground-state construction from each actual
birth S, with r0=r. The initial normalizer

    a0(R)=int r(y)g_*(y/R)dy

is independent of (S,X_S,I), positive uniformly for R>=1.
Thus the initial velocity changes to
r(y)g_*(y/R)/a0(R), while the full joint law of (S,X_S,I) in
PBA7 remains EXACTLY unchanged. In particular the positive
both-color birth-time fibers and compact spatial support remain.

The path-density formula is the FCD formula with potential integral
from S to t. It is uniformly bounded above for t<=H. The actual
marked source is then accelerated to lambda_R=a_*R^2 from S
onward, on the unchanged physical clock.

Conditional on S=s, its count over [s,H] is Poisson with mean
lambda_R(H-s). The aggregate count is a MIXTURE of these Poisson
laws, not a Poisson law with a fabricated deterministic mean.
All likelihood moments and entropy bounds used by UBR hold
uniformly because H-S<=H. BPF's moment estimates are applied to
the entire P_B mixture before Holder; no fiberwise native-error
constant is needed.

For example UBR's bound becomes, with ell_R=1+(2+sigma)log R,

    E_(Q_(B,R)) K
       <= C ell_R exp(C_H R^2) d_n^(1/ell_R),                       (PBA18)

for its stated Bellman work functionals. The same slow diagonal
R^2 log R=o(log(1/d_n)) is available in the prescribed order.
The seeded HST weight starts at the observed time S:
exp[-(t-S)/h] plus its actual post-S reset sum. Conditional
variance is (1-exp[-2(t-S)/h])/(2 lambda_R h).

FCD's existing weak Brownian argument is uniform in the starting
time s<=T0 and in the allowed original row. For a fixed initial
source measure, its limit conditional on S=s is the initial
spatial law convolved with a Brownian increment of duration t-s.
On a fixed future interval t in [T1,T2], this duration is bounded
away from zero. PBA5 and compact spatial support therefore give
both limiting tagged (s,t,x) measures a common positive density
on a fixed spatial ball, uniformly for a.e. s in [0,T0].
If native source measures vary, first take a weak subsequential
limit of their compact spatial birth measures; the same time-mass
bounds survive, and the same conditional conclusion holds.

This is a statement about the previously established WEAK limit.
It does not transfer a varying decoder to that limit, prove
actual spatial uniform integrability, or establish a source-normal
Borel trace. The adapter closes the initial-product and birth-time
fiber bookkeeping; the communication obligation remains open.

Next executable action: use PBA18 and its literal source fidelity
in the actual same-law spatial transport identity, retaining the
unpaid trace or signed-current term explicitly.
