# BRR36 — Bounded height reservoirs and positive inverse-height sending rates

21 November 2026. Author: /root/height_particles.
**Auxiliary actual-law theorem and transform comparison; audit requested.**
The unrestricted target remains open.

This continues LFR36's sender-weighted fresh source. A bounded concave
reservoir removes even its logarithmic entrance-moment assumption. The
full HSP joint generator supplies a positive rate bound that does not
require a height/velocity independence or any velocity moment.

## 1. Scope and inputs

Use the actual HSP35 v2 augmented law and closed source-control inequalities
from its sections S2--S8, source fe42198eb3ab21c7ab8715666a791b6ec58385e8
and matching audit 4b7feb677d0406be381122d05ae460d3480e22d3.
A DHR35 mixture of these actual laws is permitted. The physical row
is predictable, even, and in [lambda,Lambda] on ALL stable marks.
The height H is finite cadlag, nonnegative, and is a genuine supermartingale
up to source A>=0 on each finite-mean initial component. Native own-height
claims retain HSP's separate all-time lower trace.

Let S be an honest stopping time and [S,S+delta] a conservative legal strip.
True exit versions require their actual boundary and missing-live-time terms.
We assume only that H_S and V_S are finite almost surely. There is no
integrability assumption on H_S or log(1+|V_S|).

The first-event marking and unchanged-descendant construction are inherited
from FSR and OFH36. They are not a new replacement of the physical law.

## 2. A bounded concave reservoir pays original auxiliary receiving heights

For R>=1 define

    f_R(h)=R h/(R+h),      w_R(h)=f_R'(h)=R^2/(R+h)^2,
    D_R(h,h')=f_R(h)+w_R(h)(h'-h)-f_R(h')
             =R^2(h'-h)^2/[(R+h)^2(R+h')].              (B1)

The actual semimartingale concavity formula, including all height jumps and
the continuous height square, gives for every honest theta<=S+delta

    E[sum_(S<t<=theta) D_R(H_(t-),H_t) | F_S]
          <= f_R(H_S)+A delta.                          (B2)

The negative compensator term and continuous quadratic term are favorable.
Prove B2 first on each integrable initial component, localize the actual
semimartingale, and apply Fatou to the nonnegative costs. Sum the original
component masses afterward. Since f_R<=R, no unbounded entrance moment
is needed. This is actual-path calculus, not an assertion identifying
HSP's nonlocal singular control with the instantaneous particle state.

An elementary global inequality is

    w_R(h)h' <=6D_R(h,h')+2R,     h,h'>=0.              (B3)

If h'>=2 max(h,R), then h'-h>=h'/2 and R+h'<=3h'/2, so
D_R>=w_R(h)h'/6. Otherwise h'<2(h+R), hence
w_R(h)h'<=2R^2/(R+h)<=2R. Both cases retain the true receiving height.

Fix a compactly supported bounded receiving probability density rho.
As in LFR, choose

    m=d+sigma,
    j(v)=c0 <v>^(-m),       <v>=(1+|v|^2)^(1/2),         (B4)
    j(v)rho(u)<=lambda |u-v|^(-d-sigma).

Mark the actual physical channel j(v)rho(u)du with the predictable
additional SENDER factor w_R(H_(t-)). The selected compensator is

    a_R(t)rho(u)du dt,
    a_R(t)=j(V_(t-))w_R(H_(t-))<=c0.                    (B5)

Its receiving velocity is still exactly rho. The height factor does
not depend on the receiver. No physical jump or future law is suppressed.

Writing p0 for the base physical-channel thinning probability, 0<=p0<=1,
the marked height sum and B3 give

    E[sum_(selected S<t<=S+delta) H_t | F_S]
       <=6 E[sum_(all actual height jumps) D_R | F_S]
                       +2R E[sum_(physical jumps) p0 | F_S]
       <=6 f_R(H_S)+(6A+2R c0)delta
       <=6R+(6A+2R c0)delta.                            (B6)

All marked receivers are included, not merely the first. If H does not
jump when V jumps, D_R=0 and B3 still bounds its receiving value.
The full physical compensator makes the second count at most c0 delta.
Thus the selected first-receiver height has a finite first moment,
uniformly over arbitrary finite-a.s. entrance heights.

The moment is of the ACTUAL limiting auxiliary H. By the native trace it
also bounds native own height. It does not prove prelimit F_n receiver
uniform integrability or identify a pre-relaxation vertical mark.

## 3. Inverse powers have a favorable exact product inequality

The mass bound uses the full HSP source/control inequalities. Work first
with a bounded H_M=M H/(M+H), for which A_u H_M<=A and B_u H_M<=0.
Let beta>0, R>=1, and set

    U=R+H_M,       g=(R/U)^beta.

For a positive smooth physical test K, at a joint jump put
a=K_receiver/K_source and y=U_receiver/U_source. The exact scalar minimization is

    a y^(-beta)-1+beta(y-1)
       >=(beta+1)[a^(1/(beta+1))-1],       a,y>0.        (B7)

The minimum over y>0 occurs at y=a^(1/(beta+1)).
The actual constraint U_receiver>=R only narrows the minimization range.

Write q=1/(beta+1). Subtract g'(H_M)K A_u H_M from the joint generator,
use B7 and match the physical linear compensation. Since
(beta+1)q=1, the compensation is exact. The full ordinary source obeys

    (partial_t+A_u)(K g)
       >= -beta A/(R+H_M) K g
           +g (partial_t+v.grad_x)K
           +(beta+1) g K^(1-q) L_k(K^q).               (B8)

Pure vertical jumps have a=1 and a nonnegative remainder. Vertical
diffusion has sign g''>=0. No physical or mixed continuous diffusion
exists in HSP's admitted closure. For singular controls physical phase
does not move, and convexity gives

    B_u(K g)=K B_u g >=g'(H_M)K B_u H_M>=0.             (B9)

This is evaluated at the singular measure's actual source state; no
path-local singular-activity assertion is used.

## 4. A relative lower generator estimate, including very heavy tails

For any fixed m>0, uniformly over 0<b<=m and all even rows 0<=k<=Lambda,

    L_k <v>^(-b) >= -C_m b <v>^(-b).                   (B10)

Only a LOWER bound is claimed. No integrability of <v>^(-b) over
velocity is needed, so b may be at or below d.

For |w|<=1, the Hessian of <v>^(-b) has norm at most
C_m b <v>^(-b), and its values on the unit segment about v are comparable
with <v>^(-b), uniformly for b<=m. The paired increment is therefore
bounded below by -C_m b |w|^2 <v>^(-b). Its full small-mark integral
is finite since sigma<2.

For |w|>1, write r_v=<v+w>/<v>. The negative receiving increment
vanishes if r_v<=1. Otherwise

    1-r_v^(-b) <= b log r_v
                        <= C b[1+log(1+|w|)].

The last step follows from <v+w><=C<v><w>. The displayed logarithm
is integrable against the complete stable far tail. Integrating the
negative part proves B10. Positive far receiver terms were retained
or discarded only for this lower bound.

Apply B10 to K(v)=<v>^(-m), K^q=<v>^(-m q). Then

    (beta+1) K^(1-q) L_k(K^q) >=-C_m m K.             (B11)

The constant is independent of beta. Inserting this into B8 yields

    (partial_t+A_u)[K(R/(R+H_M))^beta]
      >=-[beta A/R+C_m m] K(R/(R+H_M))^beta,           (B12)

and the singular contribution remains nonnegative.

The bounded tests extend from HSP's compact core by its transported
cutoff/activity argument. At each fixed M all height derivatives are
bounded; all physical tests and their full generators are bounded.
Let M increase. The functions (R/(R+H_M))^beta converge uniformly
to (R/(R+H))^beta on finite and infinite H: split H<=L and H>L,
then send M and L upward. Nonnegative singular/source defects pass
by Fatou, while bounded test values pass directly. Thus B12 holds
for the actual finite H in the conditional weak-time sense.

Consequently, for honest bounded S and deterministic r>=0 in the
legal buffer,

    E[K(V_(S+r))(R/(R+H_(S+r)))^beta | F_S]
       >= exp[-(beta A/R+C_m m)r]
                     K(V_S)(R/(R+H_S))^beta.          (B13)

This is an actual conditional source-rate comparison. It follows
from a bounded submartingale integrating factor and optional sampling,
not from a Markov assumption or Jensen with an unverified moment.

## 5. Positive first-receiver mass with no entrance moments

Take beta=2 in B13. Write

    c_R=2A/R+C_m m.

The total expected selected count N on [S,S+delta] satisfies

    E[N|F_S]
       =E[int_S^(S+delta) a_R(t)dt |F_S]
       >=delta e^(-c_R delta) a_R(S),                  (B14)

where a_R(S)=j(V_S)R^2/(R+H_S)^2>0 almost surely.
Using post-first-mark compensation and a_R<=c0 exactly as in LFR,

    P(N>=1 |F_S)
       >=delta e^(-c_R delta) a_R(S)/(1+c0 delta)>0.   (B15)

Unconditionally the same bound contains the positive bounded expectation
E a_R(S). There is no uniform numerical lower bound over all arbitrary
finite entrance heights/velocities, and none is claimed. A bounded
entrance set gives a structural lower bound immediately.

Combining B6 and B15 produces a positive first-birth cohort whose
receiving velocity is exactly rho and whose actual auxiliary height
has a finite first moment. Retain the original first-birth mass and
its unchanged future. OFH's optional and maximal descendant estimates
then apply. A DHR mixture need not be rebuilt with a new compatible row
in order to obtain this refined actual subcohort.

## 6. Comparison with power and logarithmic reservoirs

The logarithmic choice phi(h)=log(1+h) has derivative (1+h)^(-1)
and requires a finite logarithmic entrance budget for its receiving
first-moment bound. It retains more high-height senders than B1.

For 0<p<1, take

    phi_p(h)=((1+h)^p-1)/p,   w_p(h)=(1+h)^(p-1).

Its actual concavity debit D_p satisfies

    w_p(h)h' <= [4/(1-p)]D_p(h,h')+4(1+h)^p.           (B16)

To verify this, set r=(1+h')/(1+h). If r<=4, the second term suffices.
For r>=4, the exact remainder obeys

    1+p(r-1)-r^p
      =p(1-p) int_1^r (r-u)u^(p-2)du
      >=p(1-p)r/4,

by restricting u to [1,2]. Since
D_p=(1+h)^p[1+p(r-1)-r^p]/p, B16 follows.

Marking with the sender factor w_p therefore gives a finite receiving
first-height moment whenever E(1+H_S)^p is finite. Its complete bound is

    E sum_selected H_post
      <= [4/(1-p)](E phi_p(H_S)+A delta)
          +4c0 delta[1+p E phi_p(H_S)+p A delta].       (B17)

The source moment bound used in the last term is itself the concave
supermartingale estimate for phi_p. The full physical row is unchanged.
The inverse-power source-rate estimate B13 applies with beta=1-p,
again without assuming height/velocity independence.

Thus the choices have an explicit tradeoff:

| Reservoir | Sender factor | Entrance assumption for paid first receiver height |
|---|---|---|
| R h/(R+h) | R^2/(R+h)^2 | finite-a.s. height only |
| log(1+h) | 1/(1+h) | finite log moment |
| ((1+h)^p-1)/p | (1+h)^(p-1) | finite positive p moment |

Every choice preserves the SAME unweighted rho in receiving velocity.
These are alternative predictable source samplings of the actual law,
not different descendant dynamics. The power range does not include
p=1: its concavity debit vanishes there and the displayed bound diverges.

## 7. What remains mathematically missing

This establishes finite-mean original auxiliary-height product-born
subcohorts without a moment assumption on the parent, and one actual
global receiving-height reservoir. It does not manufacture a fixed-time
density, preserve a later velocity product, or settle native spatial
communication.

The natural next use is to combine this first source with CPH36/BSR35
on its SAME unchanged descendants. A proof still needs an actual
height-decrement or signed communication estimate; source positivity
alone cannot supply it.

