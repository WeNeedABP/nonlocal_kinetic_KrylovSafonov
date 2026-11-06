# Amplified near-extremal pair envelopes and automatic phase separation

**Date:** 2026-10-27.  
**Status:** auxiliary derivation, author checked; independent audit pending.  
**Inputs:** ZEP/QPS, ELC, BPE, VCB, and the audited TVA/TRC approximation.  
**Purpose:** remove the trivial full-phase diagonal from a near-extremal
pair envelope, while retaining the dependence on the amplification.

## AMP1. Amplification separates a near-maximizer from the phase diagonal

Suppose a continuous ancient profile has the sharp global bound
\[
 |u(z)-u(z')|\le \rho(z,z')^\alpha,\qquad 0<\alpha\le\alpha_0<\sigma,
\]
and a normalized contact \(u(z_1)-u(z_0)=1\), \(\rho(z_1,z_0)=1\).
For two fixed-lag receiving points write
\[
 A=u(t+\tau,x,v)-u(t,y,w),\qquad P=\rho_\tau(x,y,v,w)^\alpha,
\]
using the full fixed-lag gauge in VCB3.1. Then \(A\le P\).

Choose an amplification \(c\ge2\), and define
\[
                         E=cA+1-c-P.                 \tag{AMP1.1}
\]
At the designated contact \(E=0\). At a full diagonal point \(A=P=0\),
its value is \(1-c\), rather than zero. Moreover
\[
                         E\le(c-1)(P-1).             \tag{AMP1.2}
\]
Consequently, if \(E\ge-\alpha c b/2\), then
\[
 P\ge1-\frac{\alpha cb}{2(c-1)}\ge1-\alpha b.
\]
For \(\alpha b\le1/2\), this gives
\[
                         \rho_\tau\ge e^{-2b}.        \tag{AMP1.3}
\]
The lower bound is independent of \(c\).

On any fixed spatial/time/velocity compact the gauge also has an upper
bound \(R_0\ge1\). Then
\[
 A\le R_0^\alpha,\qquad E\le(c-1)(R_0^\alpha-1).
\]
Every \(O(\alpha c b)\) near-maximizer has a genuine phase separation;
the profile estimates in VCB3 are therefore available without an
artificial inner spatial annulus. In particular this remains true when
\(v=w\). Full diagonal winners lie strictly below the floor whenever
\(\alpha b<1\).

The amplification is linear in \(A\). Thus it does not require a
nonlinear truncation of the original solution or an entropy chain rule.

## AMP2. A fixed spatial buffer and local upper normalization

Fix a compact spatial-pair set \(D\) containing the designated pair,
and a nonnegative smooth \(\psi\), zero there and at least one on
\(\partial D\). Fix a large receiving-velocity radius \(R_{\rm tail}\).
Let \(R_0\ge1\) bound \(\rho_\tau\) for \((x,y)\in D\) and
\(|(v,w)|\le R_{\rm tail}\). Put
\[
 m_\alpha=(c-1)\frac{R_0^\alpha-1}{\alpha},\qquad B=cb,
\]
\[
 F(t,V)=\max_{(x,y)\in D}
      [E(t,x,y,V)-\alpha m_\alpha-\alpha cb\psi(x,y)],
 \qquad \bar F=\max\{F,-\alpha cb/2\}.                \tag{AMP2.1}
\]
Assume \(b>2m_\alpha/c\); a convenient sufficient choice, after imposing
\(\alpha\log R_0\le1\), is \(b>2e\log R_0\).

For \(|V|\le R_{\rm tail}\), one has \(\bar F\le0\).
A boundary spatial pair has value at most \(-\alpha cb\), so every
active winner is interior. At such a winner,
\[
 E=F+\alpha m_\alpha+\alpha cb\psi
                         \ge-\alpha cb/2,
\]
and (AMP1.3) applies. The lower phase bound therefore does not deteriorate
as \(c\) increases while \(b\) is fixed.

At the original contact, its designated spatial pair is a competitor,
so
\[
                  \bar F\ge-\alpha m_\alpha,\qquad
                  0\le G:=-\bar F\le\alpha m_\alpha. \tag{AMP2.2}
\]
Another spatial winner can improve this bound; equality is not asserted.
This is an \(O(c\alpha)\) deficit bound in general. One must not report it as
an \(O(\alpha)\) deficit with a constant independent of \(c\).

## AMP3. The amplified equation and its constants

At an active classical contact hold the winning physical positions
fixed. The spatial stationarity identities are now
\[
 cD_xu_1=D_xP+\alpha cbD_x\psi,\qquad
 cD_yu_2=-D_yP-\alpha cbD_y\psi.
\]
The exact marginal identity gives
\[
 L_J[c(u_1-u_2)]=c(L_1u_1-L_2u_2).
\]
Therefore the joint kernel still has the **same** ellipticity constants;
the amplification does not multiply those constants.

The contact calculation proves
\[
 \partial_t\bar F-\mathcal M^+_*\bar F
 \le C_b\alpha+\alpha cbR_{\rm loc}\|D\psi\|_\infty+2cH
 \tag{AMP3.1}
\]
on a fixed local velocity region \(|V|\le R_{\rm loc}<R_{\rm tail}\).
Here \(C_b\) depends structurally on \(b\), through the phase lower
bound \(e^{-2b}\), but is independent of \(c\).
A conservative dependence is exponential in \(b\); no favorable
sharp bound for it is being asserted.

For a characteristic buffer as in VCB4, the transport localization
cancels and the source becomes
\[
 \partial_t\bar F-\mathcal M^+_*\bar F
 \le C_b\alpha+
       C\alpha cb|t-t_0|^\sigma r_x^{-\sigma}+2cH.
 \tag{AMP3.2}
\]
For this amplified construction, keep one **fixed physical compact**
\(D\) containing all translated active spatial windows on the equation
cylinder, and define its envelope over that same \(D\) at every receiving
velocity. Choose the characteristic cutoff so it is at least one on
\(\partial D\) at the current bounded receiving states. The old physical
winner then remains an admissible competitor after every jump, including
large jumps. Unlike VCB's unamplified globally nonpositive excess, the
amplified excess can be positive far away. It must not be replaced
silently by a supremum only over a moving spatial window, or over all
spatial points without confinement. The phase lower bound comes from
(AMP1.3), so the equation holds across \(v=w\).

The bounded-input and then polynomial-growth viscosity passages follow
VCB1--2. Sharp comparison is needed only for the true inputs; classical
approximants need only have vanishing compact comparison slack.
Clipping with a common scalar clipping map retains \(A\le P\), and
the fixed-order tail source tends to zero before any limit in \(c\).

## AMP4. The exterior negative tail must be paid

The normalization in AMP2 only makes \(G=-\bar F\) nonnegative in
\(|V|\le R_{\rm tail}\). It does not make it nonnegative at every velocity.
From (AMP1.2), the fixed bounded spatial/time domain, and
\(r^\alpha-1\le\alpha r^{\alpha_0}\log r\) for \(r\ge1\), one gets
\[
 (\bar F(t,V))^+
 \le Cc\alpha(1+|V|)^{\alpha_0}\log(e+|V|).            \tag{AMP4.1}
\]
This tail is stable-integrable since \(\alpha_0<\sigma\).

Set \(\widehat G=G^+\). In the smaller receiving region it agrees with
\(G\). Replacing negative exterior values by zero can worsen the lower
extremal supersolution inequality by at most
\[
 Cc\alpha\,\mathcal T(R_{\rm tail}),\qquad
 \mathcal T(R)=R^{\alpha_0-\sigma}(1+\log R),           \tag{AMP4.2}
\]
provided \(R_{\rm tail}\ge2R_{\rm loc}+2\).
Indeed the modified values are at distance comparable to their
velocity magnitude; use the upper kernel bound and integrate (AMP4.1).
The direction of this error is unfavorable and is retained.

Thus \(\widehat G\ge0\) satisfies the ordinary lower extremal inequality
with the sources in AMP3 plus (AMP4.2). This is the exact globally
nonnegative object to which the primary point estimate applies.

Unlike the profile source \(C_b\alpha\), the tail error is **not**
suppressed by \(c\) after normalization by the floor \(\alpha cb\).
It can instead be made small by a large fixed receiving cutoff.

For the clipping passage of AMP3, the true clipped envelopes obey the
same lower floor and the same upper majorant (AMP4.1), uniformly in the
clipping radius. Hence their weighted tails pass by domination even
though the amplified envelope is not globally nonpositive.

## AMP5. The actual short-time inequality

For zero original source, \(0<\eta<1/2\), and a cylinder of time length \(T\), velocity
radius \(T^{1/\sigma}\), and a later designated contact gives, at
threshold \(\eta\alpha cb\),
\[
 \frac{|\{\widehat G>\eta\alpha cb\}\cap Q^-|}
      {|Q^-|}
 \le C\left[
    \frac{m_\alpha}{\eta cb}
   +\frac{TC_b}{\eta cb}
   +\frac{T^{1+\sigma}}{\eta r_x^\sigma}
   +\frac{T\mathcal T(R_{\rm tail})}{\eta b}
 \right]^\varepsilon.                               \tag{AMP5.1}
\]
The constants \(C,\varepsilon\) are those of the ordinary pair-velocity
point estimate and are independent of \(c\).

The first term is at most \(e\log R_0/(\eta b)\) when
\(\alpha\log R_0\le1\). Increasing \(c\) suppresses the second term while
leaving the phase lower bound \(e^{-2b}\) unchanged.
The buffer and exterior-tail terms have the distinct dependences shown.
A larger receiving cutoff improves the last term but increases
\(\log R_0\) in the first one. These terms cannot all be declared
\(O(1/c)\).

The estimate supplies many earlier near-maximal pair states with
nontrivial full-phase separation. It still allows each velocity state to choose a different
physical spatial pair.

## AMP6. A possible normalization improvement, with its unresolved interface

If the equation and the sharp modulus are available on a region where
the actual oscillation is at most one, then
\[
 A\le\min(1,P)\quad\Longrightarrow\quad E\le0.
\]
No local shift \(\alpha m_\alpha\) is then needed. At an
oscillation-maximizing pair \(A=1\), the contact deficit is only
\(P-1=O(\alpha)\), independent of \(c\), provided its phase separation
stays in a fixed compact annulus.

This would improve the first term in (AMP5.1). It cannot be inserted
automatically for a ZEP profile. A compact oscillation maximum may lie
on that compact set's spatial, velocity, or time boundary. Moving to a
larger equation region allows an \(O(\alpha)\) oscillation excess, which
is multiplied by \(c\). A cutoff that is already positive at the
maximizing boundary point can incur the same \(O(c\alpha)\) initial
deficit. No uniform interior oscillation-maximizer selection with the
stronger normalization has been proved here.

## AMP7. Remaining geometric obligation

The amplification removes a precise diagonal defect and improves the
profile-source parameter economy. It does not by itself control the
physical spatial winners. In particular, the characteristic-window
connection scale in VCB5 remains present. Obtaining a common physical
receiving point, or a positive-measure overlap of high and low physical
regions, still needs an additional argument.

No inference that sufficiently many pair-velocity near-maximizers
produce such overlap is made in this note.

