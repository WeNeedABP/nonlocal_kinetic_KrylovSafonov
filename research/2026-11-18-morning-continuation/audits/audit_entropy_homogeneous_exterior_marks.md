# Independent review of homogeneous exterior marks

Reviewed 18 November 2026. HEM29 v1 has source blob
**f7a7815c901b9bafbbf10c74c8473af274084226**. Verdict
**NO_GAP_FOUND** for the common modified law, bounded deficit (3),
truncated covariance cost (4), and the stated tradeoff between the
two upper estimates. [Source](../notes/native_homogeneous_exterior_marks.md)

## Drift of the actual capped deficit

I checked SBR's classical comparison and markwise selector formula,
including its factor \(1/2\). On the common plateau each sender with
\(g_i\le r\le r_0\) has its own mask one and the other mask zero.
For \(D=\delta_w^2g_i\ge0\) its SBR rate is \(q_{\rm lo}\), giving
\((q_{\rm SBR}-k_j)D\le0\). For \(D<0\), the shortfall from
\(q_{\rm hi}\) costs at most
\((q_{\rm hi}-q_{\rm lo})C_\psi\epsilon_j\min(|w|^2,1)\) in this
same markwise expression. The \((q_{\rm hi}-k_j)D\) term is
nonpositive. Thus multiplying by \(0\le\chi\le1\) fits inside exactly
the SBR tolerance already covered by the barrier. This use of a
pointwise-in-mark estimate matters for an increment-dependent cutoff.

For an active sender \(d_i=g_i<r\). Capping the true two receivers
lowers the centered difference to \(D-R_i\), \(R_i\ge0\).
Since their uncapped \(g_i\)'s are nonnegative, \(D_-\le2d_i\).
The constant piece therefore contributes at most
\(2(\Lambda-\lambda)d_i(1-\chi)\) per mark relative to the original
classical operator. Its support lies at \(|w|\ge\varepsilon(t)\).
Integrating the paired generator cancels the two, giving precisely
\(a(t)d_i\) from the note. For a sender strictly above the cap the
test is constant locally and its incoming difference is nonpositive.
At equality the concave cap gives a favorable corner remainder. If
the subgradient convention takes the uncapped branch at equality,
the preceding markwise estimate still applies there because the
SBR plateau includes \(g_i=r\).

The new row is one convex combination of bounded strictly positive
increment-even rows, continuous away from zero at the classical
approximation. With smooth positive \(\varepsilon\) on the fixed
strip the existing SBR construction gives a full-tail process and a
true box exit. The field at a real exit has \(g_i\ge r\), so the
capped value and its stopped continuation are exactly \(r\), including
at an overshoot. Afterward its drift is zero. Multiplication by
\(\exp[-\int_0^t a(s)\,ds]\) leaves a bounded nonnegative local
supermartingale and hence a genuine supermartingale. Optional sampling
at any bounded stopping time gives (3) with the unchanged conditional
initial anchor and the positive multiplicative factor. The fixed
classical approximation error must be taken in its declared order
when \(\varepsilon\) is subsequently varied. In particular the input
fidelity cannot be transferred from the unmodified SBR process.

## Mark support and parameter dependence

Every physical mark at \(|w|\ge2\varepsilon(t)\) has the same amplitude
\(\lambda\) at every latent sender. Both conditional expectations
therefore equal that amplitude. Any deterministic common observation
subtraction cancels in their difference. The PBS energy has exactly
zero contribution from these outer marks, while its nonnegative common
production remains. Writing \(\rho=\varepsilon h^{-1/\sigma}\), its
remaining radial mask obeys
\[
 \int_0^{2\rho}\min(1,\eta^2)\eta^{-1-\sigma}\,d\eta
       \le C_\sigma\min(1,\rho^{2-\sigma}).
\]
The full physical units give an additional \(h^{-1}\), proving (4).

On a decreasing-width characteristic \(dt=-dh\) and
\(\varepsilon^{-\sigma}=\rho^{-\sigma}/h\). This gives the two
logarithmic integrals in (5), apart from the stated fixed prefactors.
For \(\rho\le1\) the first integrand is at least one, while for
\(\rho\ge1\) the second equals one. Their sum therefore costs at
least the full logarithmic width at the level of these two upper
estimates. The fidelity prefactor itself vanishes in the degenerate
case \(\lambda=\Lambda\). None of this comparison is a lower bound
on a realized physical debit or on the true conditional deficit.

Inputs checked were SBR28 v1, blob 9cebeda3f0951d201b2f6ed53ee7a56c8be97306
and matching audit 84a55a28180ad3febf1032cba2d0e2d95837fa20, NST29 v2
a0fbac212c45452d907074e56c23cd70ff49eb03 for the common plateau, and
PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c for the retained
quadratic production. The unrestricted classical Hölder problem remains open.
