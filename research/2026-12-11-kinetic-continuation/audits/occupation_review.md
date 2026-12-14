# Independent review of KOC39, version 1

**Verdict — NO_GAP_FOUND for the stated auxiliary theorem.** This is a
written mathematical review. There is no assertion of formal verification
or of the unrestricted Hölder estimate.

**Source checked in full.** `research/2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md`,
Git blob `468ce0fb22a01da028b84de90ea0b6638959d55a` (9,796 bytes,
SHA-256 `70b129c4447547ed5b9049febe6a6ba41aff665e491976fdd55dc50ea1d31227`).
I compared the scope to the exact target in the current checkpoint.
The proof below uses the compensator identity, the finite variation chain
rule, elementary Fourier analysis, Plancherel and Arzelà–Ascoli. It relies
on no inherited stochastic selection or regularity claim.

## Scope and interpretation

The law is given on a full time interval. I read the kinetic equation as
$X_t=X_0+\int_0^t V_s\,ds$ and the càdlàg velocity as $V_0$ plus the
sum of its actual jumps, with the displayed predictable compensator of
the jump measure. The absolutely continuous flight and zero continuous
velocity drift matter. A derivative identity a.e. allowing an extra
singular path would be insufficient. Bounds and evenness for the predictable
multiplier suffice almost everywhere in the compensator integrals.

Fix $d$, $0<\sigma\le 1/2$, $0<\theta\le1$ subject to (1). On
$[a_0,1]$, $a_0>0$, the $L^2(dt\,dx)$ bound holds for each fixed
$\psi\in C_c^\infty$ without tightness of the initial laws. Strong
compactness needs a uniformly tight family of starts in the chosen
coordinates. The full spatial projection has the claimed $L^1$ conclusion.
In particular the proof yields no full phase density, fixed-time result,
uniform positive lower bound, or assertion about a process killed at exit.

Under $(t,x)\mapsto (ct,cx)$ for $c=\lambda/\sigma$ the rate is divided
by $c$, giving the stated interval of multipliers. To convert a resulting
horizon $T>0$ to unit length use
$(T^{-(1+\sigma)/\sigma} X_{Tu},T^{-1/\sigma} V_{Tu})$,
$0\le u\le1$. The stable measure contributes the inverse time factor.
Time shifts, fixed Galilean changes of coordinates, and reflection of
position to reverse the transport sign cause no change to these rate
bounds. Relative compactness requires tightness after the coordinate
changes. The constants need not stay bounded as $T$ or $a_0$ decreases
to zero or as $\sigma$ decreases to zero.

## Reconstruction and stress tests

1. **Fourier boxes (2).** Write $B$ for the product of the two frequency
   balls. Tile by translates of a box with side lengths $c/a,c/b$ in its
   respective coordinate blocks, with $c$ small dimensionally. A product
   tent with twice these side lengths can be supported in $B$ and is
   bounded below on the central tile. Its inverse transform is a product
   of nonnegative squared sinc functions. Translating the tent adds only
   a unimodular phase to its pairing against $\mu_t*\check\mu_t$, a
   positive measure. Thus every tile integral of $|\widehat\mu_t|^2$
   is at most $C_d$ times the integral on $B$. The sum of tile suprema
   of the Gaussian multiplier is bounded dimensionally, proving the
   nontrivial direction of (2). For any $|\nu|\le M\mu_t$, majorize
   a fixed dilate of $1_B$ by the Gaussian times a constant. The
   physical Gaussian pairing for $\nu$ is bounded in absolute value by
   $M^2 e_t(a,b)$. This avoids a false pointwise comparison between
   Fourier transforms.

2. **Two-copy calculation (3).** At fixed widths the expected variation
   of marks of size at most one is finite. Larger marks have finite
   expected count and need only a bounded test. Independent copies have
   no joint jumps by conditioning on the countable jump times of one
   copy, since deterministic times have zero jump probability for the
   other. In the joint filtration each copy keeps its compensator. The
   relative transport integrand is bounded by
   $C_d(r/a)G_{2a,2r}$, so no initial moment is needed. Pairing opposite
   small jumps costs at most
   $C_d(\sigma/\theta) r^{-2}\int_0^r u^{1-\sigma}\,du$
   times $e_t(a,2r)$ per copy. The shift by at most $r$ in the Hessian
   estimate is covered by the doubled Gaussian width. Each large-jump
   loss has coefficient at least
   $|\mathbb S^{d-1}|\sigma\int_r^\infty u^{-1-\sigma}du
   =|\mathbb S^{d-1}|r^{-\sigma}$.
   For the annulus at $b\ge r$, factor out $b^{-d-\sigma}$.
   The translated Gaussian integrates to at most one for $|v-v'|\le4b$.
   Outside this region its center is at distance at least $|v-v'|/2$
   from the annulus, so the remaining integral is at most
   $C_d\exp(-|v-v'|^2/(16r^2))$. Both bounds give the stated Gaussian
   majorant with width $4b$. All annuli through infinity are retained.
   Monotonicity applies after taking expectations against the two copies.

   With $p=1+\sigma$, $r/a=A^{-1}r^{-\sigma}$. First choose $A$ large
   dimensionally, then take $\sigma/\theta$ small dimensionally. This
   leaves a fixed dimensional loss coefficient. Let $D=(p+1)d$ and
   $\tau=r^{\sigma/2}$. The derivative of $t^{2N}$ in the integrated
   energy after multiplication by $r^\sigma$ costs at most
   $C_d r^{(N+1)\sigma-D}$ on $[0,\tau]$, and
   $2N r^{\sigma/2} F(r)$ afterward. The first is bounded by the
   stipulated $N$, and the second is absorbable below a fixed
   tuple-dependent radius. Above it the absolute bound $C_d r^{-D}$
   suffices. Hence the scale sum has a dimensional coefficient times
   $\sigma/\theta$, with no hidden $N$.

3. **Transport and averaging (4)–(5).** For terminal Fourier frequency
   $(\xi,\eta)$ at $t$, test at $u\le t$ with frequency
   $(\xi,\eta+(t-u)\xi)$. The derivative from the frequency cancels
   flight pathwise, including for infinite first moments of the law.
   The remaining small-mark differences are absolutely integrable for
   $\sigma<1$. Evenness then gives the cosine difference in the source.
   For fixed $w$ the weighted left-state measure is dominated by
   $(\sigma/\theta)\mu_t$ for almost every $t$. The preceding Gaussian
   estimate and Minkowski give a factor bounded by
   $C_d(\sigma/\theta)r^{-\sigma}((2-\sigma)^{-1}+\sigma^{-1})$
   in the unsquared norm. The time-weight derivative contributes to
   $r^{2\sigma}\|g\|_2^2$ at most
   $C_d N^2 r^{(N+3/2)\sigma-D}/(2N-1)$ on the early interval, and
   $C_d N^2 r^\sigma F(r)$ afterward. Shrinking the threshold for $r$
   removes $N$ from the multiplicative bound again.

   Zero extension at time zero adds no atom since $N>0$. The backward
   formula never uses times beyond one. Squaring the integral source
   term and averaging in duration costs at most $2h\int_0^h|g|^2$ along
   the characteristic. The shifted frequency satisfies
   $|\eta+s\xi|\le1/b+1/(Ar)$. At fixed shifted time and frequency the
   possible $s$ form a subset of a line segment of length at most
   $2/(b|\xi|)$ in the duration variable. Division by $h=r^\sigma$
   gives $2Ar/(b\beta)$ on the specified annulus. The gain is in one
   direction in every dimension.

4. **Absorption (6)–(7).** Set $R=r2^{j/(2p)}$. Then
   $AR^p=a/\beta$ and $R\le b$. The low box is therefore controlled
   by $F(R)$, even when $R>1$. For the high box take the better of the
   trivial bound and (5), retaining an additive $C_*2^{-j/2}$.
   The truncated supremum of $r^\delta F(r)$ is finite by the volume
   bound at large radii and the lower cutoff. The low-box series ratio
   is $2^{-\delta/(2p)}\le2^{-1/12}$ for $\delta=1/4$.
   Splitting the second series at $\lceil4\log_2(1/\theta)\rceil$
   gives $O(\log(e/\theta))$. The additive terms are summable. Thus
   (1) can absorb the entire supremum with a dimensional threshold,
   independent of the lower cutoff. No uniform density bound on phase
   space was used to take the cutoff to zero.

5. **Projection and strong compactness.** On each spatial band, Fourier
   inversion in velocity and Cauchy–Schwarz with $|\widehat\psi|d\eta$
   reduce the inner range to (5) with $b=r^{1/4}$. The squared cost is
   $O_*(r^{3/4}r^{-1/4})$. A velocity Fourier tail bounded by
   $C_{\psi,M}R^{-M}$ in $L^1$ contributes at most
   $C_*r^{M/4-pd}$, sufficient with $M>4pd+2$. The bounds sum on
   dyadic spatial bands. Plancherel applies to the space transform in
   $L^2(dt\,d\xi)$, identifying the measure by testing against smooth
   functions. Removing the weight costs at most $a_0^{-N}$ in norm.

   For (8) count marks exceeding $R$ and apply Markov's inequality to
   the total variation below $R$. The sum of the two bounds is at most
   $|\mathbb S^{d-1}| h R^{-\sigma}/[\theta(1-\sigma)]$.
   The compensator calculation works conditionally over the interval
   after a stopping time, truncated at the horizon. Hence tight starts
   give uniform tightness of positions and velocities since
   $\sup|X_t|\le |X_0|+\sup|V_t|$. On bounded spatial frequency sets,
   the time increment bound follows from bounded $v\psi(v)$ and bounded
   jump generator applied to the test. For frequency increments split
   at $|X_t|=L$, giving an error at most
   $\|\psi\|_\infty(L|\Delta\xi|+2\Pr(|X_t|>L))$.
   Compactness on bounded sets and the uniform Fourier tail yield strong
   $L^2$ compactness. On bounded spatial sets this implies $L^1$
   compactness, and spatial tightness controls the rest. Increasing
   nonnegative velocity cutoffs bounded by one give the full spatial
   density by monotone convergence, with uniformly vanishing $L^1$
   remainder by velocity tightness. No uniformity in derivatives of the
   expanding cutoffs is needed.

## Remaining obligations

Small order relative to contrast enters both the initial loss balance and
the final series absorption. This argument gives no unrestricted absorption
estimate. Any application requiring a lower overlap, a law with the specified
compensator, or a valid comparison to a classical PDE solution must establish
those facts separately. The verdict applies only to the source hash above.
