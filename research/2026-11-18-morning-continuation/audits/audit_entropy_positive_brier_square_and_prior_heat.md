# Independent review of the positive Brier square and prior heat

Reviewed 18 November 2026 against PBS29 v1, Git blob
**208b71a3c871059dfeadddb36c26dec525af736c**. Verdict
**NO_GAP_FOUND** for (2)–(7) for the stated original, bounded Lévy
rows and actual conservative flow, with each true loss retained when a
killed balance is used. [Source](../notes/native_positive_brier_square_and_prior_heat.md)

## Exact mark pairing and the gain of a second posterior factor

Write \(b=e^ap_1\), \(P=x+b\) and \(d=u'-u\) for a shift in one
physical block. The two tilted Brier gradients are \(u^2,(1-u)^2\).
The directed first variation at this mark is consequently
\[
 A_0 x(2ud+d^2)+A_1 b(-2(1-u)d+d^2)
     =APd^2-2Wd,\quad W=PU(A_1-A_0).
\]
Reflect the increment at its own sender and translate the phase
variable on a symmetric finite annulus. Averaging the two expressions
gives \((AP+A'P')d^2/2+(W'-W)d\), including the whole receiving
measure. For \(Q=AP+A'P'>0\), the difference between this integrand
and \(Qd^2/4-(W'-W)^2/Q\) is
\((\sqrt{Q}d/2+(W'-W)/\sqrt{Q})^2\). The retained quadratic term
thus has the coefficient \(1/4\) before its two-sided normalization.

At a fixed original increment subtract a single common lower value of
its latent sender multiplier. One may take its essential infimum with
respect to the sum of the two source measures. The resulting numerator
for either color is a nonnegative convolution, and its observed
coefficient is in \([0,R]\). The log translation estimate (1) for its
kernel and for the denominator gives a change bounded by \(C_L R\eta\)
for \(\eta\le1\). The same conclusion holds for a zero numerator by
direct comparison. Also \(\log(PU)=\log x+\log b-\log P\) changes by
at most \(3L\eta\). This proves
\(|W'-W|\le C_L R\eta PU\). The common offset cancels identically in
\(A_1-A_0\). Dividing its square by \(Q\ge\ell P\) gives the inner
bound with \(P U^2=T_aU\).

For an outer increment, Cauchy with weights \(P,P'\) gives
\[
 (W'-W)^2\le R^2(P+P')\{PU^2+P'(U')^2\}.
\]
The denominator is at least \(\ell(P+P')\). After phase translation
the two outer terms have equal integrals. The integrals of
\(\eta^2\) on the core and one on the tail cost \(C_{d,\sigma}/h\)
in total. No outer receiver ratio is needed. Separately, for finiteness
of the positive \(Qd^2\) term, use the actual bounded physical upper
rate, \(|d|\le C_L\eta\) on the core and \(|d|\le1\) on outer marks.
An abstract extension with arbitrary mark-dependent common baselines
would need the corresponding Lévy integrability. The adverse bound
itself uses \(R^2/\ell\), so it vanishes identically at zero contrast.

Since \(Q\ge\ell(P+P')\), symmetry gives the retained coefficient
\(\ell/2\) times \(\iint P(\delta u)^2\) on each axis, exactly as
normalized in (4). The two FRA oblique physical productions have
coefficients at least their auxiliary coefficients. Applying the
fixed-floor flowed balance, then summing the physical block axes,
therefore proves (4). For another observer, (1) proves the spatial
estimate. A comparison in time additionally uses its actual compatible
horizon balance and a justified positive-floor first variation, as
specified in the source.

## Differentiating and mixing the prior

At fixed positive densities \(T_a=xu\) and
\[
 \partial_a T_a=xU,\qquad
 \partial_{aa}T_a=xU(1-2u),\qquad
 (\partial_a-\partial_{aa})T_a=2T_aU .
\]
The prior derivatives are dominated by an integrable multiple of \(x\).
Thus replacing the adverse term in (4) by the prior derivative gives
(6) with the factor \(1/2\) and the displayed drift. The weights and
marked coefficients continue to come from the same original physical
colors at every deterministic tilt.

For \(0<\theta<1\), substituting \(v=e^ap_1/x\) gives the coefficient
\(c_\theta=\int_0^\infty v^{-\theta}/(1+v)\,dv\) in the positive
transform of \(T_a\). The boundary terms in the two integrations by
parts vanish: for a fixed positive pair, \(T_a,\partial_aT_a=O(e^a)\)
as \(a\to-\infty\), while both stay bounded as \(a\to+\infty\).
This gives \(\frac12\theta(1-\theta)c_\theta\) exactly for the
\(T_aU\) transform. Compact physical weak tests and positivity justify
passing through the prior integral. A decreasing-width characteristic
then accumulates \(C_LkR^2\theta(1-\theta)\log(H/h_0)/(2\ell)\)
under the stated continuity hypotheses.

For TBC's finite mixture, \(T_aU\le\partial_aT_a\). Integration by
parts on \([-m,m]\) leaves the regular upper boundary \(e^{-\theta m}T_m\)
and the nonpositive lower boundary \(-e^{\theta m}T_{-m}\), plus
\(\theta\) times the regular integral. This costs at most
\(\theta c_\theta H_{\theta,m}\). The separately retained upper
atom costs at most \(e^{-\theta m}\partial_aT_m/\theta\), which is
bounded by \(c_\theta\partial_m H_{\theta,m}\) since the additional
lower-endpoint term in that derivative is positive. This proves (7).
True physical sinks require their own gradient pairings and finite
atom secants. The uncensored power can have unbounded original-coordinate
slopes. The moving-censor comparison must still pay its endpoint slope
and actual receipts.

Inputs checked at these use points were BRC28 v1
(ea7e5c9007b96aa5216c747a94e20e286222abe1, matching audit
91800df81c7a70cc0e01a22c98bc671728cacfcf), SKR28 v2
(d6d1362764f835a282ded962c6af64925e17fe31), and TBC29 v2
(5c0f2fe296957d756381e9d19f37266c2c11f01a, matching audit
a78b6c1b340de12d27336cfe7a87c47cc455f3fb). The unrestricted
classical Hölder estimate remains open.
