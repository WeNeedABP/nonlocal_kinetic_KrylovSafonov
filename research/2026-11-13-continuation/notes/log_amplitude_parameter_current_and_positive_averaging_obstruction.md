# The log-amplitude parameter current and an obstruction to positive averaging

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **LAP**, version 1.
Status: exact parameter identity and a limited positive-averaging obstruction;
independent audit requested. No impossibility theorem for native communication
or for risk-specific source cancellations is claimed.

Exact input: LKB v2, 370bddce4075afc00690479bd4b027b43a1d878c,
with its SAME ordinary parent, same current predictor, full physical row,
and endpoint losses. Its independent audit is
3070a4c3f93825de26c2248d0840d8c8b45f549d.

## 1. The upper loss is an exact amplitude-parameter current

Retain
\[
 Z=\log(\tau_*/\tau),\quad
 a=A\tau^{1+1/\sigma},\quad b=A\tau\tau_*^{1/\sigma},
\quad
 H_{\tau,A}={\sigma\over Z}\int_a^b\Gamma_s\,{ds\over s}.
\]
At fixed \(\tau\), varying A gives the exact L1 kernel identity
\[
 A\partial_AH_{\tau,A}
       ={\sigma\over Z}(\Gamma_b-\Gamma_a).
\]
The Brier envelope identity therefore gives, on the SAME actual
ordinary parent and with the SAME current mixture posterior,
\[
 A\partial_AR(\tau,A)
       ={\sigma\over Z}(L_{\rm hi}-L_{\rm lo}).          \tag{LAP1}
\]
No separately refitted endpoint risk enters this equation.

Combining LAP1 with LKB14 gives
\[
 \boxed{\quad
 (\partial_\tau-A\tau^{-1}\partial_A)R
       =C_{\rm phys}+{R-L_{\rm lo}\over\tau Z}.
 \quad}                                                  \tag{LAP2}
\]
Hence LKB's kernel barrier implies
\[
 (\partial_\tau-A\tau^{-1}\partial_A)R
 \le C_1R+{R\over\tau Z}
       -{1-C_2A^{-\sigma}\over\tau Z}L_{\rm lo}
       -c_1D_{\rm common}.                               \tag{LAP3}
\]
Taking A structurally large makes the displayed lower loss favorable.
The coefficient in LAP3 is 1, rather than the \(\sigma+1\) in LKB15,
because the other \(\sigma\) lower-loss part belongs to the exact
amplitude current LAP1.

The characteristics of the differential operator on the left are
\(A\tau=\mathrm{constant}\). Thus its literal characteristic
observation has a fixed upper SPATIAL width \(b\).
The original shrinking-noise fine proof cannot be applied to that
characteristic without an additional argument.

## 2. Exact formula for a positive log-amplitude average

Use
\[
 z=\log(\tau_*/\tau),\qquad q=\log A,\qquad
 q_-(z)<q<q_+(z),
\]
and a nonnegative \(C^1\) weight \(w(z,q)\) with
\(\int_{q_-}^{q_+}w\,dq=1\).
The letter q in this section is only the logarithmic amplitude
coordinate, not the original physical row.

Let
\[
 \overline R(\tau)=\int_{q_-(z)}^{q_+(z)}
                         w(z,q)R(\tau,e^q)\,dq .
\]
The amplitude-transport part of its derivative is exactly
\[
 \begin{split}
 {1\over\tau}\int w\,\partial_qR\,dq
        +\partial_\tau^{weights}\overline R
 ={}&-{1\over\tau}\int
                (\partial_zw+\partial_qw)R\,dq\\
 &+{1-q_+'(z)\over\tau}
                  w(z,q_+)R(\tau,e^{q_+})\\
 &-{1-q_-'(z)\over\tau}
                  w(z,q_-)R(\tau,e^{q_-}).
 \end{split}                                             \tag{LAP4}
\]
It follows simply by integration by parts and
\(\partial_\tau=-\tau^{-1}\partial_z\).
The favorable physical lower losses and common defects from LAP3
remain separately averaged with the same positive weight.

For fixed endpoints, the upper trace in LAP4 is positive and the
lower trace is negative. If one takes a uniform weight on a finite
log-amplitude interval, this is precisely the unpaid difference
between its top and bottom risks divided by the interval length.
There is no hidden cancellation of the upper trace.

If the interval length grows like \(\log z\), its normalization
derivative does produce an iterated-log coefficient
\(1/(\tau z\log z)\). Formula LAP4 shows that the upper trace is
still present, with its actual coefficient; the normalization term
alone is not a complete current estimate.

## 3. Why a bounded amplitude interval cannot remove the top by weights alone

Here is a precise obstruction, stated for the algebraic strategy it tests.

Fix a bounded interval \(q_0<q_1\), a z interval of length greater than
\(q_1-q_0\), and a nonnegative normalized \(C^1\) weight \(w(z,q)\).
Suppose:
1. its upper trace is zero, \(w(z,q_1)=0\);
2. the remaining weight current is bounded for EVERY nonnegative test
   risk profile R by a multiplicative clock \(c(z)/\tau\), where
   \(c\ge0\) is locally integrable:
\[
 -\int(\partial_zw+\partial_qw)R\,dq
                \le c(z)\int wR\,dq .
 \tag{LAP5}
\]
Then no such nontrivial weight exists on the whole interval.

Indeed testing localized nonnegative R shows that LAP5 requires
\[
 \partial_zw+\partial_qw\ge-c(z)w .                      \tag{LAP6}
\]
Choose an interior point \((z_0,q_*)\) with positive weight and with
at least \(q_1-q_*\) z-time remaining. Such a point exists by normalization
at an early time. Along the characteristic
\[
 q(z)=q_*+z-z_0,
\]
the scalar differential inequality gives
\[
 w(z,q(z))\ge w(z_0,q_*)\,
                \exp\!\left[-\int_{z_0}^z c(r)\,dr\right]>0 .
\]
It reaches the upper boundary after the finite time \(q_1-q_*\),
contradicting the zero upper trace.
This is a local finite-characteristic argument: even an integrable
clock much larger than the proposed critical clocks would not repair it.

In particular it applies to
\(c(z)=C/z\), \(C/(z\log z)\), or any finite sum of critical iterated-log
terms on a strip bounded away from their initial singularities.
A weight that vanishes at a finite upper endpoint must instead have
an unbounded negative logarithmic derivative along some characteristic,
or must retain the corresponding boundary loss.
Simply choosing a compactly supported smooth averaging density does
not produce a finite multiplicative comparison clock.

## 4. Moving upper limits and the fine geometry

For a moving upper limit, LAP4 retains the exact coefficient
\((1-q_+'(z))w(z,q_+)/\tau\).
If the trace is not zero, a sufficient sign condition for this boundary
to be nonpositive is \(q_+'(z)\ge1\).
Such a boundary carries the amplitude characteristics:
\[
 A_{\max}(z)\gtrsim e^z,\qquad
 \tau A_{\max}(z)\gtrsim1
\]
along any interval on which the same lower constant is fixed.
It therefore reaches the fixed-upper-SPATIAL-width geometry excluded
from the original fine shrinking-noise argument.

If instead the trace is zero, the characteristic proof of Section 3
applies whenever a positive-weight characteristic reaches the moving top
during the interval. For example a fixed upper bound on A, or a top
\(q_+(z)=O(\log z)\), is crossed on every sufficiently long
coarse-to-fine strip. More generally, a top with
\(q_+(z)-z\to-\infty\) is eventually crossed by every characteristic
started at a fixed coarse point.

This does not claim that every moving family with a small weighted
amount of nonshrinking noise is impossible. Such a family would need
its own native fine budget, with the actual surviving weights retained.
The standard bounded-velocity-scale/exponentially shrinking observation
budget cannot be invoked merely from LAP2.

## 5. What is and is not excluded

LAP3 keeps the negative lower endpoint and common physical square.
The obstruction concerns a claimed removal of the top by POSITIVE
parameter averaging and a universal multiplicative bound for the
weight current, while leaving those negative terms intact.

It does NOT exclude:
- a risk-specific inequality that spends a paid portion of the actual
  lower loss or common physical defect;
- a signed scale potential whose complete derivative has paid faces;
- a genuine second source population with its own proved physical/source
  equation supplying an additional cancellation;
- a different fine-face estimate for a family containing controlled
  nonshrinking spatial noise.

Merely adding another independent bounded velocity-scale sample and
then positively averaging its scale does not, by itself, supply any
of those missing equations. Each actual parameter derivative and its
boundary remains to be written. No assertion about a concrete second
population is made without doing so.

Thus the exact useful result is the two-variable current LAP2--3.
The simplest finite log-A averaging route does not turn it into a
critical one-variable comparison for free. A successful continuation
must use the native losses or a genuine additional signed identity,
rather than discard the upper trace.

Exact sources:
- LKB v2: 370bddce4075afc00690479bd4b027b43a1d878c.
- LKB independent audit:
  3070a4c3f93825de26c2248d0840d8c8b45f549d.
- LFB v2: c70dd6a3dca90da8b3718f11048982872a779bbe, only for the
  distinction between a critical clock and its required fine family.

Provenance: /root requested testing finite log-A averaging or an
iterated-log refinement of the LKB upper boundary. LAP1 is the exact
same-predictor envelope calculation, and Sections 2--4 record the
positive-weight characteristic obstruction without upgrading it to
a native impossibility claim.
