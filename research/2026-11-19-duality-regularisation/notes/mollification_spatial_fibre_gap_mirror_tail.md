# Spatial fibre gaps and the sharp mirror-clock observation tail

Date: 2026-11-19. Author: kinetic-mollification workstream.
Status: exact anisotropic observation lemma and conditional classifier.
The required general native spatial fibre gap is not asserted.

## 1. Why this direction is reopened

The complete mirror-carrier theorem
`mollification_mirror_clock_exponential_feature_risk.md`,
blob `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd\), was used with its
exact original \(q\)-labels and future inverse-Gramian reweighting.
The complete specialized barrier note
`mollification_velocity_enlarged_barriers_forecast_fibre_gap.md`,
blob `ee167dae433c3a9e5faa803e038b65f3ae69fb4b\), was reopened.
Its independent audit is
`66790887808d98cc288a5818684f2d5518df8086\).

The new reason to revisit that geometric branch is exact: after the
invertible full-phase forecast shear is undone, BOTH the actual current
velocity increment and its unspent-current Gaussian copy are purely
vertical. They do not perturb the original \(X\). A classifier based on
a proved separation of the original spatial projections therefore has
a better noise scale than the generic full-phase classifier.

## 2. Exact spatial tail under inverse-Gramian weighting

Retain \(a=\sigma/2\), \(D_r=(rI,I)^T\), \(M_r(x,v)=(x+rv,v)\), and
\[
 \Sigma_r=\int_0^r\binom{-uI}{I}(-uI,I)\,dS_{t+u},\qquad
 \widehat\Sigma=A_r^{-1}\Sigma_rA_r^{-T},\qquad
 L=\|E_v^T\widehat\Sigma^{-1}E_v\|.
\]
The normalized mirror measure on future clock, current-size parameter
\(u_*\), and fraction \(s\) is proportional to
\[
 L^a\,d{\mathbb P}_{\rm future}\,
       \frac{u_*^{-a}}{1+(1-s)u_*}\,du_*\,ds.                 \tag{X1}
\]
The notation \(u_*\) is a mark variable, distinct from the future
physical-time integration variable in \(\Sigma_r\).

After \(M_r^{-1}\), the original spatial observation is exactly
\[
          X_{\rm obs}=X+N_X,\qquad
 N_X\mid S\sim N\!\left(0,\,2b\int_0^r u^2\,dS_{t+u}\,I\right). \tag{X2}
\]
It is independent of the current mark and fraction conditionally on
the future clock. In particular the current \(q\), including all its
large values, has not been truncated or frozen.

For every \(b>0,r>0,\delta>0\), under the normalized carrier (X1),
\[
 {\mathbb P}_{\rm mir}(|N_X|>\delta)
     \leq C\min\{1,\ b^a r^{1+\sigma}\delta^{-\sigma}\}.       \tag{X3}
\]
The constant is structural. Unlike a moment bound with \(p<\sigma\),
this is the exact stable tail order.

### Proof retaining the inverse-Gramian weight

Independently mark each future Poisson clock atom with one of two
equiprobable auxiliary colours. This is a proof decomposition of the
SAME future clock, not a replacement original process:
\[
 S=S^{(0)}+S^{(1)},\qquad
 \widehat\Sigma=\widehat\Sigma_0+\widehat\Sigma_1.
\]
The two clocks are independent stable clocks of half intensity.
Both normalized matrices are positive definite almost surely.
By inverse matrix monotonicity,
\[
 L(\widehat\Sigma_0+\widehat\Sigma_1)
                       \leq L(\widehat\Sigma_i),\quad i=0,1. \tag{X4}
\]
All positive moments of each \(L(\widehat\Sigma_i)\) are finite by
the two-separated-interval proof in H9 of the earlier source.

Conditional on these clocks, split the Gaussian spatial noise as
\(N_X=N_0+N_1\), with independent covariance contributions from the
two clocks. This has precisely the conditional law (X2). For the
event involving \(N_0\), use the INDEPENDENT other clock to bound
the weight:
\[
 \begin{split}
 {\mathbb E}[L(\widehat\Sigma)^a1_{\{|N_0|>\delta/2\}}]
 &\leq {\mathbb E}[L(\widehat\Sigma_1)^a
                          1_{\{|N_0|>\delta/2\}}]\\
 &= {\mathbb E}L(\widehat\Sigma_1)^a\,
                      {\mathbb P}(|N_0|>\delta/2).            \tag{X5}
 \end{split}
\]
Swap 0 and 1 for the other event.

Each marginal \(N_i\) is an isotropic symmetric \(\sigma\)-stable
vector with characteristic exponent a structural multiple of
\[
       b^a|\xi|^\sigma\int_0^r u^\sigma\,du
                      =\frac{b^a r^{1+\sigma}}{1+\sigma}
                           |\xi|^\sigma.                    \tag{X6}
\]
Its tail at threshold \(\delta/2\) is bounded by
\(C\min(1,b^a r^{1+\sigma}\delta^{-\sigma})\).
This estimate follows directly by splitting its stable Lévy process
into large jumps and the centred small-jump martingale, then applying
the Poisson bound and the small-jump second-moment inequality.
It holds for every \(0<\sigma<2\).

Use \(\{|N_0+N_1|>\delta\}\) contained in the union of the two events,
apply (X5), and divide by the finite positive normalization
\({\mathbb E}L(\widehat\Sigma)^a\). The \(u_*,s\) measure in (X1)
integrates to a constant and does not enter (X2). This proves (X3).

The bounded original source-row reweighting changes only the
structural constant when the bound is used for the original incoming
populations. No coefficient is resampled after revealing the clock.

## 3. Conditional spatial classifier

Let \(H_i(t,x,v)\geq0\) be the two original native heights and
\(g_i=e^{-\tau H_i}\), \(\tau>0\). The two original incoming
populations can be different actual laws; their total finite
birth/time-weighted mass is at most \(\overline M\).
For each logarithmic scale \(z\), suppose one has PROVED that the
spatial projections of the two low-height sets obey
\[
 \begin{split}
 {\cal A}_i(t,z)
    &=\{x:\text{there exists an original allowed }v
                          \text{ with }H_i(t,x,v)\leq H(z)\},\\
 \operatorname{dist}({\cal A}_0(t,z),{\cal A}_1(t,z))
    &\geq\Delta_X(z)>0.                                     \tag{X7}
 \end{split}
\]
Sets are restricted to the original source-valid box if required.
This is the exact additional fibre-gap premise. A full-phase distance
between low sets does NOT imply (X7).

At \(r=e^{-\sigma z}\), classify \(X_{\rm obs}\) by the nearest
spatial low set. Outside its own low set, population \(i\) has feature
weight at most \(e^{-\tau H(z)}\). Inside it, an incorrect classification
requires \(|N_X|\geq\Delta_X(z)/2\). Formula (X3) therefore proves
\[
 {\cal R}^g_{\rm mir}(z)
 \leq C\overline M\left[
    e^{-\tau H(z)}
       +\min\{1,\ b^a r^{1+\sigma}\Delta_X(z)^{-\sigma}\}
                         \right].                           \tag{X8}
\]
The bound applies to either Brier or squared-Brier risk.
It retains all original velocity receivers even though the classifier
uses the original spatial projection.

For example, if
\[
 H(z)\geq h_*z,\qquad
 \Delta_X(z)\geq\delta_*e^{-\gamma_X z},
                   \qquad \gamma_X<1+\sigma,                \tag{X9}
\]
then the two exponential rates in \(z\) are
\[
       \tau h_*,\qquad \sigma(1+\sigma-\gamma_X).             \tag{X10}
\]
The mirror measure contributes the SAME outer factor \(Cb^{-1}dr/r\).
Thus its observation-noise contribution to the integrated risk-log
bound has a factor \(b^{a-1}\delta_*^{-\sigma}\), an exponential
\(e^{-\sigma(1+\sigma-\gamma_X)z_0}\), and only the corresponding
linear logarithmic factor. In terms of the upper lag
\(R=e^{-\sigma z_0}\), its power is exactly
\[
                         R^{\,1+\sigma-\gamma_X}.            \tag{X11}
\]
This may exceed one; the generic full-phase noise certificate did not
have this property. The feature-tail term and all source/coherent
replacement errors are still present.

## 4. What the existing enlarged-velocity barrier actually supplies

The audited barrier source ee167 applies to the SPECIALIZED native
birth pair \((0,0),(e,0)\), \(|e|=1\), with equal anchor velocities.
It does not reduce a general bad pair to this configuration.

For its heights \(H_i=g_i^L\), set the forecast coefficient \(c=0\);
then the forecast is the ORIGINAL \(X\). Its all-point finite-alpha
gap is
\[
 H_0(z^0)+H_1(z^1)
    \geq\frac{1-\varepsilon_{L,\eta}^{\alpha}}{\alpha}
                                      -2c_\delta,\qquad
 \varepsilon_{L,\eta}=2/L+\eta^{1/(1+\sigma)},                 \tag{X12}
\]
whenever \(|x^0-x^1|\leq\eta\).
Thus, at every FIXED height \(H\), one sufficient choice is
\[
 L\geq8e^{\,2H+2c_\delta+2},\qquad
 \eta=4^{-(1+\sigma)}
           e^{-(1+\sigma)(2H+2c_\delta+2)}.                  \tag{X13}
\]
Then \(\log(1/\varepsilon_{L,\eta})>
2H+2c_\delta+1\), and at sufficiently small fixed \(\alpha\),
two opposite points of heights at most \(H\) cannot have spatial
distance at most \(\eta\). This is a genuine instance of (X7),
uniform over their original velocities.

At a FIXED \(L\), however, this certificate only covers heights
\[
           H\leq \tfrac12\log(L/8)-c_\delta-1.                \tag{X14}
\]
To use \(H(z)=h_*z\) all the way to a growing upper width \(Z\),
(X13) requires \(L\) at least exponential in \(Z\).
The complete normalized original source certificate from ee167 is
\[
                         S_L\leq C_\delta L^\sigma.          \tag{X15}
\]
It is a genuine barrier source, not a classical residual that vanishes.
Hence substituting a growing \(L\) into this branch requires retaining
that exponentially large source certificate.

Alternatively, fixed \(L\) and a fixed \(H\) yield the sharper spatial
noise term in (X8), but leave a feature error \(e^{-\tau H}\).
Integrated through width \(Z\), this contributes a multiple of
\(Z e^{-\tau H}\) and its entropy logarithm. Making \(\tau\) depend
on \(Z\) also changes the original feature source and the coarse
coherent height penalty. Those changes are not free.

## 5. Exact continuation point

The useful new lemma is (X3): the spatial noise retains its sharp
\(r^{1+\sigma}\) stable tail even under the actual inverse-Gramian
mirror weighting. The two independent half-clocks are used only to
prove that weighted tail; the original law, original radial row, and
all original current marks are preserved.

A complete application now needs either a general native spatial
fibre gap of the quantitative form (X9), or a source-compatible way
to use the specialized finite-height gap (X12). It must then compare
the resulting history term with the SAME coarse common component,
the real coherent source cost, and every signed rectangle face.
No general bad-pair reduction or strict source/coarse comparison is
proved in this note.
