# An actual full-row cost of restoring the erased reset time

Date: 2026-11-03. Author: /root/communication.
Status: exact same-field calibration and clock-information identity;
independent audit requested.

RTC proves a genuine next-reset phase minorant after erasing the reset
time. This note tests whether the same fraction of that mass can be
retained at a common physical time. Even for one constant additive
stable row the answer is negative uniformly over short windows:
the erased overlap is of order \(h\), while the joint time-phase
overlap can be at most of order \(h^2\).

This does not exclude a much smaller positive component at one fixed
structural \(h\), nor does it refute a macroscopic regularity argument.
It identifies the exact lost clock coordinate without using a
nonstable routing model.

## RCT1. One original field and one genuine completed reset channel

Use \(d=1\), any \(0<\sigma<2\), and the ORIGINAL additive law
\[
 V_t=1+L_t,\qquad
 X_t=x_i+t+\int_0^tL_sds,\qquad 0\le t\le h,
                                                               \tag{RCT1}
\]
where \(L\) has one fixed symmetric stable row
\(K(w)=\kappa|w|^{-1-\sigma}\).
Both initial colors use this SAME field and differ only in
\[
 x_0=0,\qquad x_1=d_h=c_*h,\qquad 0<c_*\le1/8.        \tag{RCT2}
\]
Their initial velocities are both one.

Fix \(R>2\) and a smooth compactly supported probability density \(g_0\).
Mark a constant-rate source \(\lambda_0>0\) whose increment density,
for \(|v|\le R\), is
\[
 \Gamma_v(w)=g_0(v+w).
\]
Thus its TRUE POSTvelocity has density \(g_0\), independently of the
incoming velocity. Choose \(\lambda_0\) small enough that
\(\lambda_0\Gamma_v(w)\le K(w)\) throughout this bounded prevelocity
region. Outside it use the constant-rate bounded-increment filler
of RSC. This marking depends on \(v\), but not on \(x\).
The complete physical row is still the original even constant row.
No residual is incorrectly declared even after this marking.

Let \(E\) be the first selected source time. Retain it if \(E\le h\)
and the PREsource velocity remains in \((1/2,2)\) until \(E\).
The reset itself may leave that cone and is included. Denote by
\(\beta_i^h\) the resulting unnormalized law of
\[
                       (E,X_E,V_E).
 \tag{RCT3}
\]
Because the physical velocity and the marking do not depend on
position, the two experiments may use the identical full velocity
path and mark randomness. Their first-source clocks and retained
masses are identical in law, and \(\beta_1^h\) is the spatial
translate of \(\beta_0^h\) by \(d_h\). Write their common mass as
\(m_h\).

The original stable maximal estimate and first-source compensation give,
for small structural \(h\),
\[
                \tfrac12\lambda_0h\le m_h\le\lambda_0h.
                                                               \tag{RCT4}
\]
Indeed at time \(t\) the first-source survival probability is
\(e^{-\lambda_0t}\), while the original cone-exit probability is
at most \(Ct\). Subtract these inside the source compensation
integral. No source/physical-noise independence is needed.

## RCT2. RTC gives a common erased phase component of order h

Apply RTC with \(a=b=1\). The two initial positions lie in a box of
diameter at most \(h/8\). After erasing \(E\), both endpoint
measures dominate
\[
 \frac{\lambda_0e^{-\lambda_0h}}4
       1_{J_h}(y)\,dy\,g_0(z)\,dz,
 \qquad
 J_h=[d_h+h/4,h/2].
                                                               \tag{RCT5}
\]
The interval has length \(h/4-d_h\ge h/8\). Consequently
\[
 \big\|(\pi_{y,z}\beta_0^h)\wedge
                 (\pi_{y,z}\beta_1^h)\big\|
       \ge c_0\lambda_0h.                            \tag{RCT6}
\]
Here \(\mu\wedge\nu\) denotes the largest common submeasure.
For the normalized retained experiments
\(\nu_i^h=\beta_i^h/m_h\), the erased overlap is bounded below
by one positive structural constant.

This is an actual component of the actual next-source marginal.
No free extrapolation or changed POSTfuture has been inserted.

## RCT3. Restoring the clock leaves at most order h squared overlap

Set \(r_h=d_h/4\) and introduce two DISJOINT spacetime bands
\[
 A_i^h=\{(t,y,z):0<t\le h,\ |y-x_i-t|\le r_h\}.
                                                               \tag{RCT7}
\]
Their disjointness holds at every common physical time; the two
band centers are \(d_h\) apart and their combined half-widths are
\(d_h/2\).

For the original full law, continuity of \(X\) and the stable maximal
bound give
\[
 \begin{split}
 P\left(\left|\int_0^tL_sds\right|>r_h\right)
 &\le P\left(\sup_{s\le t}|L_s|>r_h/t\right)\\
 &\le C t^{1+\sigma}r_h^{-\sigma}.                 \tag{RCT8}
 \end{split}
\]
The bound may exceed one, which is harmless.
At a selected source, \(X_E=X_{E-}\). First-source compensation,
including the precone flag, therefore yields
\[
 \begin{split}
 \beta_i^h((A_i^h)^c)
 &\le\lambda_0\int_0^h
       P\left(\left|\int_0^tL_sds\right|>r_h\right)dt\\
 &\le C\lambda_0 r_h^{-\sigma}h^{2+\sigma}
 \le C_{c_*}\lambda_0 h^2.                         \tag{RCT9}
 \end{split}
\]
The crucial extra \(h\) comes from actual source compensation.
Subtracting an ordinary \(O(h)\) bad-event probability from the
order-\(h\) source mass would not prove this statement.

Any common submeasure of \(\beta_0^h,\beta_1^h\) has mass at most
\(\beta_0^h((A_0^h)^c)+\beta_1^h((A_1^h)^c)\), since the two good
bands are disjoint. Thus
\[
 \boxed{\quad
 \|\beta_0^h\wedge\beta_1^h\|\le C\lambda_0h^2,
 \qquad
 \|\nu_0^h\wedge\nu_1^h\|\le Ch.
 \quad}                                             \tag{RCT10}
\]
Equations RCT6 and RCT10 are compatible: projection that erases the
clock can create overlap of two measures that have very little
overlap before projection.

In particular there is no scale-uniform rule that lifts a fixed
fraction of RTC's erased minorant to the complete time-phase law.
For each fixed positive \(h\), RCT10 is only an UPPER bound. It
does not prove that the complete common part is zero.

## RCT4. The missing coordinate carries an order-one conditional bit

Let the retained normalized experiment choose \(I=0,1\) with equal
probability and then sample from \(\nu_I^h\). Put \(Y=X_E\), \(Z=V_E\).
The marginal law of \(E\) is the same under both labels, by the
translation symmetry above. In particular
\[
                         I(I;E)=0.
\]
The POSTtarget \(g_0\) is the same under both labels and is
independent of \((I,E,Y)\) in this retained endpoint experiment.

For two equally weighted laws the optimal binary classification
error is half their common-part mass. RCT6 and RCT10 therefore give
\[
 {\rm err}(I\mid Y,Z)\ge c_1,\qquad
 {\rm err}(I\mid E,Y,Z)\le Ch.                       \tag{RCT11}
\]
Using \(h_2(p)\ge2(\log2)\min(p,1-p)\) and the concavity upper bound
for binary conditional entropy,
\[
 H(I\mid Y,Z)\ge2c_1\log2,\qquad
 H(I\mid E,Y,Z)\le C h\log(e/h).
 \tag{RCT12}
\]
Consequently
\[
 \boxed{\quad
 I(I;E\mid Y,Z)
 \ge2c_1\log2-C h\log(e/h).
 \quad}                                             \tag{RCT13}
\]
Although the source clock alone does not reveal the color, retaining
it together with the position recovers the initial spatial offset
to high probability. Independence of a constant-rate source clock
from the initial label is therefore not a payment for this
conditional clock information.

This calibration does not impose the normalized two-anchor sharp
profile premises. It addresses precisely the proposed implication
from the RTC source minorant and constant-rate clock alone.

## RCT5. What an actual synchronization proof must add

For a general RTC endpoint law, disintegration of its erased
position density has the form
\[
 \beta_i(dt,dy,dz)=b_i(y)\,\pi_i(dt\mid y)\,dy\,g_0(z)dz.
\]
RTC controls a common lower bound for \(b_i\), not a common
component of the conditional clock laws \(\pi_i(\cdot\mid y)\).
To propagate a common component through the ORIGINAL future at a
common final time \(T\), one must retain the actual kernel
\[
                    P_{s+t,T}((y,z),\cdot)
\]
or its true history-dependent conditional version. Erasing \(t\)
does not make these kernels one common future.

Thus either a genuine conditional-clock overlap, a time-uniform
minorant for the actual remaining futures, or an exact signed
original-profile estimate paying the clock information is still
required. The product of two continuous clocks does not itself
prove any of these three statements.

Supporting exact sources read:

- RTC, alternative_reset_time_coarea_minorant.md,
  02c6a364cb7de2cd241869dbb33a5e6c15329d2e.
- RSC, alternative_reset_source_spatial_current_cancellation.md,
  b3e36907824075263398e3104cde262d2a70e309; independent audit
  566b06d1441ecd03752ba06ddb24ce0a2f92c5fb.
- PTC, ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, for the same original
  stable maximal split used throughout this window. The maximal
  estimate in RCT8 is also proved directly by that split.
