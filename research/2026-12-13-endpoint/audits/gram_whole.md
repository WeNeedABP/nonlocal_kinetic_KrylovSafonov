# Independent whole-proof audit of the moving covariance argument

13 December 2026. The two verdicts refer to separate complete texts.

| Text | Verdict | Finding |
|---|---|---|
| Original, archived as `versions/gramian_v1.md` | **GAP_FOUND** | The second radial moment in (7) is wrong. Its cost exceeds the constant in (5). |
| Revision, `proof/gramian.md` | **NO_GAP_FOUND** | The new radial denominator and the linked changes of constants close the gap. The revised (14), inclusive (A), and the all-order corollary follow. |

## Scope and source identity

I audited the entire note against the verbatim target block in the supplied packet. I recomputed the Git blob IDs from the local bytes with the length-prefixed blob header, read both texts and checked the complete diff. Paths in this table are relative to `research/`.

| Source | Git blob |
|---|---|
| 2026-12-13-endpoint/audit_packet.md as received | `78b30581b8de24866ca37be19639381cecc2304d` |
| 2026-12-13-endpoint/versions/gramian_v1.md | `860f9ad4b1a26cf38aeac081788e4a1adf40a758` |
| 2026-12-13-endpoint/proof/gramian.md | `e91fca66b978161241e1228f316e9fe748ff0010` |
| [D] 2026-12-13-explicit/proof/directional.tex | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| [O] 2026-12-13-characterization/proof/overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| [T] 2026-12-13-thresholds/proof/thresholds.tex | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| [P] 2026-12-13-explicit/proof/pairing.tex | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| [G] 2026-12-13-explicit/proof/covariance.tex | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |

The original and revised SHA-256 digests are respectively
`64dde674a76beea0a2bd1f9195664cd648894ed07d67e4d03e3a254c910f6e4e` and
`54a2bd014a7405b1bfe1d2c8fe951db8b9d12d0e65593fdb8ab98e88ff35eb66`.
The packet names the original. I received the revision for a second pass after identifying and reporting the error. I used the packet's target transcription, without independently authenticating its upstream launch file. The separate all-ratios manuscript is outside this review. I checked the cited implications needed here and the numerical corollary. This report makes no claim about necessity, optimality, or a dimension-only interval.

## Material error in the original and verification of the repair

At lines 226–251, the Gaussian mixed product has the stated expansion. Indeed the weighted hyperbolic sines pair to give $\sinh(\gamma\gamma' l l')$, the linear terms cancel, and integrating the two powers in $l,l'$ gives $(2m+2)^{-2}$. With $dm(z)=\Delta z^{1-\sigma}dz$ one has

$$
\int_0^1 z^j\,dm(z)=\frac{\Delta}{j+2-\sigma}.
$$

In the first expectation of (6), squaring at one radius and dividing by $z^2$ leaves $z^{4m}$. In the second expectation there are two independent radial integrations **with the same Gaussian innovation**. Dividing by $zz'$ leaves $(zz')^{2m}$. Thus the first denominator is $4m+2-\sigma$ and the second is $(2m+2-\sigma)^2$ after squaring. The original second sum used $(4m-\sigma)^2$.

For the original $g=2.3$, the first two terms alone in the correct second normalized sum are at least their limiting sum at $\sigma=2$,

$$
\frac1{96}+\frac{(2.3)^2}{4320}\frac14
=\frac{18529}{1728000}>0.0107 .
$$

This is substantive. With $R=1$ and a point initial law at clock zero, the excess vanishes and the conditional Jensen step in (6) is equality. The tilted innovation then has variance $1/q$ and is Gaussian. The limit as $q\downarrow1$ violates the original (5). For fixed $h>0$ the violation also persists for small positive clocks by convergence of the additive free law to the point start. For example, one can first restrict the spatial integral on the left to a compact set retaining strict failure, use local Gaussian convolution convergence there, and use $L^q$ convergence of $P$ on the right. This invalidates the old argument without giving a counterexample to the Hölder theorem.

The revision changes $g$ to $57/25$, changes $b_0^2$ accordingly, corrects (7), and propagates the second cost $0.0109$ through (5), (8)–(10) and (14). At the worst comparison value $\sigma=9/10$, I evaluated the first three terms as rational numbers. With the geometric upper bound starting at the third term the results are

| Series | Second term, rounded | Third term, rounded | Exact upper bound including tail |
|---|---:|---:|---:|
| First | 0.000674395605 | 0.000032615779 | $79589140469/7152600000000<0.0112$ |
| Second | 0.000444599513 | 0.000015971127 | $599095132271243/55068892200000000<0.0109$ |

Each first term is $1/96$. Both normalized radial factors decrease in $\sigma$ for $m>1$. The ratio of successive terms for $m\ge3$ is bounded by $g^2/72<1/10$, so the table uses the first two terms plus $10/9$ times the third. Even the slightly loose $5.29/72$ in the text is valid. The covered range $\rho\le6/5$ gives $\sigma\ge10/11>9/10$.

## Remaining steps of the revised argument

### Shear, normalization and entropy

At fixed $T$ one differentiates both shear factors and uses $\dot h=-1$. After the congruence in the note the top entries are $2b-(3+\rho)a=b/3$ and $-c+(2+\rho)b=-c/3$. The bottom Schur complement is $-(1+\rho)c-c^2/(3b)=-(1-\delta)$. At fixed $u$ it is $(1+\rho)c-(2+\rho)^2b^2/((3+\rho)a)=(1+3\rho)c/5=\mu$. For $G$ itself the reduced complement is $c-b^2/a=r>0$. Since $S_u^{-1}L_u=(0,I)^\top$, inversion gives precisely (1). In particular $1+\rho=2/\sigma$ and the innovation length is $\sqrt g\,z$ with covariance $2G$.

If the original lower intensity is $\lambda$, a common phase dilation by $D$ with $\lambda D^\sigma |\mathbb S^{d-1}|=2d\Delta b_0^{-\Delta}$ realizes the desired probability-angle measure, including in dimension one. The lower and upper multipliers become $1,R$. The shear preserves volume. The normalized small measure follows by $t_0^\Delta=b_0^\Delta h^\rho$ and the large mass is $2d\Delta/(\sigma b_0^2 h)$. These fixed changes preserve annular support per rule and preserve common mass of the pair under a common invertible map.

For $C=B-1+\delta$ the ratio $C/C_*$ is positive and at most $7/3$. The inequality $e^{-t}-1+t\ge t^2\min(1,e^{-t})/2$ at $t=\log(C/C_*)$ gives $C\log^2(C/C_*)\le5f(C)$ and convexity gives $0\le F\le C_RH$. For the scale heat flow the Hessian of $P^q f((PC)/P)$ gives the three terms at lines 122–123. Completing the square costs $5(q-1)/q$. Applying (1) then controls the derivative in the single indicated direction for each $\omega$.

The radial primitive is locally absolutely continuous with bounded derivatives away from zero. Its quotient rule gives $h\partial_h A_h=\rho(k(t_0\omega)-A_h)$ at almost every radius. Fubini at fixed $u$ suffices under $\mu_u$ and angular averaging. The change of center by adding $\delta$ reduces the absolute logarithm. The two one-sided bounds are below $0.158$, since $e>2.716$ and $\log(14/9)<0.45$ by their positive exponential series comparisons. There is no division by $R-1$ when $R=1$. The sign of the coefficient cost on the right of (2) is correct. No clock derivative of the measurable multiplier is taken.

### From the jump formula to (8)

On $h\ge\varepsilon$ in a bounded triangle, Gaussian derivatives through each required order have uniform $L^1$ and $L^\infty$ bounds. The paired small difference has quadratic mark control in both norms, as in [D] §1. The sheared evolution is absolutely continuous at fixed $T$ in $L^q$. The heat calculation at fixed $u$ uses bounded coefficients, $C\ge\delta$, and the conditional score estimates of [D] §2 to remove spatial cutoffs.

Differentiating the line integral in (3) gives exactly the paired difference. The measure's $2t^{-2}$ cancels the $t^2/2$ from the main term and gives $2T_w/t$ in the flux. The sign of the lower matrix bound for $\dot G$ reverses in the integrated gradient contribution. With $d\int\omega\omega^\top d\omega=I$, the remaining square coefficient is $C$. Maximizing $-Cx^2-xy$ and splitting the resulting $y^2$ gives (4).

Gaussian translation and differentiation give the stated signs in $J_\gamma$. For each $x$, split the numerator into excess and background. Apply $(a+b)^2/(c+\delta)\le a^2/c+b^2/\delta$ with $c=B-1$ and interpret zero excess by continuity. Conditional weighted Cauchy–Schwarz in the sender and radius costs $k-1\le R-1$ on the excess. For the background, conditional Jensen keeps the radial integral inside the square. This proves (6) with the factor $4/t_0^2$.

The use of [D] §2 is uniform over the law, covariance and direction. Gaussian tilting and Hölder give $M(t)\le e^{t^2/2}$. Integration by parts gives $M'-tM=(q-1)\mathbb E[e^{tZ}\partial_e\log P]$ with the score bounded in tilted $L^2$. Hence the limit is standard normal uniformly on compact moment-generating intervals. Taylor's bound for $J_\gamma/\gamma^3$ and the two-sided exponential moments imply uniform integrability after radial integration, including near $z=0$. The strict margins above therefore transfer for a common $q$ at the fixed tuple.

For large marks the translation identity has exactly one factor $1/2$. At the smaller density the excess is at most $(R-1)A$, and the excess at the larger density has a favorable sign. The uniform scalar tail is bounded by $\log(t)/t$. For $a=0.279$ the rational partial sum $a\sum_{j=0}^7(1+a)^j/j!>1.002$ proves the strict tangent comparison. The two integrated $q$-powers cancel the factor $1/2$. The large cost in $K$ is then $0.558(R-1)/(\sigma b_0^2)$. For the small cost use $h^\rho/t_0^2=1/(b_0^2 h)$. This recovers (8) without an additional angular factor.

### Time integration, constants and equality

Set $\eta=d(2+\sigma)(q-1)/\sigma<1$. At fixed finite rate the longest free gap has length at least $u/(n+1)$ conditional on the proposal marks and times, with decisions left unconditioned. Free Fourier inversion and at most $n$ doublings give the bound $H\le C_{\rm rate}u^{-\eta}$ after the Poisson average. At $u=0$, $\det G_0(h)=(ac-b^2)^d h^{d(4+2\rho)}$ gives $H_{0,h}\le C h^{-\eta}$ independently of the start and rate.

On the truncated triangle the left integral at fixed $T$ gives $\beta I_\varepsilon$ plus the terminal $h=\varepsilon$ term minus $\int_\varepsilon^{T_0}T^\beta H_{0,T}\,dT$. For $-\partial_h F$ at fixed $u$, the upper face has nonpositive sign, the interior term is at most $\beta C_R I_\varepsilon$, and the lower face is bounded by $C_{\rm rate}\varepsilon^\beta\int_0^{T_0}u^{-\eta}du$. The terminal term obeys the same bound. Thus the fixed-rate limits are justified before absorption. Since $q(q-1)/\beta=q^2\sigma$, (9) follows.

At $l=1/2$ the three $R-1$ coefficients before their $\rho$ factors are $237/400$, $68229/312500$, and $93/152$. The remaining coefficient is $1062423/5000000=0.2124846$. The first three sum to $33788529/23750000<57/40$. The difference quotient at lines 348–349 is increasing in $\rho$ and already equals $-27034887/437000000<0$ at $6/5$. The factor on the last coefficient is at most one. This verifies (10)–(11).

For $x\ge0,y>0$ the displayed minimizing $\delta$ solves $x\delta^2+2y\delta-y=0$, including $\delta=1/2$ for $R=1$. Under (A), $\Delta\le40/37$ and $\rho\le20/17$. The comparison needed in (13) is strict even at equality since $(37/40)^2-4(0.213)=29/8000>0$ and $d\Delta(AR-1/2)\le1$. For (14), subtract $\sqrt{B_\rho\Delta}$ from $1/\sqrt{d\Delta}$ and square. Positivity of the right side of (14) guarantees the required sign. These checks give a strict limit below one for $D_q$ and allow $q>1$ sufficiently close to one before passing to unbounded proposal rates.

## Closing the argument and checking the corollary

[D] §§6–7 require the phase estimates (10) there, independent of the earlier numerical hypothesis of [D]. The unsheared covariance scales by $h^{(3+\rho)/2},h^{(1+\rho)/2}$, giving $r_1^{1+\sigma},r_1$ at $h\asymp r_1^\sigma$. A sufficiently small fixed multiple ensures matrix domination. The $h$-weight on a factor-two window is comparable to $r_1^{\sigma\beta}$. Contraction gives the first bound, and the transport commutator and paired Taylor estimate cost $r_1^{-\sigma}$ for the second. Large translations have the same cost by the tail mass.

The shell estimate in [D] interpolates an $L^1$ bound with $O(r_1^{1/2})$ in $L^2$ by slicing the time-space Fourier weight in velocity. The gain in the $q$-power is $q-1-\sigma\beta=(q-1)^2/q>0$. The test deconvolution error also decays by taking $2-d(1+\sigma)(1-1/q)>0$. These conditions are compatible. Summable high shells and equicontinuous low shells give local compactness, then velocity and position tightness give global $L^1$ compactness.

In the positivity argument the first selected background mark has conditional uniform post-velocity and time density comparable to $h^\sigma$. The restriction after the stopping time retains at least half the mass. Scaling each velocity cube costs $(hr)^{-d(q-1)}$ in the $q$-power, canceled by $\sum p_j^q\le C(hr)^{d(q-1)}$ with bounded spatial overlap. The observation clock translation preserves the integrated bound. The test approximation uses finite $q/(q-1)$, and $h$ is fixed after choosing the test. Positivity of both simultaneous limits contradicts vanishing common mass by continuity of the integrated minimum in $L^1$.

[O] Theorem 1 uses the recorded time and position under one rule from rest at $0,e_1$. Its annular class covers the processes used here, and a common phase dilation is invertible on the observations. Its implication to the target uses $A^2\le CP$ and $\beta_*\ge cP$. The local classical convention is that of [O] §1, for example continuous local first derivatives in time and position and two in velocity. The localization clips essential bounds, estimates omitted receivers by a tail, and projects the residual onto the interval of available paired generators. This avoids requiring regularity of the original measurable row, exterior data or source. The result concerns the original Euclidean norm with tuple-dependent constants.

[P] Theorem 1 under [G] Theorem 1's equation supplies the other inclusive bound $s(6R-5)\le4$. I checked the large-translation pairing, the net nonpositive scale error after $y\mapsto4y$, and the strict scalar certificate that permits $k<1/(4+4s)$ in [G]. For an independent arithmetic check I expanded the cleared polynomial in [P] §3 directly by rational coefficient multiplication. Its degree is 84. For coefficients $p_j$ I computed $\sum_{j\le i}p_j\binom{100-j}{i-j}$ for $0\le i\le100$. The constant vanishes, all 100 other entries are positive and the first is $371831328/25$. The resulting strict dissipation feeds the covariance exclusion and spatial projection in [G] §§4–5.

Finally the decreasing and increasing sufficient curves cross once. For $R>3/2$ the covered intervals meet exactly when $4/(6R-5)\ge1-20/[d(57R-20)]$, giving the larger root in the note. At $d=1$ it is $1.7279474791\ldots$. Substituting $R=3/2+x/d$ gives $393x+(342x^2-120x)/d\le80$ at $x=80/393$ because $342x<120$. This is an all-order sufficient bound only. Under [T] the finite critical ratio is bad, so an inclusive sufficient bound lies strictly below any finite critical ratio at that order.

**Outstanding issues for the revised proof.** None found in scope. The revised unrounded criterion uses its own coefficients. The failed initial computation should remain associated only with the archived text.
