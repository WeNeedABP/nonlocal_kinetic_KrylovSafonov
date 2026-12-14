# Audit of the uniform linear contrast improvement

**NO_GAP_FOUND** — 13 December 2026

## Scope and provenance

I checked the sufficient condition $s(2R-3)\le26/25$, including equality, and the resulting all-order sufficient ratios for the local classical problem in the audit packet. Here $R=\Lambda/\lambda$, $d\ge1$, $0<s<1$, and the estimate is Euclidean with constants allowed to depend on the tuple. Observation includes time and position. The result does not settle whether a nonempty failure set is connected.

I reviewed the proof and the inputs it uses from the source files, reconstructed the angular, projection, moment and scalar inequalities, and ran the arithmetic with assertions enabled in CPython 3.9.6. This was a separate audit of the supplied files. I used the packet for the target and the assigned blob for the addendum, which is absent from the packet's version table. I computed the following Git blob IDs from the actual bytes. Paths omit the common prefix `research/2026-12-13-`.

| Source | Git blob |
|---|---|
| shape/audit_packet.md | `5ebf2c30d4e90fb3f54445287f356c40a3fa1593` |
| shape/proof/addon.md | `d893c1f8a61f13c97da0002f74a81a66003ba63e` |
| shape/proof/extra.md | `55eb55af4e0891786edcdf598065ec69e05a420a` |
| G, entropy/proof/angular.tex | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| L, entropy/proof/linear.tex | `819313c3ddff8651f9e56a24ea11b173268f84e4` |
| U, entropy/proof/newlower.md | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| entropy/code/rotation.py | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` |
| entropy/code/linear.py | `47fcebc07a5314531a4aa187a04df14b919a9c03` |
| C, explicit/proof/covariance.tex | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| P, explicit/proof/pairing.tex | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| explicit/code/verify_pairing.py | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| D, explicit/proof/directional.tex | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| endpoint/proof/clean.tex | `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19` |
| endpoint/proof/gramian.md | `e91fca66b978161241e1228f316e9fe748ff0010` |
| endpoint/code/verify_clean.py | `ae5a11707b1343b066a413da3bead0870f6b01ce` |
| endpoint/code/verify_gramian.py | `227561450d07eeb50146c7ba55ba23a6f88f5a32` |
| O, characterization/proof/overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |

## Analytic checks

**Angular bound.** For the independent Gaussian rotation in G §1, the mean squared difference across a quarter rotation gives the original variance and the absolute-value variance after division by two. Their respective angular integrands are $B^2$ and $B^2v(p)$. The second expression in the dual inequality adds a sum whose expectation is nonpositive, by the Hermite expansion of the even absolute value and the cosine coefficients of $\cos^{2n}t$. The integer test for that sign has maximum $-4233600$ on $1,\dots,19$ and all nine shifted coefficients negative. In the other dual inequality, $|a_j'|^2+|a_j a_j''|\le16/\pi^2+16/\pi$ and $\sum|b_j|<171$ give the stated second derivative bound even after adding $8$ for $v$. I checked the sine recurrence, Taylor enclosures, Machin identity and interpolation loss in the rotation certificate. The minimum lower bound at the 2049 nodes is $30073261770626/10^{14}$ at index 755. Subtracting the loss and $0.3005$ leaves exactly $16005963127/200000000000000>0$. The constant branch gives $1-90291/200000=0.548545$.

**Projection.** Set $b=0.3005$ and $c=1-b$. The dual constraint on the sign's mean and quadratic components is $M^2+Q^2/c\le1$. Mixing it with the ordinary squared-norm constraint with weight $cu/((1-u)b)$ gives inverse weights $1,1/(1-u),1/(1+r(u))$, where $r(u)=cu/(b-u)$. The weight is in $[0,1]$ for $0\le u<b$. The Fourier quadratic norm is $2z^2e^{-2z}$ and the remaining variance is $e^{-2z}(\cosh(2z)-1-2z^2)$. The integrated correction to $F$ is $-s2^s(u-r(u)d_s)$. The asymmetric split changes only the common factor $e^{-aU}$ of those norms.

**Source and moments.** At a maximizing covariance in C §2, variation of the velocity entry gives $H(y)\le(1+y)^{-k}$ on $y>-1$, $\mathbb E U=k$ and $\mathbb E U^2\le k(k+1)$. The split in U §§1–2 works for every $0<a<1$. Its source squared norm is exactly $H(-a)$ and its mixed signed integral is $-I$. The inverse weight integral in Cauchy–Schwarz is $t^{-s}B_0 E_0$ and $I\ge B_0$, accounting for the single outside $E_0$. The exponential tangent at $j$ gives the claimed $\beta$.

For both rows of extra §2 I checked the multiplication by $z$, odd lower and even upper Taylor substitutions, positive-exponential tail and tangent to $z^{9/10}$. The interval starting at zero uses $z=x^{10}$ for that power. The degree and affine coefficient conversion, common positive denominator and shifts in the Bernstein recursion agree with the polynomial. The six reproduced leaf-count and depth pairs are $(4,3),(1,0),(5,4)$ and $(7,6),(1,0),(4,3)$. For $z\ge10$ the positive exponential comparison follows from the degree-eight sum, and $z^2e^{-az}$ decreases there. Under the tilt the $W_a$ term gives $(H(-a)-1)/k$, explaining both the $+\ell/k$ in $B_r$ and the subtraction $-\ell H/k$. A possible atom at zero makes no extra term. The rescaling in the $3/4$ bound and the maximum at $1/(2a)$ for the $1/2$ bound are correct. The L polynomial checks reproduced $(3,2)$ and $(4,3)$.

**Range split.** The difference between P and the proposed ratio is $(11-50s)/(75s)$, nonnegative through $0.22$. P's opposite-translation estimate, cancellation of the two scale errors and tangent savings give its stated upper bound. Its exact polynomial check returned only the constant coefficient zero and first positive coefficient $371831328/25$. For $[0.22,0.54]$, $u=1/10$, $a=s/(s+k)$, $j=s/a$ and $t=aA/((1-s)F_u)$ make $\beta=0$ throughout. This uses $F_u>0$ from the certificate and $aj=s<1$. The original range cutoffs in L impose no further restriction.

On the four higher-order branches the weights have mean $s$ and sum one. Their ranges follow by endpoint evaluation, including $\mu\in[0,0.12]$ for the new first row and $\omega=0$ identically on the last. At each shared boundary either adjacent proof works. For the Euler product, $(n+\rho)(n+1+\rho)-(n+1)(n+K)$ is $0.01n-0.0719$ for $(\rho,K)=(0.09,0.17)$ and $0.009n-0.0561$ for $(0.07,0.131)$. These are positive for $n\ge17$ and $k_0\le K$ on the corresponding ranges. The reciprocal sum telescopes as claimed. The cubic log Gamma estimate follows by the positive higher terms in U §4 and the rational lower bounds on Euler's constant and the two zeta tails in L.

## Independent reconstruction of the sum

Let $v=b-u_0$, $d_0=1/5$, $W=t s d_0^h$, $x=2^{-h}$ and $S(z)=\sum_{m=0}^{13}z^m$. For $m=i-1$ the increments are $v2^{-m-1}$ and $(cb/v)2^m$. Thus the aggregate loss in the $D$ coefficient and aggregate positive correction are

$$
p=WvS(x/2),\qquad
C_{\rm sum}=2Wh\left[
 \frac{v d_0 b_2}{2-s}S(x/4)
 +\frac{cb d_0^2 b_3}{3v(3-s)}S(x/2)\right].
$$

These expressions follow from $Q(z)\ge2z^2(1-2z)$ and $T(z)\le2z^4/3$ by integration on each nested interval. The bounds on $S_2,S_3$ use $\mathbb E_*U\le1+k$. One can keep the original projection whenever the total saving is negative, which justifies dropping the divisor $\Gamma(2-s)\le1$ in the saving. I get

$$
 Y=(\alpha\beta-p)B_1+\beta(\mu B_{r_+}+\omega B_{r_-})+C_{\rm sum},
 \qquad Z=\beta-p.
$$

The checked $\alpha\beta-p>0$ ensures the interpolated expression before substituting moment bounds is nonnegative, so the upper estimate for $1/\mathbb E U^s$ has the right direction. It also gives $F_1>0$. Maximizing the resulting concave quadratic on $0\le H\le H_0$ gives the stated clipped vertex.

## Arithmetic results

I ran the full Python fences of extra and addon from the workspace root, after extracting them to a unique scratch directory. The earlier extra test also passed all seven bands, with least certified slack $111575332245/10^{14}$. In addon the string replacement changes the comparison in the low branch and its function resolves the new global `res` at call time. I checked outward integer division, all four product endpoints, positive denominator assertions, monotonicity of the two-argument minimum, and the exponential and logarithm remainder bounds. The factored powers keep the arguments within the checked ranges.

I also evaluated all 33,180 closed cells using the geometric sums above, recoding the scalar calculation separately with L's same arithmetic primitives. For this second calculation I used $1+100s/(25s+26)$ as the comparison, $1+k/s$ for $1/a$ on the low branch, $F=2(2^s-1)(2^s+1)/(1+s)$, reversed Euler factor order, and $4^{-k}((1+b')/4)^{-k}$ in the $3/4$ moment with $b'=10a/0.85$. The two columns of squared slack are integer numerators in units of $10^{-14}$. Their differences reflect different interval enclosures. The indicated cell is $[i,i+1]/n$ and minimizes both calculations within each band.

| Range | $n$ | $i$ | Supplied program | Reconstructed sum |
|---|---:|---:|---:|---:|
| 0.22–0.54 | 5000 | 2699 | 2307691349856 | 2409368526875 |
| 0.54–0.57 | 20000 | 11399 | 4329609807532 | 4310312013665 |
| 0.57–0.785 | 20000 | 14868 | 3690544970529 | 3670068612243 |
| 0.785–0.914 | 20000 | 17334 | 328969807791 | 306741078201 |
| 0.914–0.95 | 100000 | 94999 | 620385650586 | 615633123761 |
| 0.95–0.968 | 250000 | 241999 | 188776227074 | 186843334725 |
| 0.968–1 | 500000 | 489196 | 152183777383 | 151207683388 |

The supplied program verifies each published lower bound. The endpoint $s=1$ occurs only in scalar formulas. For each fixed $s<1$ all necessary strict inequalities persist at $k<k_0$ sufficiently close. This yields $(R-1)\int P_a\,d\nu<I$ with fixed relative margin, also at the proposed equality. For $R=1$ the excess term is zero.

## Passage to the PDE and the all-order corollary

In C §§2, 4–5 the maximizing covariance and shear objective remain unchanged. The strict jump estimate applies at each maximum. The original absolute jump bound applies along the shear orbit. At a maximum attaining at least half the rate-restricted supremum, the time-weight estimate bounds $r_v$. The backwards shear then retains energy on each of finitely many disjoint trimmed frequency regions. The broader Gaussian costs $O(n^{2k})$ against a linear lower bound in $n$, giving the rate-independent bound. The strict exponent $2k(2+2s)<1$ leaves positive gain on the spatial frequency shells after averaging. Velocity cutoff removal uses tightness. The broad background flight uses a single selection and the recorded time, with bounded overlap of the scaled tubes giving a uniform $L^2$ bound after normalization. Thus limits are positive almost everywhere and the time-position common mass has a positive infimum.

I checked O's sufficiency implication in §§2, 4–5. The square identity bounds position-time overlap by a constant times the square root of terminal phase overlap. Approximation with annular rules uses the two original marginal occupation measures. In the local blow-up, clipping and the buffer account for exterior tails, and projection of the residual onto the possible paired-generator interval supplies one common annular rule. Matching flagged times and velocities leaves a deterministic simultaneous spatial pair. The affine scaling to the prescribed starts preserves evenness and the stable intensity. These steps use O §1's local classical convention. No regularity of the kernel in the sender or extra observation of velocity is introduced.

For the high-order branch I checked the reduction in clean against gramian (1)–(9) and the return through D §§6–7. Where the branch exceeds P, $r=(1-s)/s<1/2$, so the covariance and tilted-moment bounds apply. The Schur complements, entropy loss, two radial denominators $4m+2-\sigma$ and $2m+2-\sigma$, and paired large-mark estimate give the indicated limit with $l=1/2+r$. Minimization in $\delta$ gives the strict inequality of clean. Both exact verification programs passed, including all three polynomial sign tests. The subsequent $q>1$ choice leaves $q-1-\sigma\beta>0$ in D's averaging bound. The same occupation argument applies with $L^q$ in place of $L^2$.

Writing $y=R-101/50$, failure requires $y>0$, $1-s<50y/(26+50y)$ and $3d(1-s)(127/100+y)>1$. Elimination gives $300dy^2+(381d-100)y>52$. The positive root after rationalization is precisely the shift in addon. Subtracting 52 from the left side at the three displayed ratios gives $-33/10^6$, $-205693/(5\cdot10^7)$ and $-920679/10^8$, respectively. All examples round safely downward.

**Issues and limits.** I found no blocking issue. The packet predates this addendum, and the addendum needs extra §2 and G §1 for the polynomial and angular checks. Its interval fence alone does not perform those two checks. I verified them separately above. This audit concerns the stated sufficient conditions and the inputs they use. It makes no claim of necessity or uniformity of the Hölder constants as the order varies.
