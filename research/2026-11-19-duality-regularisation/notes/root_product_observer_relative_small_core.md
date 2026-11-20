# A product observation with a relative small-mark curvature bound

Date: 2026-11-19. Author: `/root`.

Status: new auxiliary regularisation theorem and a finite-action source
construction; independent audit requested. The observation is deliberately
different from the stable copy in the earlier note. All changes of observer
and the extra time-derivative source are displayed. No parameter choice
closing the native two-colour criterion is claimed.

## 1. Purpose and inputs

The earlier smooth relative selector pays an additive reaction proportional
to a negative power of its smoothing width. Here the smallest marks can
instead be returned to a constant row, with their entire error absorbed by
the already retained positive curvature reserve.

The elementary kernel estimate below is independent of any kinetic law.
Its source application uses the same full original contact comparison as

- `mollification_remaining_time_stable_smoothing.md`,
  blob `c4d19502b439f8e5c936203ae15d5316093458c6`, especially
  S3--S9 and the source interpretation there;
- `mollification_global_height_guard_and_conditional_action.md`,
  blob `8640beed086a04e7a13c4191372426f749e8aa2b`, especially
  the global guarded source and retained absolute curvature.
  Its separate review is
  `../audits/challenge_audit_global_guard_conditional_action.md`,
  blob `f1e25fa750647684ec760a00c74062c2bfa4cf96`.

The first note is independently reviewed at
`../audits/challenge_audit_remaining_time_stable_smoothing.md`,
blob `90f82f2b13da1e0808a9772a3ac2674f6fb60d85`.
No conclusion for a different observer is imported without the
calculation below.

Fix (d\geq1) and (0<\sigma<2). Use the full mark measure
`nu(dw)=|w|^(-d-sigma)dw`; harmless normalizations change constants.
For a bounded function f on a velocity fiber, write

    R_sigma f(v)=integral |f(v+w)+f(v-w)-2f(v)| nu(dw).       (P1)

Nonnegative expressions may first take the value infinity. Every
convolution inequality below follows by Tonelli or bounded-function
integration by parts, so truncation and monotone limits retain the
complete receiving tails.

## 2. An elementary even-kernel identity

Choose a fixed exponent `tau>3` and the probability Student density

    p(v)=c_(d,tau)(1+|v|^2)^(-(d+tau)/2),
    p_ell(v)=ell^(-d)p(v/ell),  ell>0.

It has bounded logarithmic first derivatives, finite moments of order
strictly below tau, and

    sup_(w!=0) |D^2 p_ell(w)| |w|^(d+sigma)
                                         <=C ell^(sigma-2).    (P2)

Here and below a matrix absolute value can be the operator norm; replacing
it by an entrywise sum changes only d-dependent constants. To verify
(P2), scale to ell=1. Near zero the derivative is bounded and the
displayed weight vanishes. At infinity its product with the weight is
O(|w|^(sigma-tau-2)), which is bounded since sigma<2.

Every entry of D^2p_ell is even and has zero integral. Hence, for
bounded f and any center v,

    D^2(p_ell*f)(v)
       =(1/2) integral D^2p_ell(w)
                     [f(v+w)+f(v-w)-2f(v)]dw,

    |D^2(p_ell*f)(v)|
                     <=C ell^(sigma-2) R_sigma f(v).          (P3)

The identity is an absolutely convergent bounded-function identity;
it does not differentiate f or assume that its pointwise Hessian exists.

There is also the elementary pointwise lower convolution bound

    p_ell*p_ell >= c p_ell.                                  (P4)

Indeed, restrict one integration variable to |u|<=ell. On this ball
`p_ell(v-u)>=c p_ell(v)` uniformly in v, and the p_ell mass of the
ball is a positive structural constant. Thus, for every nonnegative R,

    p_ell*R <= C (p_ell*p_ell)*R.                             (P5)

The direction in (P5) matters: it permits the derivative estimate to
use the SAME final observer as the paid source.

## 3. Kinetic product observation and the relative small core

At fixed remaining time c>0 use forecast coordinates z=(Y,V) and
`J_c w=(c w,w)`. The corresponding original position coordinate is
`X=Y-cV`.

Let P_x be any positive probability convolution in X, and define

    P_c=P_x P_(v,ell)^2,

in (X,V) coordinates. Equivalently its forecast displacement is
`(A_x+c A_v,A_v)`, with A_x independent of
`A_v=ell(W_1+W_2)`, where W_1,W_2 have density p.
Let `Vobs=P_c F` and `Rbar_sigma=P_c R_sigma F`, with (P1)
taken along the direction J_c at fixed original X.

Apply (P3) to the last velocity convolution and commute the earlier
positive convolutions through (P1):

    |D_(J_c)^2 Vobs|
       <=C ell^(sigma-2) P_x P_(v,ell) R_sigma F
       <=C ell^(sigma-2) Rbar_sigma.                         (P6)

In the first step, `R_sigma(P_x P_(v,ell)F)` is bounded by
`P_x P_(v,ell)R_sigma F` by the triangle inequality. The second
step is (P5). Thus the source is the full P_c-observed original
absolute curvature, with no wider unmatched smoothing kernel.

Since `|grad log p_ell|<=C/ell`, the same logarithmic-score bound
holds for p_ell*p_ell and for any of its positive mixtures. Therefore

    Rbar_sigma(z+J_c a)<=exp(C|a|/ell) Rbar_sigma(z).           (P7)

For 0<r<=ell, Taylor's exact centered-difference formula applied to
the smooth Vobs gives

    |delta_(J_c w)^2 Vobs(z)|
       <=C |w|^2 ell^(sigma-2) Rbar_sigma(z),
                                                   |w|<=r.

Integrating the entire core yields the relative estimate

    integral_(|w|<=r) |delta_(J_c w)^2 Vobs|nu(dw)
           <=C (r/ell)^(2-sigma) P_c R_sigma F.              (P8)

The statement is pointwise wherever the right side is finite.
The same inequality with extended values, approximation, and monotone
limits is valid generally. The constants depend only on d,sigma,tau.
An additional independent positive convolution can be placed in P_x
or outside the whole observer without changing the conclusion.

This proof uses only the evenness of the OBSERVATION kernel. It does
not impose source--receiver symmetry on an original physical row.

## 4. A changing product observer has an explicit integrable source

Use the inverse-Gramian metric H(c) from the first input and abbreviate

    L(c)=log(eT/c),
    ell(c)=epsilon Q0^(-1/2)c^(r0+1/sigma)L(c)^(-p/2),
    k(c)=c ell(c),     0<c<=T.

Here r0>0 is a fixed exponent, and the positive constants epsilon,Q0,p,T
are fixed before any original classical or native limit. Take P_x to
have the same Student density at width k(c), independently of both
velocity factors. The actual forecast kernel is

    K_c(Y,V)=p_(k(c))(Y-cV) [p_(ell(c))*p_(ell(c))](V).         (P9)

The inverse-Gramian comparison gives

    |(k Z+c ell(W_1+W_2),ell(W_1+W_2))|_(H(c))
          <=C epsilon c^r0 (|Z|+|W_1|+|W_2|).                (P10)

Suppose the capped transformed field obeys the exact global modulus
`|F(z+A)-F(z)|<=|A|_H^(2 beta)`, with 0<2beta<1.
Then

    |P_cF-F|<=C epsilon^(2beta)c^(2r0 beta).                 (P11)

The dependence of P_c on c cannot be discarded. Its density derivative
satisfies an integrable weighted bound. The dilation derivatives of
each Student factor have absolute value at most C times that factor,
per unit logarithmic scale; the same follows for p_ell*p_ell by
differentiating its two factors. The shear derivative contributes
`-V.grad_X p_k`, whose absolute value is at most C|V|p_k/k.
Consequently, in the (X,V) variables,

    |partial_c K_c| <=(C/c)(1+|V|/ell(c)) K_c.                (P12)

We used `|ell'/ell|+|k'/k|<=C/c`; this is immediate from their
displayed power-logarithmic formulas. Since `int partial_cK_c=0`,
(P10), the global modulus, and the finite (1+2beta)-moments give

    |(partial_c P_c)F|
                       <=C epsilon^(2beta)c^(2r0 beta-1).  (P13)

This is integrable at c=0 for every r0>0, and its total cost is at
most C epsilon^(2beta)T^(2r0 beta)/(2r0 beta). It is a genuine extra
source for the new observer. No auxiliary phase jump generator is
added to the actual physical law.

## 5. The full Pucci Jensen error also remains explicit

Let P^- be the widened row infimum, written with midpoint b0 and
half-width r_* as

    P^- F=(1/2) integral [b0 D_F-r_*|D_F|]nu(dw),
    D_F=delta_(J_c w)^2 F.

Assume the global one-sided bound of the original source,

    D_F<=2 K_F(c)|w|^2,
    K_F(c)=beta(Sc)^(beta-1) K(c),
    K(c)<=C Q0 c^(-2/sigma)L(c)^p.

The exact nonnegative Jensen difference is

    P^-(P_cF)-P_c(P^-F)
        =(r_*/2) integral [P_c|D_F|-|P_cD_F|]nu(dw).          (P14)

Its integrand is bounded both by C K_F(c)|w|^2 and by
C epsilon^(2beta)c^(2r0 beta), the latter using (P10) on the
four translated values of F. The full radial integral therefore gives

    0<=P^-(P_cF)-P_c(P^-F)
       <=C K_F(c)^(sigma/2)
                   [epsilon^(2beta)c^(2r0 beta)]^(1-sigma/2)
       =: j_J(c).                                          (P15)

In particular, putting
`delta_*=r0 beta(2-sigma)-(1-beta)sigma/2`,

    j_J(c)<=C S^(-(1-beta)sigma/2) Q0^(sigma/2)
       epsilon^(beta(2-sigma)) c^(-1+delta_*)L(c)^(p sigma/2).

It is integrable if delta_*>0. There are no deleted outer increments.
The modulus and one-sided curvature are exactly S5--S6 of the stable
smoothing note; the argument here verifies their transfer to the NEW
product observer directly.

## 6. Absorbing a constant-row small core

Suppose the globally guarded transformed field has, in the established
source sense,

    partial_t F+P^-F <= a0(t)F-R_F,
    R_F>=c_R R_sigma F,     c_R>0.                          (P16)

Any declared finite classical-stage source error can be carried along
as its positive P_c average. Write `mathcal_R=P_cR_F`.
Combining (P13)--(P16), with c=T-t, yields

    partial_t Vobs+P^-Vobs
       <=a0(t)Vobs+j_J(c)+j_clock(c)-mathcal_R,
    mathcal_R>=c_R Rbar_sigma.                              (P17)

For a fixed small structural delta in (0,1), put r(c)=delta ell(c) and
choose the even multiplier

    q(t,z,w)=b0-r_* 1_(|w|>r(c))
                           sign(delta_(J_c w)^2 Vobs(t,z)). (P18)

Its interval of values is the same widened stable interval.
It is exactly the constant midpoint on the entire small core.
Its generator exceeds P^-Vobs only by

    (r_*/2) integral_(|w|<=r(c))
                               |delta_(J_c w)^2 Vobs|nu(dw)
       <=C r_* delta^(2-sigma) mathcal_R/c_R.                (P19)

Choose delta once so the last coefficient is <=1/2. Then the SAME
full row obeys

    partial_t Vobs+L_q Vobs
       <=a0(t)Vobs+j_J(c)+j_clock(c)-(1/2)mathcal_R.          (P20)

Thus there is no smooth-sign reaction a_e in this construction.
The remaining half of the original receiving reserve is still
available for the same-copy colour-flip payment, with its constant
halved. Equation (P20) is an absorption of an error by a paid positive
term, not an omission of the small jumps or a change of their true values.

On every [0,t0] with t0<T, r(c) has a positive minimum. The multiplier
differs from b0 only on marks of finite intensity; a constant stable
baseline plus finite proposal interlacing therefore constructs the
actual preterminal Markov law and its likelihood without a smooth
state-selector premise. Bounded predictable rates and finite proposals
also give uniqueness there. Consistency as t0 increases to T and the
usual stable maximal bounds give the same full cadlag extension used
in the earlier focusing-law construction. The row remains common to
the two immutable entrance colours.

The deterministic preterminal square action is bounded by

    integral_0^t0 integral |q-b0|^2 nu(dw)dt
                       <=C integral_0^t0 r(T-t)^(-sigma)dt. (P21)

At t0=T/2 this is at most
`C_delta Q0^(sigma/2)[epsilon T^r0]^(-sigma)`,
with the fixed power-logarithmic parameters in C_delta. Unlike the
earlier smooth-sign certificate, it has no additional factor
`e0^(-sigma/2)`, and there is no source reaction needing e0 small.

This is still an inverse power of the observation precision. The
resulting finite-action common-mass bound, and the remaining
Jensen/clock/source costs, must still satisfy the complete colour
criterion before any target contradiction follows. No such strict
inequality is established here.

## 7. Limits and next test

All statements are at fixed observer and metric parameters, before the
original j limit and then the native alpha limit. The guard keeps every
active original contact in a fixed source-valid box. The original
receivers, including guard and cutoff values, are preserved.

The next test is whether (P8) also holds for the unchanged kinetic stable
copy, or whether a sharper inverse-overlap argument can use (P20).
The product observer already proves the relative curvature mechanism
without importing a conjectured derivative estimate for that other
kernel. Its source contains the explicitly paid j_clock in addition
to the old type of Jensen debit. The unrestricted target remains open.

