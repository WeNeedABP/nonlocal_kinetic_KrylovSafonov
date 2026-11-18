# Early own-gray stopping: truncated native work and the exact receiving term

**DTC30, version 2. 18 November 2026.**
Author: /root/repository_identity.

Status: proved auxiliary stopped-work estimates and an exact current
identity. The early-gray receiving loss remains unpaid. This note does
not establish the signed current required for the target.

The fixed research window is 2026-11-18 14:15:50--22:15:50 UTC.
This file is stored directly as a GitHub blob while the execution
filesystem is unavailable.

## 1. Exact native inputs and stopping convention

Use the original classical folded CPB law, with its immutable initial
bit I, true box exit, and actual raw field W_j. The row is independent of
the observation and is never refitted.

Choose 0<g<1/4 and stop at S, the minimum of the fixed physical horizon,
the true box exit, and the first departure from the original own cap:
W_j>=g for I=0, or W_j<=1-g for I=1. Initial states already outside their
own cap may be removed at birth; all assertions below concern a retained
initial law satisfying the same near-bit moment bounds. It suffices to
start with the inherited compact good submasses, for which
|W_j-I|<=M_0 alpha+o_j(1), and choose g>M_0 alpha+o_j(1).

Define, with genuine terminal values,

    H_t=min(W_j,1-W_j)(t wedge S,Z_(t wedge S)),
    Y_t=(1-2I)(W_j(t wedge S,Z_(t wedge S))-I).

Before S, Y=H<g. At a terminal jump the two heights need not agree.
In particular a jump to the opposite endpoint can have Y near one and
H near zero. Both negative parts are bounded by the actual raw
overshoot

    O=sup_(t<=S) dist(W_j(t,Z_t),[0,1]).

The exact CPB decomposition and its raw absolute-source estimate give

    H=H_0+M-K+E,                       K continuous increasing,
    E_t=integral_0^(t wedge S) e_j(s) ds,   e_j>=0,
    Y=Y_0+N+B,                         |dB|<=C dK+e_j(s) ds.  (1)

The same actual jump law is used throughout. One has, after taking the
classical limit at fixed alpha and g,

    E|H_0|+E|Y_0|+E O <=C alpha,
    E O^2<=C alpha^2,
    e_*:=E_S<=C alpha^2.                                  (2)

For each fixed classical prelimit retain the approximation, box,
source, and true-overshoot errors instead of replacing (2) by its limit.
The stopping only shortens the original CPB clock and maximal overshoot,
so these inputs remain valid. If a good birth submass is normalized,
all constants may depend on its fixed positive retained mass.

The strict inequality before S is convenient but inessential. At the
continuous hitting time the receiving height is exactly g. No terminal
receiver is replaced by an interior value in (1).

## 2. The stopped folded clock has a sharper second moment

Taking expectations in the first identity in (1), and using H_S>=-O,

    E K_S <= E H_0^+ + E O + e_* <=C alpha.                 (3)

Since K is continuous, integration by parts yields, at a bounded
localization,

    (1/2) E K_S^2
      = E[-K_S H_S + integral_0^S H_(t-) dK_t
                        + integral_0^S K_t dE_t]
      <= E[K_S O]+g E K_S+e_* E K_S.                      (4)

The stochastic integral has zero expectation. Young's inequality
absorbs the K_S O product. Localization and monotone/Fatou limits give

    E K_S^2 <=C[ g E K_S+E O^2+e_*^2]
             <=C(alpha g+alpha^2).                        (5)

This is a clock bound, not a bound for the full raw or folded
martingale quadratic variation. That distinction is essential.

## 3. Tangent-linear convex energy

Define the nonnegative convex C^{1,1} function

              { h^2,             h<=g,
    Psi_g(h)= {
              { 2gh-g^2,         h>=g.

Its derivative is 2h below g and 2g above g. Write

    D_g(h,h')=Psi_g(h')-Psi_g(h)-Psi_g'(h)(h'-h)>=0.        (6)

If h<=g and c'=min(h',g), then

    (c'-h)^2<=D_g(h,h').                                  (7)

For h'<=g this is equality. For h'>g, the right side is
(g-h)(2h'-g-h), which dominates (g-h)^2.

For either stopped height Z=H or Z=Y, let

    W_g(Z)=E integral_0^S integral
             D_g(Z_(t-),Z'(t,w)) q_j(t,Z_(t-),w)
                                       |w|^(-d-sigma) dw dt. (8)

Here Z' is the actual receiving height, including a gray or box
overshoot. The phase-state notation in q_j is understood; the displayed
scalar Z_(t-) is not a replacement state variable. Every mark is included.

For the fixed classical field, the ordinary jump Ito formula applies to
Psi_g by a C^{1,1} approximation, or directly by the bounded-second-
derivative version of the formula. Small marks are quadratically
integrable; all original large receiving values remain in (8).
There is no continuous martingale part in the stable jump law.

### Folded height

One has E H_S^+<=E H_0^++e_*+E O<=C alpha. Also,

    Psi_g(H_S)<=2g H_S^+ + O^2,
    Psi_g'(H_(t-))<=2g,
    -Psi_g'(H_(t-))<=2O.

Ito and (1), followed by localization, give

    W_g(H)
     =E Psi_g(H_S)-E Psi_g(H_0)
          +E integral Psi_g'(H_-) dK
          -E integral Psi_g'(H_-) dE
     <=C alpha g+C alpha^2.                              (9)

This estimate includes positive terminal jumps into the common middle.
Their energy is linear, of size g H_S, rather than H_S^2.

### Raw own-bit height

The raw absolute drift in (1) gives

    E TV(B)<=C alpha,
    E Y_S^+<=E Y_0^++E TV(B)+E O<=C alpha.                (10)

Before S, |Psi_g'(Y_-)|<=2(g+O). Thus

    W_g(Y)
     <=2g E Y_S^++E O^2
                    +2g E TV(B)+2E[O TV(B)].             (11)

The last product is paid on the same law, not by an independent copy:

    E[O TV(B)]
       <=C E[O K_S]+e_* E O
       <=C (E O^2)^(1/2)(E K_S^2)^(1/2)+e_* E O
       <=C alpha sqrt(alpha g+alpha^2)+C alpha^3
       <=C(alpha g+alpha^2).                             (12)

The last line follows from
alpha^(3/2) sqrt(g)<= (alpha g+alpha^2)/2.
Consequently

    W_g(Y)<=C(alpha g+alpha^2).                           (13)

This is the raw own-bit version: it also caps a genuine jump all the
way to the opposite color. It does not identify Y with folded H after
that jump.

## 4. Actual upper-capped martingales

Define C^H=min(H,g) and C^Y=min(Y,g), stopped at S and constant afterwards.
Their scalar labels are capped; their underlying phase path and row
remain unchanged. By (7),

    E[M^(C^H)]_S + E[M^(C^Y)]_S
          <=C(alpha g+alpha^2).                          (14)

The predictable brackets give the same expectation. Explicitly, for
the raw cap,

    [jump receiving value of C^Y]=min(Y'(t,w),g),
    J^Y_t=integral_0^(t wedge S) integral
                    (Y'(s,w)-g)_+ q_j(s,Z_(s-),w)nu(dw)ds,
    C^Y=Y_0+M^(C^Y)+B-J^Y.                              (15)

For the folded cap the analogous identity is

    C^H=H_0+M^(C^H)-K-J^H+E.                            (16)

The compensators J^H,J^Y are continuous and increasing. Their
integrability follows first by stopping their value and then using
C^H,C^Y>=-O:

    E(K_S+J^H_S)<=C alpha,
    E J^Y_S<=E Y_0^++E TV(B)+E O<=C alpha.              (17)

These formulae are exact for the capped labels. At a continuous
own-gray hit there is no additional jump cap correction. A true box
exit is included once, even if simultaneous with the gray exit.

## 5. Why this cannot be silently promoted to a full-bracket estimate

Positive terminal jumps need not be small. A jump from H approximately
zero to H=1/4 can contribute order one to its squared increment, even
when g is arbitrarily small. The expected probability of such a jump
may be only O(alpha), which allows E[M]_S=O(alpha).

A simple semimartingale calibration makes the distinction exact:
take a rate-alpha Poisson process N, let
H_t=(N_t-alpha t)/4, K=0, E=0, and stop at its first jump or a fixed
horizon. Before the jump H<=0<g, the negative overshoot is O(alpha),
and all displayed clock and overshoot premises hold. Nevertheless

    E[M]_S is of order alpha,

whereas the upper-capped bracket is of order alpha g+alpha^2 (indeed,
for a fixed horizon its jump size after capping is at most g+O(alpha)).
This calibration is not a uniformly elliptic stable kinetic law or a
counterexample to the research target. It proves only that the
semimartingale premises (1)--(2) do not license the stronger untruncated
bracket conclusion.

## 6. Exact cap/killing current: the early-gray receiver still exists

The work improvement (14) does not erase the receiving loss when
g is smaller than the loss interval margin.

For a fixed output decision, let ell_a(c) be a nonnegative decreasing
own-side hinge or power hinge, and let G,G' be the observation density
at the real sender and receiver. At a gray jump with raw Y'>=g,
the capped receiving value is g. The capped, unkilled product jump is

    G' ell_a(g)-G ell_a(Y).

Killing this cohort at that jump subtracts its ACTUAL capped receiving
measure G' ell_a(g). The net jump is exactly

    -G ell_a(Y).                                         (18)

No part of G' ell_a(g) may be omitted or counted as an additional
positive reserve. In an optimized risk, the corresponding subtraction
is the genuine finite-removal secant, not a derivative at a newly
refitted receiving decision.

If g lies in the common zero-loss middle interval, ell_a(g)=0 for all
admissible decisions and this sink vanishes, as in RHI/FGH. If
g is an early threshold, some admissible decisions have ell_a(g)>0.
A continuous first-gray hit then also removes a nonzero loss.
The drift -dJ in (15) contributes to the cap process, but it cannot
be spent independently of (18); it is part of the exact same jump
transformation.

For opposite-side raw receivers the original expanded interval loss
uses the opposite hinge branch. Formula (18) concerns the capped
own-side label only. Any comparison back to the original interval loss
must retain that branch difference and its actual receiving measure.

Thus the useful result is a true truncated native work estimate with
all terminal marks accounted for. Closing an early-gray Gaussian
current still requires a signed, time-resolved payment of the
nonzero early-gray receiving measure. Neither its probability
O(alpha/g) nor the bracket estimate (14) alone supplies that payment.

## 7. Source checks and scope

The exact source used is CPB version 2, blob
9c264371414cff9e6206dfe9c9abb6c36147c00d,
entitled 'Classical prelimits admit a common folded law with a paid
transport derivative'. Its complete sections 1--5 were read from
the frozen blob: CPB6 supplies K, CPB7 the genuine overshoot moments,
CPB8 the first clock moment, and CPB9 the absolute raw drift.

The same sharper clock calculation is included in FLG30 version 2,
blob 9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a.
This note adds the tangent-linear energy, raw own-bit cap estimate,
and explicit cap/killing bookkeeping. It does not claim novelty for
the stopped clock moment itself.

All prelimit limits are taken at fixed alpha, g, horizon, and current
regularizations before alpha is made smaller. No copied occupation
density, phase absolute continuity, new row, or target exponent
assumption is introduced. The full target remains unresolved.

Version record: v1, blob 6bf2abc8e9e3b9da54d0d1fc36bd587eb4d1ee65,
contained an unverified historical source path. Version 2 removes that
path and identifies CPB by its exact verified frozen blob and title;
no mathematical statement or proof changes.
