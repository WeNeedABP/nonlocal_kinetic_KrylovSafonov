# Independent audit of the two-moment contrast bound

**Verdict — NO_GAP_FOUND.** I found no mathematical or certificate defect affecting the theorem, equality case, all-order corollary or stated numerical examples. The argument establishes sufficiency for each fixed tuple. It leaves the connectedness question unresolved when failure occurs.

## Scope and provenance

I reviewed the entire `extra.md` supplied with the 13 December 2026 audit packet, including its embedded Python program. I used the target reproduced in the packet and the local classical convention in O §1. I checked the supporting arguments directly from the proof files, reconstructed the inequalities below and ran the exact computations locally with Python 3.9.6 and assertions enabled. I used no earlier audit verdicts. This review concerns the two-moment theorem and its implications only.

I obtained these Git blob IDs with `git hash-object` on the supplied files. Paths in the table follow `research/2026-12-13-`. The candidate and O match the packet. U's pinned C and P match the copies used here.

| File | Git blob |
| --- | --- |
| shape/audit_packet.md | `5ebf2c30d4e90fb3f54445287f356c40a3fa1593` |
| shape/proof/extra.md | `55eb55af4e0891786edcdf598065ec69e05a420a` |
| explicit/proof/covariance.tex (C) | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| explicit/proof/pairing.tex (P) | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| explicit/code/verify_pairing.py | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| entropy/proof/newlower.md (U) | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| entropy/proof/angular.tex (G) | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| entropy/code/rotation.py | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` |
| entropy/proof/linear.tex (L) | `819313c3ddff8651f9e56a24ea11b173268f84e4` |
| entropy/code/linear.py | `47fcebc07a5314531a4aa187a04df14b919a9c03` |
| characterization/proof/overlap.tex (O) | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| characterization/notes/contrast_new.md, §§4–5 | `34420e0793ba4b2b40ff24903aa62a81cbc1833f` |
| endpoint/proof/clean.tex | `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19` |
| endpoint/code/verify_clean.py | `ae5a11707b1343b066a413da3bead0870f6b01ce` |
| endpoint/proof/endpoint.tex, Theorem 1 hypotheses | `7653f4d78b71301fa61f129ef9e7995975aae11b` |
| endpoint/proof/gramian.md | `e91fca66b978161241e1228f316e9fe748ff0010` |
| explicit/proof/directional.tex | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |

## Reconstruction of the sensitive steps

**The joint moment bound.** For each row of (2), multiplying by positive $z$ gives exactly the displayed difference. At $z\ge10$, $mT_8(0.74)>\ell$ covers the positive exponential on the left, and $z^2e^{-az}<1$ by monotonicity. On the bounded intervals odd degree gives a lower Taylor bound at $-bz$, even degree an upper bound at $-az$, and the positive exponential tail at $az$ costs at most twice the first omitted term. The latter even polynomial at $-az$ is positive, so replacing $z^{1.9}$ by the stated tangent majorant preserves the lower bound. The change $z=x^{10}$ on the first interval gives integral exponents without changing its image. I verified the powers and factors against the program.

Under the tilt $U/k$, the expectations of $W_y$ and $L_b$ are $(H(-y)-1)/k$ and $1-(1-H(b))/(bk)$, including an atom at zero in the initial law. Both upper bounds use the correct direction of C's Laplace comparison. The $3/4$ bound follows from L with argument $aU/0.85$ and the prefactor $(0.85/a)^{3/4}$. Adding $\ell(H_0-H)/k$ to either lower-power majorant is valid because $H\le H_0$.

**The asymmetric split and projection.** The contact variation of $C_{22}$ preserves positive definiteness for $y>-1$ and multiplies the determinant by $1+y$. At zero the Laplace transforms agree, giving the first moment and the second-moment upper bound by differentiation. U's split has squared source norm $H(-a)$, response Fourier weight $W_Ce^{-aU}$ and cross weight $W_C$. Keeping the actual source norm leaves the inverse-weight integral $t^{-s}B_0E_0$ unchanged. The replacement $B_0/I\le1$ is legitimate since the squared response is nonnegative.

G's rotation comparison follows by expanding the absolute quadratic both in angular harmonics and in even Gaussian Hermite degrees. The eight dual coefficients have nonpositive pairing with every such degree. The angular lower bound survives the second-derivative interpolation error. Duality against the sign of the response then gives coefficients $1-u$ and $1+r(u)$ on the two nonconstant squared norms. The projection is in the Gaussian mark alone, so one can average the absolute value before Cauchy–Schwarz. Integrating $Q$ and $Q+T$ against $z^{-2-s}dz$, with prefactor $s/\Gamma(1-s)$, gives $s2^s$ and $2^{1+s}(2^s-1)/(1+s)$. This yields $F_u$ for any chosen $a\in(0,1)$.

At each nested cutoff, the actual change in projection is from $u_{i-1}$ to $u_i$. The changes telescope pointwise. Before normalization the lower bound on the saving at step $i$ is

$$
 k\left[
 \frac{2\Delta_i u\,D\delta_i^{1-s}}{1-s}
 -\frac{4\Delta_i u\,S_2\delta_i^{2-s}}{2-s}
 -\frac{2\Delta_i r\,S_3\delta_i^{3-s}}{3(3-s)}
 \right].
$$

Here $S_2\le(1+k)/(ae)$ and $S_3\le4(1+k)/(ae)^2$ by the tilted first moment. After multiplying by $t/I$ the sum is at least $k/\mathbb E U^s$ times $\sum_i W_i(2\Delta_i u D-C_i)/\Gamma(2-s)$. One can keep the unmodified projection whenever the sum is negative. For a positive sum, $\Gamma(2-s)\le1$ allows dropping its reciprocal. This proves the sign-sensitive saving in (3).

**Eliminating the moments.** In each row the interpolation weights are nonnegative, sum to one and have barycenter $s$. The resulting coefficient on $D$ is $\alpha\beta-2\sum_i W_i\Delta_i u>0$. The other moment coefficients and error terms are nonnegative. Thus the upper bound $Y-\ell HZ/k$ is itself nonnegative at the actual $H$, so replacing $1/\mathbb E U^s$ by $Eg$ preserves the inequality. Also $Z>0$. Maximizing the resulting quadratic on $H\le H_0$ gives exactly $H_*$, without needing any control of the moment bounds at unrealizable values of $H$.

For the Gamma product tail the difference of denominators is $n(1+2\rho-s-k)+\rho+\rho^2-sk$. With $n\ge17$, the pairs $(\rho,k_{\max})=(0.09,5/32),(0.07,0.131)$ each give a positive lower bound even using $s\le1$. The second bound on $k$ follows at $s\ge0.914$. The reciprocal differences then telescope as claimed. L's cubic reciprocal Gamma bound follows by keeping three terms of U's expansion and using the indicated lower bounds on the two series.

## Certificate and source checks

I extracted the Python fence from the candidate unchanged and executed it from the workspace root. The imported prefix of L changes only the comparison value. Its integer floor and ceiling operations enclose the four product endpoints and reciprocals of positive intervals. The logarithm remainders at the two certified radii and the reduced exponential remainder are each below $10^{-14}$. The factorizations represent $(1-\tau)^{-k}$, $(1+b)^{-k}$ and the geometric sequence of cutoffs with the correct exponents. I checked the affine power conversion to Bernstein form, the common denominators, and both half-interval coefficient shifts. The six leaf-count and depth pairs were $(4,3),(1,0),(5,4)$ and $(7,6),(1,0),(4,3)$. L's two checks gave $(3,2),(4,3)$.

All 23,570 closed cells passed, with shared endpoints checked in both applicable branches. The following are the exact minimum lower endpoints on the program's scale.

| Order interval | Minimizing cell's left endpoint | Squared margin times $10^{14}$ |
| --- | --- | ---: |
| $[0.24,0.5]$ | $1200/5000$ | 15734275379479 |
| $[0.5,0.6]$ | $2999/5000$ | 3353927881911 |
| $[0.6,0.785]$ | $7567/10000$ | 8008854106054 |
| $[0.785,0.914]$ | $17590/20000$ | 2819153108976 |
| $[0.914,0.96]$ | $38399/40000$ | 319475864899 |
| $[0.96,0.975]$ | $194999/200000$ | 291916714463 |
| $[0.975,1]$ | $497637/500000$ | 111575332245 |

For $s\le0.24$, P's advantage is $1/(6s)-103/150>0$. I checked its paired-translation estimate, small-mark correction from C, cancellation of the two scaled Laplace errors and the positive-factor polynomial comparison. The pairing certificate reproduced the sole zero constant and 100 positive coefficients. L's first branch only needs $0<s<1$ and $F_u>0$ to set $aj=s$ and $\beta=0$, so the additional range down to $0.24$ is legitimate. The angular certificate reproduced the maximum $-4233600$ for indices 1 through 19, negative shifted coefficients thereafter and nodal lower bound $0.30073261770626$, sufficient after interpolation.

**Passage to the equation.** At each fixed $s<1$, strict signs and the margin persist by continuity for $k$ just below $k_0$. This choice precedes the choice of rule. The positive square root gives $(R-1)\int P_a\,d\nu<I$ with a strict relative margin even on the proposed boundary. At $R=1$ the dissipative term is $-I$. Since $I\ge B_0>0$, U supplies exactly the negative jump estimate at maxima required in C. The auxiliary split leaves C's objective and shear derivative unchanged. C's absolute bound away from contact still uses the original symmetric split.

In C §§4–5 the upper derivative bound is integrated in the negative shear direction. Disjoint frequency regions would force growth proportional to $n$ against $O(n^{2k})$, excluding a diverging maximum. The phase power $2k(2+2s)<1$ gives positive decay for the cutoff spatial frequency shells. Tightness and the selection of a background jump with broad post-velocity yield strong compactness and positive limits of the recorded time-position densities. The conditional cutoff estimate is uniform in the starting law, so restriction to the retained flight can be handled by domination. O §§2, 4–5 give the required direction from that overlap to the estimate. In particular the squared jump identity transfers position overlap to phase overlap, and the normalized stopped pair argument uses a common annular rule. The local extension pays for omitted receiving tails and approximates the interval of possible generators by retaining the full lower background. This does not require continuity of the given kernel or derivative control of the exterior data.

**High-order implication.** I checked the high-order test in `clean.tex` against (1)–(9) of `gramian.md` and the tilted Gaussian and projection arguments in `directional.tex`. Where this branch improves P one has $r=(1-s)/s<1/2$, inside the range of those estimates. The covariance Schur complements, the weighted square estimate with the radial average inside the second square, and the scale integration at fixed clock give the coefficients stated in `clean.tex` at $l=1/2+r$. Optimizing $\delta$ gives the strict comparison there. The three polynomial sign checks reproduced the claimed bounds $2,8,106$. The resulting strict absorption permits fixing $q>1$ before the rate limit. The projected gain $q-1-\sigma\beta>0$ then suffices for the same overlap argument.

Finally a failure requires $y=R-101/50>0$, $s>1/(1+2y)$ and $y+127/100>1/(3d(1-s))$. Eliminating $s$ gives $12dy^2+(381d/25-4)y>2$. Rationalizing its positive root gives the stated cutoff, with equality allowed. For the three sample ratios the polynomial minus two is respectively $-11757/10^8$, $-1284/9765625$ and $-5011/25000000$. This verifies all three rounded-down examples. These exclusions do not imply an interval of failures.

## Issues

No correction is required for the reviewed mathematical claims. The local snapshot does not contain the candidate's relative target link destination. The packet reproduces the target explicitly, so this did not impede the review. The certificate depends on the cited version of `linear.py`, including its literal prefix delimiter.
