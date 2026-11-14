# Dynamic averages have native generator and weak velocity work

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **DGW**, version 1.
Status: positive auxiliary estimates; independent audit requested.
No uniform velocity derivative of the actual semigroup is asserted.

## 1. Dynamic average and a complementary Bellman majorant

Keep DAF's SAME natural baseline, same NGB field F, same positive
Student velocity regularization F_l, and fixed prereward endpoint T_1.
For t+delta<=T_1 set

    G_(delta,l)(t,z)
       =(1/delta) E_(t,z) int_t^(t+delta)F_l(s,Z_s)ds,
    0<l<=L,       l^sigma<=C_*delta.                     (DGW1)

Every process in this note is the original full natural process.
There is no free-flight or constant-reference kinetic continuation.

Apply the SAME NGB construction a second time to the complementary
reward integral a(s)[1-theta_tilde(s,X_s)]ds. Call its upper Bellman
envelope F^c and its baseline harmonic value U^c. Before T_1,

    U^c=1-U,       0<=U^c<=F^c<=1.

All NGB hypotheses and constants are unchanged: the receiving binary
loss of the complementary original reward with label 1-I equals
the original receiving loss. This is a concrete second application
of NGB, not a new assumption about its first field. In particular
F and F^c each have the same pointwise conditional full-curvature
bound as PSM3, and are nonnegative supermartingales before T_1.
Define

    H_0=F,            H_1=F^c.                           (DGW2)

DAF's comparison with W=F-U gives, at EVERY starting state,

    |G_(delta,l)-i|<=C_(L,C_*) H_i,      i in {0,1}.      (DGW3)

For i=0, use W<=F. For i=1, use 1-U<=F^c and
W=F-U<=1-U<=F^c. The constant is uniform over the entire family in
DGW1. Thus the same majorants hold at arbitrary actual stopping
times and at the receivers of actual channels; no trace limit is
needed to evaluate this POINTWISE inequality.

After averaging the original first-source cohort,

    E H_I(S,Z_S)<=C d_j.                                 (DGW4)

The first term is NGB's original source estimate, and the second is
its complementary-reward counterpart. No new source is introduced.

## 2. Exact extended-generator action of the rolling average

At the fixed-stage classical approximants F_n, form F_(n,l) and
G_(n,delta,l) by the same operations. The actual time-inhomogeneous
backward evolution gives exactly

    (T+L_Q)G_(n,delta,l)(t,z)
      =[P_(t,t+delta)F_(n,l)(t+delta,.)(z)
                                      -F_(n,l)(t,z)]/delta. (DGW5)

The shift of the upper time endpoint is essential. It is not replaced
by a velocity-smoothing derivative. Here Q is the complete original
natural row, including its canonical small-mark drift.

Local-uniform convergence of F_n at a fixed native stage gives
pointwise convergence of the regularizations and their actual future
expectations, by bounded convergence and the full fixed-law tails.
Thus G has the extended-generator action

    K_(delta,l)(t,z)
      =[P_(t,t+delta)F_l(t+delta,.)(z)-F_l(t,z)]/delta.    (DGW6)

More precisely, G(t,Z_t)-int K(s,Z_s)ds is the limit martingale on
each permitted time strip. This is enough for the estimates below;
it does not claim separate classical T or L_Q derivatives of G.
At each fixed delta, K is globally bounded by 1/delta.

Binary affinity and the SAME-law conditional expectation give

    E |P_(t,t+delta)F_l(t+delta)(Z_t)-I|
       =E |F_l(t+delta,Z_(t+delta))-I|.                  (DGW7)

This equality includes the original label in the conditioning.
For a cohort born at S, changing variable s=t+delta sends its
integration interval [S,b] into [S+delta,b+delta], contained in the
same prereward strip. Consequently VSR's original-sender value
budget yields

    E int_S^b |K_(delta,l)(t,Z_t)|dt <= C_L d_j/delta,
                 b+delta<=T_1.                         (DGW8)

No occupation comparison appears in this step. The time-shifted
population is the continuation of the same actual cohort.

## 3. The full physical jump square is also paid

For each classical approximation, apply the exact square identity
to G_n-I along the unchanged law. It gives

    E int_S^b Gamma_Q G_n dt
       =E(G_n(b)-I)^2-E(G_n(S)-I)^2
          -2E int_S^b (G_n-I)K_n dt.                    (DGW9)

All physical marks are present. The right side converges by bounded
convergence, since |G_n|<=1 and |K_n|<=1/delta. The endpoint at b
is bounded by C d_j using DGW3--4 and optional sampling of H_I;
the initial negative square can be discarded. Fatou in the full
receiving-mark integral then proves

    E int_S^b Gamma_Q G_(delta,l)dt
           <=C_(L,C_*)(1+delta^(-1))d_j.                (DGW10)

This is a bound for the complete physical jump square of the limit.
It does not require differentiating that limit in velocity or asserting
an unproved semigroup gradient contraction. The construction also
justifies the extended-generator martingale in DGW6 by passing the
bounded classical martingale identities.

## 4. Every genuine finite-rate even channel sees linear receiving work

Let c(t,z,w) be a nonnegative original-even coefficient satisfying

    0<=c<=q,       sup c<=B,
    ell_c(t,z):=int c(t,z,w)g(v+w)/g(v)nu(dw)<=E_c<infinity.

It is an actual marked subchannel of the existing physical law. For
either positive Bellman majorant H_i, its exact receiving identity is

    int c g'/g H_i(t,x,v+w)nu(dw)
       =ell_c H_i+(1/2)int c D_gH_i nu
       <=E_c H_i+(B/2)A_gH_i.                           (DGW11)

PSM3 applied to the corresponding reward and the supermartingale
property therefore imply from EVERY starting (t,z), for b<=T_1,

    E_(t,z) int_t^b int c g'/g
                           H_i(s,X_s,V_s+w)nu(dw)ds
       <=[E_c(T_1-t)+B/kappa]H_i(t,z).                  (DGW12)

The same bound without the B/kappa term holds for the parent value
H_i(s,Z_s). Combining DGW3 with the elementary inequality

    |G(v+w)-G(v)|<=|G(v+w)-i|+|G(v)-i|

thus proves after the unchanged native source average

    E int_S^b int c g'/g |Delta_w G_(delta,l)|nu(dw)dt
       <=C_(L,C_*,B,E_c) d_j.                           (DGW13)

This estimate has NO inverse delta. Indeed it remains true with the
supremum over all (delta,l) satisfying DGW1 and t+delta<=T_1 inside
the mark integral: DGW3 uses the same pointwise H_i for that entire
family. Positive parameter continuity, or a measurable countable
dense subfamily followed by its ordinary pointwise extension, suffices
for the supremum convention. No scale-dependent new law is selected.

## 5. Explicit weak velocity estimates and their exact order

For every beta>sigma, choose the actual even subchannel

    c_beta(t,z,w)=q(t,z,w)min(|w|^beta,1).

Its coefficient is bounded by Lambda. Its total natural rate is
uniformly bounded: on |w|<=1 use the bounded local ground ratio and
int_0^1 r^(beta-sigma-1)dr; outside the unit ball use the full natural
incoming-tail bound. Hence DGW13 gives

    E int_S^b int min(|w|^beta,1) Q(t,Z_t,w)
                   |Delta_w G_(delta,l)|nu(dw)dt
           <=C_(L,C_*,beta)d_j.                         (DGW14)

The constant can deteriorate as beta decreases to sigma. In particular
beta=2 is available at EVERY order 0<sigma<2. Thus any bounded mark
test psi with |psi(t,z,w)|<=C min(|w|^2,1) has a linear bound when
paired with Q|Delta G|. This includes a smooth bounded velocity
test's centered second difference and its compensated first difference

    phi(v+w)-phi(v)-1_(|w|<=1) w.grad_v phi(v).

For sigma<1 one may also choose beta=1. The ordinary mixed jump
bracket against a bounded velocity-Lipschitz phi then has a linear
absolute bound, with no velocity derivative of G required.

For sigma>=1 this argument does NOT pay the uncompensated first-order
velocity increment at that same linear scale. A generic Cauchy--Schwarz
bound from DGW10 retains a square-root native loss. That distinction
must be preserved in any current calculation using DGW14.

## 6. Use and remaining obligation

DAF's arbitrary-time fidelity can therefore be supplemented by a
paid absolute extended-generator action, full physical jump square,
and uniform linear weak velocity work on every genuine finite-rate
even channel. These are actual same-law estimates and allow complete
receiving tails. They do not assert pointwise velocity smoothness.

What remains missing for a stronger current is a bound on unweighted
A_gG, a uniform velocity score, or the specific uncompensated mixed
term if it needs one. Separating T G from L_QG, assigning ordinary
occupation to an arbitrary reset receiver, and changing to a kinetic
reference future still require their own arguments. No complete
covariance or spatial communication estimate is proved here.

## Exact dependencies

- DAF v1, `5ab9e7347759e0ceb81538c13a290a2d068fc5f6`.
- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, applied to
  the original and complementary rewards with the same baseline.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`, and audit
  `31606f7f31f264d0c4a9ae688c4ad6510fe1f702`.
- VSR v1, `287c446373a1c18052956a1c3f581ec515f55706`.

All changes of a velocity smoothing scale are mathematical diagnostics
of the same field/law, and all actual event counts refer to reserved
subchannels of that law.

