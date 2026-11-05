# A cheap-characteristic stationary point of the optimized ratio scale

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: RSC. Status: exact asymptotic penalty-geometry calibration.
It is NOT a classical native solution or a counterexample to the target.

This tests the proposed temporal repair of DRC that optimizes A as an
extra contact parameter and adds `q log A-t/A^sigma` to the score.
The retained-cosh estimate sees the TOTAL velocity gradient of the
penalty. The example below makes that total gradient zero while
retaining a positive physical transport cost and satisfying the
A-stationarity equation. Thus that gradient estimate and parameter
stationarity, by themselves, do not close this temporal repair.

## RSC1. Exact quantities and derivative conventions

Work in dimension one, put `p=1+sigma`, and fix `K>0`, `0<q<sigma`,
and `0<r<1`. For `A>1`, let

    L=log A,      C_A=L^r,
    w=v_0-v_1<0,      Y=x_0-x_1,
    s=Y/(1+w^2)^(p/2).

Consider the score

    F-P_v-C_A arctan(s)+q log A-t/A^sigma,
    P_v=K L(1+w/A)_+^2.                                  (RSC1)

The ratio denominator is independent of A. Other rational velocity
penalties from DRC vanish with zero gradient on the mean-zero,
one-dimensional configurations used below, so they do not alter the
calculation.

All A derivatives hold `t,Y,w` fixed. All velocity derivatives hold
`t,Y,A` fixed. Physical transport holds the velocities fixed and has
`T Y=w`, `T t=1`. In particular the identity `Y=tw` below describes
the chosen configurations; it must NOT be substituted before taking
the velocity derivative, where Y is held fixed.

Write `d=1-y`, with `0<y<1/2`, and set

    w=-Ad,        t=A^sigma h,        Y=tw.                (RSC2)

Then

    s=-h d^(-sigma)(1+1/(A^2d^2))^(-p/2).

The exact total velocity derivative is

    partial_w[P_v+C_A arctan(s)]
      =2K L y/A - p C_A w s/[(1+w^2)(1+s^2)].             (RSC3)

Both w and s are negative, so the second term in RSC3 is negative.
It can cancel the positive derivative of the relative penalty.

## RSC2. A stationary family with zero total velocity gradient

There are positive `h_A,y_A` for all sufficiently large A such that
the derivative in RSC3 is exactly zero and the A derivative of the
score RSC1, with F independent of A, is exactly zero. Their asymptotics
are

    h_A/sqrt(C_A) -> sqrt(p/sigma),
    L y_A/sqrt(C_A) -> sqrt(p sigma)/(2K).                 (RSC4)

To verify this, the exact A-stationarity equation is

    q+sigma h
       =K y^2+2K L y d+(r C_A/L) arctan(s).               (RSC5)

Here
`A partial_A P_v=K y^2+2K L y d`, and the last term is the derivative
of the arctangent amplitude. The latter has size `O(C_A/L)=o(1)`.

Put `h=sqrt(C_A) H` and `y=sqrt(C_A) J/L`. Divide the zero-gradient
equation RSC3, multiplied by A, and RSC5 by `sqrt(C_A)`. Since
`C_A->infinity` but `sqrt(C_A)/L->0`, these two equations converge,
locally smoothly for positive H,J, to

    2K J=p/H,
    sigma H=2K J.                                       (RSC6)

Their unique positive solution is
`H=sqrt(p/sigma)`, `J=sqrt(p sigma)/(2K)`.
The limiting two-by-two Jacobian is nonsingular: after substituting
the first equation, the second is `sigma H-p/H=0`, whose derivative
is `sigma+p/H^2>0`. The ordinary implicit-function argument proves
an exact nearby stationary family and RSC4.

The relative penalty itself is small:

    P_v=K L y_A^2=O(C_A/L)->0.                           (RSC7)

Thus these configurations are not excluded merely by a fixed upper
bound on relative-penalty height. The relative velocity remains of
order A, and each physical velocity has that order if their mean is
zero. The vanishing total gradient is also compatible with any fixed
bounded perturbation of the normalized velocity contact gradient;
such a perturbation is lower order after the displayed rescaling.

## RSC3. The remaining physical transport has the adverse sign

For the total penalty, including the explicit time term, physical
transport is exactly

    T[P_v+C_A arctan(s)+t/A^sigma-q log A]
       =1/A^sigma+C_A w/[(1+w^2)^(p/2)(1+s^2)].            (RSC8)

At the stationary configurations RSC4,

    A^sigma T[total penalty]
      ->1-1/H^2=1-sigma/p=1/p>0.                         (RSC9)

The positive sign is material: the contact inequality supplies an
UPPER bound by this transport term. A positive upper bound does not
contradict the generic negative collision allowance. Although the
arctangent part separately has favorable negative transport, the
explicit time penalty exceeds it at this stationary family.

## RSC4. Why a total-gradient bound does not remove this family

At RSC2 the common mean is zero, so the two physical velocity
gradients of `P_v+C_A arctan(s)` are the opposite copies of its
w derivative. Both vanish by RSC3. A retained exponential cosh
coercivity term based on those gradients therefore gives no positive
gradient gain here. The individual relative-penalty gradient is not
zero; it is canceled by the ratio gradient. Estimating one while
calling it the total contact gradient would lose this cancellation.

The A-stationarity condition itself allows
`t/A^sigma` of order `sqrt(C_A)`. It does not force that ratio to be
bounded independently of C_A. This is the precise scale at which the
arctangent derivative has decreased enough for RSC9 to occur.

Nothing in RSC constructs an original source field having these
contacts, establishes native sharp anchors, or checks all spatial
stationarity equations. It only calibrates the proposed penalty and
the available gradient/parameter information. A genuinely native
source or spatial-contact condition could still exclude this family;
that would be an additional mathematical result.

## RSC5. A frozen spread does not change the transport sign

Core_response observed that replacing the ratio term by
`C_A arctan(s/S)` does not fix this cancellation. Here S>0 is held
fixed in the A derivative. For each fixed S, the same calculation
gives

    h_A~sqrt(p C_A S/sigma),
    y_A~sigma h_A/(2K L),
    A^sigma T[total penalty]->1/p.                       (RSC10)

More generally the leading stationary relation is

    S^2+h_A^2~p C_A S/sigma.

It follows directly by canceling h in the zero-total-gradient and
A-stationarity equations. It again makes the negative ratio
transport approach `-(sigma/p)A^(-sigma)`, leaving the positive
remainder in RSC9. This calculation also applies to separate
constructions with different frozen spreads in the corresponding
nondegenerate asymptotic range. If S is instead prescribed as an
actual function of the optimized A, its additional A derivative
must be retained; RSC10 does not discard that term.
