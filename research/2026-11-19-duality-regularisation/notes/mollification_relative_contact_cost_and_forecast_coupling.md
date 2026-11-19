# Relative contact costs and one-reset forecast communication

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary comparison and exact limitations of currently available
upper certificates; independent audit pending. No obstruction to the
target theorem is claimed.

Inputs: `mollification_fractional_forecast_penalty.md`, reviewed version
`8656e692efbd152d4abcb2d2dcd347924ab1819a`; RWO32 at
`2690a16b0a29e95b0edc4a8928441a64d3ffb101`; FCF32 at
`84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`.

## 1. Contact convergence is weaker than a relative-cohort comparison

For the source-free fractional envelope, write its advertised bound as

    B(T)=C T b^(sigma/p),       sigma<p<2.

At a minimizing contact, Markov's inequality gives the upper certificates

    P(U>h)<=B(T)/h,
    P(|v*-v0|>rho)<=B(T)/(b rho^p).                  (R1)

If the source estimate is stopped, U and the contacts here are evaluated
at the TRUE stopped output `(T wedge tau,Y_(T wedge tau))`. Removing
that stop from a conservative communication comparison has its own loss.

For b=T^r with r>0, the second certificate has power

    T^(1-r(p-sigma)/p) rho^(-p).                    (R2)

Even when p is chosen so that B(T)=o(T^P) for some P>1, the exponent in
(R2) is below one. Therefore the generic p-moment estimate does not
show that contact failures are o(T^P), which is the scale needed if
one removes them from a common component of mass comparable to T^P.
The all-order result in the preceding note only asserted convergence
of the contact moment to zero, not this stronger comparison.

This is a statement about UPPER certificates. Their being too large
does not prove that actual contact failures are large.

## 2. Exact optimization of these two generic certificates

For fixed h,rho,T, the maximum of the two penalty contributions in (R1)
is

    C T max{b^(sigma/p)/h, b^(sigma/p-1)/rho^p}.      (R3)

The first expression increases in b and the second decreases. Their
maximum is minimized at `b=h rho^(-p)`, with value

    C T h^(sigma/p-1) rho^(-sigma).                  (R4)

Thus selecting a different fractional power or b does not make both
of THESE certificates small compared with a rare common mass m(T)
without another ingredient. In particular, with `0<h<1/2` and
`0<rho<1`, the factor multiplying T in (R4) is bounded below by a
positive constant (and grows when rho is made tiny).

The same conclusion persists when including the source `A0 T/H` and
birth terms: those only increase the displayed certificates. This is
not a lower bound on actual errors, nor a refutation of a method using
the actual original curvature reserve or cohort-conditioned payment.

## 3. A stronger communication scale exists for one common forecast row

There is a useful difference between a common forecast row and the two
separate rows permitted by SFS. Assume an ACTUAL conservative consistent
strong Markov transition family for the forecast coordinate Y, lifted
to the full kinetic law, with

    Y=X+c(t)V,       c(t)=T_*-t,
    0<c_-<=c(t)<=c_+ on [0,T],
    ell<=q(t,Y,w)=q(t,Y,-w)<=U.

This premise is stronger than merely choosing a Markov family on the
full phase space with a forecast-dependent coefficient: when the Y
martingale problem is not unique, a full-phase selection could still
depend on hidden V. Here the specified forecast transition family is
part of the actual law, as in a legitimate NDF/FCF construction.

Its original physical mark w produces a Y jump `eta=c(t)w`, and its
Y-jump density is between

    ell c_-^sigma |eta|^(-d-sigma)
        and U c_+^sigma |eta|^(-d-sigma).             (R5)

The same actual forecast transition kernel `P_(s,t)(u,dy)` is used after
every marked jump. No uniqueness of an arbitrary Borel martingale
problem or transfer to a reinterlaced selection is asserted.

Fix a compact starting Y set. Choose R larger than that set by a fixed
margin, and a smooth probability density r supported in a fixed ball.
For sufficiently small structural kappa>0, the symmetric reset channel

    J_y(eta)=kappa 1_(|y|<=R)
                  [r(y+eta)+r(y-eta)]               (R6)

is bounded above by half the lower density in (R5). Its support is
bounded in eta when |y|<=R, so it is a finite-rate channel. One may
use a constant proposal clock of rate 2kappa; inside the gate, its
positive half resets Y to an independent draw from r, while its
negative half sends Y to the reflected draw. Outside the gate the
proposal is rejected. This realizes (R6) exactly, preserving evenness.

For a proof preserving the given actual law, independently MARK its
jumps: a jump from y to u is marked positive-reset with probability
`kappa 1_(|y|<=R) r(u)` divided by its actual Y-jump density at u-y.
This probability is at most one. Let tau be the first such marked jump.
Its predictable intensity is `kappa 1_(|Y_(s-)|<=R)`, and conditional
on the pre-jump history and this mark the receiver has density r.
Marking changes neither the physical row nor its actual selected law.

For each allowed initial point i, the upper-row maximal estimate and
`P_i(tau<=s)<=kappa s` imply

    a_i(s):=P_i(tau>=s, |Y_(s-)|<=R)
                  >=1-C s-kappa s>=1/2,  0<=s<=T/2,   (R7)

for structurally small T. The pre-jump gate and survival in (R7) are
predictable. The first-mark compensator, followed by the SAME actual
strong Markov continuation from its receiving point, yields for every
bounded nonnegative test phi and `t in [T/2,T]`

    E_i[1_(tau<=T/2) phi(Y_t)]
      =kappa int_0^(T/2) a_i(s)
           int r(u) P_(s,t)phi(u)du ds.              (R8)

No future gate event is inserted inside a compensator. Therefore every
such terminal law dominates the common subprobability measure

    mu_t(dy)=(kappa/2) int_0^(T/2)
                       int r(u)P_(s,t)(u,dy)du ds.  (R9)

Conservativity gives `|mu_t|=kappa T/4`. Integrating (R9) over
`t in [T/2,T]` gives a common time-retaining forecast occupation of
mass `kappa T^2/8`. The constants depend on the fixed chart, initial
compact, stable bounds, and reset choice. This proves the comparison
on the specified actual family without coupling a newly selected
residual martingale problem.

This elementary communication is in Y, not original X. It cannot be
applied to separate rows q0 and q1 after reset: their future laws can
differ, and the same Markov continuation is then unavailable. The
existing phase/forecast singular examples are consistent with (R6):
coalescence yields common measures, not Lebesgue densities.

## 4. What that stronger communication would require from the envelopes

A union envelope could supply one common forecast row. If, under that
same row, the immutable birth label remained readable from the unique
low-contact label at the current Y, then Section 3 would contradict
perfect retention after a positive reset. However, such retention
requires both a low-height estimate and exclusion of ambiguous or
misaligned contacts. The generic upper certificates (R1)--(R4) do not
give a small error relative even to cT, much less the integrated cT^2
margin, when the native separation radius rho is small.

The correct next question is therefore source-sensitive: can original
complementary-field curvature or receiving-gap work pay contact changes
on the ACTUAL reserved reset cohorts, instead of estimating them by
the two global Markov bounds (R1)? A positive answer would use the
stronger same-row forecast geometry. A global moment tending to zero,
without a relative-cohort comparison, does not provide that answer.
