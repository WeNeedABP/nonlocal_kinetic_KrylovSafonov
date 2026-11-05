# Native inward power contacts: exact sign and scale tests

Date: 2026-11-04. Author: `/root/core_challenge`, testing `/root`'s new
native-time inward geometry. Abbreviation: IPC.
Status: exact transport calculation and scoped obstruction to closing it
using only height placement plus the sharp lower-distance estimate.

This direction differs from IWB's original-forward inward logarithm.
Here native time satisfies \(TW+L_kW=g\), the centers are INWARD, and
an increasing spatial penalty has favorable negative transport. BGD's
unrestricted capped barriers may be used for positivity; they do not
change the algebra below.

## IPC1. Full weighted quadratic formula

Let \(R=|x_0-x_1|>0\), \(e=(x_0-x_1)/R\), and choose
\(0<\theta<1/(1+\sigma)\). Put
\[
u_i=v_i/R^\theta,\quad q_0=u_0+Ae,\quad q_1=u_1-Ae,
\quad Q=q_0-q_1,\quad E=|q_0|^2+|q_1|^2,
\quad W=u_0-u_1=-2Ae+Q.
\]
Use a velocity weight exponent \(b\in\mathbb R\) and the penalty
\[
P_v=B R^b E,\qquad P_x=C R^a,\quad a,C,B>0.
\tag{IPC1}
\]
The letter \(b\) here is a radial weight exponent, not an envelope
amplitude. Direct differentiation along the paired physical transport
gives
\[
T R=R^\theta W_\parallel,
\]
\[
T P_v=B R^{b+\theta-1}
 \{(b-2\theta)W_\parallel E
       +2\theta A W_\parallel Q_\parallel
       +2A|Q_\perp|^2\},
\tag{IPC2}
\]
and
\[
T P_x=Ca R^{a+\theta-1}W_\parallel.
\tag{IPC3}
\]
At ideal centers, IPC3 is
\(-2Ca A R^{a+\theta-1}\). The velocity receiving cost is of order
\(B^{\sigma/2}R^{(b-2\theta)\sigma/2}\). For \(b=0\), the ideal
transport is more singular at meeting if
\(a<1-\theta(1+\sigma)\), as proposed.

The obstacle is not that ideal homogeneity. To first order in the
relative error, IPC2 contains
\[
-4\theta B A^2 R^{b+\theta-1}Q_\parallel.
\tag{IPC4}
\]
It has the adverse positive sign when \(Q_\parallel<0\), meaning the
velocities are MORE inward than their target centers. The angular term
is also nonnegative. In one dimension the angular term vanishes but
IPC4 remains.

## IPC2. What height placement actually pays

Suppose only the ordinary high-score estimate gives
\(B R^b E\le D\). Relative center control requires
\(B A^2R^b\gtrsim D\). The absolute bound on IPC4 then costs
\(C\theta A^2\sqrt{BD}R^{b/2+\theta-1}\). Dominating that bound by
IPC3 would require
\[
\theta A\sqrt{BD}R^{b/2}\ll Ca R^a.
\tag{IPC5}
\]
Together with relative center control, this entails the necessary
comparison
\[
\theta D\ll Ca R^a.
\tag{IPC6}
\]
Changing the radial weight \(b\) does not remove this height-only
requirement. The score bound itself gives an upper bound on \(CR^a\),
not a lower bound large enough to establish IPC6 near meeting.
This is a statement about the displayed sufficient estimates, not about
the actual sign of every native contact error.

## IPC3. The sharp lower-distance bound is exponentially expensive

Normalize the positive fields so \(u_i\ge\alpha\) on the relevant
compact. Suppose a high contact has
\[
F_0+F_1-P\ge2\log(1/\alpha)-D_{\rm tot},\quad
F_i=-\log u_i,\quad P\ge0.
\]
Then
\(u_0u_1\le\alpha^2e^{D_{\rm tot}-P}\), so each field is at most
\(\alpha e^{D_{\rm tot}-P}\). Since their added barriers are positive,
the original sharp field differs at the two contacts by at least
\(1-2\alpha e^{D_{\rm tot}-P}\). Its same-time modulus therefore gives
\[
\log\rho(z_0,z_1)\ge-Ce^{D_{\rm tot}-P}
\tag{IPC7}
\]
for sufficiently small alpha, with fixed parameters first. If the
relative velocity errors are controlled and \(0<R\le1\), then
\(\rho(z_0,z_1)\le C A R^\theta\), because
\(\theta<1/(1+\sigma)\). Consequently a valid coarse lower bound is
\[
R\ge\exp(-K/\theta),\qquad
K=\log(CA)+C e^{D_{\rm tot}}.
\tag{IPC8}
\]
The same formula holds with fixed lower-barrier constants absorbed into
\(D_{\rm tot}\). Native approximation errors are sent to zero first.

Even after optimizing \(a/\theta\), the guarantee supplied by IPC8 is
only
\[
\max_{a>0}\frac a\theta
       \exp\!\left(-\frac{aK}{\theta}\right)=\frac1{eK}.
\tag{IPC9}
\]
Thus taking both exponents small does not provide an independent gain
in IPC6. The best lower-bound-based guarantee has size \(C/(eK)\),
where \(K\) already contains an exponential of the score debit. A large
spatial penalty also enters that debit through its anchor value, or
through its negative lower bound if a constant is subtracted from it.
No consistent parameter choice closing IPC6 follows from these bounds
alone. Extra information selecting the favorable error sign could
still change the conclusion.

## IPC4. Two sign repairs and the upper-speed price

The parent's one-sided one-dimensional penalty
\[
B_0\{(v_0/R^\theta+A)_+^2+(-v_1/R^\theta+A)_+^2\}
\]
has favorable radial derivative once the velocities have the correct
inward signs. It enforces a lower inward speed but not an upper one.
Hence a fixed nonzero physical velocity can remain admissible as
\(R\to0\); the two phase points need not merge. Adding the missing
upper-speed control restores a region with the adverse derivative.

A second formal repair is to optimize the inward-center size itself.
For fixed \(B,R\), maximizing
\(F_0+F_1-BE-CR^a+D_0\log A\) over \(A\ge A_0\) forces
\(Q_\parallel\ge D_0/(2BA)>0\) at a lower-bound or interior maximum.
This removes IPC4's adverse sign. But, without a coercive upper bound
on \(A\), the parameter can grow like \(R^{-\theta}\), again preserving
nonzero physical velocities at the meeting face. An upper parameter
boundary has the opposite derivative inequality and restores the
unpaid sign. A bounded saturating reward does not fix phase meeting:
the escape \(R\to0\), \(A\to\infty\) can still keep the physical
velocities separated.

There is a simple geometric reason for this tradeoff. Along an inward
free flight with fixed nonzero physical velocities, \(R\) reaches zero
while \(|v_i|/R^\theta\to\infty\). Any penalty that excludes this
upper-speed escape must eventually increase along that flight. A
uniformly favorable transport sign on the whole admissible velocity
range cannot therefore come from the penalty alone. The original
native source might exclude the increasing-penalty part of the contact
set, but this additional assertion has not been proved.

The next useful statement would be such a native contact-selection
lemma, or another way to pay the upper-speed/meeting face. This note
does not exclude a complete inward-contact argument with that added
information.
