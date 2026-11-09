# Independent audit of the quantitative copied source refits

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.
Source: `../notes/quantitative_copied_source_refit_from_time_regular_birth.md`.
Frozen source blob: `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
Verdict: **NO_GAP_FOUND in the stated fixed-source, original-tag,
positive-copy quantitative refit scope**.

I reconstructed QSR1--19, including the source time derivative,
free-flight cancellation, initial and final birth edges, interpolation,
and the genuine-copy polynomial constants. I also directly checked
the cited Hou--Zhang primary unit-time theorem and its derivative-moment
remark. The note's final original-tag clarification was requested
during this review; it changes scope exposition, not a displayed
mathematical formula. The earlier source is preserved as v1.

## 1. Source and color scope

The first-source killed population has generator `G-J`, with the
receiving gain removed. The source is fixed, compact in incoming
and receiving velocity, and independent of the original initial tag.
No extra spatial or receiving-dependent selection is inserted. These
are exactly the hypotheses needed for the colorwise SCW derivative.

In particular, a new Borel bit assigned at birth as
`chi(S,X_S)` need not have the same copied birth time regularity:
multiplying the source by that classifier can add uncontrolled time
or spatial variation. QSR now states this distinction explicitly.
Observation-stable relabeling errors can be used separately, but are
not a proof of SCW9 for the recolored source.

The lower uncolored birth mass in QSR4 is an explicit premise. It can
be supplied by a suitable fixed source and the short-window FPC
argument, but it is not inferred from the source upper rate alone.
No lower mass of each color is required in the interpolation lemma.

## 2. The two copied-prior approximations

SCW's copied derivative is a finite integral of translates of `k`
and `grad_x k`. Its coefficients are `v kappa`, `L_q kappa`, and
the first-source killing coefficient. Compact incoming support and
the even upper row bound control those coefficients. The original
beta moment controls the weighted translation norm. This proves the
`L1`, `L-infinity`, and weighted `L1` time estimate QSR10, without a
derivative of the row.

For QSR12, the test

    Phi_l(z)=k(o-E_(u-l)z)

has zero kinetic transport derivative. Its velocity jump changes the
kernel argument by `((u-l)w,w)`, and even pairing gives the displayed
second difference with factor one half. The true stopped endpoint
is retained before localization is removed. The test and paired
generator are bounded, so no first velocity moment is needed.

For small marks, the second difference is an integral of translated
phase Hessians times `|w|^2`. For large marks, three translated
copies of `k` suffice. The measure `(1 wedge |w|^2)nu(dw)` is finite,
and its large-mark beta moment is finite because `beta<sigma`.
The shear `E_(u-l)` costs only a fixed-horizon constant in the beta
moment. Thus all three norms of the actual-minus-free-flight term
are bounded by `C_k u`. The remaining free-flight term uses the
bounded BIRTH velocity, proving QSR11 for every `0<sigma<2`.

The normalized truncated exponential and gamma-two ages have mean
at most `delta_t+2h`. For gamma two, conditioning on age at least
`delta` gives residual mean `h+h^2/(delta+h)`; an upper truncation
decreases it. This checks QSR9 and hence QSR13.

## 3. Initial and final birth support edges

Dividing both colors by `z_(j,h)(t)` leaves their posterior unchanged.
It removes the missing initial-age mass near `t=a`, where comparing
the unnormalized arrival directly to `B_t` would create a false
order-one discrepancy. The conditional age estimate remains uniform
arbitrarily close to that edge.

After `t=b`, the comparison prior is the actual copied time trace
`B_b*k`; the age lower endpoint is `delta_t=t-b`. QSR13 then costs
`C(delta_t+h)`. The gamma-two scalar mass is at most
`(1+delta_t/h)exp(-delta_t/h)`. Its integral against
`(delta_t+h)^(1+gamma)` is `O(h^(2+gamma))`. Thus the final birth
support edge is not discarded.

The complete cap carries the actual terminal phase and its separate
posterior. Its gamma-two mass is at most

    p[1+(T-a)/h]exp(-(T-b)/h).

Bounding its binary refit square by one is valid and retains the
entire cap. An interior-density continuation at `T` is not used.

## 4. Lower copied density and refit interpolation

The uncolored mass lower bound and beta moment put at least a fixed
positive amount of every birth measure in a structural compact ball.
Convolving with QSR5 gives the polynomial lower bound QSR14. This
is an analytic COPY-density lower bound, not a physical transition
density assertion.

For the interpolation lemma, the exact relation

    q(theta-u)=(q_1-p_1)+u(p-q)

gives `q|theta-u|<=2epsilon sum_i|d_i|`. On a ball of radius `L`,
use the lower bound for `q` and the quotient `L-infinity` bound to
obtain `C epsilon^2 L^m` after integration; no extra volume factor
is needed because the remaining difference is integrated in `L1`.
Outside the ball, one use of the same identity and the weighted
`L1` bound gives `C epsilon L^(-beta)`. The stated radius choice
proves exponent `1+beta/(m+beta)`.

For the second refit, changing its integration measure from `q` to
`p^(2)` leaves the extra term displayed in QSR15. Inside the ball it
is bounded by `C epsilon^3 L^(2m)`, and outside by the same weighted
tail. The inside exponent is `1+2gamma`, so it is smaller than the
claimed error for `epsilon<=1`. Neither perturbed density needs its
own pointwise lower bound.

Multiplying back by the actual scalar time masses proves QSR16--17.
No actual entropy equation is normalized in this step; only posterior
comparisons use the analytic factors.

## 5. Genuine copy input and polynomial powers

I opened the primary text
[Hou--Zhang, arXiv:2410.18614v1](https://arxiv.org/html/2410.18614v1)
and checked Theorem 1.1 and Remark 1.6. At UNIT TIME they supply the
stated positive profile lower bound, smooth bounded derivatives, and
integrable sub-stable-order derivative moments for the additive kinetic
copy. The paper's coefficient is a Levy increment coefficient; none
of these estimates is imported for the arbitrary physical state row.

The profile lower bound implies the simpler radial power
`m=2(d+sigma)`. The note deliberately obtains time powers from its
own exact Fourier scaling, not from the printed time prefactor of
the primary display. I independently checked

    Q=d(sigma+2),
    m(1+1/sigma)-Q/sigma=d+2sigma+2=a_0,
    a_1=2+2/sigma,
    a_infty=Q/sigma+2+2/sigma.

The strongest derivative scaling used is the two-spatial-derivative
one. Under the kinetic contraction at `tau<=1`, the positive beta
moment weight does not introduce a larger power. Convolution with
the fixed oblique Student factor preserves these estimates using
its beta moment, and its bounded-mark portion preserves the radial
lower floor.

Tracking the compact-ball refit estimate costs at most one weighted
quotient norm, two supremum quotient norms, and two inverse lower
constants. This gives the stated conservative power

    N=a_1+2a_infty+2a_0
      =4d+4d/sigma+4sigma+10+6/sigma.

Thus QSR19 is a valid nonoptimized polynomial estimate with the
displayed gamma. The conclusion for a schedule `h=tau^A` concerns
only these refits; it does not pay the complete source-risk difference
or validate a whole native schedule.

## 6. Supported result and remaining current

The two named copied receiving-refit squares are smaller than first
order in the mean age, quantitatively at each positive copy scale.
Their support edges, original common law, true cap, and full receiving
tail are retained. No phase derivative of the actual resolvent or
coefficient regularity is assumed.

The separate copied risk increments in EAE/MRA remain. The source
explicitly leaves them and the changing-age/physical-current
compatibility unresolved. The audit supports that exact scope and
does not infer a target theorem.
