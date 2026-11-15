# Two original large jumps force spatial tails even at bounded final velocity

Date: 2026-11-15 UTC. Author: /root.
Abbreviation: **OST**, version 1. Status: proved auxiliary tail estimate;
independent written review requested. The target remains unresolved.

This note checks the spatial-tail interface of JBP's polynomial route.
Compactness of the source and a rapidly decreasing endpoint velocity
weight do not give compact, or exponentially integrable, old-source
positions. Two genuine large jumps suffice to show the failure uniformly
over the original state-dependent rows. No later jump is censored from
the law: the proof selects a positive event in the complete process.

## 1. Exact scope and statement

Let sigma in (0,2), d>=1, and let the original velocity row satisfy

    lambda_0 <= q(t,x,v,w) <= Lambda_0,
    q(t,x,v,w)=q(t,x,v,-w),
    nu(dw)=|w|^(-d-sigma)dw.

Use X'=V and the original compensated-small/full-large jump convention.
It is enough to use GSM's actual smooth global process at any fixed
classical index. More generally the argument applies to a realization
with the standard finite-large-mark proposal interlacing and its
conditionally uniform small-jump martingale estimate. No uniqueness or
density theorem for arbitrary measurable martingale problems is invoked.

Fix 0<h_0<=H and R_0<infinity. There are structural constants
c>0, C_X>c_X>0, R_1<infinity and R_*<infinity, depending only on
d,sigma,lambda_0,Lambda_0,h_0,H,R_0, such that for every
h=t-s in [h_0,H], every start |x|,|v|<=R_0, and every R>=R_*,

    P_(s,x,v){c_X R<=|X_t|<=C_X R, |V_t|<=R_1}
                                  >=c R^(-d-2sigma).       (OST1)

The constants are independent of the phase/time derivatives of q and
of the native classical index. The same statement holds conditionally
at an actual source birth, with its original immutable label retained.

## 2. A finite proposal event in the full law

For |w|>1 use proposals with intensity

    dt nu(dw) du,             0<=u<=Lambda_0.

Accept when u<=q(t,X_-,V_-,w). In particular proposals with
u<=lambda_0 are always accepted. The total proposal rate

    L=Lambda_0 nu{|w|>1}<infinity

is structural. It is legitimate to condition on these finite proposal
times and marks and construct the small-jump motion between them,
as in GSM's finite-activity perturbation. In the native smooth
construction the large-proposal noise is independent of the driving
small-jump noises. Conditioning on prescribed large proposals therefore
does not remove the small-jump martingale estimate below.

On any interval of length at most H with finitely prescribed large
jumps, let M be the compensated velocity contribution of marks |w|<=1.
Increment evenness makes its canonical drift zero. Its bracket obeys

    E tr[M]_H <= Lambda_0 H int_(|w|<=1)|w|^2 nu(dw)=:C_0.

The same bound holds after any specified large jump and conditionally
on the preceding history. Doob's inequality gives

    P{sup |M-M_start|>B}<=4C_0/B^2.                 (OST2)

Choose one fixed B so that the right side is at most 1/4.
The coefficients may depend on the entire preceding trajectory; their
uniform upper bound is all that is used in OST2.

Select exactly two large proposals on [s,t], at times

    u_1 in [s+h/8,s+h/4],
    u_2 in [s+3h/4,s+7h/8],

and require both proposal coordinates u to lie in [0,lambda_0].
There are no other |w|>1 proposals on this selected event. The
Poisson factor for their absence is exp(-Lh)>=exp(-LH).
The time integrals each have length h/8>=h_0/8.

The first mark is selected in

    w_1 in B(R e_1,R/16).

For large R this lies in |w|>1 and

    int_(B(R e_1,R/16))nu(dw_1)>=c_1 R^(-sigma).      (OST3)

For every fixed first time and mark, the small-jump motion up to
u_2 has probability at least 3/4 of satisfying

    sup_(s<=r<u_2)|M_r|<=B.                         (OST4)

At the second proposal choose its receiving velocity in B_1:

    w_2 in B(-V_(u_2-),1).

On OST4, V_(u_2-)=v+w_1+M_(u_2-). For R sufficiently large in
terms of R_0+B+1, every such w_2 has magnitude between fixed
positive multiples of R and exceeds one. Hence its original mark
measure has the uniform lower bound

    int_(B(-V_(u_2-),1))nu(dw_2)>=c_2 R^(-d-sigma).   (OST5)

This receiving ball is selected AFTER the actual preceding history
is observed. OST5 is a lower bound for its genuine conditional mark
probability; it is not an independent-residual approximation or an
alteration of the mark law. Every proposal in it with u<=lambda_0
is actually accepted, and its postjump velocity z belongs to B_1.

After that jump require the small-jump increment to stay within B
until t. Its conditional probability is at least 3/4 by OST2.
In particular |V_t|<=1+B=:R_1.

Integrating the two proposal times, their always-accepted coordinates,
OST3, and then OST4--5 followed by the last conditional estimate gives

    P{all selected conditions}
       >= exp(-LH) lambda_0^2 (h_0/8)^2
                          (3/4)^2 c_1c_2 R^(-d-2sigma). (OST6)

This order of conditioning matters: subtracting an unconditional
small-martingale failure probability from a rare large-jump event would
not prove OST6. Here the small-jump bounds hold uniformly for each
prescribed first large mark, and the second receiving ball is integrated
using its uniform density lower bound before the future conditional
small-jump estimate is used.

## 3. Actual position on the same selected event

Write M for the complete small-jump contribution over [s,t], starting
at zero. Before the second large proposal |M|<=B, and afterwards
|M-M_(u_2-)|<=B. The exact velocity and position identities are

    V_r=v+M_r+w_1 1_(r>=u_1)+w_2 1_(r>=u_2),
    X_t=x+hv+int_s^t M_r dr+(t-u_1)w_1+(t-u_2)w_2.

At the second jump w_2=-v-w_1-M_(u_2-)+z, |z|<=1. Therefore

    X_t=(u_2-u_1)w_1+E,
    |E| <= (1+H)R_0+3HB+H=:E_0.                    (OST7)

Since u_2-u_1 is between h/2 and 3h/4 and
15R/16<=|w_1|<=17R/16, for R large enough the right side belongs
to an annulus [c_X R,C_X R], with, for example,

    c_X=h_0/4,                  C_X=2H+1.

All preceding lower bounds are uniform there. This proves OST1.
No first absolute moment of the full stable large-mark law is used.

## 4. Endpoint grounds and actual first-source mixtures

Let g be any fixed positive continuous velocity ground. Since
min_(|v|<=R_1)g(v)>0, OST1 implies

    E[g(V_t)1_(c_X R<=|X_t|<=C_X R)]
                                      >=c_g R^(-d-2sigma). (OST8)

Consequently for EVERY a>0 and gamma>0,

    E[g(V_t)exp(a|X_t|^gamma)]=infinity.              (OST9)

Indeed the expectation is at least the right side of OST8 multiplied
by exp(a(c_X R)^gamma), and this tends to infinity with R.
The conclusion includes both the original Student ground and JBP's
subexponential endpoint velocity ground.

For a finite actual birth mixture, restrict only its initial births
to a fixed compact phase set of positive mass. Retain ALL of their
later original continuations. If the observation time is separated
from the latest of these births by h_0, integrate OST1 or OST8 over
those birth coordinates. The same lower bound holds with its fixed
positive birth mass as an additional factor. It holds for each color
whose restricted birth mass is positive. NCM gives precisely this
compact-birth input for the current complete native population.

This restriction is used only to prove a lower bound on the complete
population. It neither changes the original observation law nor
conditions on later survival.

## 5. Exact consequence for the polynomial proposal

JBP uses F=X+tau V+epsilon Z and the weight g(V)h(F), with
h(f)=exp(-<f>^beta), beta in (0,1), tau<=H and epsilon<=1.
On the selected event above and on the independent event |Z|<=1,
|F-X|<=HR_1+1. Enlarging R_* gives

    E[g(V)h(F)1_(c'_X R<=|F|<=C'_X R)]
                   >=c R^(-d-2sigma) exp(-C R^beta).    (OST10)

Thus the endpoint velocity ground does not create a spatial tail
of the form exp(-c tau^(-beta)|F|^beta) for the OLD population.
Such a tail is available for a genuinely compact parent X, but these
large integrated-velocity excursions retain bounded final V. The
subexponential output weight has only its original fixed tail scale.

OST10 is an annular mass bound, not a pointwise density lower bound.
It does NOT by itself prove moment indeterminacy or a nonzero
polynomial approximation defect for the native classifier. That
defect is still a legitimate native-specific question. It does rule
out applying a compact-parent approximation lemma by using the
small CPB original-box exit error: those boxes have radii R_j->infinity,
and their pre-exit positions are not uniformly confined.

## Source bindings and exact limitation

- GSM v2: `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  blob `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`, supplies the fixed-j
  globally smooth original row and its full small/large realization.
- CPB: `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`.
  Its Section 1 explicitly has R_j->infinity; CPB7 pays the exit by
  C_T R_j^(-beta). The complete source was inspected in this run.
- NCM: `native_compact_color_mass_and_the_actual_output_bridge_cost.md`,
  blob `31486bd63d25acf9b11c776f089dc4fd977e7c5e`, retains compact
  original births and their complete unstopped continuations.
- JBP: `../../2026-11-13-continuation/notes/joint_ballistic_polynomial_no_transport_reduction.md`,
  blob `8435117a14ed78899841d99957ccb64c3d01d5e1`, has the valid
  degree-independent current and an explicit unresolved polynomial
  fine defect. Its earlier JPC example already gives a constant-row
  density obstruction; OST supplies a uniform actual-row spatial-tail
  interface and does not replace JPC's stronger density conclusion.

These tails are compatible with the target Hölder estimate. No
classical solution counterexample or complete native contradiction
has been constructed here.
