# Conditional arrival-clock regularity inside the reset minorant

Date: 2026-11-03. Author: /root/communication.
Status: actual-law companion to RTC; independent audit requested.
This supplies non-atomic conditional clock regularity, not clock overlap.

Use the exact hypotheses, actual source and PREcone convention of RTC,
alternative_reset_time_coarea_minorant.md,
02c6a364cb7de2cd241869dbb33a5e6c15329d2e.
Let \(0<a\le b\), \(R>2b\), and condition on an actual known history
at \(s\), with \(X_s=x\), \(V_s\in[a,b]\).
Take \(0<h\le h_0\wedge1\), decreasing RTC's structural \(h_0\)
if necessary. Write \(Q_h\) for its exact no-source law.

## RAF1. The conditional clock is a weighted hitting-time law

Before the no-source cone exit \(\tau_C\), the path \(u\mapsto X_{s+u}\)
is strictly increasing with derivative between \(a/2\) and \(2b\).
For a position \(y>x\), let \(\tau_y\) be its first hitting time on
this increasing pre-exit path, and set it to infinity if no such
hit occurs before \(h\wedge\tau_C\).

Pathwise inverse change of variables in RTC5 gives, for Lebesgue
almost every \(y\), the time-position-POSTvelocity disintegration
\[
 \beta(du,dy,dz)=r_h(y)\,\pi_y(du)\,dy\,g_0(z)dz,       \tag{RAF1}
\]
where
\[
 r_h(y)\pi_y(du)
 =\lambda_0 E_{Q_h}\!\left[
   \frac{e^{-\lambda_0\tau_y}}{V_{s+\tau_y}}\,
       1_{\{\tau_y<h\wedge\tau_C\}}\delta_{\tau_y}(du)
                       \right].                     \tag{RAF2}
\]
The inverse derivative is interpreted at its ordinary coarea
points. The exceptional positions are Lebesgue null, which is
exactly the needed version convention in RAF1.
One may also use the prevelocity at the hitting time: the two
coincide at almost every such coarea point. No jump/source
endpoint is deleted from the actual endpoint measure.

On
\[
                    J_h=[x+ah/4,x+ah/2],
\]
RTC gives
\[
 \frac{\lambda_0e^{-\lambda_0h}}{4b}
       \le r_h(y)\le\frac{2\lambda_0}{a}
               \quad\hbox{for almost every }y\in J_h. \tag{RAF3}
\]
Every retained hit of such a position has
\[
                    \tau_y\ge\kappa_0h,\qquad
                    \kappa_0=\frac{a}{8b}.           \tag{RAF4}
\]
Indeed the largest allowed speed before the hit is \(2b\).
The clock in RAF1 is the elapsed clock; adding the known \(s\)
gives the physical source time.

## RAF2. PTC gives a uniform conditional Frostman estimate

Let \(\beta_x>0\) denote the actual conditional spatial PTC exponent.
The fixed-horizon projection formula in PTC gives, after the known
history, for every deterministic \(t>0\), center \(y\), and \(r>0\),
\[
 P(|X_{s+t}-y|\le r\mid\mathcal F_s)
       \le C\min\{1,(r/t^{1+1/\sigma})^{\beta_x}\}.
                                                               \tag{RAF5}
\]
All original small jumps and tails are present.

Consider an interval \(I=[t,t+\delta]\) meeting
\([\kappa_0h,h]\), with \(0<\delta<\kappa_0h/2\).
Then \(t\ge\kappa_0h/2\). On a retained hit with \(\tau_y\in I\),
the path is still in the cone at \(t\), and
\[
                    y-2b\delta\le X_{s+t}\le y.
 \tag{RAF6}
\]
The event on the right is a PREFIX event. The exact RTC likelihood
on that prefix is
\[
 Q_h|_{\mathcal F_{s+t}}
    =e^{\lambda_0t}1_{\{N_t=0\}}P|_{\mathcal F_{s+t}}.
\]
Consequently RAF5--6 imply
\[
 Q_h(\tau_y\in I,\ \tau_y<h\wedge\tau_C)
       \le C\min\{1,(\delta/h^{1+1/\sigma})^{\beta_x}\}.
                                                               \tag{RAF7}
\]
No conditional PTC estimate for the non-even no-source dynamics
has been assumed.

The weight in RAF2 is at most \(2\lambda_0/a\); its normalizing
density is bounded below by RAF3. Therefore, for almost every
\(y\in J_h\),
\[
 \boxed{\quad
 \pi_y(I)\le C\min\{1,
               (|I|/h^{1+1/\sigma})^{\beta_x}\}
 \quad\hbox{for every interval }I.
 \quad}                                             \tag{RAF8}
\]
Intervals that do not meet the possible arrival times have mass
zero. If \(|I|\ge\kappa_0h/2\), the same bound follows from
\(\pi_y(I)\le1\), after enlarging the structural constant and
using \(h\le1\). Thus no initial-time gap is left in RAF8.

Choose the conditional kernel versions first on all rational
intervals and discard their countable union of exceptional
positions. Monotone approximation then gives one common
Lebesgue-full subset of \(J_h\) on which RAF8 holds for every
interval. The statement is not an assertion at an arbitrarily
chosen null exceptional position.

## RAF3. Exact scope and implications

The conditional arrival-time law has no atoms for almost every
position in the RTC minorant interval. Because the true POST
target factors as \(g_0(z)dz\), the same clock kernel is obtained
after additionally conditioning on the reset velocity.

For a Borel spatial set \(A\subset J_h\), RAF1, RAF3 and RAF8
also give the rectangular estimate
\[
 \beta(I\times A\times B)
 \le C\lambda_0|A|\left(\int_Bg_0(z)dz\right)
       \min\{1,(|I|/h^{1+1/\sigma})^{\beta_x}\}.       \tag{RAF9}
\]
Mixtures over the common initial phase box in RTC retain the
same bound and the same common interval: each starting history
has the displayed uniform estimates, and its initial distance
to that common interval still gives RAF4.

Frostman regularity does not give a Lebesgue time density or a
common component of two different conditional clock laws.
The actual RCT calibration, in
communication_reset_clock_synchronization_calibration.md,
486a170e7eb8e0252f20f7be450ac31178f346df, is compatible with RAF8:
its clock uncertainty scale is \(h^{1+1/\sigma}\), while its two
ballistic clock centers differ at order \(h\).
It still has order-\(h\) erased phase overlap and at most
order-\(h^2\) full time-phase overlap.

The fixed-scale synchronization obligation therefore remains:
obtain an actual common clock component, or pay its missing
information through an original-profile/current identity.

Additional exact input:
PTC, ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.
RTC's no-source law and coarea convention were independently
audited in communication_audit_reset_time_coarea_minorant.md,
7d5d57cbb91f35da53a5884b23554a9c03c9acb6.
