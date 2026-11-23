# NRL36 — The true-receiver lift of the positive binary current

21 November 2026. Author: `/root/contact_current`.
**Exact auxiliary interface and identified unpaid inequality; audit requested.**
The unrestricted target remains open. This note follows the root's request
to use actual receiving heights in the CBR current, rather than substitute
source heights or a static integrability argument.

## 1. Same law, same physical time, and same observer

Work at one ordinary physical time of a genuine immutable-color HSP
cohort. Its actual physical row is predictable, increment-even and in
`[lambda,Lambda]`. Its height H has the native all-time own-height trace,
which also holds at actual physical receivers. For opposite colors use
the SAME native same-time pair gap CLC36 C1, with its explicit global
carrier/legal-region scope. The two source priors being compared must
be at the same physical calendar time.

Use the unrevealed SFC full-phase copy k_h, not BHR's source-position
observer. Let `mu_i` be the finite source law of color i, retaining the
original latent history, and write

    p_i(o)=integral k_h(o-z)mu_i(dz,dH,dhistory),
    p=p_0+p_1,       b=p_1/p,       v_b=b(1-b).

Choose the SFC intensity `0<A_copy<=lambda/2`. For each physical mark w,

    a_i(o,w)=E[k(w)-A_copy | O=o,I=i],
    a=(1-b)a_0+b a_1,       delta_k=a_1-a_0.

This is the actual conditional source row. It is not the rough row
evaluated at a moved source, and it may retain the full cohort history.
The CBR paired integrand is

    j(o,w)=v_b delta_k S_b-a(S_b^2+A_b^2)/4,
    S_b=b(o+(0,w))+b(o-(0,w))-2b(o),
    A_b=b(o+(0,w))-b(o-(0,w)).                       (N1)

Write

    D(h)=integral p v_b do,
    Q(h)=integral p(o) integral j(o,w)_+ nu(dw)do.

Exact source interfaces read: SFC
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`; CBR
`5dd3b3572b229db29b7b87e036d95964a0d24507` with matching audit
`dfe0000fe98885c0797abdfbc2c80e3301c647e2`; HSP35 v2
`fe42198eb3ab21c7ab8715666a791b6ec58385e8` with matching audit
`4b7feb677d0406be381122d05ae460d3480e22d3`; EHT35
`503304cdeba4d06b37e77bf1321ab7586672034a` with matching audit
`dd8bf0b23722d3cbc2a6c25dd64da04112ee7f9a`.

## 2. An exact positive-current measure carried by true receivers

For orientation eta in `{+1,-1}` put

    R_eta(o,w)=sum_(i=0,1) b_i(o)a_i(o,w)
                                      b_(1-i)(o+eta(0,w)),
    Rbar(o,w)=[R_+(o,w)+R_-(o,w)]/2,                 (N2)

where `b_1=b`, `b_0=1-b`. For any two probabilities b,b',

    (1-b)b'+b(1-b')>=min(b,1-b)>=b(1-b).

Consequently `Rbar>=(lambda-A_copy)v_b`. CBR's full-copy relative
score bounds and completion of the square also give

    j_+(o,w)<=C theta_h(w)v_b(o)^2,
    theta_h(w)=min(|w|^2 h^(-2/sigma),1).            (N3)

Define

    gamma_h(o,w)=j_+(o,w)/Rbar(o,w),
    gamma_h=0 if Rbar=0.

Then

    0<=gamma_h(o,w)<=C theta_h(w)v_b(o).             (N4)

There is a literal pair measure whose `(o,w)` marginal is
`p(o)Rbar(o,w)do nu(dw)`. Its construction is:

1. Choose orientation eta with weight one half and source color i.
2. Use the actual source prior, weighted by its observation density
   `k_h(o-z)` and by its true physical mark coefficient `k(eta w)-A_copy`.
3. Retain the ACTUAL receiving state `z+eta(0,w)` and its actual receiving
   auxiliary height H_post from the physical-jump Palm kernel.
4. Independently draw an opposite-color source from its posterior at
   output `o+eta(0,w)`, with total mass `b_(1-i)(o+eta(0,w))`.

Equivalently, the opposite source posterior has numerator
`1_(I'=1-i) k_h(o+eta(0,w)-z')mu(dz',dH',dhistory')`
and denominator `p(o+eta(0,w))`, rather than its color-specific p_i.
The marginal claim follows by integrating the two latent records.

The residual factor is merely a weight on actual physical marks:
`(k-A_copy)/k` lies in `[0,1]`. No residual process is constructed and
no future jump is removed. One may first use fixed finite annuli and
then pass by monotone convergence with the integrable theta_h factor.
The receiving height kernel is the genuine joint physical-jump Palm
kernel, which exists by disintegrating the actual physical compensator;
it is not a value assigned to a rough row or a prelimit height mark.

Multiply this pair measure by gamma_h and call the resulting measure
`Pi_h^+`. Its marginal is EXACTLY

    p(o) j(o,w)_+ do nu(dw),
    Pi_h^+(whole space)=Q(h).                       (N5)

Thus the positive-before-mark current itself has a nonnegative lift to
true receiving points and opposite actual source points. No larger
current majorant is silently used in N5.

## 3. Native separation at the true receiver, with exact noise costs

On this pair record put

    W_0=o-z,
    W_1=o+eta(0,w)-z'.

The receiver/opposite-source difference is exactly

    z+eta(0,w)-z'=W_1-W_0.                          (N6)

The height in the native pair inequality is H_post, not H_pre. Let
`D_h(x,v)=(h^(1+1/sigma)x,h^(1/sigma)v)`, so the same-time kinetic
metric satisfies `d_kin(D_h z,0)=h^(1/sigma)d_kin(z,0)`. Set

    L_j=log(1+d_kin(D_h^(-1)W_j,0)),       j=0,1.

The original native pair gap and N6 give, pointwise on the pair record,

    log(1/h)<=C[1+H_post+H_opposite+L_0+L_1],
                                             0<h<=h_0. (N7)

Indeed the native distance is at least `c exp[-C(H_post+H_opposite)]`
and at most
`h^(1/sigma)[d_kin(D_h^-1 W_0,0)+d_kin(D_h^-1 W_1,0)]`.
Take logarithms and bound the logarithm of the sum by the two L_j plus
a numerical constant. This proves N7 without declaring the copy noise
small. It includes the large-noise outputs that a conditional Student
or stable observation can generate.

Integrating the ACTUAL lift yields

    log(1/h) Q(h)
       <=C integral [1+H_post+H_opposite+L_0+L_1] dPi_h^+. (N8)

The nonnegative integrals are well-defined with value infinity allowed.
No conditional log-noise or receiving-height integrability is inferred
from the unconditional copy law. Such a bound, if used later, must be
proved on this exact current-weighted pair measure.

## 4. What the rational debit can pay, and the exact missing weight

At an actual receiver, BRR's pointwise inequality is

    (R/(R+H_pre))^2 H_post<=6D_R(H_pre,H_post)+2R.

On the event `H_pre<=R` this gives

    H_post<=24D_R(H_pre,H_post)+8R.                 (N9)

The source part of `Pi_h^+`, conditional on output o, source color,
orientation and w, is tilted only by the row coefficient `k-A_copy`.
Its height mean is therefore at most
`Lambda/(lambda-A_copy)` times the source color's own posterior
height mean at o. Thus a UNIFORM bound on those two posterior means
would let one retain a fixed positive fraction of Pi_h^+ with H_pre<=R,
by choosing R sufficiently large. This conditional bound is a premise,
not a consequence of the source's unconditioned first moment.

On that retained part, N8 can use N9. The proposed normalized current
payment would then need control of terms such as

    integral_(actual source-age/copy region)
      [integral_(H_pre<=R) D_R(H_pre,H_post) dPi_h^+]
                                 /(D(h) log(1/h)).  (N10)

This is the precise remaining weight. By N4 it contains a moving
ambiguity tilt `gamma_h/D(h)`, which can become large when the total
Bayes risk is small. BHR's denominator is the actual source-output
mass B_s(y), and CLC pays an UNNORMALIZED full marked current. Neither
result is an estimate for N10.

There are two separate observer issues as well. BHR controls receiving
height for its position/source observation, while N1 uses the full
unrevealed SFC phase observation. N8 also samples the opposite source
at a SHIFTED output. Revealing additional velocity information or
changing to that shifted posterior cannot be done for free.

## 5. Why a receiver-debit-only pointwise charge cannot be valid

The native pair inequality bounds a SUM of receiving and opposite
heights. It does not bound a height INCREMENT. An already large source
height can pay the native logarithm at many marks without a new debit.

In particular consider a one-time tagged prior supported on two disjoint
spatial grids of positive minimum separation, with arbitrary velocity
priors. Give every source and every true velocity receiver of color i
the SAME constant height M on its own spatial grid. Taking M larger
than a fixed multiple of the logarithmic inverse grid separation makes
the native same-time pair gap valid for ALL its true velocity receivers.
Every actual height jump debit is zero. Nevertheless the CBR positive
current can be positive for suitable different even row multipliers
and velocity priors; the independent direct-current diagnostic constructs
such a spatial-grid prior from its explicit positive base current.

This is only an instantaneous algebraic configuration. Kinetic transport
does not preserve the spatial grids, so it is NOT an actual HSP/native
continuation or a target counterexample. Its exact role is to rule out
a pointwise inequality charging positive j solely to receiving jump
debit under same-time geometry and receiving-height bounds. A valid
chronological estimate must retain additional spatial transport,
selection, or noise terms; N8--10 display where they occur.

The next substantive action is to derive such a chronological estimate
for the moving ambiguity weight in N10, or to show that an actual
same-source evolution can realize its obstruction. Omitting that weight
would incorrectly convert BHR's receiver theorem into the missing
normalized communication theorem.
