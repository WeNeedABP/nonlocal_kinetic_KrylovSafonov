# Covariance proof review

## CANDIDATE_VERSION

Files under `research/2026-12-13-explicit/`, checked by Git blob hash.

| File | Blob |
|---|---|
| `versions/covariance_v1.tex` | `713a54ebb319509a93fb8e8014cd27774953f122` |
| `proof/covariance.tex` | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| `code/verify_scalar.py` | `b3478e5676c26365263159f274f1f972017784e3` |
| `code/scalar_result.txt` | `a88dfa73e0833cadf87e20fc18c7fc144e5ed5f6` |

The original and revised TeX SHA-256 values are respectively
`ec14731611bb239906dcef2cbca5df51d148b859cfb192b21456bbae53cbd02f` and
`9b6b095c90af9c6922182cac02582eb91f85ec3bd200b268c0ef41b660608f24`.
A unified diff shows just one change, the small-time estimate in the projection proof.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Independent adversarial mathematical reading by the assigned AI reviewer in this session. I read the original TeX and calculation, reported the cutoff problem, then checked the supplied revision against the original and rederived the changed estimate. I read the relevant source proofs locally, reran the certificate and also expanded the polynomial with a separate exact-arithmetic method. I did not author or edit the papers. This review uses ordinary mathematical reasoning and exact arithmetic, with no formal proof assistant, external referee or remote retrieval.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked Theorem 1 of both versions throughout, including the unbounded family of proposal rates and initial distributions, shears, Laplace comparison, scalar bound and arithmetic, phase-to-position projection, strict positivity, and the implication from [O] needed for the original local estimate. Checked the strict critical-ratio remark, also by a direct argument below. The theorem is a **sufficient region** for the requested estimate. It makes no necessity claim and leaves other parameter tuples undecided by this paper.

I did not audit the separate directional-entropy paper, the sharp modulus and converse implications of [O], the endpoint and counterexample inputs of [T], or any assertion of novelty. I checked the mathematical content of the TeX sources, without checking typesetting or PDF correspondence. Standard Fourier inversion, Lévy–Itô integration, martingale inequalities, compensation, conditional disintegration and gamma identities are used in their usual forms.

## VERDICT

| Candidate | Verdict |
|---|---|
| Original `713a54ebb319509a93fb8e8014cd27774953f122` | **GAP_FOUND** |
| Revised `ad71c79f6a7d9f51d3033fca6318699820d52a4b` | **NO_GAP_FOUND** |

The original gap was local and repairable. The revised proof establishes the stated Euclidean interior estimate under $2s(\Lambda/\lambda-1)\le1$, including equality, under the stated interior classical convention.

## ISSUES

**Original lines 590–592.** With the cutoff $r^{\sigma/2}$ the proposed elementary bound for the squared contribution of $Nt^{N-1}\widehat\mu_t$ is proportional to

$$
 r^{2\sigma-d(p+1)}\int_0^{r^{\sigma/2}}t^{2N-2}\,dt
 = \frac{r^{\sigma(N+3/2)-d(p+1)}}{2N-1}.
$$

The declared $2N>d(p+1)/\sigma+2$ alone does not make this $O(r^{-\gamma})$. For example $\sigma=1,d=4,N=8$ are allowed, and the exponent is $-5/2$ while $\gamma<1$. A stronger initial choice of $N$ would suffice. The original argument as written omits that choice.

**Revised lines 590–594.** On $t\ge r^\sigma$ the factor $r^\sigma/t$ is at most one. Below this time the same volume estimate now gives exponent $(2N+1)\sigma-d(p+1)>3\sigma$. This proves the asserted bound with the original choice of $N$ and preserves all later estimates. I found no outstanding material issue.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### Uniform contact and escape along a shear

For a finite proposal rate bound $L$, conditioning on proposal times and marks leaves the additive noise independent. A free gap of length at least $t/(n+1)$ regularizes any input law by the characteristic exponent lower bound $c t(|\eta|^\sigma+|t\xi|^\sigma)$ with the gap substituted for $t$. A proposed mark splits a density into two subdensities, then translates one. This costs at most two in supremum norm regardless of how discontinuously acceptance depends on the pre-state. The Poisson moment of $2^n(n+1)^{d(p+1)/\sigma}$ is finite for fixed $L$. Thus $E(C)\le C_L$, and also $E(C)\le C(\det C)^{-d/2}$. Since $0<k<d/2$, the normalized energy decays at either determinant extreme. For a fixed rule and start, escape along a bounded-determinant sequence has a subsequence whose largest eigenvector converges. The weights tend to zero off a null subspace, with integrable majorant $t^{2N}|\widehat\mu_t|^2$. This proves attainment for each rule and start. Attainment over the class of rules is unnecessary.

On $[a/2,a]$ the phase dilation $D_a$ costs $(\det D_a)^{-d}$ and the new covariance determinant is $(\det D_a)^{-2}\det C$. The rescaled initial distribution is admissible and the proposal rate is at most $aL$. The factor in the bound for $\int t^{2N-1}e_t(C)dt$ is at most $2a^{2N-(d-2k)(p+1)/\sigma}$, summable over dyadic $a$. Crucially its coefficient uses $M_L$ uniformly.

For two copies free flight sends $(\Delta X,\Delta V)$ to $(\Delta X+h\Delta V,\Delta V)$. Fourier substitution therefore gives $W_C(\xi,\eta-h\xi)$ in the initial variables. The shear parameter of the paper uses the opposite sign, so the flight term is $-\partial_h E(C(h))|_0$. The flight generator of this test is bounded even for infinite first moments. The jump terms pair at each sender, and convolution with the same positive half-Gaussian on each copy gives $J_C=2\int\langle m_w,\delta_w m\rangle J(dw)$. This uses neither symmetry in the sender and receiver nor regularity of the multiplier. Matrix Cauchy–Schwarz bounds $|\eta|^4W_C$ by $C_*r_v^4 W_{C/2}$. The determinant cost from $C/2$ is only $4^k$. Thus
$|J_C|\le C_*D_Lr_v^\sigma$ at every shape, with $D_L=M_L(\det C)^{-k}$.

At a maximizer adding $y/r_v^2$ to $C_{22}$ multiplies the determinant by $1+y$ and preserves positivity for $y>-1$. The resulting Laplace transform inequality has equality at zero, implying $\mathbb EU=k$ and $\mathbb EU^2\le k(k+1)$, with exponential moments up to each rate below one. The determinant is constant along the shear, so the flight derivative vanishes at the contact. The strict scalar bound below gives $J_C\le-c E(C)r_v^\sigma$ there, even at the claimed ratio boundary. For a maximizing shape with $E(C)\ge D_L/2$, the time cost and nonnegative endpoint energy give a uniform bound on $r_v$.

If $M_L$ diverged, the determinant of these shapes would tend to zero. Completing the square gives $r_v^2=r_y^2+m^2r_x^2$ and $r_xr_y=(\det C)^{-1/2}$. Thus $r_y$ stays bounded and $r_y/r_x\to0$. For fixed $0\le l\le B$ take $h=-lr_y/r_x$. The new second variable is $Y-lX$, and the new $r_v$ is at most $r_v+B r_y$. The shear identity at each such point gives **an upper bound** $\partial_hE(C(h))\le C_B D_L$ since the endpoint term enters this derivative negatively. Accordingly $E(C(h))\ge E(C)-C_B|h|D_L$ for negative $h$. Every prescribed bounded shear range in $l$ therefore carries at least $D_L/3$ for large sequence index.

Increasing the coefficient of $|X|^2$ to $1+c^{-2}$ bounds the mass at $|X|<c$ by $e^{1/2}(1+c^{-2})^{-k}D_L$. Halving either coefficient bounds each discarded large tail by $2^ke^{-A^2/4}D_L$. These determinant factors concern the $2\times2$ covariance. Choose $c,A$ leaving $D_L/12$ on $c\le |X|\le A$, $|Y-lX|\le A$. For $l_j=3Aj/c$ the sets are disjoint by the triangle inequality. With $B=l_n$ one has $|Y|\le(1+B)A$, so one comparison Gaussian with second variable $Y/(1+B)$ retains at least $e^{-A^2/2}$ of each weight. Its energy costs at most $(1+B)^{2k}D_L$. This forces $ne^{-A^2/2}/12\le(1+3An/c)^{2k}$, impossible for large fixed $n$. The order of choices is $c,A$, then $n,B$, then the sequence index. Hence $\sup_L M_L<\infty$ and the phase exponent $2k(p+1)$ is strictly below one.

### Scalar dissipation and independent certificate

After normalization $m\ge0$, $\|m\|_2=1$. Mixing the law of $w=\sqrt y g/r_v$ against $y^{-1-s}dy$ gives $2^s\pi^{-d/2}\Gamma(d/2+s)r_v^{-2s}J(dw)$. The excess in $m_w$ is between zero and $(\Lambda-\lambda)m$. This justifies the one-sided jump bound even though the excess may depend on the mark. Plancherel gives $\mathbb E\langle m,D\rangle=-l(y)$ and $A(y)=2l(y)-l(4y)/2$ by expanding $(1-\cos)^2$. Consequently $4P\le aA+a^{-1}-2l$. On large marks the overlap $z$ on $Y>m$ satisfies $z\le H(y)\le y^{-k}\le1/8$. The squared $m$ mass there is at least $z^2$ by $\mathbb E\|Y\|^2\le1$. Thus $P\le z-z^2$ and the advertised subtraction follows from $B\ge1/2-b/y$.

For the small-mark correction I checked the rotation inequality. An angular shift by $\pi/4$ produces two quadratic values with oscillatory parts proportional to $\cos\theta$ and $-\sin\theta$. The angular ratio of squared differences after taking absolute values is $2I(x)$. For $0<x<1$ the two roots have opposite signs, squared sum one and sum $-x$, so the arcsine difference is $\pi/2$ and the square-root boundary term is $-x$. This gives $I'(x)=2(\pi x/2-x)/\pi$. For $x\ge1$ monotonicity holds pointwise. The minimum is $I(0)=1/2-1/\pi$. The Gaussian pair has correlation $1/\sqrt2$, hence covariance of the quadratics is half their variance. The absolute values have nonnegative covariance by conditionally independent copies with a common Gaussian part. This yields the stated variance lower bound. The integrated quadratic moment and squared mean are $3y^2\mathbb E U^2$ and $y^2\mathbb E U^2$, giving $\rho_0^2=(2+2/\pi)/3$. The eighth moment $105$ and $\mathbb E U^4\le(4/(0.9e))^4 10^{1/4}<14$ give the $7y^2$ remainder. The two triangle inequalities cost at most $14y^2$. The tangent saving divided by $y$ is at least $(1-\rho_0^2)/(1.5+y)-28y>0.07$ for $y\le10^{-4}$.

The equal first moments justify comparing $e^{-yU}-1+yU$ directly with the Gamma law under $y^{-2-s}dy$. This gives the upper moment bound, whereas $1-e^{-yU}$ gives $I\ge B_0$. The first cancellation yields the factor $2(4^s-1)$ in the integral of $A$ against $y^{-2-s}dy$. Direct large-mark integration gives
$$
 \frac{T^{-s}}s\left[\frac{k}{2(s+k)}-\frac{bs}{(1+s)T}+\frac{s}{16(s+2k)}\right]
$$
with $T=8^{1/k}\ge4096$. The small-mark correction is $7h^{1-s}/[100(1-s)]$. Dividing these by $B_0E_0=\pi/\sin(\pi s)$ confirms both savings used in the scalar inequality.

I checked the Euler-product tail using $\sum_{n\ge3}(n+1)^{-2}\ge1/4$, the exponential Taylor bounds (tail ratio at most $1.387/8$), and both sinc bounds by the cubic sine inequality on the nearer endpoint. The four logarithm comparisons passed exact rational summation with the indicated degree-21 series and tail. The sign of the coefficient of $4^s$ follows from $6(k_0+s)-(1+s)=(1/2+4s+5s^2)/(1+s)>0$. The bracket replacing $b^{-s}-H_0-T_0$ is positive using $2/3-1/2-1/16-7/100>0$. Thus the product can be bounded from above using $E_*$ after replacing that bracket. The possibility $1-5s^2/3<0$ causes no problem because $H_0$ is positive there.

I ran `python3 -B code/verify_scalar.py` in the research directory. Its output matched `code/scalar_result.txt` byte for byte. All calls of the cleared polynomial use rational arguments. The recurrence builds the falling factorials and uses successive forward differences divided by the correct factorials.

As an independent check I used polynomial multiplication over Python fractions. Put $A_1=(w+1)(1+s)$, $A_2=(2w+1)(2+s)$, $V=(1+u)(2+u)$, and $L=(1-5s^2/3)(1-13u/200)^{32}$. The expanded polynomial came from

$$
\begin{aligned}
P_0={}&A_1A_2(4w+s)V\,[w(1+s)(8s+P_*/2)-3(P_*-1)(1+u)]\\
&-4w^2(1+s)(1+u)(A_1-s)(A_2-s)\\
&\quad\cdot\left[V(M_*-T_*)-L\left((2+u)/2-3sV/8192+u(1+u)/16\right)\right].
\end{aligned}
$$

Its degree is 80. From the monomial coefficients $p_i$ I computed $c_j=\sum_{i\le j}p_i\binom{100-i}{j-i}$ directly, obtaining $c_0=0$ and $c_1,\ldots,c_{100}>0$. The newline-separated fraction list with final newline had SHA-256 `920023ef05f4a5cb5eef5e952387b8b06e10247f3c5f2bee978b0fb678622261`, agreeing with interpolation. Thus the positive-denominator substitution $X=s/(1-s)$ certifies strictness throughout the open interval. Continuity supplies $k<k_0$ with a strict margin at each fixed $s$, and $I\ge B_0>0$ converts that margin into the claimed uniform comparison with $I$.

## SOURCE_AND_HYPOTHESIS_CHECKS

### Exact problem

The 1,466 bytes between target markers in the packet agree byte for byte with the local copy `work/gates/launch_message.txt`, Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. The multiplier is $k(t,x,v,w)=|w|^{d+2s}K(t,x,v,v+w)$ for $w\ne0$. This preserves measurability, the two exact bounds and increment evenness. The domain, velocity tail, sign, source norm and open Euclidean core match. The only extra parameter restriction is the displayed sufficient condition. Neither $C$ nor $\alpha$ is asserted uniform in order or dimension.

The target leaves “classical” undefined. As stated in [O] §1 and the candidate, the proof uses individual interior first derivative bounds, continuity of the transport derivative, and locally uniform vanishing of the absolute paired small-mark tails. Local continuous first derivatives in time and position and two in velocity suffice. The proof gives no extension to a reading requiring only pointwise principal values without this classical regularity. No uniform derivative bound is used.

### Projection and positivity in the revised version

The exponential with velocity frequency moving at $-\xi$ cancels transport before taking expectations, avoiding any assumption of a velocity moment. The small-mark paired integrand is quadratic. The dual Gaussian estimate for $k_w\mu_t$ follows from $0\le k_w\le\Lambda$ and positivity of the physical Gaussian. Minkowski costs $O(r^{-\sigma})$, canceled by the weight in the squared norm. The revised time-weight estimate is checked above. Extension to negative times adds no boundary term as $F(0)=0$.

For $a=(1-\gamma)/2$, averaging on backward durations of length $r^\sigma$ translates $\eta$ by at most $r^{-1}$. The multiplicity at each translated frequency is at most $2r^{-a}/|\xi|$. After division by the duration the gain is $O(r^{1-a})$, leaving $O(r^a)$ on the restricted shell. Cauchy–Schwarz against a fixed smooth velocity cutoff has a bounded Fourier $L^2$ factor. The complementary tail is summable by rapid decay after spatial shell volume. This yields a uniform high-frequency tail and $L^2$ bound for each cutoff. Tight initial laws give tight phase laws by the stopped tail estimate. Tightness, the bounded generator on the cutoff Fourier tests, and Arzelà–Ascoli supply compactness on bounded frequencies. Plancherel, spatial tightness and removal of the velocity cutoff give strong $L^1$ precompactness for the full time-position laws.

For the positivity argument I checked the conditioning at the first selected background jump. Predictable thinning into a uniform post-velocity on $B_{D/h}$ costs rate $c h^\sigma$, because the original density dominates $c'h^{d+\sigma}$ there. Earlier selection probability is at most $c h^\sigma$. This leaves a normalized launch-time density between $1/4$ and one for small $h$. Marks only observe the process. Future independent increments apply at this stopping time. For each launch the retained event has conditional probability at least $1/2$ by the uniform tail bound. Its position error is at most $2Bhr$. The original occupation dominates $c h^{1+\sigma}\zeta_h$ since there is at most one selected window and observation in that window costs density $1/h$.

Conditional on each launch history the rescaled process on each velocity cube has another admissible annular rule and a bounded starting velocity in the translated frame. Restricting to the event is domination by an unrestricted cutoff law, so it requires no assumption that future drivers remain independent after conditioning on the event. The tube centers are separated at scale $hr$ for $1\le\tau\le2$, yielding squared norm at most $C(hr)^{-d}\sum p_j^2\le C$. Integrating in launch time with $s'=t-h\tau$ has unit Jacobian at fixed $\tau$. This gives the uniform $L^2$ bound on $\zeta_h$. The predicted position has density at least $1/(2^d|B_D|)$ on the target ball for each admissible prehistory and $\tau$. The lower bound on the retained probability works conditional on every selected velocity. Approximate each fixed positive-measure set by a continuous test before shrinking $h$, using the uniform $L^2$ bound for the error. This gives positive mass uniformly in rules for that set. Hence all strong limits are positive a.e., and continuity of the integral of the minimum under joint $L^1$ convergence rules out zero infimal overlap. These steps also agree with [G] §§4–5, `2026-12-13-characterization/notes/contrast_new.md`, blob `34420e0793ba4b2b40ff24903aa62a81cbc1833f`.

### The load-bearing implication in [O]

I checked `2026-12-13-characterization/proof/overlap.tex`, blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`, especially lines 68–120, 169–336 and 460–679. The argument needed here can be expressed with annular infima throughout since the candidate treats every such rule. The launches are at rest at $0,e_1$, and $U$ is independent uniform on $[1,2]$. Both coordinates $(U,X_U)$ are recorded.

1. **Rules and approximation.** The additive small-jump part has finite second moment on bounded mark balls after compensation. Evenness cancels every truncated drift. Counting larger jumps and applying the martingale maximal inequality to the rest gives $Chb^{-\sigma}$ after deterministic and stopping launches. Smooth annular excesses approximate each Borel annular rule in the combined finite pre-state occupation measure of both runs times the mark measure on a slightly extended annulus. Coupling with the same proposals and uniforms bounds the probability of first discrepancy by the integrated acceptance error times the dominating multiplier. Hence observation laws converge in variation. If one uses the binary formulation, the dyadic approximation followed by independent cell bits mirrored in the mark gives fresh bits until a time-slice repeat, with repeat probability $O(\rho^2(T+1)\Delta)$. Testing the signed difference linearly and choosing a deterministic realization proves the extremal direction needed. At $R=1$ no approximation is needed.

2. **From recorded positions to terminal phase.** For a smooth rule a compact smooth test $0\le g\le1$ can achieve terminal classification error $\le b_0+\epsilon$ by regularity. The backward functions $u_0=\mathbb E g(Z_2)$ from the running state and $u_1=1-u_0$ are classical. In $y=x-tv$ the additive operators are averages of translations by increments along $(-tw,w)$. Their generators act from two more bounded uniformly continuous derivatives to the desired order, and the smooth finite excess acts boundedly at each order. The simplex iteration converges, permitting differentiation with two extra derivatives. The shear handles any growth of the ordinary time derivative in the original coordinates. Dynkin's formula on each square gives the expected squared value plus the integrated squared jump energy bounded by $b_0+\epsilon$. For $|V|\le H$ the density to $v'\in B_H$ is at least $\lambda(2H)^{-d-\sigma}$. Dividing by ball volume costs only $C H^\sigma$ on the energy. For $|V|>H$ pay $CH^{-\sigma}$ by the tail bound. The two ball averages of $u_i^2$ sum to at least $1/2$ at common $(t,x)$. Integrating against the common part and choosing $H=(b_0+\epsilon)^{-1/(2\sigma)}$ when $b_0+\epsilon\le1$ gives overlap $\le C\sqrt{b_0+\epsilon}$. Thus the uniform recorded-position lower bound forces a uniform terminal phase lower bound $P>0$.

3. **Original equation and exterior values.** In the backward coordinates of [O] lines 297–336 the transport derivative gains $-r^\sigma$, the jump operator $+r^\sigma$ after change of marks, and the residual is for $\mathcal T+L_k$. Clipping to the essential bound preserves interior values, and affects the receiver integral only on a null set of senders by Fubini. A compact cutoff matching all receivers through a buffer $H$ costs $CBH^{-\sigma}$ for a value bound $B$. The paired extremal endpoints are continuous for the extension by local small-tail convergence and bounded large marks. Distance to this interval therefore inherits the a.e. residual bound everywhere on the closed interior region. Restricting the excess to a finite annulus changes each endpoint uniformly by an arbitrarily small amount. Projection onto the interval and interpolation of the two sign choices construct a single Borel even rule. This argument avoids assuming a process representation or continuity of the original kernel. The extension admits the stopped formula by mollification, with actual overshoots paid using the full extension bound.

4. **Quantitative contradiction.** If the estimate fails at $\gamma/p$, the symmetric kinetic distance on the core is $\le C|z-z'|^{1/p}$. Its quasi-triangle inequality follows by bounding mixed time–velocity errors by the sum of the two distances to power $p$. Weighting by distance to the lateral and lower boundary, and capping each domain below the top time, gives finite individual suprema $S_j\to\infty$. Near-maximizing pairs give $L_j=b_j/r_j\to\infty$ and $D_j\ge(1-o(1))S_j L_j^{-\gamma}$. Thus both $r_j^\sigma/D_j$ and $L_j^{-\sigma}/D_j$ vanish. The transformed growth estimate holds on every required box of radius a sufficiently small multiple of $L_j$ for fixed horizon. Stopping first at exit and then removing this extra stop costs $O(L_j^{-\sigma}/D_j)$. For arbitrary couplings the expected positive excess of the absolute stopped gap over one is at most $C\gamma+o(1)$, since $2\gamma_0<\sigma$ gives the needed distance moment from marginal tails, and $W^\gamma-1\le C\gamma W^{2\gamma_0}$ for $W\ge1$.

5. **Matching and scaling.** The background flag in [O] lines 600–619 has post-velocity intensity $\lambda(1+|v|)^{-d-\sigma}\mathbf1_{B_1}(u)du\,dt$. A bounded-state event of probability at least $3/4$ and a short interval with earlier flag probability at most $1/4$ yield fixed common mass in time and velocity, with both positions bounded. Coupling that mass and estimating the remainder by the positive excess gives a deterministic simultaneous equal-velocity pair with signed gap at least $1-C\gamma-o(1)$. Its separation $D>0$ is bounded above. A rotation, common flight and scaling by $r=D^{1/p}$ transport the prescribed unit experiment to this pair, preserving $dt\,J(dw)$ and annularity. No lower bound on $D$ or common proposal bound is needed. The fixed horizon can be chosen using the position bound from the first three time units. Matching terminal states on mass $P$ gives the opposite upper estimate $1-P+C'\gamma+o(1)$. Thus failure would force $P\le C''\gamma$ for arbitrarily small fixed $\gamma$ if no exponent worked. Since $P>0$, a small positive $\gamma/p$ works. All constants depend only on the fixed tuple and chosen structural parameters.

### Strict critical-ratio remark

I checked the relevant normalization, transfer and critical-ratio statements of [T], `2026-12-13-thresholds/proof/thresholds.tex`, blob `50b7746bb5cd83f07008a261c2822928fb35a93c`. Its good region uses the same local classical estimate. The change of scale $\ell=(a/b)r^\sigma$ maps lower multiplier $b$ to $a$, preserving contrast. The openness argument uses fixed-order comparison with a value-dependent smooth excess, separate small-mark bounds at a doubled phase maximum and simultaneous translation on its complementary finite annulus. For the remark one can also bypass general openness entirely. Decrease the scalar margin if necessary so $0<\epsilon_s<2s$. The same contact proof works whenever $(R-1)(2s-\epsilon_s)<1$. This open condition contains the claimed boundary and a strictly larger interval of ratios. It proves $R_c(d,s)>1+1/(2s)$ directly, with no need for the other claims in [T].
