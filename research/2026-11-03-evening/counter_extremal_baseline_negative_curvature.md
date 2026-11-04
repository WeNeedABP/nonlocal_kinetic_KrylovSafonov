# An extremal sign law isolates the low-baseline replacement debt

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete auxiliary decomposition and scoped calibration;
independent reconstruction requested. Abbreviation: EBN.

This refines the inherited TSC construction by choosing the two
EXTREME coefficients of its expanded interval. Its exact field-action
identity localizes the excess activity to negative tagged paired
curvature. It does not transfer that action estimate to an additive
law, and does not resolve the unrestricted target.

## EBN1. Inputs and a different finite-annulus sign control

Use the complete original sharp MRP package, including its retained
initial bit I, continuous ancient field U, actual original multiplier
k in [lambda,Lambda], and the true martingale U(t,Z_t). Put

    e=1-2I,     Y=I+e U,
    D_w Y=Y(t,x,v+w)+Y(t,x,v-w)-2Y(t,x,v),
    nu(dw)=|w|^(-d-sigma)dw,
    l=lambda/2,     u=Lambda+lambda/2,     Delta=u-l=Lambda.

On an even finite annulus E_n={1/n<=|w|<=n}, replace k by

    a_n=l on {D_w Y>=0},
    a_n=u on {D_w Y<0},                              (EBN1)

and retain k outside E_n. At zero curvature the finite construction
chooses l only for definiteness. Every new row is even and remains
in the FIXED interval [l,u]. Pointwise on E_n,

    (k-a_n) D_w Y >= (lambda/2)|D_w Y|.              (EBN2)

The finite-annulus change has likelihood ratio a_n/k bounded above
and bounded away from zero by constants depending only on the
original stable interval. Its compensated squared likelihood rate
is finite for every fixed n. TSC1's stochastic-exponential proof
therefore gives an equivalent law Q_n preserving the entire initial
tagged law. The constants of this likelihood are NOT used to transfer
an old occupation estimate.

Evenness cancels the changed annular first moment. The product rule
for the original exact field martingale gives

    Y=Y_0+N_n-A_n,
    A_n(t)=(1/2) integral_0^t integral_(E_n)
                        (k-a_n)D_w Y nu(dw)ds,
    dA_n >= (lambda/4) integral_(E_n)|D_w Y|nu(dw)dt. (EBN3)

This is the same strict curvature domination as TSC, with a different
nonnegative clock. The deterministic two-anchor range bound and the
NEW-law stable moment estimate give, on every fixed horizon,

    E_(Q_n) A_n(T) <= C_T alpha,
    E_(Q_n) integral_0^T integral_(E_n)|D_w Y|nu dw dt
                                                        <= C_T alpha.

The TSC integration-by-parts argument gives the same L2 clock bound.
The sharper inherited AHB horizon dependence is available unchanged:
write D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma), and replace
the displayed C_T alpha by C D_alpha(T). No new all-horizon estimate
is being claimed here.

## EBN2. What the relaxed limit really retains

First take n to infinity at FIXED alpha. Retain I, the phase path,
and the compact relaxed even control measure, exactly as in TSC3.
The fixed-annulus curvature clocks pass by continuity of the SAME
field; increasing the fixed annulus then gives an actual law Q with

    l<=a_t(w)<=u,
    Y=Y_0+N-A,
    dA >= (lambda/4) integral |D_w Y|nu(dw)dt,
    E_Q A_T + E_Q integral_0^T integral |D_w Y|nu dw dt
                                                <= C D_alpha(T). (EBN4)

An extra nonnegative limiting drift is allowed, as in TSC. It would
be incorrect to assert equality in the last clock domination.

There is one further constraint specific to EBN1. For each fixed
finite annulus E_m and n>=m, both nonnegative integrals

    integral_0^T integral_(E_m) (a_n-l)(D_w Y)_+ nu dw dt,
    integral_0^T integral_(E_m) (u-a_n)(D_w Y)_- nu dw dt

vanish. Their integrands are continuous in the phase and linear in
the weak-star control after compact localization: the positive and
negative parts of the fixed continuous second difference are
continuous, and the annulus has finite measure. The inherited spare
moment removes the localization. Passing to the joint limit gives

    a=l on {D_w Y>0},       a=u on {D_w Y<0}          (EBN5)

for Q times dt times nu-almost every point. At D_w Y=0, the limiting
coefficient can be ANY number in [l,u]. No discontinuous sign-selection
convergence or special coefficient at zero is asserted. In particular
the law is not claimed to have literal low activity on a zero-curvature
region.

Nevertheless its action on this one field has the exact identity

    (L_a-l L_nu)Y
         =-(Delta/2) integral (D_w Y)_- nu(dw),       (EBN6)

at Q times dt-almost every source. EBN4 makes both sides absolutely
defined in paired form. Values of a on zero curvature do not affect
this identity. This is an action identity, not a forward-generator
identity on unrelated test functions.

## EBN3. The precise low-baseline source and its remaining law issue

On Q define the continuous signed finite-variation process

    B^l_t=-A_t+(Delta/2) integral_0^t integral(D_w Y)_-nu(dw)ds.

Then, merely rearranging the actual semimartingale identity,

    dY=dN+(L_a-l L_nu)Y dt+dB^l,
    E_Q TV(B^l;[0,T]) <= C D_alpha(T).               (EBN7)

TSC6 already pays comparison with every bounded even reference on the
same field. The extra information here is the exact negative-curvature
term, with its sign and coefficient, in B^l. The negative part of
paired tagged curvature is the ONLY positive contribution to this
baseline-source decomposition.

The martingale N in EBN7 still has the ACTUAL Q characteristics.
Equation EBN7 does not realize Y on the additive l-stable law.
Deleting the excess jumps changes the future occupation. Its source
cost under that new future law has not been bounded. Neither small
field action nor EBN5 licenses that deletion.

## EBN4. Coarse negative response is paid by the same wrong-color source

For a [0,1]-valued tagged profile F at one source,

    (D_w F)_- <= 2F(t,x,v).                          (EBN8)

Thus for any finite even mark set E, with q_E=int_E nu, and ANY
positive source population mu retaining the same profile and label,

    integral integral_E (D_w F)_- nu(dw)dmu
                         <=2q_E integral F dmu.     (EBN9)

For the tag-zero convention F=clip(Y), its source mean is exactly
the clipped wrong-color mean. More generally use the corresponding
tagged deficit; both bits are covered by Y=I+eU. For |w|>r,
q_E=|S^(d-1)|r^(-sigma)/sigma. The estimate therefore has the exact
coarse factor r^(-sigma), on the SAME positive source population.

For the unclipped Y, write R=Y-clip(Y). Directly,

    (D_w Y)_- <= 2clip(Y)(t,x,v)
             +2|R(t,x,v)|+|R(t,x,v+w)|+|R(t,x,v-w)|. (EBN10)

The receiving overshoots in EBN10 must be retained. They are not
source overshoots evaluated at another point. For the full sharp
package, the deterministic two-anchor logarithmic range envelope,
the actual upper stable moment bound, and the integrability of
|w|^alpha(1+log(2+|w|)) against nu outside a unit ball pay them.
On a fixed horizon and for 0<r<=1 this yields

    E_Q integral_0^T integral_(|w|>r)(D_w Y)_-nu dw dt
                                              <= C_T alpha r^(-sigma).
                                                               (EBN11)

To check the tail step explicitly, a receiving gauge is at most
C times the source gauge plus C|w|. The source part contributes
q_E times its integrable logarithmic range envelope; the large-mark
part contributes alpha times an integral bounded uniformly for
alpha<=sigma/2. The fixed-horizon moment is exactly the one used in
AHB2--3. EBN11 is not uniform as r tends to zero.

No raw principal value of the clipped profile has been inserted:
EBN8--10 are finite-band algebraic inequalities. A nonsmooth clipping
can have infinite pointwise small-mark action even though its actual
Tanaka source is paid. The full untruncated action in EBN6 uses the
UNCLIPPED field and EBN4.

Consequently a fixed coarse cutoff is paid on Q, but taking that
cutoff down to a microscopic steering scale amplifies the old
wrong-color budget. The remaining small-mark negative-curvature
action is paid on Q by EBN4, not on a newly selected baseline law.

## EBN5. Small adverse action does not make the excess activity rare

Here is a direct classical h=0 calibration of this exact sign support.
It is a one-color small-amplitude example, NOT a normalized sharp
two-anchor counterexample.

Take d=1 and nu(dw)=|w|^(-1-sigma)dw. Let

    kappa_sigma=integral (1-cos w)nu(dw),
    lambda<=a_0<=Lambda,
    b(t)=exp[-a_0 kappa_sigma(T-t)],
    U_epsilon(t,x,v)=epsilon[2+b(t)cos v],
    0<epsilon<=1/3,          I=0.                    (EBN12)

This bounded globally smooth profile is independent of x and obeys

    partial_t U_epsilon+a_0 L_nu U_epsilon=0,
    epsilon<=U_epsilon<=3epsilon.                   (EBN13)

Thus it is an exact h=0 backward profile for a fixed additive row;
reflection of the time convention gives the usual forward equation.
Its paired response is

    D_w U_epsilon=-2epsilon b(t)cos v(1-cos w).      (EBN14)

Except on the null set of resonant marks, its extremal EBN row is

    a_Q(v)=u if cos v>0,       a_Q(v)=l if cos v<0.  (EBN15)

Choose any value in [l,u] at cos v=0. This actual law can be constructed
directly by a bounded positive time change of the additive symmetric
stable process: if L is that process, invert
`s -> integral_0^s 1/a_Q(L_r) dr` and use L at the inverse clock.
Its predictable velocity row is a_Q(V_(t-))nu, with zero symmetric
drift and no continuous covariance. Set X'=V. No convergence through
a discontinuous Borel generator is needed for this example.

The row a_Q is INDEPENDENT of epsilon. Start at V_0=0. Choose a fixed
small T such that the upper stable maximal estimate gives

    P_Q(sup_(t<=T)|V_t|>=pi/3)<=1/2.

On the complementary event, cos V_t>0 throughout. For the fixed
annulus J={1<=|w|<=2}, the expected compensator of excess activity
therefore satisfies

    E_Q integral_0^T integral_J (a_Q(V_t)-l)nu(dw)dt
                                    >=(Delta q_J/2)T>0. (EBN16)

This lower bound is independent of epsilon. In contrast,

    sup_t E_Q U_epsilon(t,Z_t)<=3epsilon,
    E_Q integral_0^T integral|D_w U_epsilon|nu dw dt
                                                     <=C epsilon T,
    E_Q integral_0^T Gamma_(a_Q)U_epsilon dt
                                                     <=C epsilon^2 T.
                                                               (EBN17)

The exact Q-source is decreasing and has total variation at most
C epsilon T. All statements follow directly from the bounded cosine
mode; its full absolute paired curvature integral is
`2epsilon b(t)kappa_sigma|cos v|`.

Thus an excess-activity clock cannot be paid by the small tagged
curvature action, wrong-color mean, or receiving energy alone, even
for the precise extremal sign control and one shared classical h=0
profile. Its negative response can be tiny in amplitude while its
sign occupies a macroscopic region. This does not refute a baseline
comparison using the missing normalized opposite anchors, ancient
availability, or a genuinely source-sensitive signed argument.

## Inputs inspected and exact next obligation

- TSC: `../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
  complete finite-annulus likelihood, same-field limit, source and
  arbitrary-reference action sections read and reconstructed.
- AHB: `../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  frozen `1f03dfed40ed048469ae409ca9921d6bc36be82c`, complete note read.
- MRP and OLU: exact versions cited by TSC; their common-field control
  compactness and original linear receiving estimate were read.

The next concrete mathematical obligation is to control the remaining
negative-curvature source AFTER the low-baseline future is selected,
or to retain an original-law primitive that accomplishes the comparison
without selecting that future. EBN isolates this obligation; it does
not pay it by a generic activity or source transfer.
