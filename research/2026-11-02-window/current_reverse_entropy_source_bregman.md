# The base current is an exact source Bregman defect minus reverse dissipation

Date: 2026-11-02. Author: /root/signed_current.
Status: candidate exact identity, with independent audit requested.
The identity retains the actual post-source temporal trace. Its generic
upper bound still has the critical logarithm and does not close the
original problem.

## RBE1. One selected actual law and its two source traces

Use the EOS selected actual feedback law, ASP's genuine constant
annular source of rate lambda with mark PROBABILITY Gamma, and the
actual tag

       T_h(t)=h^(-1) integral_(0,t] exp[-(t-s)/h]dN_s.

Fix h>0. Write a_h(t,z)=E[T_h(t)|Z_t=z]. Under the whole ordinary
graph this is also the old base conditional tag mean. RTP and RCT
give a nonnegative regulated process A_h(t), agreeing with
a_h(t,Z_t) dt dP-almost everywhere, and having finite moments of
its supremum of every fixed finite order on a fixed time strip.
For the latter assertion use RTP's reverse martingale formula,
Poisson count moments, and Doob on finitely many windows of length
at most 2h. Constants may depend on h. No uniform h supremum bound
is being asserted.

At an actual source time tau, SRG identifies the physical left and
right temporal traces separately:

       A_h(tau-)=a_h(tau,Z_(tau-))=:a_tau,
       A_h(tau+)=g_h^src(tau,Z_tau)=:g_tau.             (RBE1)

The function g_h^src is a Borel function on the actual POSTsource
phase measure. It is the future time-average trace of the ordinary
posterior, not an arbitrarily assigned off-graph ordinary value.
The actual source label has conditional mean a_tau+1/h under the
whole-graph source bridge. RBE1 does not identify g_tau with that
different mean.

All displayed identities below use buffered finite time strips.
For endpoint statements choose deterministic a<b at which the
ordinary posterior and regulated version have the same endpoint
values in the required expectations. Almost every pair of endpoints
is admissible. Equivalently, use the canonical one-sided entropy
faces throughout. No initial or terminal face is discarded.

## RBE2. Reverse dynamics with the actual simultaneous source jump

First take b-a<=2h and reverse time by r=b-t. Let Y_r be the
right-continuous reversed version of A_h, let M_r be RTP's reversed
conditional martingale, and let N^left_r count the actual source
events crossed while moving from b toward a. RTP's formula gives

       dY_r=(Y_(r-)/h)dr+exp(r/h)dM_r-(1/h)dN^left_r. (RBE2)

Endpoint conventions include an event only after it has been crossed
in reverse time. Thus at a physical source tau the reverse PREvalue
is g_tau and the reverse POSTvalue is a_tau. In particular

                   Delta Y=a_tau-g_tau.             (RBE3)

The martingale M may jump at that same event. There is no assumption
that its jump is zero or independent of the count jump. Its exact
jump is already included in RBE3. Removing the count jump alone
from the convex remainder would be incorrect.

Let Phi be C2 on [0,infinity), convex, with bounded second derivative
and at most quadratic growth. The main case is

       psi(r)=(1+r)log(1+r)-r,

or its centered version Psi_lambda from ASP. Write

       D_Phi(x||y)=Phi(x)-Phi(y)-Phi'(y)(x-y).

Reverse Ito gives a nonnegative finite remainder

 R_Phi,all = (1/2)integral Phi''(Y_r)exp(2r/h)d[M]^c_r
             +sum_r D_Phi(Y_r||Y_(r-)).             (RBE4)

Its contribution at a genuine source is exactly D_Phi(a_tau||g_tau).
Let R_Phi,non denote the continuous part and all jump terms at
times that are NOT genuine source events. It is nonnegative and
includes any reverse information jump even when the physical state
itself has no jump.

For completeness, these expectation identities are genuine equalities.
Stop the martingale at bounded localization levels, apply Ito there,
and then exhaust. The entropy endpoints are dominated by the square
of the fixed-h supremum. The finite-variation and source integrals
are dominated by constants times the same square and by
N_b(1+sup|Y|), respectively. Finally

 [Y]_(b-a)<=2 exp(4) [M]_(b-a)+2h^(-2)(N_b-N_a),

with harmless endpoint conventions, so the bounded-curvature
remainder is integrable. Dominated or monotone convergence removes
the stopping levels and retains equality. All terms are finite for
each fixed h. Longer strips are obtained by adding the finitely many
local identities; the intervening entropy faces cancel.

## RBE3. The forward entropy identity retains both faces

Put H_Phi(t)=E Phi(a_h(t,Z_t)). Taking expectations in RBE2--4
and reversing the order of the endpoints gives

 H_Phi(b)-H_Phi(a)
  =-h^(-1)integral_a^b E[a_h Phi'(a_h)]dt
    +h^(-1)E sum_(a<tau<b) Phi'(g_tau)
    -E sum_(a<tau<b) D_Phi(a_tau||g_tau)
    -E R_Phi,non((a,b)).                             (RBE5)

The last measure is written in physical time after reflection.
Every convex remainder has the negative sign in forward time.
This is the sign relevant to the base-current comparison.

Set c=1/h. The exact scalar algebra

 c Phi'(g)-D_Phi(a||g)
   =Phi(a+c)-Phi(a)-D_Phi(a+c||g)                    (RBE6)

absorbs the ENTIRE simultaneous source/martingale jump, not just the
bare count increment. Source compensation of the predictable
function Phi(a_tau+c)-Phi(a_tau) then also gives

 H_Phi(b)-H_Phi(a)
  =-c integral_a^b E[a_h Phi'(a_h)]dt
    +lambda integral_a^b E[Phi(a_h+c)-Phi(a_h)]dt
    -E sum_(a<tau<b) D_Phi(a_tau+c||g_tau)
    -E R_Phi,non((a,b)).                             (RBE7)

This is a projected jump-entropy identity with a specified negative
projection defect. It is not a claim that the actual tag's past
bridge at a source equals an ordinary phase bridge.

## RBE4. Exact identification of the fixed-h base-current limit

Convolve ASP's old and recent base measures and both fluxes by the
same spatial Gaussian. Let r_(h,S) be their ratio and define

 C_(h,S)^Phi(t)=integral [JN_S-r_(h,S)J_S]
                                      .grad Phi'(r_(h,S))dx.

The exact observed equation is

 d_t H_(h,S)^Phi=C_(h,S)^Phi
                    +h^(-1)integral M_S(lambda-r_(h,S))
                                                   Phi'(r_(h,S)). (RBE8)

At fixed h the actual Poisson moments give integrable polynomial
domination. Common-convolution posterior recovery, conditional
Jensen, and this domination show convergence of the entropy and
reaction terms in L1 in time as S decreases to zero. For psi or
Psi_lambda, ASP4 already gives the needed entropy integrability.
Consequently the currents have the unique distributional limit

 C_h^Phi=dH_Phi+h^(-1)E[(a_h-lambda)Phi'(a_h)]dt.     (RBE9)

RBE5 identifies this distribution as the following FINITE signed
Radon measure on every fixed-h compact strip:

 C_h^Phi
  =E sum_source {c[Phi'(g_tau)-Phi'(a_tau)]
                        -D_Phi(a_tau||g_tau)}delta_tau
       -E R_Phi,non

  =E sum_source {D_Phi(a_tau+c||a_tau)
                        -D_Phi(a_tau+c||g_tau)}delta_tau
       -E R_Phi,non.                                (RBE10)

Both entropy faces in RBE5 are part of this identification. No
uniform total variation of the prelimit observed currents is claimed;
the convergence asserted here is distributional. Integrated current
limits on intervals use their entropy faces, or choose continuity
endpoints for the resulting measure.

Because SRG makes g_tau a genuine receiving-state function, the
source part in RBE10 is absolutely continuous in physical time.
Explicitly its density is lambda times the old expectation and the
true mark probability integral of the displayed scalar expression,
with a=a_h(t,x,v) and g=g_h^src(t,x,v+w). Only the non-source reverse
dissipation can contribute a singular negative part in time.

## RBE5. The sharp generic logarithm and the exact closing obligation

For psi, put A=1+a and G=1+g. The source scalar in RBE10 is

       F_c(a,g)=(A+c)log(G/A)+A-G.                  (RBE11)

Its maximum over g>=0 occurs at g=a+c and equals

 D_psi(a+c||a)=(A+c)log(1+c/A)-c
                 <=c log(1+c/A)<=c log(1+c).        (RBE12)

Therefore the unconditional upper measure bound supplied by this
identity alone is

             C_h^psi <= (lambda/h)log(1+1/h)dt.     (RBE13)

It has the same critical logarithm as the genuine history entropy
ASP18. It is not the required C/h integrated-current bound. The
static maximizer in RBE12 is an algebraic extremizer only; no claim
is made that it is realized by the actual source trace.

The stronger exact formula isolates the possible improvement:

 integral C_h^psi
  =lambda integral E D_psi(a_h+1/h||a_h)dt
    -E sum_source D_psi(a_tau+1/h||g_tau)
    -E R_psi,non.                                   (RBE14)

A lower bound on the last two nonnegative terms that cancels the
logarithmic leading part of the first one, up to O(1/h), would close
ASP's entropy gate. Equivalently, a uniform bound on the actual
source logarithmic ratio, with the favorable convex remainder
retained, would suffice. Neither RCT's continuous-clock trace nor
SRG's source germ identification alone supplies this lower bound.

On a proved source/continuous-pressure phase overlap, RCT and SCF
identify g_h^src with the corresponding temporal clock trace.
That identity can be inserted into RBE14. It does not establish
the overlap, bound its source density, or by itself force a gap
between g_tau and a_tau+1/h. Those are explicit remaining tasks.

Dependencies: ASP for the actual tag, base equations and moments;
RTP/RCT for the reverse regulated projection; EOS/SRG for its source
germ and predictable incoming trace. RCT core frozen
84762be07f8bfcf9c8ad2f42f0c3289ca86415af passed the independent
direct audit cbcb1be78864e766357e1a0c2c3269bf72fcf0e5. SRG's core
da4dbc2a5638b3269f29ca1bd00ec5475faad6f3 was independently checked
in current_audit_source_germ_identification.md.
