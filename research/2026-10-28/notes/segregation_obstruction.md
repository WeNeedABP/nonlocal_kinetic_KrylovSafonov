# Exact segregation: adversarial tests and a relative-domination interface

27 October 2026. ## 1. Outcome

I have not proved the proposed no-segregation theorem, and have not found a counterexample satisfying the full original generator, canonical initial laws, viable common domain, and exact exit conventions.

The broad assertion for arbitrary nonnegative weak forward solutions is stronger than the assertion for the particular compact limits of the canonical failure sequence. No argument here identifies those two classes. The stationary-resurrection construction in `segregation_superposition.md`, independently audited in `segregation_superposition_independent_audit.md`, does remove the need to keep stochastic representation conditional: the compact limits produce actual common-kernel martingale laws on strictly interior domains. They need not be a common Markov family or the unique solution of that martingale problem.

The concrete findings of this additional investigation are:

1. The universal logarithmic coupling budget, full topological support, nonatomicity, positive Frostman exponents, and bounded-Wasserstein time compactness still do not imply overlap. Section 2 constructs an explicit measure-side diagnostic satisfying all of those properties.
2. Lusin localization and finite steering have an unresolved quantitative tradeoff even when the intended theorem is only qualitative. Section 3 identifies the exact missing comparison.
3. Exact purity is preserved by bounded finite-annulus changes of intensity, but this does not identify labels from distinct initial states. Section 4 records the precise scope and the tail-zero-one limitation.
4. There is a useful stronger bookkeeping fact for original-law emissions and finite-channel modifications: their Radon--Nikodym weights are uniformly integrable relative to the parent occupation. Section 5 proves the associated weak-limit lemma. A common weak limit within one fixed weight budget would yield actual overlap; producing such a common limit remains unresolved.

## 2. Full support and every logarithmic coupling bound still allow segregation

### Proposition 2.1. A measure-side diagnostic

For every `0<theta<1`, there exist mutually singular, nonatomic probability measures `rho_0,rho_1` on `[0,1]`, both with full support, such that

$$

 \rho_i(B_r(x))\le C_i r^\theta

$$

for all `0<r<=1`, and such that **every** subcoupling `gamma` of `rho_0,rho_1` satisfies

$$

 \int\log_+\frac1{|x-y|}\,d\gamma(x,y)\le C<\infty.

$$

#### Construction and proof

Enumerate all nonempty rational open intervals in `[0,1]` as `I_n`. Recursively choose compact, Lebesgue-null, nowhere-dense Cantor sets `C_n,D_n` inside `I_n`, with all the sets in the two lists pairwise disjoint. This is possible because at each finite stage the union of the sets already chosen is nowhere dense. A smaller open subinterval remains in `I_n`, and it can contain a scaled Cantor set of Hausdorff dimension strictly greater than `theta`.

Choose nonatomic probability measures `tau_n,sigma_n` on `C_n,D_n`, respectively, with finite Frostman constants `F_n,G_n` at exponent `theta`. For example, use suitably scaled uniform self-similar Cantor measures with dimension greater than `theta`.

Every pair `C_n,D_m` has a strictly positive distance because the two sets are compact and disjoint. Put

$$

 c_{nm}=\log_+\frac1{\operatorname{dist}(C_n,D_m)},
 \quad A_n=\max_{m\le n}c_{nm},
 \quad B_m=\max_{n<m}c_{nm},

$$

where an empty maximum is zero. Then

$$

 c_{nm}\le A_n+B_m

$$

for every pair: use `A_n` if `m<=n`, and `B_m` otherwise.

Choose positive normalized weights

$$

 a_n=Z_0^{-1}\frac{2^{-n}}{(1+A_n)(1+F_n)},
 \qquad
 b_m=Z_1^{-1}\frac{2^{-m}}{(1+B_m)(1+G_m)}.

$$

The normalizing constants are finite and strictly positive. Define

$$

 \rho_0=\sum_n a_n\tau_n,
 \qquad\rho_1=\sum_m b_m\sigma_m.

$$

They are mutually singular because their countable unions of Cantor carriers are disjoint, and are nonatomic because every component is nonatomic. Every open interval contains one of the rational intervals and therefore contains a positive-weight component of each measure, proving full support. Also

$$

 \rho_0(B_r(x))\le r^\theta\sum_na_nF_n,
 \qquad
 \rho_1(B_r(x))\le r^\theta\sum_mb_mG_m,

$$

and both sums are finite.

Define `A(x)=A_n` on `C_n` and `B(y)=B_m` on `D_m`. On the product of the two carriers,

$$

 \log_+\frac1{|x-y|}\le A(x)+B(y).

$$

Every subcoupling is supported on that product up to a null set. Marginal domination therefore gives

$$

 \int\log_+\frac1{|x-y|}\,d\gamma
 \le\sum_na_nA_n+\sum_mb_mB_m<\infty.

$$

This proves the proposition.

### Consequence for the new compactness program

The constant time curves `p_t^i=rho_i` have zero bounded-Wasserstein variation. Their spacetime occupations are mutually singular, obey a universal finite logarithmic bound for every same-time subcoupling, and have the corresponding summable nested-partition overlap bound. They also obey

$$

 \int_0^T p_t^i(B_r(\gamma(t)))dt\le T C_i r^\theta

$$

for every deterministic Borel moving center `gamma(t)`.

**This is not a kinetic counterexample.** Constant spatial marginals with arbitrary assigned velocity laws need not solve the kinetic forward equation, and no admissible full stable collision law has been supplied. Its purpose is exact: the new measure-side conclusions, together with topological support and tube bounds, are not logically enough to force overlap. The generator must still contribute a new structural fact.

## 3. Why qualitative Lusin localization does not by itself finish the proof

Suppose `A` is the exact spatial-time color set, with `nu_0(A^c)=nu_1(A)=0`. By regularity of finite measures one can select compact color cores `K_0 subset A`, `K_1 subset A^c` carrying all but `epsilon` mass of their respective measures. Their separation is positive, say `delta(epsilon)>0`.

An argument that couples actual paths to within `delta(epsilon)` with mass `c delta(epsilon)^a` only contradicts the color cores if

$$

 \epsilon<c\,\delta(\epsilon)^a

$$

after accounting for all discarded masses. Neither Lusin's theorem nor regularity of Radon measures gives this relation. The cores' separation can shrink arbitrarily rapidly as the discarded mass decreases. Exact purity does not remove this mismatch.

The same issue appears if one uses a continuous approximation of the binary label: its modulus can deteriorate arbitrarily fast as its approximation error decreases. A fixed-kernel qualitative claim still needs a proof that some approximation scale has a steering probability larger than the exceptional mass. Merely allowing constants to depend on the limiting pair does not prove that such a scale exists.

The construction in Section 2 is a diagnostic for this issue even with a finite universal logarithmic coupling budget. That budget permits extremely rapid loss of separating scales on small portions of the measures.

## 4. What finite original jump changes and tail arguments really imply

### 4.1 Finite-annulus changes preserve each exact label

Consider an actual martingale law with the full even jump compensator, stopped in a fixed finite horizon. On one fixed annulus `r<|w|<R`, multiply its intensity by a predictable factor `h(t,w)` with fixed bounds

$$

 0<c\le h\le C<\infty.

$$

The usual finite-point-process likelihood is

$$

 Z_T=\exp\left\{
 \int\log h\,dN_{r,R}
 -\int(h-1)k\,1_{\{r<|w|<R\}}|w|^{-d-\sigma}\,dw\,dt
 \right\}.

$$

The annular intensity is bounded and finite. Hence this defines an equivalent finite-horizon law, with finite moments of the likelihood and its inverse controlled by the fixed annulus, horizon, and bounds on `h`. If `h` is even in the increment, the finite-annulus drift correction cancels, and the centered kinetic structure remains exact.

Any path event that has probability one under the original law, including an exact occupation label, continues to have probability one under the equivalent law. Thus exact purity permits bounded changes of a finite collection of original jump channels without a new label deficit.

This does not compare the two initial populations. Equivalence holds relative to each original law separately, with its own initial state. It does not give an equivalence between laws started at different spatial points. A fresh inserted jump gives a Palm or other positive sublaw, not a reverse domination of every original history. In particular, a no-reset component may have positive mass.

### 4.2 Why sending the annulus to zero is not free

If the modified annulus extends down to `r`, its reference rate is of order `r^(-sigma)`. The available likelihood-moment bounds generally deteriorate exponentially in that rate. Consequently the laws can cease to be uniformly integrable relative to the original law as `r` tends to zero.

The same problem arises when a control forces marks into shrinking windows or introduces an increasing number of prescribed events. Positive absolute continuity for every fixed control does not supply a useful common domination for their limiting family.

### 4.3 Tail-zero-one is not yet a cross-population argument

In a finite-proposal or Poisson representation, independent driving regions at different scales can be modified finitely. This can imply tail invariance for an observable if the necessary pathwise invariance under those modifications has first been proved.

Two points must not be skipped. Changing an accepted jump changes future states and therefore all later state-dependent acceptance rules; one cannot hold the entire accepted small-jump future fixed merely by holding its proposal noise fixed. Also, even a valid zero-one law makes a tail label deterministic **for a given initial state**. The two canonical labels are already deterministic under their separate starting laws. A separate transformation or irreducibility argument is needed to identify their constants across those starting states.

Thus tail triviality does not currently rule out the exact segregation obtained from compactness.

## 5. Relative-domination compactness for genuine emissions

The following elementary lemma strengthens the bookkeeping of a prospective original-law modification argument.

### Lemma 5.1. An `L^p` domination survives weak limits

Let `S` be a compact metric space, `p>1`, and suppose finite positive measures satisfy

$$

 \nu_n\rightharpoonup\nu,\qquad\eta_n\rightharpoonup\eta,
 \qquad\eta_n=f_n\nu_n,
 \qquad\int f_n^p\,d\nu_n\le C.

$$

Then `eta=f nu` with `f in L^p(nu)` and

$$

 \int f^p\,d\nu\le C.

$$

**Proof.** Hölder's inequality gives, for every continuous test `g`,

$$

 \left|\int g\,d\eta_n\right|
 \le C^{1/p}\left(\int |g|^{p'}d\nu_n\right)^{1/p'}.

$$

Pass to the weak limits. Density of continuous functions in `L^(p')(nu)` extends the resulting functional, and `L^p` duality identifies its density and norm. The finite-measure case requires no normalization. The same argument works for tight measures on a Polish space after a standard compact exhaustion. `square`

### Lemma 5.2. A fixed finite channel supplies such domination

Let `nu` be an actual stopped discounted occupation. Suppose an emitted occupation has the exact pathwise representation

$$

 \eta(B)=E\int_0^{T\wedge\tau}e^{-qt}W_t
             1_B(t,X_t)dt,
 \qquad0\le W_t\le N_T,

$$

where `N_T` is the number of proposals in one fixed finite original channel. If that proposal process has rate at most `Q`, then for every fixed `p>1`,

$$

 \eta\ll\nu,
 \qquad\int\left(\frac{d\eta}{d\nu}\right)^p d\nu
 \le T E[N_T^p]
 \le T E[\operatorname{Poisson}(QT)^p].

$$

**Proof.** Disintegrate the weighted path-time measure over `(t,X_t)`. Its conditional expectation of `W_t` is the Radon--Nikodym derivative. Conditional Jensen bounds the `p`th power by the conditional expectation of `W_t^p`. Integrate and use `W_t<=N_T`, discount at most one, and duration at most `T`. `square`

The original cone-emission construction has exactly this form: its weight counts recent actual tagged resets whose child segments have survived. It is bounded by the total number of proposals in the reserved channel. No new independent continuation or reference process is introduced.

Likewise, a family of bounded finite-annulus likelihood changes with uniformly bounded `L^p` likelihoods yields uniformly `L^p`-dominated occupation measures relative to the original occupation, by the same conditional-Jensen argument.

### Exact potential use

Suppose two fixed parent occupations are segregated, and one can construct positive emitted or equivalently modified measures `eta_j^0,eta_j^1` with a uniform relative `L^p` budget, such that both converge weakly to the **same nonzero measure** `eta`. Lemma 5.1 gives

$$

 \eta\ll\nu^0,\qquad\eta\ll\nu^1,

$$

which contradicts segregation.

This permits a common weak limit to be used; it does not require a priori total-variation overlap at every stage. However, the fixed relative-integrability budget is indispensable. Sending rates to infinity, normalizing vanishing-probability steering events, or suppressing progressively smaller original jumps can lose that budget.

I have not constructed the required two families with a common positive weak limit. The full rough continuation after each velocity reset is still present and still obstructs the naive free-flight or holding-mode construction.

## 6. Current scope of the no-segregation question

The new superposition argument makes the most precise outstanding assertion dynamical:

> Two actual stopped kinetic martingale laws with one common Borel even stable-comparable state-only kernel, the canonical two initial position laws and common full-dimensional initial velocity law, and a viable common interior domain cannot have mutually singular projected spacetime occupations.

It would be enough to prove this for the reconstructed compact-limit laws, which also satisfy the universal logarithmic subcoupling budget and inherit the classical failure construction's other retained constraints. It has not been shown here for all weak forward solutions or all martingale solutions.

No counterexample in this report has the full generator. The abstract diagnostic in Section 2 should not be promoted into one. Conversely, the existence of actual reconstructed laws and of fresh velocity marks should not be promoted into an overlap theorem without controlling their actual continuation.

The most concrete new possible use of exact purity identified here is the relative-domination interface in Section 5: find a common weak limit of original-law modifications while retaining one finite channel or uniformly integrable likelihood budget. That is a narrower, checkable task than asserting generic qualitative irreducibility, but it remains unsolved.
