# Independent audit of the drift-free occupation appendix

Audited file: `work/drift_free_occupation_notes.md`, read completely. This is an independent reconstruction of its algebra and analytic passages, not a review inferred from the earlier repository audits.

## Verdict

**No gap found in the stated drift-free occupation theorem or its derivation.** The proof can supply the manuscript's core probabilistic appendix. All constants and exponents in (A.1)--(A.18) are consistent with the covariance convention `g_C = density of N(0,2C)`. The result is uniform for progressively measurable elliptic A and does not invoke a conditional Gaussian law for an adapted stochastic integral.

Two short clarifications are recommended before finalizing the manuscript: explicitly establish finiteness of the quantity to be absorbed, and spell out the Gaussian score justification of differentiation/integration by parts. Both are proved below and require no new hypothesis.

## 1. Transport coordinates and covariance

`Y_t=X_t-tV_t` satisfies `dY_t=-t sqrt(2A_t)dW_t`. Thus `dZ_t=L_t sqrt(2A_t)dW_t` and the generator in transport coordinates is `L_t A_t L_t^T : D²`, with no extra factor 1/2. The matrix-measure equation (A.2) is correct before any density is known.

For r=t-s, the shear S_s maps `(−u I,I)^T` to `(−(s+u)I,I)^T`. Hence `G_(s,s+r)=S_s G_(0,r) S_s^T`. The stated inverse of G_(0,r) is exact. It gives

`L_s^T G_(s,t)^(-1) L_s=4/(t-s) I`.

The Loewner inequality `L_s L_s^T≤4G_(s,t)/(t-s)` follows by applying the operator norm bound to `G^(-1/2)L_s`. The determinant is `(r^4/12)^d`, not `(r^3/12)^d` or a full phase-space dimension error.

For the doubling covariance comparison, `G_(0,8r)−2G_(0,r)` has two-by-two scalar blocks `(170r³,−31r²;−31r²,6r)`. Its determinant is `59r⁴>0`, so (A.5) is correct.

## 2. Structure-preserving smoothing

For fixed terminal t, `∂_s G_(s,t)=−L_sL_s^T`. With the convention `N(0,2aG)`, the Gaussian derivative is `∂_s g_(aG)=−a D_s²g_(aG)`. Combining this with the matrix-measure equation yields exactly

`∂_s P=D_s²:((B−aI)P)`.

The sign is crucial: `a<λ` makes B−aI positive definite, which is why the range [λ/4,λ/2] is used later.

Integration by parts of `∂_s ∫P^q` gives

`−q(q−1) ∫P^q [w^T(B−aI)w + b·w]`,

where `w=D_s log P` and `b_i=Σ_j D_(s,j)B_ij`. Completing the square bounds the bracket contribution above by `|b|²/[4(λ−a)]`. Since `|b|²≤d Σ_ij|D_(s,j) B_ij|²`, (A.7), including its factor d, is correct.

## 3. Functional monotonicity and dissipation

The scalar function `f(u,p)=u²p^(q−2)` is jointly convex for `1<q<2`. Its Hessian has determinant

`2(2−q)(q−1)u² p^(2q−6)≥0`,

and positive first diagonal entry. Therefore convolution with the Gaussian covariance increment reduces the spatial integral entry by entry. This proves the first assertion of (A.8), including for signed off-diagonal entries of Q. Singular covariance increments follow by approximation. The second assertion follows from `|B|_F²≤dΛ²`.

Both P and U evolve under `∂_a=G:D²`. Differentiating `∫U²P^(q−2)` and integrating by parts gives the bracket in section D. Substituting U=Pb yields coefficients

`2`, `4(q−1)`, and `q(q−1)`

for `|∇b|_G²`, `b〈∇b,∇logP〉_G`, and `b²|∇logP|_G²`, respectively. The stated square completion is exact: the square contributes `4(q−1)/q` to the first coefficient, and the remainder `2(2−q)/q` makes the total 2.

Using `|D_s b|²≤4|∇b|_G²/(t-s)`, the combination of (A.7) and (A.9) gives exactly

`∂_s H≤−d q²(q−1) / [2(2−q)(λ−a)(t-s)] ∂_a F`.

Its right-hand side is nonnegative because F decreases with covariance. The proof does not assume a favorable sign of `∂_s H`.

## 4. Telescoping and absorption

Integrating s up to t−ε and then integrating t gives (A.12), with the left side precisely `I_ε(T)`. For fixed s the integration variable r=t−s ranges from ε to T−s.

The covariance comparison implies

`F_s(r)−F_s(8r)≥mathcalF_s(a0G_r)−mathcalF_s(a1G_r)≥0`,

with a1=2a0. The logarithmic identity in (A.13) is valid for every R≥ε, including R<8ε; it is simply cancellation of signed definite integrals. Positivity and monotonicity then bound it by `(log8)F_s(ε)`.

The Gaussian comparison factor is `2^d`, since the Gaussian dimension is 2d and the determinant ratio appears to the power one half. Thus

`g_(a0G)≤2^d g_(aG)` for a∈[a0,2a0].

Raising to q and averaging yields the coefficient in (A.14):

`κ(q)=4d²Λ² q²(q−1)2^(dq)log8 / [(2−q)λ²]`.

This tends to zero as q decreases to one at fixed d,λ,Λ. The simultaneous restriction `2d(q−1)<1` makes the time integral of the initial Gaussian finite.

**Recommended explicit sentence before subtracting κ(q)I_ε(T):** For every fixed ε>0, this quantity is finite. Indeed,

`det G_(s,s+ε)=(ε⁴/12)^d`,

and a≥λ/4 imply `sup_z P_(s,s+ε)^a(z)≤C ε^(−2d)`, uniformly in s. Since ∫P=1,

`H_(s,s+ε)^a≤C ε^(−2d(q−1))`.

Hence I_ε(T)<∞. The absorption step is then an inequality between finite numbers, and gives the claimed uniform bound.

## 5. Analytic legitimacy without prior density

Here is a concise expansion suitable for the appendix's justification paragraph. At fixed s and positive C, take a jointly distributed pair (Z,A) realizing the measure pair (μ_s,Q_s), and take an independent ξ∼N(0,2C). Put R=Z+ξ and `S_C(ξ)=−(1/2)C^(-1)ξ`. Then

`∇log P(z)=E[S_C(ξ) | R=z]`,

`∇B(z)=E[(A−B(z)) ⊗ S_C(ξ) | R=z]`.

These identities follow by differentiating the Gaussian convolution and are independent of any Markov property. Jensen, boundedness of A and B, and the finite Gaussian score moment imply

`∫P|∇logP|²≤E|S_C(ξ)|²=(1/2)tr(C^(-1))`,

`∫P|∇B|_F²≤4dΛ² E|S_C(ξ)|²<∞`.

For a positive gap t−s≥ε and a in a compact subinterval of (0,λ), P is uniformly bounded above and the covariances stay positive definite. Multiplication by P^(q−1) preserves these integrability bounds. Thus all quadratic terms in the integrations by parts are integrable; compact spatial cutoffs can be removed by dominated convergence and Cauchy–Schwarz.

In addition, derivatives of the Gaussian kernel have finite L¹ norms uniformly on such a parameter range. The smoothed measure equation therefore gives absolute continuity of P in s with an L¹ derivative. The derivative of H is justified because P^(q−1) is bounded. For the covariance functional, `|f_u|≤2ΛP^(q−1)` and `|f_p|≤(2−q)Λ²P^(q−1)` when |U|≤ΛP; L¹ bounds on the kernel derivatives justify differentiating F in a. This covers both differentiations used in the proof without assuming any prior density of μ_s or regularity of A.

## 6. Removing smoothing and exponent

The averaged densities ρ_ε have a uniform L^q bound by Jensen. The covariances G_(s,s+ε) tend to zero uniformly for s in any bounded interval. Testing against a compactly supported continuous spacetime function therefore identifies their distributional limit with `ds μ_s(dz)`; the omitted terminal time interval has measure at most ε and causes no problem. Weak compactness in L^q, q>1, implies that the limit measure has an L^q density. There is no need to choose pointwise limits of unknown time-slice densities.

Disintegration then identifies μ_s with the density for almost every s. The physical coordinate shear and initial-point translation have determinant one. With `p=q/(q−1)`, Hölder yields the time exponent

`[1−2d(q−1)]/q = 1−(2d+1)/p`.

The restriction on q gives p>2d+1. Stopping is bounded by the outer time span, and the kinetic scaling contributes time factor r² and volume factor r^(4d+2). Thus (A.17)--(A.18) are correct. Since there is no velocity drift, the scaled statement is valid for all r>0.

## Remaining scope

This appendix supplies exactly the difficult occupation input of the local viscosity bridge. It still uses standard stochastic calculus, semimartingale integration, basic Gaussian analysis and L^q weak compactness. It does not establish the kinetic ink-spots theorem. The separate tube bound can in fact be proved by the short additional argument below, so no separate deep stochastic tube theorem need remain an external input.

## 7. Optional fully proved uniform tube bound

This is an independent elementary replacement for the cited tube input. It uses a polynomial barrier in place of a Pucci principal eigenfunction. The resulting numerical constant is worse, which is immaterial here.

Let `M_t=∫_0^t sqrt(2A_r)dW_r` with `aI≤A_r≤bI`. Define

`ψ(x)=(1−|x|²)²`, and `c=(2a+db)²/(2a)`.

For |x|≤1, put y=1−|x|²∈[0,1]. Direct differentiation gives

`A:D²ψ(x)=−4y tr A+8x^TAx ≥8a−(8a+4db)y`.

The quadratic `c y²−(8a+4db)y+8a` is nonnegative: its discriminant is zero for the stated c. Therefore `A:D²ψ≥−cψ` throughout the unit ball.

Let `τ_R=inf{t≥0:|M_t|≥R}`. Use the globally defined polynomial `ψ(x)=(1−|x|²)²`; do not extend a clipped version by zero. It is C-infinity on all of R^d, and its values and derivatives are bounded on the stopped region. Continuous paths reach the exit sphere exactly, where ψ=0, and on the finite time horizon the stopped martingale integrand is bounded. Thus ordinary stopped Itô and expectation are legitimate without a boundary regularity or extension assumption. Applying Itô to `exp(c(t∧τ_R)/R²) ψ(M_(t∧τ_R)/R)` yields

`1≤E[exp(c(t∧τ_R)/R²) ψ(M_(t∧τ_R)/R)]`.

Since ψ vanishes on the exit sphere and 0≤ψ≤1 inside,

`1≤exp(ct/R²)P(τ_R>t)`.

Consequently, for every H,R>0,

`P(sup_(t≤H)|M_t|<R)≥exp(−cH/R²)`.

Now let φ:[0,H]→R^d be absolutely continuous, φ(0)=0, and `∫_0^H|φ'|²≤E`. Set

`ξ_t=(sqrt(2A_t))^(-1) φ'(t)`.

Then `∫_0^H|ξ_t|²dt≤E/(2a)` pathwise. Novikov holds, and the density

`L=exp(∫_0^H ξ_t·dW_t−(1/2)∫_0^H|ξ_t|²dt)`

defines an equivalent probability Q. Under Q, `W_t^Q=W_t−∫_0^tξ_rdr` is Brownian and

`M_t−φ(t)=∫_0^t sqrt(2A_r)dW_r^Q`.

The same ellipticity bounds hold. The preceding small-ball inequality thus gives `Q(B)≥exp(−cH/R²)` for the tube event `B={sup_(t≤H)|M_t−φ(t)|<R}`. Moreover,

`E_P L²≤exp(E/(2a))`,

because `L²=mathcalE(2ξ·W)_H exp(∫|ξ|²)` and the exponential martingale with integrand 2ξ has expectation one. Cauchy–Schwarz yields

`Q(B)²=(E_P[L1_B])²≤E_P[L²]P(B)`.

Therefore

`P(B)≥exp(−2cH/R²−E/(2a))>0`.

This proves exactly the uniform finite-energy tube statement needed for the links, for all progressively measurable A and with no regularity, Markov or feedback assumption.

### LaTeX-ready statement and proof

```latex
\begin{lemma}[Uniform velocity tubes]\label{lem:velocity-tube}
Let $M_t=\int_0^t\sqrt{2A_r}\,dW_r$, where $A$ is progressively
measurable and $aI\le A_r\le bI$. If $\phi(0)=0$ is absolutely
continuous on $[0,H]$ with $\int_0^H|\dot\phi|^2\le E$, then

$$

 \mathbb P\left(\sup_{0\le t\le H}|M_t-\phi(t)|<R\right)
 \ge \exp\left(-\frac{2cH}{R^2}-\frac E{2a}\right),
 \qquad c=\frac{(2a+db)^2}{2a}.

$$

\end{lemma}
\begin{proof}
Use the globally defined polynomial $\psi(x)=(1-|x|^2)^2$.
For $|x|\le1$ and $y=1-|x|^2$,

$$

 A:D^2\psi=-4y\operatorname{tr}A+8x^TAx
 \ge8a-(8a+4db)y\ge-cy^2=-c\psi.

$$

The second inequality follows because the corresponding quadratic
has discriminant zero. With
$\tau_R=\inf\{t:|M_t|\ge R\}$, stopped It\^o's formula applied
to $e^{c(t\wedge\tau_R)/R^2}\psi(M_{t\wedge\tau_R}/R)$ gives

$$

 1\le e^{ct/R^2}\mathbb E[\psi(M_t/R)\mathbf1_{\{\tau_R>t\}}]
 \le e^{ct/R^2}\mathbb P(\tau_R>t).

$$

The use of a global polynomial makes ordinary It\^o applicable;
stopping keeps its derivatives and the martingale integrand bounded,
and continuity places the exit point on the sphere where $\psi=0$.
Thus the zero-control tube has probability at least $e^{-cH/R^2}$.

For a general $\phi$, set $\xi_t=(\sqrt{2A_t})^{-1}\dot\phi(t)$.
Then $\int_0^H|\xi|^2\le E/(2a)$. The exponential martingale

$$

 L=\exp\left(\int_0^H\xi_t\cdot dW_t
                     -\frac12\int_0^H|\xi_t|^2dt\right)

$$

defines a probability $d\mathbb Q=L\,d\mathbb P$ under which
$M-\phi$ is a drift-free martingale with the same ellipticity.
Novikov's criterion also applies to $2\xi$, so
$\mathbb E_{\mathbb P}L^2\le e^{E/(2a)}$.
For the desired tube event $B$, the zero-control estimate under
$\mathbb Q$ and Cauchy--Schwarz give

$$

 e^{-2cH/R^2}\le\mathbb Q(B)^2
 \le\mathbb E_{\mathbb P}L^2\,\mathbb P(B)
 \le e^{E/(2a)}\mathbb P(B).

$$

Rearranging proves the claim.
\end{proof}
```

