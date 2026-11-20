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
separate rows permitted by SFS. Suppose one actual conservative
consistent Markov family has forecast coordinate

    Y=X+c(t)V,       c(t)=T_*-t,
    0<c_-<=c(t)<=c_+ on [0,T],
    ell<=q(t,Y,w)=q(t,Y,-w)<=U.

Then Y itself is a nonkinetic Markov process. Its original physical
mark w produces a Y jump `eta=c(t)w`, and its Y-jump density is between

    ell c_-^sigma |eta|^(-d-sigma)
        and U c_+^sigma |eta|^(-d-sigma).             (R5)

Assume the same actual Markov family is used after every marked jump;
this is supplied by a legitimate finite-interlacing construction, not
by uniqueness of an arbitrary Borel martingale problem.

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

Couple two initial points in the compact set using the same proposal
time, same reset sign, and same draw r. Before a successful positive
reset their residual drivers can be independent. The residual rows
retain a positive stable lower bound and the same upper bound. Their
upper-row maximal estimate implies that both remain in the gate until
the first proposal with probability at least 1-C T, uniformly over
the initial points. For T sufficiently small, the event consisting
of one proposal before T/2, no earlier proposal, a positive reset,
and both pre-reset paths in the gate has probability at least cT.

After that reset the two Y values coincide. The SAME continuation
family can be coupled identically thereafter. Consequently at every
`t in [T/2,T]` the terminal forecast marginals have a common part of
mass at least cT. Their time-retaining forecast occupations on that
interval have common mass at least cT^2. These constants depend on
the fixed chart, initial compact, stable bounds, and reset choice.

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
