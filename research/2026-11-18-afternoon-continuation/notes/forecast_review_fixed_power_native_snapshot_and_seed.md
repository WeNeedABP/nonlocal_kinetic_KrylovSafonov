# Independent audit of FOS30 v2: native clock and actual rare seed

**18 November 2026.** Source audited: FOS30 v2,
\`351964023851c6467663191f91c52c91f5a537a5\`,
\`notes/communication_fixed_power_common_field_native_snapshot.md\`.

**Verdict: NO_GAP_FOUND in the declared snapshot counter-calibration.**
I checked the complete fixed-power native current, its exact selected-row
clock, the full stable-mark normalization, and the actual RPG-seed
extension. I also checked that the global ratio estimates used by those
steps have the stated log-Lipschitz/Gaussian proof. This is not an audit
of a future solution or an attained initial-ensemble law: neither is
claimed by the source.

## 1. The normalized clock and first-order sign

Here the common exponential scale is \(\delta=c\alpha\), while
\(Y_1=G\alpha+(c\alpha/p)(a-f)\). Thus
\[
 K_1=\frac{\lambda c\alpha}{4p}A_f,\qquad
 \frac p\delta BK_1=\frac\lambda4 BA_f.
\]
This convention is different from AOC's original placement of \(p\)
in the exponential scale, but produces exactly the same complete
normalized current.

The actual jump ratio is \(e^{\Delta f/p}\); hence the incoming term
combines with the original sending exponential to give the true
receiving \(B(v+w)\). Its tangent is \(-B L_{q_1}f\).
Adding the positive clock gives exactly (8), because
\[
 L_{q_1}f-L_{k^*}f=\frac\lambda4 A_f .
\]
No inequality replaces the receiver or the comparison row.

For \(f=a\cos v\), the first Gaussian convolution and the actual
backprojection each contribute \(e^{-p\tau/2}\). Therefore
\[
 B=1-a+\frac ap[1-(1-p)e^{-p\tau}]\cos v+O_{C^2}(a^2).
\]
The three first-order pieces of the current are respectively
\[
 \frac{\Lambda a}4[1-(1-p)e^{-p\tau}]\!\int A_{\cos},
 \qquad-\frac{\Lambda a}4\!\int A_{\cos},
 \qquad+\frac{\lambda a}4\!\int A_{\cos}.
\]
Their sum is (10). The fixed tuple \(p=1/4,\lambda=1,\Lambda=4\),
\(\tau\le1\) gives a strict negative margin. Small-mark pairing and
bounded large-mark remainders make the \(O(a^2)\) error uniform for
the full stable integral.

## 2. Common field, selector, and full-mark passage

On the actual color-1 plateau,
\(\delta_w^2W=(c\alpha/p)\delta_w^2f(\kappa v)\).
Thus the displayed smooth selector converges to the row used above;
the exact selected height clock differs from \(\lambda A_W/4\)
only by \(O(\alpha^2)\), which is \(O(\alpha)\) after exponential
normalization. On the color-0 plateau all velocity second differences
vanish. Velocity marks keep the spatial coordinate, so these facts
hold at every true receiver, including large marks.

The global modulus construction is valid for each fixed \(\kappa\)
and sufficiently small \(\alpha\). Its ordinary Lipschitz bound implies
the stated kinetic upper modulus with \(G_\kappa=O(\log\kappa)\).
The material jet realizes the original comparison equation at the
chosen time only; the source consistently does not extend it to a
future solution.

The positive Student/barrier envelope has bounded logarithmic
derivatives. Conditional Gaussian spatial smoothing at scale
\(\kappa^{-1}\), a bounded periodic primitive of \(A_i-1\), and
\(\epsilon=\kappa^{-3}\) give a uniform relative stripe error.
Gaussian differentiation followed by the corresponding
\(\kappa^{-1}\) rescaling gives the two velocity derivative bounds.
These estimates justify global boundedness above and below of the
actual likelihood ratios and duals.

After \(w=z/\kappa\), the integrated paired current is bounded near
zero by \(Cz^2\). At large rescaled marks, the receiver is bounded
and the exact barrier tangent grows at most \(C(1+|z|^\beta)\).
Thus (28) is an integrable full-mark majorant, since
\(\beta<\sigma<2\). The barrier/source remainder is \(O(Z_\kappa)\),
rather than \(O(Z_\kappa\kappa^\sigma)\), and disappears in (29).
This verifies the ordered classical-selector and frequency limits
without an infinite incoming-current subtraction.

## 3. Actual rare-seed extension

The inequality \(cQ_0^0\le Q_1^0\le CQ_0^0\) is preserved exactly by
any common positive convolution, in particular by the genuine RPG
accumulated seed. Therefore the actual seeded duals retain uniform
bounds independent of seed mass.

The pure-Gaussian estimates imply
\(|D Q_i^0|+|D^2 Q_i^0|\le C_\kappa Q_i^0\) globally.
Positive convolution preserves these relative bounds. Quotient and
power differentiation then bound the first two derivatives of the
actual duals uniformly in the seed parameter. The seed convergence
in probability, uniformly on the compact age band, gives local
\(C^2\) convergence of the likelihoods and dual backprojections.
The global derivative bounds and the same full-mark majorant permit
integration against the finite, noncompact Euclidean priors.

This establishes (33) at fixed already chosen \(\alpha,\kappa\).
The risks converge as well. Fresh auxiliary Poisson production is
nonnegative, and RSD's separate accumulated-seed transport tends to
zero on this fixed positive age band. The strict negative current
therefore survives the actual observation law; it is not a pure
Gaussian tail artifact.

## 4. Scope of the common-row corollary

Every used color-0 and color-1 plateau stays entirely on its own
branch of the fold. The common folded selector consequently agrees
with the own-tag selectors on every used sender/receiver edge, and
the material trace and clock agree there too. A smooth concave fold
matching those branches changes none of these actual snapshot
quantities.

The snapshot priors are prescribed, disjoint spatial populations.
The field is not supplied with the required original two-anchor
contact and full-future equation, and those priors are not proved
to arise from the authorized initial ensembles. Consequently FOS30
rules out the proposed instantaneous inference from its listed
snapshot hypotheses. It does not refute the physical-time integrated
OMC/FAL moderate-risk obligation or the exact repository target.
