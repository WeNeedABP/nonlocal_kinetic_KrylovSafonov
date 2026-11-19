# The actual native union law, including exits and fixed-metric retention

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Identifier: **NUI32**, version 1.
Status: written auxiliary theorem; independent audit requested.
No common receiving mass or unrestricted Hölder conclusion is claimed.

## 1. Inputs recovered from the actual native family

Use the precise CPB v2 classical interface, blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, Sections 1--2,
and DFB28 v2, `9c1127952e835436345db351fdbb8f8df5760c76`.
Their complete arguments were read. The source construction below
uses CPB's POINTWISE original comparison row, not its old folded law.

Fix a finite horizon T and a strict future buffer. Choose
0<beta<min(1,sigma), 0<alpha<=beta/8. The native U_alpha and
classical compactly supported W_j have, on the buffered strip,

    |W_j|<=M_j<=C_T(1+R_j)^alpha, R_j -> infinity,
    |W_j-U_alpha|<=delta_j ->0 on |x|,|v|<=2R_j,
    |T W_j+L_kj W_j|<=h_j ->0 on |x|,|v|<R_j,          (NUI1)

for a pointwise even row k_j in [lambda,Lambda]. The original
kernel can be merely measurable. CPB's continuous Pucci-extremal
argument supplies this pointwise comparison even if the first
classical residual was only almost everywhere.

The prescribed compact entrance (Z_0,I) has
E|U_alpha(0,Z_0)-I|<=C alpha. The exact same-time sharp modulus is

    |U_alpha(t,z)-U_alpha(t,z')|<=d_k(z,z')^alpha,
    d_k(z,z')=|v-v'|+|x-x'|^(1/(1+sigma)).              (NUI2)

This is MRP1.1 in
`research/legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`.
Its coefficient ONE matters in Section 6. Reflection of x changes
the transport convention to X'=V but leaves this same-time metric.

Let B_(alpha,j) be DFB's nonnegative deterministic barrier, with
its range multiplier enlarged if necessary and its decreasing
time correction defined using the buffered terminal time T+1:

    B_(alpha,j)=B_alpha+delta_j
      +2M_j[chi(v/R_j)+chi(x/R_j)]+D_j(T+1-t),
    B_alpha=C_b[Q(x,v)^alpha-1]+C_b alpha,
    D_j=C_T alpha+C_cut M_j R_j^(-sigma).              (NUI3)

The complete proof in DFB gives, at every original sender in the
source box and for EVERY even row bounded above by Lambda,

    (T+L_k) B_(alpha,j)<=0,
    A_B:=int|delta_w^2 B_(alpha,j)|nu
                           <=C_T alpha+C M_j R_j^(-sigma). (NUI4)

There is no new source from the backward time correction. Its
nonnegative entrance height is paid explicitly below. Enlarging
the upper bound used to choose D_j only changes a structural
constant and is harmless if a later application needs it.

## 2. Original deficits, without a cap or an extra premargin

Put Y_i=i+(1-2i)W_j and define the ORIGINAL fields

    H_i=(Y_i+B_(alpha,j))/alpha,  i=0,1.               (NUI5)

They are nonnegative on the entire phase strip, with every velocity
receiver retained. Inside the 2R_j box this follows from the range
barrier and approximation error; outside it at least one cutoff
is one and covers |W_j|<=M_j. In particular, with F_j=clip W_j,

    H_0>=F_j/alpha,       H_1>=(1-F_j)/alpha.           (NUI6)

At a fixed classical stage they are smooth as required by UGL32
and have growth p=2alpha<beta in velocity and at most that growth
in position. Their coefficients can depend on alpha,j. Crucially,
both use the ORIGINAL pointwise row k_j:

    (T+L_kj)H_i <= h_j/alpha.                          (NUI7)

Indeed (T+L_kj)Y_i=(1-2i)g_j with |g_j|<=h_j, while
the barrier's combined drift is nonpositive under that same row.
No tag-specific selector or additional curvature margin is needed
before applying UGL. Thus the final common envelope row remains
in [lambda/2,Lambda+lambda/2], not a repeatedly enlarged interval.

For the compatible metric Q_t of UGL choose delta<=1, b>=1 and a
fixed focus T_*. Let U_i=inf(H_i+Q_t), U=min(U_0,U_1). Use UGL's
q_U selector with, for example, epsilon=alpha^2.

The actual entrance is bounded independently of the metric:

    E U(0,Z_0)<=E H_I(0,Z_0)<=C_T+o_j(1),             (NUI8)

where j goes to infinity at FIXED alpha. The terms in o_j(1)
include delta_j/alpha and M_j R_j^(-sigma)/alpha. The barrier
B_alpha/alpha and its backward time correction are O_T(1) on the
fixed compact entrance. They are paid, not silently removed.

## 3. Every contact is source-valid on a growing center box

Let K_j have phase part |x|,|c|<=R_j/2, and choose the physical-clock
cutoff supported in |x|,|c|<3R_j/4, with the strict future buffer.
At a center in this larger box the zero-penalty competitor gives

    U<=min_i H_i
      =[min(W_j,1-W_j)+B_(alpha,j)]/alpha
      <=[1/2+B_(alpha,j)]/alpha
      <=C_(alpha,T)(1+R_j^(2alpha)).                  (NUI9)

The cutoff terms in B_(alpha,j) vanish there. Every true contact
therefore has Q bounded by the right side. Since delta<=1, b>=1,
and S=sup|t-T_*| is fixed, its velocity and position distance from
the center is at most C_(alpha,T)R_j^alpha. As alpha<1 this is
less than R_j/8 for all sufficiently large j. Every contact over
the cutoff support lies strictly inside the original source box.
This verifies the all-contact condition, not merely a favorable
selected branch. It remains valid if delta is made smaller or b
larger at a fixed classical stage.

UGL now constructs the full slowed law before taking its honest
exit tau_j from K_j. Before tau_j it has physical X'=C and the
full q_U row, independent of the immutable entrance tag. A fixed
constant-row continuation after tau_j preserves the actual exit
state and the upper-row moment estimate. The joint law may be
chosen for the mixed tagged entrance; uniqueness or a common
transition density is not asserted.

With

    B_*j=E U(0,Z_0)+(h_j/alpha+C_epsilon)T,

its actual source ledger is

    E U(t wedge tau_j,Z_(t wedge tau_j))
     +(lambda/8)E int_0^(t wedge tau_j)(A_HJ+A_U)ds
       <=B_*j,          limsup_j B_*j<=C_T,             (NUI10)

and the full positive realized gap sum is at most
C_gap B_*j, C_gap=4(Lambda+lambda/2)/lambda.
The same selected true contact J,Y,V is used in all these costs.

## 4. Actual exits and original material work are paid

The upper-row beta maximal moment is uniform in alpha,j,delta,b.
Hence

    P(tau_j<=T)<=C_T R_j^(-beta) ->0.                  (NUI11)

This is the actual exit probability of the full law. It is not
an assertion about convergence of approximating exit times.
The literal receiving height also vanishes in mean:

    E[1_(tau_j<=T) U(tau_j,Z_tau_j)] ->0               (NUI12)

at fixed alpha. To verify it, use U<=min_i H_i and (NUI3).
The terms 1+M_j multiply the exit probability and give
O_alpha(R_j^(alpha-beta)+R_j^(-beta)). The barrier's unbounded
part is controlled by C_alpha(1+|Z_tau|^(2alpha)); on the exit
event the path supremum is at least R_j/2. Its beta moment gives
O_alpha(R_j^(2alpha-beta)). The cutoff and deterministic source
corrections have the same or smaller bounds. All powers vanish
because 2alpha<beta. Arbitrarily large receiving velocities are
included in this estimate.

The selected ORIGINAL field curvature also controls the unscaled
classical curvature, pointwise:

    A_Wj(t,Y,V)<=alpha A_HJ(t,Y,V)+A_B(t,Y,V).

Consequently (NUI4) and (NUI10) give

    E int_0^(T wedge tau_j) A_Wj(t,Y,V)dt
                                <=C_T alpha+o_j(1),
    E int_0^(T wedge tau_j)|T W_j(t,Y,V)|dt
                                <=C_T alpha+o_j(1).   (NUI13)

The second assertion follows from the POINTWISE original equation
|T W_j|<=h_j+(Lambda/2)A_Wj. These are costs at the actual selected
true contact. They are not automatically costs on a different law,
on the center, or on a completed spatial contact gap.

## 5. Vanishing tag error with stage-dependent metrics

At each fixed alpha,j the globally smooth compact W_j has a finite
same-time Lipschitz constant L_j. Choose H=1/(8alpha), set
D=alpha/(1+L_j), and take

    delta<=D^2/(32H),
    b>=16(S+1)^2 H/D^2.                               (NUI14)

Then the Euclidean distance between any two phase candidates of
penalty at most H at the same center is at most D, and the
F_j difference is at most alpha. For alpha<=1/4,

    g=1-2alpha H-alpha >=1/2.

The uncapped UFP argument now applies literally: low height gives
a unique active color, and each actual low-to-low jump flip has
original same-penalty gap at least g/alpha. The nonnegative source
supermartingale maximal inequality, including left limits, pays
the high-height event by B_*j/H. If the entrance H_I<H, its tag
is the active color; the remaining initial mass is at most
E H_I/H. Positive full-mark compensation therefore gives

    P(initial mismatch, high height, or a live color flip)
     <=E H_I/H+B_*j/H+(alpha C_gap/g)B_*j.              (NUI15)

Add only the actual exit probability for a full-horizon statement.
On the complementary event, the true contact has its original
tag and its field error is at most alpha U. Transfer to the
center adds at most alpha by (NUI14). Thus, for the actual law,

    sup_(t<=T) E|F_j(t,Z_t)-I|<=C_T alpha+o_j(1).       (NUI16)

This uses a metric that can depend on the classical stage.
No lower bound for communicating mass uniform in those metric
parameters is thereby obtained. The assertion (NUI16) is not a
substitute for such a bound.

## 6. A fixed-metric alternative using the unit sharp modulus

Suppose only a small CONSTANT probability of tag error is needed.
Then an alpha-dependent exponential metric is unnecessary. This
point uses the exact coefficient one in (NUI2), not an arbitrary
bound C r^alpha with fixed C>1.

Fix a height H>0 and L>2H. Choose delta,b ONCE so that

    D_H^kin=2sqrt(H/b)
       +[2sqrt(2delta H)+2S sqrt(H/b)]^(1/(1+sigma))
       <=exp(-L).                                    (NUI17)

For example, with r=exp(-L), it suffices that

    delta<=(r/2)^(2(1+sigma))/(32H),
    b>=16(S+1)^2 H(2/r)^(2(1+sigma)).

On the live low-height comparisons both original candidate phases
are inside the 2R_j approximation box for large j, including the
literal shifted prejump candidate of a live low-to-low jump.
Thus the modulus costs at most exp(-alpha L)+2delta_j, and

    g_(alpha,j)=1-2alpha H-exp(-alpha L)-2delta_j,
    lim_(alpha->0) lim_(j->infinity) g_(alpha,j)/alpha
                                             =L-2H.  (NUI18)

For all sufficiently small alpha and then sufficiently large j,
g_(alpha,j)/alpha>=(L-2H)/2. Hence (NUI15), with the actual
order of limits, yields

    limsup_(alpha->0) limsup_j P(tag-retention failure)
       <=2 C_T/H+2 C_gap C_T/(L-2H).                   (NUI19)

The constant C_T bounding the entrance/source ledger is independent
of H,L and of the chosen metric. Given any eta>0, choose H and
then L so the right side is below eta. The metric is then FIXED
before alpha tends to zero. This is a genuine constant-accuracy
retention statement for one actual common-row family.

There is a related spatial separation of its low-color sets. If
U_0(t,z)<=H and U_1(t,z')<=H at two live centers, their selected
contacts differ in F_j by at least 1-2alpha H. The triangle
inequality for d_k and the metric displacement bounds give

    d_k(z,z') >= (1-2alpha H-2delta_j)^(1/alpha)
                                -D_H^kin.             (NUI20)

For L>2H+2, the right side has a fixed positive lower bound for
small alpha and sufficiently large j. Thus the low-color center
sets are separated in the kinetic phase metric at a scale fixed
before the native limit. This is separation, not a population
overlap theorem.

The estimate does NOT make the probability in (NUI19) tend to
zero with alpha at a fixed metric. Nor does it transfer the raw
profile label from its true contact to the center with a small
absolute error: exp(-alpha L) tends to one. The retained bit is
the unique low ACTIVE COLOR. A common center component would
nevertheless conflict with that bit, if its mass beats the displayed
error. A common-mass bound allowed to decay rapidly with L may be
too small; no such comparison is proved here.

## 7. Why a zero entrance budget has not been obtained

Exact same-time sharp anchors can make the RAW initial deficit
zero, but the inherited compact entrance only supplies O(alpha)
raw error. In either case the nonnegative global barrier and its
backward time correction still have O_T(alpha) entrance height.
After division by alpha this is O_T(1), as retained in (NUI8).

A scalar recentering does not freely remove that cost. If a
nonnegative field h is replaced by h-c(t), its source bound changes
from A to A-c'(t). The entrance plus integrated source changes
exactly by -c(T), because -c(0) and -int c' cancel. A vanishing
initial barrier accompanied by an unpaid positive source would
therefore be an invalid improvement. No lower bound on the best
possible native barrier is claimed; a genuinely smaller final
budget remains a legitimate research question.

The new established resource is the full uncapped native source
law with honest exits, original receiving curvature and fixed-
metric constant-accuracy color retention. Positive simultaneous
communication, the real receiving-time comparison, and the signed
entropy-history gate remain separate and unresolved.
