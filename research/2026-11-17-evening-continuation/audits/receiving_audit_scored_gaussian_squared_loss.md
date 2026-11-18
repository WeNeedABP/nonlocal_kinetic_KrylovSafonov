# Independent audit of SGS28 and its native hinge-amplitude interface

Date: 2026-11-17 UTC. Reviewer: `/root/receiving_exit`.
Candidate: `notes/root_scored_gaussian_squared_loss_compensation.md`,
version 1, Git blob `fa1231816ea54067088e3007fc58c480fcb75fef`.
Verdict: **NO_GAP_FOUND in the written finite-mark theorem and declared source scope.**
This is an independent mathematical review, not formal verification.

## 1. Exact scalar calculation

For a sender outside the fixed interval, put u=dist(f,J)>0 and let e be
the outward sign. Convex distance gives dist(f+D,J)>= (u+eD)_+ for every
real receiver, including a jump across the entire interval. Thus SGS1
has the correct direction. On d>=-1 the scalar expression in SGS2 is
`(A+qr)d^2+2q(r-1)d+q(r-1)`. Its minimizer is
`q(1-r)/(A+qr)>-1`, and its value is exactly
`q(A+q)(r-1)/(A+qr)`. On d<=-1 the expression is
`A d^2-2qd-q`; its constrained minimum is at -1 and is no smaller.
The r=0 boundary is included. An inside sender has zero loss and zero
first derivative, so its full receiving term is nonnegative.

## 2. Paired Gaussian estimate and constants

I independently reconstructed the average of the two rational minima
with r_+ r_-=exp(-b). Dividing by q gives precisely
`(1+t)N/D0` with N,D0 in the source. Write C=cosh(xi)-1 and x=xi^2.
The signed numerator bound is obtained by separating its positive
C-part from the remainder:

    N >= (1-t)exp(-1/2) C -(1+t)b/2.

For the positive part use D0<=(1+t)^2+2tC; for the negative part use
D0>=1. Monotonicity of C/[(1+t)^2+2tC] and C>=x/2 give the displayed
x/2.0602 lower bound because t<=.01 and tx<=.01. The resulting
positive coefficient exceeds 1/4 and the negative coefficient is below
1. Consequently q(x/4-b) is a valid lower bound. It implies the stated
`(lambda/4)(x-b)-Lambda b` bound without reversing the sign of a
Gaussian Hessian. The source uses a deliberately nonsharp negative
constant, which is harmless.

For b>1, the rational minimum is increasing in r>=0, so its value is
at least -q(1+q/A)>=-1.01 Lambda. The declared -2 Lambda bound follows
with all large marks retained.

## 3. Score integration and actual-law orientation

At a fixed sender and actual mark, the raw increment D is independent
of the added observation Gaussian. Hence int g xi^2=b exactly. On
b<=1, int A g<=200 Lambda; on b>1, A=100 Lambda. This proves the
full-stable square debt with no covariance-width factor. The actual
compensation is at the sender: the live term is the true receiver
loss times its shifted Gaussian minus the sender loss and the sender
linear label increment. No receiving posterior or recolored law enters.

The second derivative convention is also consistent:
`partial_hh g=2 (hh^T):partial_Gamma g`. Thus the small-mark
coefficient lambda/4 supplies the stated covariance coefficient
lambda/2 after mark integration. The native material drift of the
label is separate. The note does not silently absorb it or assert
that the ordinary O(alpha) bracket pays delta^-2.

## 4. A valid adaptation to the interval-hinge amplitude

Let u_a(W)=dist(W,[a,a+1-delta]) be RHI28's unnormalized raw hinge.
For the squared risk at current output decision a, use the amplitude
u=u_a(W)>=0 and its true increment D_u. The scalar proof applies to
the square u^2/delta^2 directly, including u=0 by nonnegativity. Its
actual drift is 2u b(u_a)/delta^2. RHI gives b(u_a)>=-e_j, so the
negative drift is at most 2e_j u/delta^2.

There is an essential order-of-operations qualification: D_u depends
on the output-selected a, and therefore cannot itself be pulled
outside the Gaussian score integral. UHB28 supplies the pointwise
domination

    |D_u|^2 <= |Delta A|^2+|Delta B|^2

by the SAME two fixed extreme hinges. These increments are independent
of observation noise. Apply that domination before integrating the
score, then use UHB's true full bracket
O(alpha delta+alpha^2). This yields the unweighted native debt

    C (alpha/delta+alpha^2/delta^2),

and the selector/classical drift error O(e_j/delta) when eta/delta is
fixed. At delta=alpha log L these are O(1/log L) and
O(alpha/log L), respectively, after the fixed-alpha classical limit.

This is a valid improvement of the native interface, not a closure:
the actual integrating factor may amplify an inverse-logarithmic debt
at a polynomial-logarithmic fine floor. No clock-compatible payment
is proved in this audit.

## 5. Nonsmooth and stopping scope

At the fixed classical stage the declared convex/envelope
approximations retain receiving values and first variations. Any
finite-grid tie is handled by a supporting active loss or its positive
convex mixture. The estimates are uniform under those mixtures.
A new time-varying-decision Ito process is not introduced. True box
receivers and their square losses remain in the localized identity;
the inherited moment estimates justify their fixed-alpha limit.

Sources independently read: SGS28 v1 above; UHB28 v1
`052809bb28b70a95f4f37f0e74ced2d013d557e7`; RHI28 v1
`7b8cb6108da54d0dbe763823c233e2c02f381f58`; PKC28 v2
`1a2f08e4b985937f2b112bac7dd6f3323ccc9841`.
The unrestricted target remains unresolved.
