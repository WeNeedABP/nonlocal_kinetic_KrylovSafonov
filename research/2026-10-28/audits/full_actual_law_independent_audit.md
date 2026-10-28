# Independent audit: high-rate occupations from actual original channels

Date: 27 October 2026.

Reviewed `work/full_actual_law_push.md`, including the improved moment constants, random-age extension, strong-convergence corollary, and cone-child assertions.

## Verdict

**No substantive gap found under the stated fixed-parent, interior-birth hypotheses.** The localized factorial calculation gives the sharper constants

$$

C_p(z)=\sum_{k=1}^p S(p,k)z^{k-p},\qquad C_2(z)=1+z^{-1}.

$$

The weak $L^p$ and fixed-Borel-carrier conclusions are valid. Strong $L^p$ convergence is valid in the many-tags/vanishing-age regime. The cone statements are valid in their separate short persistence regime. None supplies an $o(\varepsilon)$ modulus for a measurable monokinetic field, common occupation between the two colors, or preservation of a Borel graph under a varying-parent blowup.

Two minor clarifications were sent to the author and have been applied: include a marked jump that causes the original exit in the stopped jump measure (its child length is zero), and replace the informal claim that paths “forget” their initial sector by the precise absence of a proved sector-direction estimate in the many-tags regime. The identified formula typo was also corrected. The audit scope includes the final sharp Touchard constants, random-age formula, strong-$L^p$ corollary, and the hazard upper bound in Section 6 below.

## 1. Exact localized factorial constants

Conditional Jensen under the finite path-time occupation measure gives

$$

\int w^p\,d\mu\le(q\ell)^{-p}E\int_0^\tau e^{-q_0t}W(t)^pdt.

$$

For the falling factorial of order $k$, anchor the earliest birth $s$. At receiving age $a\le\ell$, the conditional expected number of increasing future $(k-1)$-tuples is at most $(qa)^{k-1}/(k-1)!$. This uses only the predictable rate bound; it does not require a Poisson conditional law or independent continuation. The receiving discount is at most the birth discount. Therefore

$$

E\int e^{-q_0t}(W(t))_kdt
\le k!\int_0^\ell\frac{(qa)^{k-1}}{(k-1)!}da
\,q\mu(B)
=(q\ell)^k\mu(B).

$$

Expanding the ordinary power with Stirling numbers gives the stated constants. Keeping the age integral is essential: bounding each tuple's life merely by $\ell$ introduces an unnecessary factor $k$. This calculation is an integrated spacetime estimate. The analogous localized pointwise-in-receiving-time bound need not have the same constant.

The factor $\mu(B)$ is real, so simultaneous normalization of the parent and children by that birth mass preserves the relative budget. It does not by itself make the normalized parents locally tight when the birth sets shrink.

## 2. Random age weights

For $h\ge0$ in $L^1\cap L^2$, the diagonal shot-noise term is bounded by $q\mu(B)\int h^2$. After anchoring the earlier birth, the cross term is bounded using

$$

2\int_0^\infty h(a)\int_0^a h(a-r)dr\,da=\left(\int h\right)^2.

$$

This proves the random-age bound with constant $1+\int h^2/(qH^2)$. Nonnegativity allows every stopping/end-time restriction to be dropped in the upper estimate. The Cauchy–Schwarz comparison for weights supported in a fixed age window is correct. It concerns this upper bound, not a lower bound on every actual conditional density.

## 3. Stopping, discount, and convergence

The natural stopped jump measure includes the jump at $\tau$ when that jump causes exit. Its predictable live indicator is $1_{\{t\le\tau\}}$, which agrees with $1_{\{t<\tau\}}$ under $dt$. A terminal birth emits zero time. With this convention, the exact source compensation used in the proof is unambiguous. Excluding killing jumps would instead thin the channel rate, and the moment upper bounds would still hold, but the claimed exact compensator would need revision.

For a fixed compact interior birth set and sufficiently small increments, the birth jump itself cannot exit. The source's time margin prevents terminal-time truncation. Conditional even-kernel maximal estimates, valid after tag stopping times without a Markov assumption, show that later exit in a vanishing age window has probability tending uniformly to zero. Transport displacement is bounded by the velocity bound times the age before exit; a positive phase-space distance to the complement handles arbitrary open domains, not just rectangles.

For a bounded continuous observation, the receiving state converges uniformly in probability to its pre-jump birth state: the birth increment tends to zero, the child age tends to zero, and future noise obeys the conditional maximal estimate. The discount ratio tends to one. Compensation then identifies the measure limit as $\mu|_B$.

For the **fixed** finite Radon parent $\mu$, uniform relative $L^p$ bounds and density of continuous functions in $L^{p'}(\mu)$ identify the full family of relative densities weakly with $1_B$. Every fixed bounded Borel observation is an admissible test. No closed-carrier or boundary-null assumption is hidden in this passage.

For varying parents, this particular argument is unavailable. Relative $L^p$ domination survives a suitable weak limit by convex duality, but a fixed Borel carrier need not survive weak convergence of the parents. After normalizing shrinking birth sets, the global fixed-parent setwise limit gives no relative rate. The draft correctly preserves these distinctions.

## 4. Strong convergence regime

When $\ell_\varepsilon\to0$ and $q_\varepsilon\ell_\varepsilon\to\infty$, the same weak-limit proof applies and $C_p(q_\varepsilon\ell_\varepsilon)\to1$ for integer $p$. Lower semicontinuity and the matching upper bound force convergence of $L^p$ norms. Uniform convexity gives strong convergence to $1_B$. Interpolation and finite parent mass give every $1<p<\infty$.

Thus children from different sectors of the same original parent have receiving measures approaching the same birth restriction in total variation. This does not assert that paths lose all information about their first mark. In this regime the stated persistence estimate no longer supplies the normalized direction of that first mark.

## 5. Cone children and the monokinetic application

For $\ell_\varepsilon=\theta\varepsilon^\sigma$, the conditional probability of future velocity displacement exceeding $\delta\varepsilon$ is at most $C\Lambda\theta\delta^{-\sigma}$. Choose fixed $\theta$ small enough. For interior births, bounded displacement also guarantees geometric survival. On good births, the receiving ages in $[\ell/2,\ell]$ have total length $\ell/2$. Conditional expectation after the actual tag, followed by compensation of the predictable birth weight, therefore bounds every weak density limit between $(\kappa/2)1_B$ and $(1/2)1_B$.

Goodness depends on the future and is not itself a predictable tag thinning. The proof does not treat it as one: it first takes conditional expectations at the tag and uses uniform lower/upper bounds, then compensates the remaining predictable birth weights. This is valid.

Both normalized increment inequalities follow pathwise from the original tag and $dX=-Vdt$. The full good-child receiving measure is dominated by the all-child measure, so fixed-carrier leakage tends to zero. Its birth/receiver pair measure has different physical times; it cannot be inserted into a same-time logarithmic coupling budget.

On a fixed monokinetic singular component, compensation transfers the graph identity to births and occupation domination transfers it to almost every retained receiver. The cone conclusion therefore genuinely constrains differences of the measurable graph field. It permits differences of order $\varepsilon$. Fixed-parent Lusin approximation proves only an unscaled difference tending to zero, with no $o(\varepsilon)$ rate. Those two facts are compatible. The remaining graph/tangent obstacle is accurately stated.

## 6. Exact upper bound for the full-age persistence event

The author's additional hazard argument is valid. Count future jumps strictly after the tagged birth with size greater than $2\delta\varepsilon$. If the velocity stays within $\delta\varepsilon$ of its post-birth value throughout the age, both sides of each future jump are in that ball, so no counted jump occurs. On the good event the path also remains live for the entire age. The counted jump intensity while live is at least $c\lambda_0(\delta\varepsilon)^{-\sigma}$.

The bounded finite-rate survival exponential has conditional expectation one, including the original stopping convention. On the good event its integrated rate is at least $c\lambda_0\ell(\delta\varepsilon)^{-\sigma}$. Hence

$$

P(G_s^\varepsilon\mid\mathcal F_s)
\le\exp[-c\lambda_0\ell_\varepsilon(\delta\varepsilon)^{-\sigma}].

$$

After the same birth compensation, the normalized half-age good-child mass is at most one half of this factor times $\mu(B)$. It vanishes when $q_\varepsilon\ell_\varepsilon\to\infty$ at fixed cone and aperture. This is a no-go statement for the specified whole-age persistence event, not a general assertion about all possible endpoint cone distributions or controls.
