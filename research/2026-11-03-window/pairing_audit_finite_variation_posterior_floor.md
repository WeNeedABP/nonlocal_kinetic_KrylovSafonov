# Independent audit of finite-variation population posterior floors

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Verdict: **NO_GAP_FOUND in the stated actual-path finite-variation scope.**

Read the complete candidate
`alternative_finite_variation_population_posterior_floor.md`,
blob `dde604b3f6f689288620290986fb1481f161f917`.
The actual WPD forcing window and RDP recent-death arguments were
independently reconstructed previously, including the FULL
lower-row requirement and all original-future conventions.

## FQA1. The moving-weight inequality is exact

At the beginning \(s=t-h_r\) of a genuine forcing window,
the adapted \(W_s\) is known. The conditional WPD inequality
may therefore be multiplied by \(W_s\). For an unbounded
integrable weight, first use \(W_s\wedge n\) and then monotone
convergence. The terminal test \(f_t=w(V_t)g_\ell(y-X_t)\)
is bounded at fixed scale. No future weight is inserted into
the conditional generator.

With \(W_t=W_s+A_{s,t}-D_{s,t}\), \(J_t\) the terminal tail
indicator, and \(0<a_r\le1\), the pointwise positive decomposition
gives exactly
\[
 \begin{split}
 E[W_t f_tJ_t]
 &\ge E[W_s f_tJ_t]-E[D_{s,t}f_t]\\
 &\ge a_rE[W_t f_t]
       -a_rE[A_{s,t}f_t]
       -(1-a_r)E[D_{s,t}f_t].
 \end{split}
\]
Replacing \(1-a_r\) by one enlarges only the negative error.
In particular the birth term really has its additional factor
\(a_r\). This sign and coefficient are not inferred from an
informal changed-row interpretation.

Both increasing processes are evaluated on the continuing
ORIGINAL path. Their terminal state in the observation is
the actual terminal state, regardless of the time at which
the weight changed.

## FQA2. Window integration gives the stated different powers

Each positive or negative variation increment can enter
terminal windows for a total time length at most \(h_r\).
Normalization of the spatial copy and \(w\le1\) therefore give
the two exact bounds \(h_r E A_T\) and \(h_r E D_T\).
Tonelli handles continuous, singular and jump variation
equally, including simultaneous source/death events.

The tail coefficient is \(a_r=c\ell r^{-1-\sigma}\), and
\(h_r=\epsilon\ell/r\). After clipped-square layer cake,
the death error is \(C\ell E D_T\), while the birth error is
\[
 C\ell^2 E A_T
       \int_{\ell^{1/(1+\sigma)}}^{r_*}r^{-1-\sigma}\,dr
 \le C\ell^{(2+\sigma)/(1+\sigma)} E A_T .
\]
The powers in FVP2 and all three ratios in FVP8 follow.
The source/weight oscillation rate has no further price:
its actual expected variation is already present.

The measurable robust-loss infimum and the finite weighted
second moment are justified exactly as in RDP. Thus the
exceptional weighted-output-mass and covariance conclusions
follow in the full stated dimension and order range.

## FQA3. The stopped BCM variation is the genuine one

For \(W_t=1_{\{t<\tau\}}W_{\rm mix,\eta}(t)\), the pathwise
birth process is the sum of actual sources with \(s<\tau\),
each of size \(1/\nu\). The continuous downward variation is
\(\int H_s Z_\eta(s)\,ds\).

At the death itself, the NET surviving-weight jump is
\(-W_{\rm mix,\eta}(\tau-)\). If that same original source
causes death, its newborn contribution is canceled by killing
and contributes no surviving birth. The remaining phase in
the corresponding population equation is still the TRUE
POSTphase, as in RFC/KCT. The variation identity uses the
PREweight and does not count that canceled newborn twice.

An initial death is represented by \(W_0=0\). The displayed
processes start at zero and do not add an initial death a
second time. The exact pathwise balance and \(W_T\ge0\)
then give
\[
 E A_T\le T,\qquad
 E D_T=E W_0+E A_T-E W_T\le1+T.
\]
These are uniform in age and source rate. For an immutable
initial color, constant predictable compensation gives the
same bounds multiplied by its initial mass. No independence
of the future count from that color is assumed.

## FQA4. Scope of the improvement

For \(\sigma\ge1\), both exceptional-mass ratios tend to zero
as the copy shrinks, uniformly in the BCM age. This removes
SMP's residual \(O(\eta T)\) term in that regime. At
\(\sigma<1\), the genuine death variation still costs order
one after normalization by the floor; the candidate explicitly
retains SMP/RDP when their smaller actual death probabilities
are useful.

The theorem concerns a nonnegative ADAPTED finite-variation
weight on the unchanged original law. It does not apply merely
because a phase population has a finite distributional source,
nor to an arbitrary nonlinear posterior weight without such a
pathwise decomposition. It proves no inverse-density estimate,
nonlinear transport product, or EWR heat cancellation.

Within this exact scope, the birth/death powers and the
stopped-BCM application are completely reconstructed.
