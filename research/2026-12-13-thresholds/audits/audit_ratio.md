# Independent review of the critical-ratio argument

**Verdict — NO_GAP_FOUND** under the explicit interior classical hypotheses of §1 and, for §6, the stated sector inputs interpreted at each fixed dimension and finite ratio. This is a written mathematical review of the version identified below.

## Scope and versions

I read §§1–6 of `work/threshold_property.md` against the marked problem in `checkpoint.md`. I reconstructed the implications from the draft itself. I did not use earlier viscosity results as black boxes. The earlier positive sectors at the two ends of the order range, the example covering $[1/4,2/3]$, and the conditional statement about the constant multiplier are inputs to the respective deductions in §6. I did not audit their proofs here.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| `work/threshold_property.md` | 25676 | `15fa762e76d00d3307d67d17b7da6eabc3c1312e5c2027b4be05ee5c33e687f9` |
| `checkpoint.md` | 7845 | `d5bf3a57a17544c6edb7d301cdac7164aba8c05e99f40d82dc4c30d2b779c892` |
| Target including both markers, excluding final newline | 1508 | `6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64` |

The target leaves “classical” undefined. The proof specifies the individual local derivative bounds, continuity of transport, and continuity of paired local extremals it uses. These hold for the usual joint interior $C^1$ regularity with continuous second velocity derivatives. Merely having a conditional principal value and an equation almost everywhere would not by itself justify the continuity step below. The draft distinguishes that broader reading. The estimates use essential data bounds, and no uniform derivative bounds or exterior regularity enter.

## Tests and the parameter reduction

The normalization in §2 turns transport into $\ell T$ under pullback, and the multiplier into $\ell r^{-\sigma}k=(a/b)k$. Symmetric principal value cutoffs rescale to symmetric cutoffs. The time, spatial and velocity offsets fit within the equation domain, including the earlier preimage of every sufficiently close pair. The later preimage has time one. Continuity at that point of the transformed core follows from interior continuity at the original center, whose time is strictly less than one. The same scale can be used on compact parameter ranges away from zero diffusivity and the limiting orders. The full Hölder norm follows from the seminorm estimate by the interior supremum bound.

Evenness gives the factor $1/2$ in the second-difference formula. The sign choices realize (1) pointwise, including when one sign is absent. Interpolating with the projected transport value gives measurable rows and a bounded residual of magnitude (2). The Hessian bound near zero and bounded tail give continuity of the extremals for the tests. At $H_n>0$ the two affine inequalities $RA\ge T\phi+B-H_n$ and $RB\ge A-T\phi-H_n$ justify all denominator conventions in (3). Below (4) one choice of $n$ works for every test, with $H_n\le0$ immediate. Strictly above (4) each $n$ admits a test with ratio of seminorm to data at least $n$. A fixed positive exponent bounds those ratios for large $n$ by the diameter inequality. No infimum needs to be attained.

The passive-coordinate integral in the dimension argument equals $c|\pi w|^{-d-\sigma}$ off the null set $\pi w=0$. The paired integrand is absolutely integrable by smoothness and boundedness. The chosen value of the multiplier on that null set preserves the pointwise bounds. The embedded core at zero passive coordinates recovers every low-dimensional pair without a distance change. This proves downward inheritance of the test estimate and hence, by transfer, of goodness.

## Transfer from (5)

### Blowup and passage to (7)

The cap below time one keeps the individual derivative estimates on a compact interior region. Omitting the cap from the definition of the weight permits expansion backwards even when the later point is on the cap. The corrected spatial increment is left invariant, and the two cross terms in a concatenation are bounded by half of each mixed time-velocity product. This gives the uniform quasi-triangle estimate. On a bounded set the Euclidean comparison gives the required divergence of $S_j$, while the local derivative bound and $\gamma<\min(1,\sigma_-)$ give finiteness for each $j$.

The chosen gap satisfies $D_j\le 2$ and $D_j^{-1}\le 2L_j^\gamma/S_j$. Hence $L_j\to\infty$, $r_j\to0$, $r_j^a/D_j\le2/S_j$ eventually, and $D_j^{-1}L_j^{-a}\to0$ uniformly for $a=\sigma_j$. The weight comparison gives (6) on the expanding backward balls. The moving unit anchors stay in a fixed compact set, so their gaps persist in the local uniform limit, even if both limiting times are zero.

Clipping changes the equation only on an exceptional set of senders by Fubini. On bounded sets of rescaled senders, marks up to $c'L_j$ remain controlled by (6). Integrating $1+|w|^\gamma$ outside radius $K\ge1$ costs $O(K^{\gamma-\sigma_-})$ there. The more distant marks cost $O(D_j^{-1}L_j^{-a})$. For fixed $K$ the inner receivers eventually lie in the original classical region. Replacing the tail and source by uniform numerical bounds leaves continuous inequalities on neighborhoods of the contacts, so the almost everywhere inequalities extend everywhere on those neighborhoods. This step does not require continuity of the actual source or the original rows.

At a strict upper contact the classical approximating maxima have the test transport derivative and smaller local second differences. On a fixed inner ball the test costs an integrable quadratic majorant since $\sigma_+<2$. On the remaining fixed annulus compact convergence suffices. Taking $K$ to infinity gives the upper patched inequality, and negation gives the lower one. The same reasoning accepts tests $C^1$ in time and smooth in phase as used later.

### Classical strip solutions

In sheared coordinates $D_tj=(-tj,j)$ gives the actual paired translations. Symmetric small annuli yield centered independent terms with summable second moments. Finite-rate truncation gives the stated generator identity. Passage to zero truncation uses convergence of the translation averages on each fixed bounded uniformly continuous derivative and the $O(a^{2-\sigma})$ generator error from two extra derivatives. The translations commute, so independent time intervals give the needed evolution law even with the time-dependent shear.

For fixed $e$ the nonlinear term uses finite mass and smooth functions of the current and translated values. Its local Lipschitz constants on bounded $X^m$ balls are uniform in time. The zeroth norm grows at most linearly, and the terms involving a derivative of order $m\ge1$ are linear in such derivatives with bounded lower-order coefficients. The induction and uniqueness in $X^0$ therefore give compatible solutions in every $X^m$ through time one. Two extra phase derivatives suffice to differentiate the mild equation, without any time differentiation of the sheared jump direction. The multiplier in (9) is even and pointwise admissible. The growth estimate is uniform by (10), since for fixed $e$ boundedness guarantees attainment of a positive maximum against the growing barrier.

### Contact comparison

For a purported positive excess, the faster growing spatial barrier, the quadratic relative penalty and the singular final-time penalty jointly confine all maximizing triples to a common compact set. Comparing with $Z'=Z$ makes $k|Z-Z'|^2$ tend uniformly to zero by the modulus of $U$ alone. One can fix $k$ first, then take $e$ small enough to exclude time zero and activate $P^-_e$.

The primed lower test with unprimed $Z$ fixed has transport derivative $\partial_t w_e-\partial_t\Psi+kv'\cdot(x-x')$. Subtraction gives exactly the sign and mixed term of (12). This test is below $U$ globally in phase. Even if (7) is invoked first with a smaller patch radius, increasing it to $e$ only decreases the patched lower extremal.

On the inner ball twice the integrand difference is at most $\Delta_j\Psi+(1+R)k|j|^2$ when the factor $1/2$ is included in the integrand. On the complement the common translation cancels the relative penalty. The increasing $R$-Lipschitz lower scalar extremal gives an upper bound $R|\Delta_j\Psi|$ before the factor $1/2$, plus smoothing error of integrated size $O(\eta e^{-\sigma})=O(e)$. The barrier absorbs its own jump cost. The remaining terms $k|Z-Z'|^2$, $O(ke^{2-\sigma})$ and $O(e)$ contradict the fixed positive margin. For the opposite sign, a fixed negative excess activates $P^+_e$ and negation gives the same lower-operator argument. No uniform bounds on approximant derivatives as $e\to0$ are required.

### Return to the tests

Scaling the ancient solution gives (8) uniformly in $N$ by homogeneity of the corrected distance. The bound on $\chi w_e$ in §5 is understood on the original domain $D$, where $|x|<1$ and the cutoff restricts $|v|\le3$. The phrase “whole original strip” would be clearer as “whole original domain $D$”. Uniform boundedness over unrestricted $x$ would not follow from (8) and is unnecessary. At senders the cutoff changes only marks larger than one, with uniformly integrable cost because $\gamma<\sigma$. The actual multiplier of (9) thus witnesses a uniform upper bound on the minimal residual.

On the indicated compact box the available derivatives suffice for the differentiated Bernstein approximations. Rational coefficient perturbation for each finite polynomial and multiplication by the fixed cutoff preserve the required convergence. The velocity Hessian controls the small marks in the error, and uniform function convergence controls all other marks. Passing (5) pairwise first through polynomial approximation, then through $e\downarrow0$ at fixed $N$, requires no convergence on the top face. Inverting the rescaling gives exponent $\gamma-\beta\min(1,\sigma)<0$. Constancy at negative times extends to zero, contradicting the anchors.

## Equality and order endpoints

Transfer supplies good larger ratios at any finite good ratio, ruling out goodness at finite equality in (4), including a hypothetical value one. It also supplies joint openness and lower semicontinuity in order. Infinite critical ratio causes no endpoint issue since admissible ratios are finite.

The two positive sectors at each fixed parameter pair put the relatively closed bad set inside a compact subinterval of $(0,1)$. Its extrema when nonempty belong to it, and the guaranteed end intervals are open at those extrema. For $R_j\downarrow R$ the sets are nested inside the single compact $B_d(R_1)$, and their intersection equals $B_d(R)$. Each limit of extrema lies in every set and bounds the intersection on the appropriate side, giving right continuity. This uses the sectors at a larger finite ratio as well as at $R$. No common positive-sector width over all ratios is required. Lower semicontinuity on $B_d(R_0)$ gives the global least failing ratio because outside that set the values exceed $R_0$.

The component containing $1/2$ consists precisely of the orders for which the entire interval back to $1/2$ belongs to the bad set. Closedness includes the limiting endpoints. Relative openness of every strict superlevel set justifies using a dense subset for the interval suprema. If every finite sublevel is an interval, applying this to the larger of the two endpoint values gives the displayed three-order inequality whenever both values are finite. Otherwise the inequality is automatic. The converse follows by testing any two members of a sublevel. No connectedness or numerical threshold is inferred from the scalar representation alone.
