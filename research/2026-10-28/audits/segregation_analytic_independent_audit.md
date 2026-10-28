# Independent audit: single-color Dini uncertainty and binary covariance

Date: 27 October 2026.

## Scope and conclusion

I independently read and reconstructed `work/segregation_analytic.md`, including the posterior coupling, common translated-grid argument, arbitrary-channel Dini estimate, binary covariance and derivative calculation, and the two endpoint diagnostics. I also read the precise RV7 identity in `sources/relative_variance.md` and freshly fetched `source_checks.md` from the connected repository to check N7's actual smoothing multiplier, spatial scaling, and N13's stated relative derivative bounds.

**No substantive gap was found in the stated auxiliary results.** In particular, the Dini estimate applies to the actual triangular stable convolution used in RV7. The covariance improvement has the claimed squared binary variance and remains conditional on the conservative weak-evolution interface explicitly stated in the candidate. Neither result proves the impossibility of the limiting segregated pair or the full all-order regularity theorem.

This is a reconstruction by another agent in the same working session, not an external peer review. It does not independently reprove the primary kinetic density theorem used by N13. The relative derivative and local likelihood-ratio bounds are explicit hypotheses of the new covariance argument, so that narrower scope does not leave a gap in that argument.

Reviewed versions:

| Item | Exact version |
|---|---|
| `work/segregation_analytic.md` | SHA-256 `e544bf947738f0abd6d777fdf26e9ab329a0b876cc4d8b33ebe6dfd1835c782a` |
| `work/breakthrough_mixing.md` | SHA-256 `cdc17297e5249cbe763106154d58f9a01755eec1388eedcbf1e83d2d669333eb` |
| `sources/relative_variance.md` | SHA-256 `d0132f3d6c1fb597dc1537d26c8ed4cb1b9fcd6dfbfc65fd571cd96a7e273cbf` |
| Fresh repository `source_checks.md` | Git blob `0431ed1fe2049231618fa32c3eb9c891c7ec61e6` |

## 1. Posterior coupling and its two kinds of domination

With the notation of (2.1), the first source/observation marginal of the constructed measure is exactly

$$

 b_1(t,y)\,M^0(dt,dz_0,dy),

$$

because $b_0\Pi_0\,d\eta=dM^0$. The other source/observation marginal is $b_0M^1$. Both are dominated by the corresponding original joint measure. Integrating out the observation gives source marginal domination by $\mu^i$, and projecting the sources to position gives a legitimate same-time spatial subcoupling. The physical time is part of the conditioned observation and is never resampled or shifted.

The mass is $\int b_0b_1\,d\eta$, precisely binary posterior variance integrated against the combined observation measure. No factor of two is missing: the two colors together have observation mass up to two, and the posterior is normalized against that combined mass. For a pure binary original label,

$$

 \int p_hb_h(1-b_h)
 =\int q_h-\int q_h^2/p_h
 =\mu_t^1(1)-\mathscr R_h(t).

$$

This remains valid for subprobabilities, unequal color masses, singular source measures, and extra observed velocity coordinates.

The **source/observation** domination, not merely source domination, is what justifies the later tail removal. The candidate correctly retains that stronger property.

## 2. Shared translated grids really are nested

For a fixed $r_*>0$, set $\ell_k=4dr_*2^{-k}$. Cubes with one common origin $\vartheta$ and side lengths $\ell_k$ are nested: every coarse cube is the union of its $2^d$ half-open children. Intersecting these cubes with the fixed compact set $K$ gives a finite Borel partition at every level. The outer boundary of $K$ causes no issue; no assumption that either measure avoids that boundary is used.

Taking $\vartheta$ uniform modulo $\ell_0$ makes it uniform modulo every $\ell_k$, since $\ell_0/\ell_k=2^k$ is an integer. For a fixed pair,

$$

 \mathbb P_\vartheta\{x,y\text{ share a level-}k\text{ cell}\}
 =\prod_{j=1}^d\left(1-\frac{|x_j-y_j|}{\ell_k}\right)_+.

$$

For $|x-y|\le2r_k$, all factors are nonnegative and

$$

 \frac{\sum_j|x_j-y_j|}{\ell_k}
 \le \frac{2\sqrt d\,r_k}{4dr_k}
 =\frac1{2\sqrt d}\le\frac12.

$$

Thus the lower bound $1/2$ is valid, with room to spare in dimensions above one. The cell diameter is at most

$$

 \sqrt d\,\ell_k=4d^{3/2}r_*2^{-k}\le2^{-k},

$$

under the candidate's restriction on $r_0$.

For each fixed translation and each level, the mass of the level-specific subcoupling inside matching cells is at most the marginal-minimum sum for that partition. The hierarchical theorem bounds the sum of those marginal-minimum sums. It is therefore legitimate that the short-distance couplings themselves vary with the level. The candidate does not incorrectly sum separate applications of the universal log bound to unrelated couplings.

For every $r_*\le r_0$, the resulting estimate is $\sum_k\gamma_{r_*2^{-k}}(1)\le2B$. Integrating $r_*=r_0\theta$ over $1/2<\theta<1$, using $d\theta/\theta$, gives

$$

 \int_0^{r_0}\gamma_r(1)\frac{dr}{r}\le2B\log2.

$$

The dyadic intervals cover $(0,r_0)$ up to endpoints of zero logarithmic measure. No monotonicity in $r$ is needed.

## 3. Tail normalization and the change of scale

Let $r=h^{a/2}$. For each color, source/observation domination and the conditional moment bound imply that the removed mass is at most

$$

 \int_0^T\int M h^{a\beta}r^{-\beta}\,d\mu_t^i\,dt
 \le TMh^{a\beta/2}.

$$

The sum over the two colors is $2TMh^{a\beta/2}$. This union bound does not require independence of the two posterior source states, and conditioning on additional observed velocity causes no problem.

On the retained event the common observed position is within $r$ of both source positions, so their separation is at most $2r$. The geometric bound and $dh/h=(2/a)dr/r$ give the retained contribution $4B\log2/a$. The discarded contribution integrates to

$$

 2TM\int_0^{h_0}h^{a\beta/2}\frac{dh}{h}
 =\frac{4TM}{a\beta}h_0^{a\beta/2}.

$$

These are exactly the constants in (3.4). The source time-mass bound used here is the bound by one for **each** color, not a mistakenly normalized combined probability law.

The usual measurable-family convention is needed: the observation channel should be a jointly measurable kernel in $(h,t,z)$, with standard Borel observation space, so that the posterior family and the integral in $h$ are measurable. Euclidean spatial and velocity observations in the application have this property. Making this convention explicit would improve the theorem statement, but it is not a mathematical obstruction to the application.

## 4. The actual RV7 convolution has the claimed spatial scale

The freshly read N7 defines a **convolution**, with multiplier

$$

 \widehat g_h(\xi,\eta)
 =\exp\left[-c\int_0^h(1-r/h)|\eta-r\xi|^\sigma\,dr\right]

$$

in normalized stable-measure notation. It does not add a deterministic displacement $hv$ depending on the source velocity. Hence there is no hidden first-order spatial error that would invalidate the exponent $a=1+1/\sigma$.

Setting $\eta=0$, the spatial marginal has characteristic exponent

$$

 \frac{c}{(\sigma+1)(\sigma+2)}h^{\sigma+1}|\xi|^\sigma.

$$

The unnormalized convention in RV7 simply multiplies this by its fixed dimensional stable-symbol constant. Thus the spatial noise is a centered symmetric stable vector with scale proportional to $h^{1+1/\sigma}$. Its positive moments of every order $\beta<\sigma$ are finite. This verifies the stated moment bound with a structural constant $M$, uniformly over source states. The Dini theorem therefore applies to precisely the auxiliary convolution used in RV7.

## 5. Binary covariance and derivative estimates

Writing $b=\mathbb P(\chi=1\mid y)$ and $V=b(1-b)$, conditional color means give

$$

 \operatorname{Cov}(\chi,k\mid y)
 =b(1-b)(a^1-a^0).

$$

Therefore $|c_w|\le(\Lambda-\lambda_0)V$. At posterior weights zero or one the covariance is zero, and the unused conditional mean can be assigned arbitrarily within the ellipticity interval. No division by a vanishing color probability is required.

For derivative checks, write the kernel score as $s_i=\partial_i g_h/g_h$. Direct quotient differentiation yields

$$

 \partial_i b=\mathbb E[(\chi-b)s_i\mid y],

$$

and

$$

 \partial_{ij}b
 =\mathbb E\left[(\chi-b)\frac{\partial_{ij}g_h}{g_h}\,middle|,y\right]
 -\frac{\partial_i p_h}{p_h}\partial_jb
 -\frac{\partial_j p_h}{p_h}\partial_ib.

$$

For a binary label, $\mathbb E(|\chi-b|\mid y)=2V$. The stated relative kernel gradient and Hessian bounds therefore give the two estimates in (4.2), each proportional to $V$, including all quotient-derivative terms.

For a local velocity shift, the uniform posterior Radon–Nikodym bound implies

$$

 V(y+u)=\inf_m\mathbb E_{y+u}(\chi-m)^2
 \le C\mathbb E_y(\chi-b(y))^2=CV(y).

$$

Taylor's formula then gives $|\delta_w^2b_h|\le C|w|^2h^{-2/\sigma}V_h$ for $|w|\le h^{1/\sigma}$. Multiplication by the binary covariance bound yields $V_h^2$, not merely $V_h$. The radial integral of $|w|^2$ below $h^{1/\sigma}$ gives the factor $h^{-1}$.

For larger jumps, the Young inequality in RV7 absorbs the squared first difference into the remaining vertical elliptic baseline. Its remainder is proportional to $|c_w|^2/\lambda_0$; the large-jump tail is proportional to $h^{-1}$. This again gives $h^{-1}\int p_hV_h^2$. The favorable comparison $\nu_{B_h}\le\nu_{M_h}$ from N7 removes the auxiliary smoothing derivative term exactly as in RV7.

Consequently the improved inequality (4.3) is correct in the explicitly stated conservative weak-evolution setting. For the actual killed pair, source, terminal, and exit contributions still require their perspective chain-rule terms; the candidate explicitly preserves this qualification.

Since $0\le V\le1/4$, the integrated right side is bounded by a constant times the Dini integral already proved. Its unnormalized integral over $0<h<\epsilon$ tends to zero by absolute continuity of a finite integral. This does not supply a rate, a diagonal trace, or a normalized estimate.

## 6. Endpoint diagnostics

For $J(t,h)=ch^\gamma$, one has $\partial_tJ-\partial_hJ=-c\gamma h^{\gamma-1}$. Thus the candidate's lower differential inequality holds whenever $0<\gamma\le C$, even though $J>0$, $J\to0$, and $\int J\,dh/h<\infty$. This is a correct scalar diagnostic against the proposed endpoint inference.

For the two half-interval measures and the uniform smoothing kernel, the only overlap region is $(-r,r)$, with total density one and posterior $b=(x+r)/(2r)$. Therefore

$$

 2r\int_0^1u(1-u)\,du=\frac r3,
 \qquad
 2r\int_0^1u^2(1-u)^2\,du=\frac r{15}.

$$

The ratio is exactly $1/5$. Every subcoupling restricted to $|x-y|<\delta$, $0<\delta\le1$, has first marginal inside $(-\delta,0)$, so its mass is at most $\delta$. Layer-cake then gives the universal logarithmic integral bound $\int_0^\infty e^{-u}du=1$. Thus the example meets the claimed static log-budget hypothesis while disproving the proposed little-o inference. It is correctly labeled an algebraic diagnostic rather than a counterexample to a kinetic theorem.

## 7. Editorial precision and retained obligation

Two optional precision edits would make the note easier to reuse:

1. Replace “Equivalently for the present argument” before (1.2) by “Consequently”; only the implication from the universal log budget to the hierarchical bound is used.
2. State joint measurability in the auxiliary age and the standard Borel observation-space convention in Theorem 3.2.

Neither edit changes the proved application. The unresolved obligation remains a dynamical rigidity argument that uses the finite single-color information budget without a vanishing-scale normalization or an uncontrolled terminal trace. The audit does not certify such an argument, a common Markov family, uniqueness of the martingale problem, or full all-order regularity.

## Addendum: separately checked affinity and curvature diagnostics

After the review above, the parent supplied two further formulas from the analytical worker. I independently checked these formulas as stated below. This addendum does not silently extend the file-version hash at the start of this audit to any subsequently edited candidate text.

For $p_0,p_1>0$, $0<q<1$, write

$$

 p_\epsilon=p_0+\epsilon p_1,\qquad
 J_\epsilon=\frac{\epsilon p_0p_1}{p_\epsilon},\qquad
 Q_\epsilon=\frac{\epsilon^2p_0^2p_1^2}{p_\epsilon^3},\qquad
 A_q=p_0^{1-q}p_1^q.

$$

The change of variable $u=\epsilon p_1/p_0$ gives

$$

 \int_0^\infty J_\epsilon\epsilon^{-q-1}\,d\epsilon
 =A_q\int_0^\infty\frac{u^{-q}}{1+u}\,du
 =B(1-q,q)A_q,

$$

and

$$

 \int_0^\infty Q_\epsilon\epsilon^{-q-1}\,d\epsilon
 =A_q\int_0^\infty\frac{u^{1-q}}{(1+u)^3}\,du
 =B(2-q,1+q)A_q
 =\frac{q(1-q)}2B(1-q,q)A_q.

$$

The endpoint integrability restrictions are exactly $0<q<1$. If one of the two densities is zero, both identities extend by assigning all expressions the value zero. These are exact algebraic identities, with the coefficient $1/2$ verified.

For the curvature statement, take $F>0$, $F\in C^2(0,1)$, and $F=O(V)$ at both endpoints, where $V=b(1-b)$. Set

$$

 x=\log\frac b{1-b},\qquad F(b)=\sqrt{V(b)}\,G(x).

$$

Since $db/dx=V$ and $(V')^2+4V=1$, direct differentiation yields

$$

 F''(b)=V^{-3/2}\left(G''(x)-\frac14G(x)\right),
 \qquad
 -\frac{V^2F''}{F}=\frac14-\frac{G''}{G}.

$$

The endpoint assumption gives $G=O(\sqrt V)\to0$ at both ends of the real line. The positive continuous function $G$ therefore attains a positive maximum at some finite point, where $G''\le0$. Consequently

$$

 \sup_{0<b<1}\left[-\frac{V(b)^2F''(b)}{F(b)}\right]\ge\frac14.

$$

This conclusion needs neither concavity of $F$ nor a claimed optimization over all possible dynamical methods. It is a valid limitation on shrinking this particular curvature-charge ratio within the displayed endpoint class. It does not by itself establish a lower bound for every error term in a generalized entropy calculation.
