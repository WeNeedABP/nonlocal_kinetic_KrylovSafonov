# Independent audit of the angular cost and ratio bound

**VERDICT NO_GAP_FOUND**

I find the claimed sufficient condition valid within the cited reduction. I checked the change to the Gaussian jump bound in §§2–4, the numerical inequalities on the closed scalar order interval, and the way the three order ranges meet. An independent rational computation gives squared slack **greater than 0.023** on the entire interval `[7/10,1]`, exceeding the required 0.021. This addresses the sufficient condition only. It gives neither the exact critical ratio nor constants uniform in the order or dimension.

## Scope and source identities

I worked from the supplied packet, original arguments and calculation sources in a fresh context, without consulting previous reviews. The following are Git blob identities computed directly from the files. The first six paths are relative to `research/2026-12-13-entropy/`. The other labels use the packet's paths and the two source paths in [U].

| Source | Git blob |
|---|---|
| audit_packet.md | `3898d5dbd0394ff14852074fbca565a139385c20` |
| proof/angular.tex | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| proof/newlower.md [U] | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| code/split.py | `6a6a6936e9d438197335653d3f0470396ccbe750` |
| code/rotation.py | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` |
| code/newlower.py | `13a8ed430e44bd122447b6c9d726d2bec70b776c` |
| covariance.tex [C] | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| pairing.tex [P] | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| overlap.tex [O] | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| directional.tex | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| thresholds.tex [T] | `50b7746bb5cd83f07008a261c2822928fb35a93c` |

The SHA-256 of angular.tex is `06c8669ca47d016b9e483d3754a0535425397e71ac2044345c6e8ba1205cb891`. I used the text of the target reproduced in the packet. I read [U], [P], the contact and subsequent reduction in [C], [O] §1 including Theorem 1, [T] Theorem 1 and normalization, and the related projection and positivity arguments in directional.tex §§6–7. I use the earlier overlap equivalence and openness theorem as inputs. I have not independently established their entire proofs, rederived the low-order polynomial certificate by an independent method, or audited the separate entropy theorem. I checked the input from §1 of angular.tex, including the rotation and Hermite normalizations and a rerun of its supplied arithmetic. My independent computation concerns (finite) and [U] (3).

## Projection and Fourier normalizations

In §1, the angular average of the squared difference over a quarter turn is $2B^2$ for the signed quadratic and $4B^2\mathbb E_\theta\min(p^2,\cos^2\theta)$ for its absolute value. The two Gaussian arguments are independent at that separation. The squared Fourier amplitude contributes with factor $1/2$ to the autocorrelation, and the coefficient of $\cos(2jt)$ in $\cos^{2n}t$ is $2^{1-2n}\binom{2n}{n-j}$. The phase shift when $A<0$ does not affect the squares. At $B=0$ the nonconstant terms vanish. Thus the nonpositive weighted Hermite sum gives the lower variance bound with the stated direction. The constant branch $p\ge1$ gives $1-90291/200000>0.3$. The derivative bounds give $8+171((4/\pi)^2+16/\pi)<2000$ for the interpolation step. The rerun gives excess $116005963127/200000000000000$ after the interpolation loss.

In §2 let $Z=\operatorname{sgn}(D_w)$, with value zero at zero. For a constant $b$ and centered quadratic $L$, the variance bound implies
$$
 |\langle Z,b+L\rangle|^2
 \le (\mathbb E|b+L|)^2\le b^2+c\|L\|_2^2 .
$$
Duality gives $M^2+Q^2/c\le1$. Combining with the unit norm bound with weight $\theta=cu/((1-u)(1-c))$ on this constraint gives coefficients $1$, $1/(1-u)$ and $(1-c-u)/((1-c)(1-u))=1/(1+r(u))$. The weight is in $[0,1)$ throughout the indicated range. In particular $u_1=0.298<0.3$, despite its proximity to the endpoint. Weighted Cauchy–Schwarz gives (projection), including the case of a zero projection or zero response.

For $v=\sqrt y\,\eta/r_v$ one has $|v|^2=2z$ with $z=yU$. The variance of $\cos(g\cdot v)-1$ is $(1-e^{-2z})^2/2$. Pairing with $g_i g_j-\delta_{ij}$ gives $-v_i v_j e^{-z}$, hence the centered quadratic component is $-e^{-z}((g\cdot v)^2-|v|^2)/2$. Its squared norm is $2z^2e^{-2z}$. The residual is $e^{-2z}(\cosh(2z)-1-2z^2)$, bounded by $(2z)^4/24$ by the third-order Taylor remainder and $e^{-2z}\cosh(2z)\le1$. Both pieces vanish for $U=0$. The orthogonal projections act on the Gaussian factor alone, so phase Plancherel applies to their complexifications. The factor from $|W_{C_+}|^2$ is $W_Ce^{-aU}$, while the source norm uses $H(-a)$ and the mixed product uses $W_C$. There is no second tilt in either mixed pairing.

## Reconstructing the savings

[C] gives $H(y)\le(1+y)^{-k}$ for $y>-1$ and $\mathbb EU=k$. In [U], $C_++C_-=C$ and $1-a>0$, so the asymmetric convolution preserves the jump identity. The sender-dependent multiplier has already been bounded pointwise using $\lambda m_-\le m_{-,w}\le\Lambda m_-$. The resulting $2P_a+l$ has source $m_-$ independent of $g$, which justifies averaging the absolute response before Cauchy–Schwarz. The Gaussian mark mixture contributes $r_v^{-2s}$, so the jump upper bound has $r_v^{2s}$.

Write $L_s=\Gamma(1-s)/s$, $V_s=\mathbb E U^s$, and $I=L_sV_s$. The inverse-weight integral is $t_*^{-s}B_0 E_0$. Dividing the weighted response integral by $I$ leaves the outside coefficient at most $E_0(1-a)^{-k}t_*^{-s}$ since $I\ge B_0$. For the second moment $3/2-2e^{-z}+e^{-4z}/2$ the two integrals, normalized by $L_s$, yield $A$ and $F$ respectively. Changing variables in the second gives $U^{1+s}$, essential for the common factor $M$ in [U]. The small-$z$ behavior is quadratic, and the large-$z$ second moment is bounded. The Gaussian tilt makes the needed positive moments finite. These integrations use $0<s<1$.

The projection bound changes the weighted response by $-uQ+r(u)T$ in the $t_*y^{-2-s}$ part. Direct integration gives
$$
 L_s^{-1}\int Q(z)z^{-2-s}dz=s2^s,\qquad
 L_s^{-1}\int(Q+T)(z)z^{-2-s}dz
 =\frac{4^{1+s}/2-2^{1+s}}{1+s}.
$$
Here all integrals are over the positive half-line. The second identity follows from half the exponential remainder at $4z$ minus the remainder at $2z$. Subtracting the first gives $s2^s d_s$ for $T$. Thus the constant choice $u_2$ yields $F_2$ as printed.

Switching only on $0<y\le\delta$ gives a lower bound on the additional saving, before the factor $t_*$, of
$$
 2\Delta u\left[\frac{\delta^{1-s}}{1-s}\mathbb E U^2e^{-aU}
   -\frac{2\delta^{2-s}}{2-s}\mathbb E U^3e^{-aU}\right]
 -\frac{2\Delta r}{3}\frac{\delta^{3-s}}{3-s}\mathbb E U^4e^{-aU}.
$$
Here $\Delta u=u_1-u_2$, $\Delta r=r(u_1)-r(u_2)$. The bound follows from $e^{-2z}\ge1-2z$ even where the right side is negative. The tilt by $U/k$ removes one power in every moment, giving $D$, $3/4$ and $11/5$ as the first value and two upper bounds. In particular $r(u_1)=104.3$, $r(u_2)=0.7$. The resulting affine factor is
$$
 H(D)=\frac{37}{125}\left(D-\frac{3(1-s)}{80(2-s)}\right)
        -\frac{2849(1-s)}{30000(3-s)}.
$$
After division by $I$ the coefficient is $(k/V_s)s\delta^{1-s}/\Gamma(2-s)$. If $H(D)<0$, the everywhere-$u_2$ choice guarantees zero saving, which justifies dropping the Gamma divisor even in that case. Without this fallback the sign would be problematic.

The tangent inequality yields $(1-aj)J+aM\le w_0$ and $\mathbb E_*e^{-aU}\le X(D)$. Hölder gives $M\le(k/V_s)D^sX(D)^{1-s}$. Substitution for $B>0$ gives the bracket in (master), with the same $k/V_s$ on the saving and the $BS(D)$ term. The saving must be subtracted before maximizing over $D$. The pointwise estimate [U] (3) and $H(5)\le6^{-k}$ for the **contact Laplace transform** give $0<D\le\bar D$. The symbol $H$ here is reused in the paper for the affine saving.

## Two numerical checks

I ran the three supplied Python certificates with assertions enabled using Python 3.9.6 and compared stdout byte for byte with their accompanying text files. All matched. The [P] verifier also returned only the zero constant among nonpositive coefficients, with first positive coefficient $371831328/25$.

I checked the sign of the Taylor remainders for [U] (3), the positive Möbius-substitution binomial coefficients tested by split.py, the fixed-point reciprocal and product rounding, both logarithm tail ranges, and the exponential range reduction. The exponential error $2\cdot2^{-17}/17!$ and both logarithm errors $2r^{2n+1}/(1-r^2)$ are smaller than $10^{-14}$ before their stated propagation. The scalar intervals are closed, since $10^4$ divides $10^{14}$. The recomputed least squared slack bound is $2167702006394/10^{14}$ on $[9705/10000,9706/10000]$. The script's last assertion checks only positivity. **Minor reproducibility suggestion** — strengthen that assertion to `1000*lo > 21*B`. The actual printed integer proves the stronger comparison, so this is no mathematical gap.

For the independent check run `python3 -B work/split_independent.py` from the workspace root. The script uses no supplied arithmetic or numerical output. It avoids logarithms by enclosing rational powers with 37-bit dyadic exponents and directed integer square roots on a $2^{-56}$ grid. The exponent rounding direction depends on which side of one the base lies. All later rational operations are exact. The exponential base for $g_*$ is bounded by a positive Taylor sum at one plus its geometric tail. The bounds on $w_0$ use opposite signs of the Taylor remainders at $-0.51$. For [U] (3), divide by $u^2$ for $u>0$ and use
$$
 \big(u-(1-e^{-5u})/5\big)/u^2=5\int_0^1(1-v)e^{-5uv}\,dv .
$$
Both sides of the normalized inequality decrease, so adverse endpoints and one-sided Taylor sums on 1100 closed intervals suffice up to $11/10$. The normalized slack is at least $0.001990648$. At zero the undivided inequality is equality. For larger arguments the bound $1/(ae)<(27/50)(9/11)$ suffices.

For (finite), $sk$ increases with $s$ and $\bar D$ increases with $k$ since $(1-6^{-k})/k=\int_0^{\log 6} e^{-kt}dt$. I used separate rational upper and lower expressions on each interval, bounding the product for $E_*$ factor by factor and using $0<\bar D,X(\bar D)<1$ for the powers. The positive lower bounds for $H(\bar D)$ and the logarithmic derivative of $S$ were also checked before use. Bisection yielded **660** contiguous closed intervals whose lengths sum to $3/10$. The minima of certified lower bounds, rounded down, were as follows.

| Quantity | Lower bound |
|---|---:|
| $B$ | 1.397334873 |
| $\bar D$ | 0.366629040 |
| $X(\bar D)$ | 0.583863587 |
| $H(\bar D)$ | 0.094514282 |
| $Y(\bar D)$ | 0.551008338 |
| $Y'(\bar D)$ | 0.487062317 |
| $(1+2P_*)^2$ minus the scalar cost | 0.023003614 |

The last lower bound occurs on $[6153/6400,984603/1024000]$. The two minima reported by the different algorithms are enclosure bounds, so they need not agree in value or location.

## Endpoint, sign and transfer checks

The Euler product for $E_0$ gives the retained 16 factors, with the omitted subtracted fractions summing to at least $sk\int_{18}^\infty x^{-2}dx=sk/18$. The expansion for $\log\Gamma(2-u)$ in [U] has positive coefficients from degree two on. The independently verified inequalities $H_{20}-1/40-0.577>\log 20$ and $\sum_{m\ge2}m^{-2}>0.6$ give $1/\Gamma(1+s)\le g_*$. For the former I used the degree-24 lower exponential sum at the proposed upper bound on $\log 20$.

Since $X(\bar D)>0$, $X$ remains positive on the whole feasible interval. Concavity of the weighted geometric mean and $Y'(\bar D)>0$ imply $Y(D)\le Y(\bar D)$, also by continuity at zero. Its terminal positivity permits replacing $1/V_s$ by $E_0/\Gamma(1+s)$, even if the actual $Y(D)$ were negative. The bounds on scalar functions persist for a fixed $s<1$ when $k$ is chosen just below $k_0$. No continuity of optimizing covariances is needed. The artificial endpoint $s=1$ is confined to the scalar formulas. The PDE exponent uses $2k(2+2s)<1$ strictly.

The denominator $P_*$ changes branch at $3/4$ and ties again at 1. Clipping at $999/1000$ first matters at $249/250$. For $P_*>0.999$, the squared cost of this clipping is at most $9-2.998^2=0.011996<0.021$. This yields a strictly positive dissipation margin at the claimed ratio boundary. For $R=1$ the coefficient is exactly $-1$. For $0<s\le0.3$, $(4-s)(2-s)\ge3.7\cdot1.7>6$ and $6s/(4-s)\le18/37<0.75$, so [P] suffices. On $[0.3,0.7]$, $s(1-s)\ge0.21$, $(3+s)/4-(s+0.2)\ge0.025$ and $s+0.2\le0.9$, so [U] suffices. Both joins are covered, while $s=0$ is excluded by hypothesis.

Finally the change is solely to the contact estimate. Away from contact [C] retains the symmetric absolute jump bound. At contact $I\ge B_0>0$ and the margin is independent of the proposal rate, giving exactly the bound needed in [C] §4. The determinant-preserving shear derivative still vanishes. The positive Fourier shell gain $(1-2k(2+2s))/2$ in [C] §5 survives. This uses its own $L^2$ phase estimate, with no need to assume the different order condition of directional.tex. The observation law includes time and position at a common independent uniform clock, with the same annular rule for both starts. This matches [O] Theorem 1, including its local classical convention and full exterior velocity data. The result gives at least $R\le 1+1000/999$ at every order and dimension, in particular ratio two. If [T] is applied to a fixed pair $(d,s)$, openness gives a strict lower bound for the critical ratio beyond the stated sufficient boundary.
