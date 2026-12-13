# Independent audit of the simpler numerical range

**Verdict — NO_GAP_FOUND** for Theorem 1 and the all-order consequence in the specified version of `clean.tex`, including both weak inequalities. These are sufficient conditions. They give no necessity result or exact critical ratio.

## Scope and provenance

I read the target in the packet and the entire new proof, traced both sufficient conditions to the original equation, examined the relevant arguments in the source chain below, and independently recalculated the constants and polynomial signs. I used the working-tree contents identified by the following Git blob IDs, computed by `git hash-object` without writing objects. No drafts or prior reviews were consulted. The target was read from the packet, not separately checked against the launch file. This is a mathematical review with exact arithmetic checks, not a formal proof verification.

Paths are relative to `research/2026-12-13-endpoint/`.

| Source | Blob |
|---|---|
| `audit_packet.md` | `05add5255139830c6de75e22f7c430047bd0371c` |
| `proof/clean.tex` | `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19` |
| `code/verify_clean.py` | `ae5a11707b1343b066a413da3bead0870f6b01ce` |
| `code/verify_clean.txt` | `ec203fba2aabf7d9f485a8bf7dc1bd00a9870015` |
| M, `proof/gramian.md` | `e91fca66b978161241e1228f316e9fe748ff0010` |
| `code/verify_gramian.py` | `227561450d07eeb50146c7ba55ba23a6f88f5a32` |
| `code/verify_gramian.txt` | `e1e5a242df0cfa7fc7f0f692d89c72661b32776e` |
| E, `proof/endpoint.tex` | `7653f4d78b71301fa61f129ef9e7995975aae11b` |
| P, `../2026-12-13-explicit/proof/pairing.tex` | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| `../2026-12-13-explicit/code/verify_pairing.py` | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| G, `../2026-12-13-explicit/proof/covariance.tex` | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| D, `../2026-12-13-explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| O, `../2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| T, `../2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |

The SHA-256 of the audited `clean.tex` is `169591977d94a6eccce0dde2b0481243e1cfa1d4757502a5713c6c43fea059a7`. E is used only for the theorem's hypotheses and local classical convention. T is consulted for the critical-ratio convention only. I did not audit E's adaptive partition proof, T's openness proof, or unrelated claims in the sources. I checked M through (9), the scalar minimization and the return to observations. For P I checked the changed scalar proof and its use in G. For D and O I followed the parts needed for the implication from a uniform occupation estimate to local regularity.

## Reconstruction of the crucial step

Write $r=(1-s)/s$, $z=d^{-1/2}$, $\sigma=2/(1+r)$ and $\Delta=2r/(1+r)$. This $r$ is M's $\rho$, distinct from its covariance Schur complement. P covers $R\le3/2+2r/3$. A strict gain from the second branch requires
$8dr^2+(9d-4)r-4<0$. Since $d\ge1$, this implies $8r^2+5r-4<0$ and hence $0<r<1/2$. A tie is already covered by P. In particular $\sigma>4/3$ and M's domain through (9) is sufficient without assuming M's proposition (A).

M's splitting parameter $l$ is arbitrary positive in the completed square (4), and is only fixed to $1/2$ after (9). Holding $l=1/2+r$ fixed therefore leaves all estimates valid. In M (9), $q(q-1)/\beta=q^2\sigma$ and $\sigma r=\Delta$. With $g=57/25$, $b=2g/5=0.912$, the four coefficients before the geometric factors in the new $A,B$ are exactly

$$
 \frac{10(0.158)}4=\frac{79}{200},\quad
 \frac{g^3(0.0112)}{2b}=\frac{22743}{312500},\quad
 \frac{2(0.279)}{b}=\frac{93}{152},\quad
 \frac{g^3(0.0109)}{2b}=\frac{354141}{5000000}.
$$

Indeed $\sigma/(6-\sigma)=1/(2+3r)$ and $\sigma/(4-\sigma)^2=(1+r)/(2(1+2r)^2)$. These give exactly the displayed expression in lines 90–105 directly from (8)–(9), with no loss from rounding.

For $x=A(R-1)\ge0$ and $y=B\Delta>0$, the unique minimizer of $(x+y/\delta)/(1-\delta)$ in $(0,1)$ is $\sqrt y/(\sqrt{x+y}+\sqrt y)$. The minimum is $(\sqrt{x+y}+\sqrt y)^2$. Set $M_0=z^2/\Delta$. The strict condition $x<M_0-2\sqrt{M_0 y}$ forces $M_0>4y$, so moving $\sqrt y$ and squaring is reversible. This gives $\lim_{q\downarrow1}D_q<1$, the needed strict absorption even at the claimed closed ratio boundary.

It is enough to use the largest proposed $R$ on the active second branch since $A>0$. At that value the difference $M_0-2\sqrt{M_0 y}-x$ is
$(1/2-A/3)(1+r)z^2/r-2z\sqrt B+A/4$. Multiplication by $12ra>0$ gives $Xz^2-2z\sqrt Y+W$ exactly. On the first interval $W>0$ and $XW>Y>0$ imply $X>0$ and a strictly positive minimum. On the second interval $X+W>0$ at the left edge and cannot cross zero since $(X+W)^2>4Y$. Thus $X+W>2\sqrt Y$ throughout. For $0<z\le1$, $W-Xz>0$ whether $X$ is negative or nonnegative, using $W>0$ and $W>X$. The decomposition in line 129 now gives strict positivity including $z=1$.

### Independent exact arithmetic

I ran the three supplied checkers with Python 3.9.6, using `-B` and assertions enabled. Both endpoint outputs reproduced the text files exactly. I also expanded the polynomials independently over rational coefficient lists by direct addition and multiplication. With $D_1=1+3r$, $D_2=1+3r/2$, $l=1/2+r$, I used $a=8l^2D_1D_2$ and cleared $aA$ and $(12ra)^2 B$ from the four fractions above. For $P(r)=\sum p_i r^i$, the independent transformation was the direct expansion of $\sum p_i(u+vt)^i(1+t)^{12-i}$. This avoids the supplied interpolation routine.

| Polynomial | Degree in $r$ | Minimum tested coefficient | Index |
|---|---:|---:|---:|
| $XW-Y$ | 12 | $186154960923477/88134765625000$ | 1 |
| $W-X$ | 6 | $41460093729/4638671875$ | 0 |
| $(X+W)^2-4Y$ | 12 | $2295083420759797197849/21517276763916015625$ | 0 |

The first row has zero constant coefficient, with all degrees 1 to 12 tested. Both other rows include degree zero. The leading coefficients cover the right endpoints. Independently, $(X+W)(2/5)=286857292293/4638671875>0$. The supplied recurrence uses $\binom{t}{j+1}=\binom tj(t-j)/(j+1)$ and is correct.

## Checks on the analytic inputs

- **M's moving covariance.** Undoing the shear and rescaling gives the stated two derivative matrices. Their Schur complements are $-(2+3r/2)c=-(1-\delta)$ and $(1+3r)c/5$. The covariance's own complement is $2(1-\delta)/(5(2+r))$. This gives $\gamma^2=gz_{\rm rad}^2$ for M's radial variable. In the entropy derivative the term with the moving cutoff is taken at fixed clock. The radial primitive is locally absolutely continuous, with $h\partial_h A_h=r(k_{\rm edge}-A_h)$ almost everywhere. Boundedness, Fubini and $C_\omega\ge\delta$ justify the operation. The log bound survives the shift by $\delta$. The square estimate retains $1-5(q-1)/q>0$ for $q$ near one.
- **M's remainder.** Conditional on the observation, split $k=(k-1)+1$ and apply weighted Cauchy–Schwarz against $(B-1)+\delta$. The first term loses at most $R-1$ and the second keeps its radial integral inside the square. The mixed Gaussian product after cancellation has powers $(\gamma\gamma')^{2m+1}$, so the radial denominators are $4m+2-\sigma$ and $2m+2-\sigma$, respectively. For an independent bound at $\sigma=0.9$, eight terms and a tail of at most the eighth term divided by 59 give upper bounds $0.011125$ and $0.010878$. The successive ratio for $m\ge8$ is at most $g^2/(18\cdot19)<1/60$. D §2's translated Gaussian moment bound and score identity give uniform convergence for the tilted moments. The positive margins in (5) are genuine. Pairing a large translation with its opposite costs at most $0.279(R-1)(q-1)H$ for $q$ near one, with the factor $1/2$ canceled by integrating the sum of both translated powers. I checked the elementary log and exponential comparisons by rational series bounds.
- **M's integration.** The free interval of length at least $u/(n+1)$ and the at-most-twofold proposal cost give the required integrable majorant for each fixed proposal rate when $d(2+\sigma)(q-1)/\sigma<1$. Integrating the clock derivative at fixed $u+h$ gives $+\beta I$ and the initial term. Integrating $-\partial_h F$ at fixed $u$ gives a nonpositive upper boundary and a cost at most $\beta C_R I$. The lower boundaries vanish before the rate limit. The Gaussian determinant controls the initial term uniformly. The resulting $D_q$ permits a single $q>1$ for the fixed tuple, after fixing the optimizer and before varying rules.
- **P and G.** Translation pairing gives $2P+l\le\sqrt{1-H^2}$, whence $4P\le2H-H^2$. With $c=6/5$, $b=3/2$, the small-mark saving remains valid by G's quadratic rotation estimate and fourth-moment bound. The large-mark saving uses monotonicity in $a$ when $A\ge7/10>1/c^2$. After $y\mapsto4y$, the residual integrals of the nonnegative Laplace defect have nonpositive sum since $2c-2<c/2$. I checked the Gamma moment comparisons, Euler product bound, trigonometric and exponential replacements, and sign of the bracket multiplying $E_*$. Direct rational polynomial multiplication gives degree 84 for P's cleared polynomial. Direct homogenization to degree 100 gives one zero constant and 100 positive entries, first $371831328/25$, reproducing coefficient SHA-256 `582d8bb038c35518ce80af5ac05464cf175615c2476c486aec4ebd33f5a6ec9c`. The strict scalar inequality at $k_0$ persists for $k<k_0$ near it. Since $(R-1)6s/(4-s)\le1$, G's contact dissipation is strict. In G §4 the one-sided shear bound is integrated backward and the count of disjoint regions is chosen before the sequence index. The contradiction uses $2k<1$. The projected phase exponent is $2k(2+\sigma)<1$, as required in §5.
- **Return to the target.** The simultaneous dilation in position and velocity preserves free flight and the rule class up to fixed normalization. The unsheared covariance at $h$ a small fixed multiple of $r_1^\sigma$ is dominated by the target smoothing covariance. D §6's commutator and paired-increment bounds then apply. The shell gain is strict since $q-1-\sigma\beta=(q-1)^2/q$. One can also ensure $2-(1+\sigma)d(1-1/q)>0$ for removing the velocity smoothing. Tightness and low-frequency equicontinuity yield strong $L^1$ compactness. In the first-selected-flight argument, $p_j\le C(hr_1)^d$ offsets the rescaled density cost via $\sum p_j^q\le(\max p_j)^{q-1}$. Bounded tube overlap, conditional retention and the uniform $L^q$ bound permit a fixed test approximation before taking the flight scale small. This gives positive mass on each positive-measure set for every limiting density. G §5 uses the same mechanism with $q=2$. Simultaneous limits for the two starts therefore contradict zero common mass for the recorded time and position. This is precisely O's test.
- **Hypotheses.** O passes through smooth annular approximations and uses the square identity for the terminal test to relate phase and observed overlap. Its normalized blow-up argument uses local cutoff and projection onto an interval of admissible paired generators to obtain one common rule. The stopped error is controlled by $L_j^{-\sigma}/D_j=o(1)$ since $\gamma<\sigma$. The flag coupling gives equal times and velocities on fixed positive mass before mapping back to the prescribed pair. These steps require neither a uniform derivative bound nor continuity of the multiplier. The classical convention is O §1's local one, including locally uniform vanishing of the paired absolute small-mark integral, as holds for local continuous first derivatives in time and position and two in velocity. No extension to merely pointwise principal values without this convention is asserted. The result keeps the full exterior data norm, the original sender-wise increment symmetry and the Euclidean interior norm.

## Intersection and issues

The branch difference has the sign of $8dr^2+(9d-4)r-4$. Its positive root is $8/(9d-4+\sqrt{(9d-4)^2+128d})$. Since the branches are strictly monotone in opposite directions, the maximum is minimized at that root. Substitution gives exactly the stated all-order bound. At $r=4/(9d)$ the polynomial is $-16/(81d)$, proving the simpler sufficient ratio with slack. Constants may depend on the order. The statement does not supply a common exponent as $s$ varies.

No substantive issue was found. The symbol $r$ changes meaning between M and the addendum, but line 81 identifies it with M's $\rho$. The only right-endpoint case in the transformed polynomial tests is accounted for by the leading coefficients. The closed boundaries do not require a passage to the limit in the original PDE estimate.
