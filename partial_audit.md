# Partial audit of elementary reductions and probes

This is an audit of auxiliary claims only. It is not a whole-proof audit and does not establish or refute the target estimate.

**CANDIDATE_VERSION:** ER1–ER3 in `extremal_reduction.md`, Git blob hash `7e2fd2691c69902a83d580e20c1d26a18b3b8de1`; CP1–CP3 in `counterexample_probe.md`, initially read at blob version `f7c323bdaa6c9e7f65ded8f8340a086492f75d47`. The latter file was subsequently extended to blob `740c8552eccbf527317265c9b411581c98bd15b2`; the new CP4–CP5 are outside this audit's verdict.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate LLM worker `/root/partial_audit`, using inherited conversation context and directly reading the complete procedure, exact target, and the two proof files. The calculations below were reconstructed in this worker. This was not a fresh-context review, expert review, or formal verification. Observed review timestamp: 2026-10-23T12:19:14Z.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked CP1's source bound and exponent restriction; CP2's transport and collision signs; CP3's transpose-cancellation integral; ER1's symmetric integral, extremal bounds, and converse kernel selection; ER2's rescaling; ER3's smooth cancellation family. No general kinetic oscillation lemma, source theorem, stochastic argument, or full Hölder estimate was audited.

**VERDICT: NO_GAP_FOUND** in the enumerated auxiliary mathematical claims with the regularity and parameter scopes stated in their proofs. Two wording qualifications appear below. This verdict cannot support a `PROVED` or `DISPROVED` label for the full research target.

## MOST_FRAGILE_STEP_RECONSTRUCTED: CP1 forcing remains uniformly bounded

Let \(a=2s\), \(\delta=\varepsilon^{1/(1+a)}\), and \(A=\delta^a\). Then
\[
A\delta^{-a}=1,\qquad A\delta/\varepsilon=1.
\]
For \(f_\varepsilon=A\phi(x/\varepsilon)\psi(v/\delta)\), direct differentiation and changing the integration variable \(w=\delta z\) give
\[
Tf_\varepsilon=(v/\delta)\cdot\nabla\phi(x/\varepsilon)\psi(v/\delta),
\qquad
L f_\varepsilon=\lambda\phi(x/\varepsilon)(L_0\psi)(v/\delta).
\]
The first expression is uniformly bounded because \(y\psi(y)\) is bounded. The second is uniformly bounded because the small-jump radial integral is bounded by a constant times \(\int_0^1 r^{1-a}\,dr\), while the large-jump integral is bounded by a constant times \(\int_1^\infty r^{-1-a}\,dr\). Both are finite for every \(0<a<2\). Thus defining \(h=Tf-Lf\) produces a smooth admissible classical solution with bounded source, without an existence theorem.

At the two interior points differing only by \(\varepsilon e_1\) in position, the value difference is \(A=\varepsilon^{a/(1+a)}\), so the Euclidean Hölder quotient is \(\varepsilon^{a/(1+a)-\alpha}\). The right side of the requested estimate stays bounded uniformly in \(\varepsilon\). This indeed disproves every proposed exponent \(\alpha>a/(1+a)\), for every fixed admissible tuple of parameters. It says nothing against the permitted smaller positive exponents. The quantifier restriction is explicit and correct.

## ER1 converse reconstruction

With \(m=\mathcal M^-f\), \(M=\mathcal M^+f\), the assumptions imply \(m\le M\) and
\[
Tf\in[m-H,M+H].
\]
Projection \(q\) onto \([m,M]\) therefore satisfies \(|Tf-q|\le H\). For \(M>m\), \(\theta=(q-m)/(M-m)\in[0,1]\). The two endpoint kernels assign the lower or upper allowed coefficient according to the sign of the centered second difference and consequently realize exactly \(m\) and \(M\). Their convex combination realizes \(q\). The sign is even in the increment, so the selected kernel is increment-even. Its coefficient is measurable in all relevant variables and lies in \([\lambda,\Lambda]\).

If \(M=m\), including the case \(\lambda=\Lambda\), choosing the lower endpoint kernel realizes the common value. There is no division by zero. The construction introduces no extra hypothesis on the kernel and its source satisfies the required uniform bound. The stated equivalence is properly restricted to bounded smooth functions with the asserted absolute second-difference integrability; it does not silently resolve a weaker interpretation of “classical.”

## Other reconstructed calculations

- **CP2:** For \(\theta=k\cdot x-tk\cdot v\), \(T\theta=-k\cdot v+v\cdot k=0\). If \(B(t)=\exp[-c|k|^{2s}t^{1+2s}/(1+2s)]\), then \(B'=-c|tk|^{2s}B\). The velocity Fourier multiplier of the stable kernel is exactly \(-c|tk|^{2s}\). Hence \(T(B\cos\theta)=L(B\cos\theta)\), with the correct sign.
- **CP3:** For fixed \(v>0\), the coefficient difference vanishes for \(v'>0\), and \(\int_{-\infty}^0(v-v')^{-1-2s}\,dv'=v^{-2s}/(2s)\). Absolute convergence holds at each such \(v\); divergence occurs only in the limit \(v\downarrow0\). This is a kernel obstruction, not a solution counterexample.
- **ER2:** The transport chain rule yields \(r^{2s}(\partial_t+(v_0+ru)\cdot\nabla_x)f\). Multiplying the original collision integral by \(r^{2s}\) and using \(dv'=r^ddu'\) gives the displayed \(r^{d+2s}\) kernel factor. Ellipticity and evenness are preserved exactly. Source normalization gives \(r^{2s}H/A\).
- **ER3:** At \(v=0\), the coefficient difference is \(\varepsilon(1-\cos(nv'_1))\ge0\). The substitution \(w=nv'\) gives the factor \(n^{2s}\). Near zero the integrand is controlled by \(|w|^{2-d-2s}\), and at infinity by \(2|w|^{-d-2s}\). The integral is finite and strictly positive, so the cancellation constant cannot be uniform as \(n\to\infty\).

## ISSUES: precision qualifications, without effect on the auxiliary conclusions

1. **CP2, wording “smooth” on the time interval:** The displayed solution is smooth for \(t>0\) and continuously time-differentiable at \(t=0\). For generic \(s\), the factor \(t^{1+2s}\) is not infinitely differentiable at zero. The target equation is imposed for \(t>0\), so this does not affect admissibility or the damping calculation. Prefer “smooth in \(Q\), bounded on \(D\)” if discussing the closed initial-time boundary.
2. **ER2, wording “can absorb the source only when”:** The exact checked statement is that a general fixed bounded nonzero source normalized with amplitude \(r^\beta\) tends to zero when \(\beta<2s\), stays bounded at equality, and may grow when \(\beta>2s\). A zero source needs no such restriction. The precise scaling formula already in the note is correct; this is a qualification of the inference, not of the formula.

## SOURCE_AND_HYPOTHESIS_CHECKS

No external theorem is needed for these elementary claims. The examples use the allowed full-velocity boundedness, the exact domain's interior points, the permitted range \(0<s<1\), fixed ellipticity parameters, and bounded sources. The transpose-cancellation probes with strict inequality \(\lambda<\Lambda\) are explicitly restricted to that case. Their failure to treat \(\lambda=\Lambda\) is not a defect because they assert only that the general target hypotheses do not imply the extra cancellation property.

The full existence of some \(\alpha>0\) remains unresolved after this audit.
