# Independent review of the joint tilted-moment test

**Verdict — NO_GAP_FOUND** for the stated sufficient condition, its strict dissipation at equality and the necessary restrictions on bad orders.

Reviewed 13 December 2026. The subject is `research/2026-12-13-shape/proof/tilt.md`, 9,251 bytes, blob `8cfb620aea7feaeb2e79e2ea825a1f2bb7260917`, SHA-256 `08427499f959749b9aaae5a188276b80ede4d32c3e9563966b6d5e0efdce662d`. I computed these identities from the bytes reviewed. I used the exact marked problem in `checkpoint.md` (blob `b9934cda39b2cc2ed593e54d12230708f81da6eb`) and the classical convention of O §1.

I reviewed the entire argument, including the embedded Python and the relevant implications of the earlier proofs. I checked the full velocity exterior, increment evenness at each sender, the distinction between a single rule and independent starting laws, and the Euclidean norm on the requested interior. The result concerns each fixed tuple. It gives no criterion for connectedness when the bad set is nonempty. This is a mathematical review with exact calculations, without formal verification.

## Source versions

Paths in this table start at `research/2026-12-13-`. Each identifier is the blob hash of the bytes read.

| Dependency | Path suffix | Blob |
|---|---|---|
| L | `entropy/proof/linear.tex` | `819313c3ddff8651f9e56a24ea11b173268f84e4` |
| L certificate | `entropy/code/linear.py` | `47fcebc07a5314531a4aa187a04df14b919a9c03` |
| G | `entropy/proof/angular.tex` | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| G quadratic lemma | `entropy/code/rotation.py` | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` |
| U | `entropy/proof/newlower.md` | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| P | `explicit/proof/pairing.tex` | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| P certificate | `explicit/code/verify_pairing.py` | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| C | `explicit/proof/covariance.tex` | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| O | `characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| High-order branch | `endpoint/proof/clean.tex` | `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19` |
| High-order signs | `endpoint/code/verify_clean.py` | `ae5a11707b1343b066a413da3bead0870f6b01ce` |
| Moving covariance | `endpoint/proof/gramian.md` | `e91fca66b978161241e1228f316e9fe748ff0010` |
| Directional estimates | `explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |

## Joint bound and polynomial check

Varying the velocity entry in C multiplies the determinant by $1+y$ and the squared-frequency weight by $e^{-yU}$. This gives the contact bound on both sides of zero, including the finite exponential moments at $a$ and $\tau$. Differentiation gives $\mathbb E U=k$. Under the tilt by $U/k$, the terms $W_a,W_\tau,L_b$ integrate to $(H(-a)-1)/k,(H(-\tau)-1)/k,1-(1-H(b))/(bk)$ respectively. Each identity holds with a possible atom at zero. The coefficients of $H(-\tau)$ and $H(b)$ are positive. Keeping the negative term in $H(-a)$ yields exactly (2).

In (1) the factor $z$ clears both denominators. For the two negative exponential arguments the odd and even truncations respectively lower the positive term and enlarge the subtracted term. For the positive arguments the degree 80 polynomial is a lower bound and twice the first omitted term bounds the $az$ tail since $az\le 8.5$. I recovered the polynomial and the binomial conversion to degree 199. The integer shifts in the two subdivision rows multiply every coefficient by the same positive factor at each split. The printed six leaves and depth five are correct.

I also checked this polynomial independently. Let $p$ be the lower polynomial in the original variable. For each $i=0,\ldots,31$ I expanded by exact rational shifts and the binomial theorem

$$
(1+X)^{199}p\left(\frac5{16}\left(i+\frac{X}{1+X}\right)\right).
$$

All 6,400 coefficients were positive except for the zero constant when $i=0$. This covers the entire closed interval including its right endpoint by the leading coefficient. Beyond 10 the strict Taylor comparison for $m e^{0.6}$ and monotonic decrease of $z^2 e^{-az}$ give the positive residual stated in the proof.

## Reduction to (3)

For the two positive Gaussian factors the convolution covariances add to $C$, and the source norm squared is precisely $H(-a)$. The multiplier stays on that source, so the excess after convolution lies between zero and $(\Lambda-\lambda)m_-$. The unweighted cross pairing still gives $-l(y)$. Averaging the absolute response over the Gaussian mark before applying Cauchy–Schwarz is valid because $m_-$ is independent of that mark. The source integral is $H(-a)t^{-s}B_0E_0$. The response integral is divided by $I$ and $B_0/I\le1$ accounts for the other normalization.

I checked G's variance estimate through the Hermite correlation identity, the signs of its eight-harmonic combination, and its angular interpolation error. The dual bound allows every $0<u<0.3$, including $0.2997$. The projection replaces $F$ by $F_u$ on the part carrying $t/y$. On $y\le\delta$ the additional gain before the factor $t$ and division by $I$ is at least

$$
 \frac{k\delta^{1-s}}{1-s}
 \left(2(u_1-u)D-B_1\right).
$$

This follows by integrating $2z^2-4z^3$ for the quadratic contribution and $(2/3)z^4$ for the remainder with $z=yU$. The two error moments are at most $(2/(ae))^2<3/4$ and $(3/(ae))^3<11/5$. Using the better of the baseline bound and this bound gives the positive part before using $\Gamma(2-s)\le1$. Thus the signed lower saving remains valid even when the bracket is negative. The tangent at $j$ subtracts $aA/(1-aj)$ from $tF_u$. Convexity in the exponent bounds $S_s$ by $4(1-s)M+(4s-3)D$. These checks give the sign and every factor in (3).

## Scalar inequalities and reproducibility

For $s\ge0.93$ one has $k_0<0.13$. The product comparison uses $(n+0.07)(n+1.07)-(n+1)(n+0.13)=0.01n-0.0551>0$ for $n\ge17$. The reciprocal sum telescopes to $1/17.07$, giving the stated denominator by the exponential bound. L's three-term upper bound for the reciprocal Gamma function has the correct signs. The comparison $1/\mathbb E U^s\le E_0/\Gamma(1+s)$ follows from $I\ge B_0$.

The positive denominator assertion in the interval division by $2F_1\ell$ certifies $F_1>0$. Independently, $2^s>9/5$, $d_s\ge0$ by the nonnegative integrated remainder in G, $A\le0.38$ and $F_u\ge1.84$ imply $\beta>2.63$. Since $4s-3\ge0.72$ and $W\le1.8$, the slope of $Y$ is positive. Its constant is nonnegative. This justifies replacing the reciprocal moment by its upper bound before using (2). Maximizing the resulting concave quadratic over $0\le H\le(1-a)^{-k}$ gives the displayed clipped vertex. Dropping other constraints linking $H$ and $D$ is safe for an upper bound.

I ran the embedded certificate as written from the repository root under Python 3.9.6 with assertions enabled. The minimum squared slack lower bound was $295235915117/10^{14}>0.00295$ at the cell beginning at $79870/80000$. Every cell endpoint lies on the integer grid since $80000$ divides $10^{14}$. Multiplication uses all four endpoints, division requires a positive lower denominator, and the two endpoint minima enclose the minimum of the quantities. I verified the initial exponential and logarithm errors against $10^{-14}$ by exact rational comparisons. The stated power decompositions retain the exact expressions. These are interval checks on closed cells.

I also ran the four separate certificates in the table. The angular nodal minimum lower bound was $30073261770626/10^{14}$ with strictly positive excess after interpolation. L gave positive squared slack on all four ranges, with overall minimum $2052128703201/10^{14}$. Both power inequalities passed. P gave one zero constant and 100 positive coefficients. All three high-order sign tests passed. The standalone final constants of U and G are unnecessary for this argument.

## From the scalar margin to the target

For $s\le0.93$, L's linear ratio allowance exceeds the proposed bound because $(1-s)(1/(2s)-1/4)$ is decreasing there and its endpoint exceeds $1/55$. P supplies L's lowest-order range. For larger fixed $s<1$, strict scalar slack persists by continuity for $k<k_0$ sufficiently close. This choice precedes any varying rule. The relative margin gives $J_C\le-c E(C)r_v^{2s}$ using $I\ge B_0>0$. At $R=1$ the lower background alone gives the negative term.

I checked C §§1–2 and 4–5 with this substitution. The shear derivative still vanishes at the maximizer of the same functional. The symmetric absolute estimate at other covariances is unaffected. The one-sided derivative bound is integrated toward negative shear. Finitely many separated frequency regions contradict a diverging maximum since $2k<1$. The resulting phase exponent $2k(2+2s)<1$ leaves a positive power in the averaging estimate. Velocity cutoffs, tightness and compactness then allow the broad-flight argument to give positive densities almost everywhere in any limit of time-position observations. The argument chooses the test approximation before fixing the small flight duration, using the uniform conditional density bound.

For O's sufficient implication I checked the common-rule approximation, the squared terminal test bounding position overlap by a constant times the square root of terminal overlap, and the normalized stopped comparison giving a positive Euclidean exponent from terminal overlap. The local cutoff in O uses the actual exterior bound and then pays the receiver tails. Its only individual regularity inputs are those in the stated local classical convention. The blow-up argument uses equal-time, equal-velocity matching and rotates and rescales one common annular rule. Thus it requires no symmetry between senders, no uniform derivative bounds, and no regularity of the original kernel.

Finally I checked the separate high-order input in `clean.tex`, including the substitution $l=1/2+(1-s)/s$ in the moving covariance estimate, its sign conditions, and the return through the directional averaging and positivity bounds. With $x=R-2$, failure forces both $1-s<4(x-1/55)$ and $1-s>4/[3d(5+4x)]$. Their strict compatibility gives exactly $3d(5+4x)(x-1/55)>1$. The empty-set corollary follows directly from the new sufficient condition.
