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

## Conditional bridge audit: NB1–NB2

**CANDIDATE_VERSION:** `nonlocal_bridge.md`, blob hash `9a4e7b6a228060c55713b2c7aeb7f49e6f89d6e4`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** The same separate worker `/root/partial_audit`, directly reading the full new note and reconstructing its comparison argument, clipping error, induction, and domain geometry. This is an additional inherited-context LLM review, not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** NB1's additional uniform-fiber-abundance lemma and NB2's implication `OS implies the target estimate`. The premise OS itself is unproved and is not certified by this audit. No missing transfer from spacetime measure to fiber abundance is supplied here.

**VERDICT: NO_GAP_FOUND** in NB1 as a pointwise auxiliary comparison and in NB2 as a conditional implication, provided OS uses the same interior classical-solution and essential \(L^\infty\) source conventions as the target. In particular, this verdict does not assert OS or the target.

### NB1 reconstruction

For the fixed smooth cutoff \(b\), increment symmetry bounds \(L_Kb\) uniformly using the integrable radial powers \(r^{1-2s}\) and \(r^{-1-2s}\). Thus \(w=\kappa tb\) satisfies \(Yw-L_Kw\le\kappa C_b\) for \(T\le1\).

If \(q=g-w\) is negative somewhere, its negative minimum over a preceding compact time interval and the cutoff support occurs at positive time and interior \((x,v)\). Even if continuity at time zero is not included in the phrase “classical in the equation region,” the bound \(q\ge-\kappa t\) prevents a strictly negative minimum from escaping to time zero. At a time endpoint the left time derivative is nonpositive; at an interior time it is zero. Spatial derivatives vanish. Consequently \(Yq\le0\).

The minimum is global in velocity for that \((t,x)\), since outside the cutoff support \(q=g\ge0\). For \(v'\in E_{t,x}\),
\[
q(v')-q(v)\ge1-\kappa T\ge1/2.
\]
Both velocities belong to \(B_1\), so \(|v'-v|<2\) and
\[
L_Kq\ge\lambda 2^{-d-2s-1}|E_{t,x}|\ge c_0\mu.
\]
Since the integrand is otherwise nonnegative, discarding other velocities is legitimate. The choice of \(\kappa\) gives \(\kappa C_b\le c_0\mu/4\), yielding \(-H\le-3c_0\mu/4\), a contradiction to \(H\le c_0\mu/4\). No transpose cancellation, averaging over the receiving velocity, or unproved propagation fact enters this comparison.

### NB2 reconstruction: envelope and clipping sign

The nested interval property gives \(|m_j-m_k|\le a_j-a_k\) for \(j\le k\). A point on the \(k\)-scale time-space projection whose original velocity lies inside the \(j\)-scale ball therefore obeys
\[
|u_0-m_k|\le a_j+(a_j-a_k)=2a_j-a_k.
\]
Selecting \(j\) by its velocity annulus gives the displayed envelope
\[
|u_k(t,x,v)|\le2r^{-\beta}\max(1,|v|)^\beta-1.
\]
For original velocities outside the initial ball, \(|u_0|\le1\) and \(|m_k|\le1-a_k\) give the needed replacement bound. Hence the envelope genuinely controls all velocity tails, rather than only the current cylinder.

Let \(\bar u_k\) be clipping to \([-1,1]\). In \(Q_1\) it is identical to \(u_k\), so at evaluation points \(|v|<1/2\) the new source is
\[
\bar h_k=h_k+L_Ku_k-L_K\bar u_k.
\]
This sign does not affect its absolute bound, but is the correct equation identity. Only \(|v'|>1\) changes. There
\[
|u_k(v')-\bar u_k(v')|\le2(r^{-\beta}|v'|^\beta-1),
\qquad |v'-v|\ge|v'|/2.
\]
The radial integration is exactly
\[
2^{d+2s+1}\Lambda|\mathbb S^{d-1}|
\left(\frac{r^{-\beta}}{2s-\beta}-\frac1{2s}\right)=T(\beta).
\]
It is finite for \(\beta<2s\) and tends to zero as \(\beta\downarrow0\). Thus \(\|\bar h_k\|_\infty\le\epsilon_0\) in \(Q_{1/2}\). Rescaling this cylinder to \(Q_1\) multiplies the source by \(2^{-2s}\), preserves ellipticity, and supplies a globally bounded velocity strip, as OS requires. OS gives contraction on \(Q_{\rho/2}=Q_r\). Since its oscillation is at most \(2\theta\) and its values lie in \([-1,1]\), an interval of length \(2\theta\) contained in \([-1,1]\) can be selected; scaling back preserves interval nesting. The induction closes without assuming a new global bound on the untruncated normalized function.

### NB2 reconstruction: localization and Euclidean exponent

At each target center, \(R\le1/4\) and \(R^{2s}\le1/8\). Hence backward time stays above \(3/8\), velocity stays below \(3/4\), and the spatial displacement is at most
\[
R^{1+2s}+|v_0|R^{2s}\le1/4+1/16<1/2.
\]
All required equation points are strictly inside the original spatial and velocity balls. The full velocity strip remains available because its \((t,x)\) coordinates are independent of velocity. The amplitude \(A=M+2R^{2s}H/\epsilon_0\) makes the initial global bound at most one and source bound at most \(\epsilon_0/2\).

The chosen cylinders are backward cylinders. In particular, their inclusion is uniform when the later point tends to time one; no future interval beyond the target domain is used.

For two points with later center \((t,x,v)\), the earlier point's spatial offset relative to the center's transport line is exactly \(x'-x+(t-t')v\). For Euclidean separation \(\ell\le1\), the three intrinsic radii are bounded by a constant times \(\ell^{1/(1+2s)}\). A slightly larger cylinder puts both points strictly within its velocity and spatial balls, giving exponent \(\alpha=\beta/(1+2s)\). If this radius exceeds the fixed localization radius \(R\), the separation is bounded below by a parameter-dependent positive number, and the trivial difference bound \(2M\) yields the same Hölder estimate with a larger permitted constant. Thus both small and larger pairs are covered.

### ISSUES and precise conditional scope

1. OS's full-velocity bound is not an added target hypothesis: it is supplied initially by the target's bound on \(D\), and at subsequent steps by clipping. Only interior classical regularity is needed of the clipped function; it may fail to be smooth in the exterior velocities where no equation is used.
2. OS should use \(\|h\|_{L^\infty}\le\epsilon_0\), with the same pointwise/a.e. equation convention as the target. If an eventual proof of OS applies only to a stricter source-representative convention, that would require a separate extension. NB1 expressly remains a pointwise lemma and does not make that extension.
3. OS captures the central missing regularity property. It is not asserted to follow from NB1, and the iteration does not prove it. The implication is valid but is not a resolution or evidence that OS is true.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The conditional proof uses only the original kernel bounds, increment symmetry, bounded exterior values, ordinary scaling and comparison, and the explicitly unproved OS premise. No external theorem is applied. All new constants depend on the permitted parameters and on OS's constants, which OS itself requires to have only those same dependencies.
