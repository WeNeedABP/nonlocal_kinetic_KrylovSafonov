# Independent audit of the two-pulse decoder obstruction

**Verdict — NO_GAP_FOUND** in the conditional results, with the scope recorded below. The estimates concern the specified decision rule, a separate fixed-time weighted model and an occupation bound for velocity. They leave the regularity question open at and above order $3/2$.

## Sources checked

Both identities were computed from the bytes read for this review. Line numbers refer to those versions.

| File | Git blob | SHA-256 |
|---|---|---|
| work/allorders.md | d9e61be0ca44973817c4d63218127180b9ecd7da | cd2e0175ec4e6b85f1a51fca24bc3ea895360df2c35dc666876dc8ad5c48f14e |
| research/2026-12-13-order-transition/proof/order_transition.tex | 7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b | 20efcc60ecdc752b4962450d417eed5b374c5bdc49f828142e9409c90489af07 |

## Qualifications for the statement

* The hypothesis $0<2a<P$ in the opening governs §§1–2. The velocity bound in §3 uses $1<\sigma<2$ and (5) uses $0<a<P$. The final comparison also treats larger exponents by weakening the raw velocity test. The introduction describes two results but §§3–4 add the occupation estimate and its consequences.
* Only the form of the reference decoder, its meshes and finite constants are carried over. The simultaneous parameter restrictions in the reference at lines 119–146 cannot hold in the new range. In particular the proof of ambiguity does not assume the reference's separation inequality.
* Use an axis-parallel velocity cube in §2. This is the product-cube interpretation required by the coordinate factorization there. The tests that pass with high probability concern the **pre-mark** law. The classification statement concerns the **post-mark** law. One can select a deterministic design for each $b,n$ at a fixed observation time. The error bounds are uniform in $n$, without a simultaneous assertion about a single infinite design or all observation times.
* In (4) take $0<\lambda\le\Lambda<\infty$, a càdlàg pure-jump martingale, and the stated density for the whole jump compensator with respect to time and Lebesgue measure. The proof of (5) uses a deterministic starting velocity, as in the reference. Random initial velocities are also allowed under the same deterministic intensity bounds by the conditioning argument below.
* The final implications assume, for each sufficiently large fixed integer $b$, a sequence in $n$ with positive expected occupation bounded away from zero in $n$ for the raw velocity tests and successful integrated classification for both labels by the specified rule. The lower bound on occupation and ellipticity parameters may depend on $b$. Raw velocity offsets are time independent. The allowance $12\eta$ is fixed and positive. The argument makes no claim about success via a different decision rule, reliance only on corrected tests, or a diagonal regime with no estimates as $n$ grows at fixed $b$.

## 1. Fictitious lists and error on a set of times

I checked the correspondence against reference lines 183–197, 238–259, 599–646 and 661–669. The latest start is available whenever $t\ge\tau_1$. The proof of high acceptance for the true path in the reference discards several kinds of pairs. The decision rule itself just checks the two corrected congruences on at least $\lceil(1-12\eta)dn\rceil$ distinct available pairs for some listed correction. It does not test the actual pulse history or require the listed background mark to have occurred. In particular the deletion of the final affected level in the proof of true acceptance imposes no extra test on the fictitious list.

For fixed phases and age $\alpha=\tau_n/2$, the slope has the form
$$
 q_{jh}=b^{-\nu}+\alpha/\tau_j-(t-u_{jh})/\tau_j.
$$
It belongs to $(-1,3/2]$. Its reduction modulo one is a translate of $-b^jt$ modulo one, a uniform circle variable with respect to Lebesgue measure on $[0,1]$. The time-dependent integer $k_{jh}$ drops out. A restriction to $[\tau_1,1]$ can only decrease the unnormalized bad measure. This reasoning works for completely coincident phases across axes. The exceptional time set can depend on phases, $b,n$ and the test parameters. It is independent of the offsets and the observed state.

For $N=\lfloor\theta R/128\rfloor$, eventually $N\theta\ge32$. The pigeonhole approximation by $l/h$ gives $|q-l'/h'|\le1/(hN)$ with $h'\le h\le N$ after reduction. For $0\le j<h'$ the accumulated error is at most $1/N$. The covering radius for $h'\ge16/\theta$ is at most $1/(2h')+1/N\le\theta/16$. Smaller denominators have at most $h'$ circle representatives, each costing length $2/(h'N)$. This proves the asserted $C/(N\theta)$ bound, including the case of zero numerator. Translating a whole block of multiples preserves the covering radius. The scalar parent after trimming has length $\theta(R-1)/16$ in units of $r_j$, more than enough for $N$ consecutive translates. A child radius $\theta/32$ gives velocity error at most $\theta/32$ and forecast error at most $\theta/8+2\theta/32<\theta/4$. These strict margins allow arbitrary targets at every step. Summing the individual time estimates and applying Markov gives the stated bound for $|E|$. There is no use of temporal or cross-level independence.

The substitution $p=v-w$ in the reference numerator is exact:
$$
 x_h+(T-t)v_h-(T-t+\alpha)w_h
   =x_h-\alpha v_h+(T-t+\alpha)p_h .
$$
In particular the targets stay fixed while choosing nested intervals in $p$. The initial cube keeps $w$ within $\sqrt d\,\theta/32$ of $e_1/2$, at most $1/8$ at fixed $d$ for large $b$. Taking $R>4$ keeps even the rounded value in bin zero. At $t\ge\tau_1$ the proposed jump time is nonnegative and in every window. With $i=0,e=n$ the background length is $n+M+1$, greater than $B$ and within budget once $n$ is large and $\eta n\ge M+1$.

More explicitly, for a single mark in bin $i$ and mesh parameter $m_0\le1$, the rounding errors have norms at most $m_0r_n/1000$ and $m_0\tau_n r_n/(1000 b^\nu r_i)$. Hence the rounded age stays in $[0.499,0.501]\tau_n$, the velocity error in test units is at most $m_0/1000$, and the spatial error is at most
$$
 \frac{m_0}{1000}\frac{r_n}{r_j}
 \left(2+3\frac{\tau_n}{\tau_j}\right)\le m_0/200 .
$$
This uses $|T-s_*|\le2\tau_j$ and $|\widetilde w|\le3b^\nu r_i$. It avoids a factor of the possibly unbounded observed velocity. Thus selecting any net representative of the prescribed accuracy suffices. The same unrounded age can be used for both labels. The integer number of successes exceeds the real threshold and therefore meets its ceiling. For $n\ge1/\eta$ one has $b^{-\eta n}\le\tau_1$. The tie output is zero on $E$ for every state, so the label-one integrated risk is at least $|E|$ regardless of trajectory law. This need not force ambiguity exactly at $t=1$.

For $i=\lfloor5\eta n\rfloor$, every level $j>i$ is affected. The rescaled initial cube and rounding remain inside bin $i$. Now $n-i+M+1\le(1-5\eta)n+M+2\le(1-4\eta)n$ once $\eta n\ge M+2$. This length still tends to infinity. Losing $di$ pairs in addition to the bad pairs costs at most $6\eta dn$.

## 2. Weighted example

At a fixed time, conditional on phases, the offset map $(D',A)\mapsto(D',A+kD')$ preserves product Haar measure. Its conditional law is constant in the phases, giving independence of the slope. Uniform phases give the slope on an interval of length one. Independent offsets for two labels can share the slopes. These statements concern the random design alone.

The Fejér weight has finite degree and mean one. Its zero set in each nonconstant linear argument has zero product volume. This proves $Z>0$ for every finite design even if a slope vanishes. For fixed $x$, independent offsets give mean one and replace each pair of copies of a factor in the second moment by an autocorrelation $g$. The coordinate difference of two independent uniform velocities on intervals of length $L$ has density $H_L$. The same calculation is independent of the center of the axis-parallel cube. Periodicity, nonnegativity and unit mean give the slope bound by covering an interval of length $|y|$ with complete periods and one remainder.

The frequency estimate in (3) follows from $D\sum_{j<l} R^j\le D R^l/(R-1)$, even if $R$ is nonintegral. Thus only the all-zero term has zero frequency. Integrating each other exponential costs at most $C R^{-l}$ and the geometric sum converges uniformly in $n$ since $(2D+1)/R\to0$. For $|z|\ge1/R$ the slope product is at most $\exp(2/(R|z|))\le1+C/(R|z|)$. Nonnegativity permits extending the main term to the whole support. Integrating (3) on superlevel intervals of $H_L$ gives error at most $CD/(LR)$. The positive and negative dyadic pieces have combined length $O(2^l/R)$ and discrepancy $O(D/R)$, so the additional contribution is at most $C(1+D2^{-l})/(LR)$ per shell. The shell count is $O(1+\log R)$ for $L\le1$.

On shell $R^{-k-1}\le|z|<R^{-k}$, $1\le k<n$, all remaining slope factors together are bounded by $\exp(2)$. Equation (3) gives an integral of the remaining $G_{k+1}$ bounded by $C R^{-k}(1+D/R)$. With the first $k$ factors of each kind this gives $C(D^2/R)^k/L$. The innermost bound $2(D^2/R)^n/L$ is valid even for $L<R^{-n}$. The middle-shell sum is empty for $n=1$. Since $D^2/R\to0$, these estimates give (1).

Integrating the pointwise second moment bound and using Cauchy–Schwarz gives $\mathbb E\int|W-1|\le\Delta$ and $\mathbb E|Z-1|\le\Delta$. The identity $\int|W/Z-W|=|Z-1|$ avoids any inverse moment assumption. For an event of unnormalized mass $A\le Z$, $|A/Z-A|\le|Z-1|$ as well. With the remaining unnormalized weight the offset average gives density $f$ in each argument. Its tail is bounded by integrating $1/(4D\|y\|^2)$ outside radius $\theta$. A union bound for two arguments and Markov's inequality for the number of failures give (2).

For the centered cube $|p|\le\sqrt d\,L/2$, the translated density differs from $m$ in $L^1$ by at most $|p|\|\nabla m\|_1$. This bound applies inside the mixture with no independence needed between position and pre-mark velocity. The chosen $\gamma$ ensures $(D^2+\log R)/(LR)\to0$, and $D\theta\to\infty$. The expected sum of the two pre-mark failure probabilities and two post-mark distances to the common product law is $o_b(1)$. Selecting a design by this nonnegative sum suffices. Equal-prior optimal error is $(1-\mathrm{TV})/2$, and contraction holds for a common transition of the observed state. This transition cannot be assumed to model label-dependent future feedback.

## 3. Convex test and covering exponent

After removing coincident centers one may relabel their number $N$, since the bound increases with $N$. The empty set is trivial. For $N=1$ the objective modulo constants has just one point. In general the normalization by the minimum is a closed slice, sublevel sets there are bounded by the displayed coercivity estimate, and a minimizer on the slice minimizes globally by shift invariance. Ties lie on finitely many null hyperplanes for distinct centers. Differentiating the objective gives $1/N$ minus the normalized cell volume. The dual supremum is finite, convex and 1-Lipschitz, equals $a_i$ at $z_i$, and each cell slope gives a global supporting affine function there.

Put $s_N=N^{-1/d}$. A ball of radius $s_N/2$ about any $q$ has only $2^{-d}/N$ of the unit-ball volume, so the required separated $p$ exists. The lower bound for the tangent remainder uses
$$
 \psi_\delta(v+w)\ge\psi(z_i)+p\cdot(v+w-z_i)-\delta,\qquad
 \psi_\delta(v)\le\psi(z_i)+q\cdot(v-z_i)+\delta .
$$
The second inequality is convexity at $v$ evaluated at $z_i$. On the chosen mark ball the projection of $v+w-z_i$ onto the unit vector along $p-q$ is at least $(3-1/2-1)r=3r/2$. Thus the remainder is at least $(3/4-2/100)r s_N>r s_N/2$. All those marks have length in $[5r/2,7r/2]\subset(0,1)$ for $r<1/8$. Integrating over this ball of volume $|B_1|(r/2)^d$ against the lower density gives the stated $c_d\lambda s_N r^{1-\sigma}$. The remainder elsewhere is nonnegative. No selection measurable in $v$ is needed because the result is a pointwise bound on the integral over all marks.

The jump formula has an integrable remainder bounded by $\frac12\|\nabla^2\psi_\delta\|_\infty|w|^2$. The martingale term is justified by the bounded gradient and the finite expected sum of squared jumps. The martingale $V-V_0$ starts at zero and has expected quadratic variation at most $\Lambda|\mathbb S^{d-1}|/(2-\sigma)$. Localization or the square-integrable martingale isometry gives the bound on the expected displacement. The unbounded test itself has at most linear growth and its increment is bounded by the displacement. Replacing $V_{t-}$ by $V_t$ under the time integral loses nothing. If extra martingale rates are added, their squared-jump budget enters the constant. The positive lower bound must still be present.

For the raw test consequence, a fixed large cube about deterministic $V_0$ loses at most half the positive occupation by the uniform displacement bound. Its location does not affect the count. For random $V_0$, condition on the countable partition by the unit cube containing $V_0$. Each positive-probability event is initial, so martingale and deterministic compensator bounds persist under the conditional measure. Enlarge that cube by a common displacement radius. The same covering estimate holds for each enlarged cube with a uniform constant. Average and bound the probability of leaving the enlarged cube by the displacement estimate. This gives the same conclusion without a uniform bound on starting locations.

In a parent interval the number of relevant lattice centers is at most $\theta R+2\theta+1\le\theta R+3$. Each allowed interval takes two children of length $\theta r_j$. If unrestricted, $\lceil R\rceil$ suffice. This remains an upper bound if $\theta\ge1/2$ or $R$ is barely above one since $\theta R\ge1$ for $a\le P$. A subset of successful pairs can be specified at cost at most $2^{dn}$. The stage-zero cover and the factor $(\sqrt d\,\theta)^{\sigma-1}$ are independent of $n$ at fixed $b$, and the final ball radius eventually lies below $1/8$. The exponential factor in (4) becomes
$$
 R\theta^{1-\delta_0}R^{-(\sigma-1)}
 = b^{2P-1-(1-\delta_0)a}.
$$
All costs exponential in $n$ that remain have absolute constant base. A strictly subunit combined base contradicts the assumed positive occupation along any unbounded sequence of stages. This gives (5) with the claimed logarithmic slack.

## 4. Unequal tolerances and limits

For $h=(R m M_*)^{-1/2}$, $N=\lfloor mR/128\rfloor$ satisfies $NhM_*\asymp h^{-1}\to\infty$. Thus the scalar estimate applies with density radius $hM_*/16$ and exceptional measure $O(h)$. The condition $|q|<h$ costs at most $2h$ by reduction modulo one. Trimming $\theta_v/8$ at each parent endpoint leaves room for the translate block since $mR\to\infty$. If $M_*=\theta_v$, correcting the signed forecast residual by dividing by $q$ moves the center by at most $\theta_v/16$. The child adds at most $m/32$ velocity error and $m/16$ forecast error. If $M_*=\theta_x$, no adjustment is needed and the total forecast error is at most $h\theta_x/16+m/16\le\theta_x/8$. Either branch works at equality. The rounding bounds above apply with $m_0=m$.

For $3/2<\sigma<2$, the strict upper condition on the fixed raw velocity loss can be written as
$$
 \delta_0<1-\frac{2(2P-1)}{P}=\frac2P-3=2\sigma-3.
$$
This upper endpoint is positive and below one. With $a_*$ strictly between $(2P-1)/(1-\delta_0)$ and $P/2$, every $a\ge a_*$ forces passage at the weaker $a_*$, violating (5) for sufficiently large $b$. For $a<a_*$ interpolation at $a_*$ followed by actual mesh rounding gives total errors at most $b^{-a_*}/4+b^{-a}/200<b^{-a}$. This covers $a$ tending to zero as well.

If $\limsup a_v>2P-1$, choose a fixed exponent strictly between $2P-1$ and both $P$ and that limsup. Passage at the weaker fixed exponent on a subsequence contradicts (5) as the losses vanish. This also treats $a_v\ge P$ on a subsequence. If $a_v+a_x\le P-c$ on another subsequence, tightening both exponents by $c/4$ leaves sum at most $P-c/2$ and forces the tighter tolerances to vanish uniformly. The corresponding $h$ is at most $b^{-c/4}$. Actual mesh rounding adds at most the actual smaller tolerance divided by $200$ to either error. The bin and age checks persist, and ambiguity then forces integrated error for label one. Subtracting the velocity limsup bound from the sum liminf bound yields $\liminf a_x\ge1-P$. At $\sigma=3/2$ equal exponents can survive these necessary conditions only by tending to $1/3=P/2$. The estimates give no sufficiency at the boundary.
