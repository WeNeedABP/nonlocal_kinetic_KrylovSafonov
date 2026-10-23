# Independent audit of the invariant-measure construction

## Required audit record

CANDIDATE_VERSION:

- `invariant_measure_probe.md`, Git blob hash `7dac3e18f5acef5de28ac13b1845843d4e3a95c0`.
- The same file's SHA-256 is `fb475aa8d35dbea5c8fefb9ce5cfa936d6a6f9c6e84d4071e201c49e98a79f72`.
- Procedure read in full: `mathematical_research_goal.md`, Git blob hash `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.
- Exact target and current contract read in full: `checkpoint.md`, Git blob hash `e8579ff43849f6f1b0240c342d22cd8875721d6d`.
- The candidate was read initially, followed by a complete reread of the above final version, including IM2 and IM3. These hashes identify the bytes reviewed; later edits require a freshness check.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:

A separate LLM reviewer worker, `/root/invariant_audit`, manually reconstructed the mathematical argument. The reviewer is distinct from the author worker and did not rely on the author's confidence or a previous verdict. The review used the supplied exact target and written candidate. During review, the reviewer requested a precise Fejer-core argument and correction of the velocity-torus transport interpretation; both were supplied in the frozen version. This is additional mathematical scrutiny, not formal verification or certification by a human expert. No numerical computation or external theorem search was used to substitute for a proof. Only this audit file was written by the reviewer; no Git state was changed.

SCOPE_CHECKED_AND_NOT_CHECKED:

Checked: the finite-shell construction and fixed ellipticity constants; Fourier normalizations; invariant-measure existence, uniqueness, characterization, and smoothness; the two-scale product limit; the entropy lower-limit argument; the quantifiers in IM1; the moment-based nonuniform-integrability theorem IM2; the real-velocity finite-mass lift IM3, including absolute continuity and the uniform tail estimate; and the stated scope of the kinetic consequences.

Not checked or claimed: a proof or disproof of the target's uniform kinetic Holder estimate; an estimate for a fixed Haar initial law; an invariant probability on real velocity space; a quantitative choice of frequencies; uniform bounds on derivatives of the finite-shell densities; or any asserted applicability of these examples to an unspecified localized adjoint estimate. The target remains unresolved by this construction.

VERDICT: **NO_GAP_FOUND** in the frozen candidate, with the scope above.

ISSUES:

1. **Section 2 core characterization, earlier version:** bare Fourier truncation would not by itself justify uniform graph-norm approximation on `C(T)`. Ordinary Fourier partial sums need not converge uniformly for arbitrary continuous functions. **Repair performed and checked:** the frozen version uses Fejer convolution, which approximates both a domain element and its generator uniformly and commutes with the translation-invariant small-jump generator. The bounded large-jump perturbation preserves the domain and core. No remaining gap at this interface.
2. **Section 6 kinetic interpretation, earlier version:** the coefficient `v` does not canonically descend to a velocity torus. Thus a product probability on two tori cannot silently be called a solution with the target's literal transport. **Repair performed and checked:** the frozen version distinguishes an infinite-mass periodically extended real-velocity stationary density, a two-torus equation with an explicitly chosen velocity field, and the separate finite-mass real-velocity construction IM3. No remaining gap in the stated interpretations.
3. **IM1 versus IM2 quantifiers:** IM1 constructs one infinite nested frequency sequence. IM2 permits a fresh finite list for each final value of `N`. Its moment error tolerance is `N^{-2}`, so its written proof does not establish nonuniform integrability along the particular infinite sequence selected only by IM1. The final statement explicitly allows the list to depend on `N`, and therefore is correct. **Required repair:** none; preserve this distinction in summaries and subsequent use.
4. **Scope of IM3:** its initial densities vary with `N` and are already concentrated. It rules out the indicated bounds for arbitrary initial probabilities, not bounds depending on an initial density norm or entropy. **Required repair:** none; the candidate states this restriction explicitly, and it must not be dropped later.

MOST_FRAGILE_STEP_RECONSTRUCTED:

The two-scale conditional-invariance limit and the entropy dual limit are reconstructed in detail below. The crucial order is: keep all old frequencies fixed, send only the new integer frequency to infinity, identify every weak subsequential limit, test against a fixed continuous dual function, and only then take the supremum over dual functions. No convergence rate or uniformity in the old list is used.

SOURCE_AND_HYPOTHESIS_CHECKS:

The argument uses foundational facts about symmetric Levy processes, bounded perturbations of strongly continuous semigroups, weak compactness of probability measures on a compact metric space, disintegration on compact metric spaces, Fourier approximation, and the elementary entropy variational formula. The construction verifies the relevant integrability, positivity, continuity, compactness, and finite-mass hypotheses directly. The delicate core and invariant-measure implication are justified in the text, rather than imported as an unspecified regularity theorem. No outside kinetic regularity result or unverified assertion about the target is a dependency.

## 1. Shells, normalization, and parameter dependencies

Write `sigma=2s` to compare with the target in dimension one. For each fixed `0<sigma<2` and strict ellipticity ratio `0<lambda<Lambda`, the construction sets `a0=(lambda+Lambda)/2` and `epsilon=(Lambda-lambda)/2`. Because `n_{j+1}>2n_j`, the increment shells `[1/n_j,2/n_j)` are disjoint. At every increment, at most one cosine appears. Consequently the coefficient lies in `[lambda,Lambda]`, is increment-even, and is periodic and smooth in the base variable for every finite list. The same coefficient defines a real-velocity kernel. No estimate at the excluded endpoint `lambda=Lambda` is claimed.

The change of variables `z=nw` gives exactly

\[
q_n(k)=n^\sigma q(k/n).
\]

There is no missing `2pi` factor: the circle has period `2pi`, its Fourier functions are `e^{ikv}`, and its reference probability is `H=dv/(2pi)`. The integrals defining the generator remain integrals over real increments. The full stable symbol is `-c_sigma |k|^sigma`, with `0<c_sigma<infinity` precisely for `0<sigma<2`. The small-argument bound on `1-cos` gives `q_n(k)<=C_sigma k^2 n^{sigma-2}` for each fixed `k`.

The recurrence (6) follows by multiplying the shell symbol by `cos(n_jv)` before integrating against the invariant measure. It contains `q_{n_j}(k)`, not `q_{n_j}(k+n_j)` or `q_{n_j}(k-n_j)`. The candidate uses the correct ordering.

## 2. Finite-shell processes and their invariant measures

For each finite frequency list, `r=min_j 1/n_j` is positive. The small-jump Levy measure satisfies

\[
\int_{|w|<r} w^2 a_0|w|^{-1-\sigma}\,dw<\infty.
\]

The remaining dominating rate is finite. Thus an additive small-jump process interlaced with finitely many proposed large jumps on each bounded time interval defines the process without explosion. Its state-dependent acceptance probability is in `[0,1]`. The integrated dependence on the state is continuous because there are only finitely many cosine coefficients. This supplies the Feller property. Compactness then gives an invariant probability by time averaging.

The reset calculation is correct. All shells lie below jump size `2`; on increments `[2pi,4pi)` the coefficient is exactly `a0`. Subtracting the constant density `a0(4pi)^{-1-sigma}` on this interval leaves a nonnegative jump kernel. Its periodization is a reset to Haar probability with rate

\[
\gamma=2\pi a_0(4\pi)^{-1-\sigma}.
\]

For coupling, use a common *destination* at the reset, not merely a common increment from distinct starting points. This is exactly the uniform-reset interpretation in the text. After this common reset, common subsequent noise keeps the processes together. The no-reset probability is `e^{-gamma t}`, which proves uniqueness.

For completeness, if `A` is the small-jump convolution generator and `f` is in its domain, the Fejer approximants satisfy

\[
A(f*F_M)=(Af)*F_M,\qquad
f*F_M\to f,\quad (Af)*F_M\to Af
\]

uniformly. Each approximant is a trigonometric polynomial. The remaining jump operator `B` is bounded on `C(T)` with norm at most twice its finite rate. Thus the same polynomials are a core for `A+B`. A probability annihilating this core annihilates the full generator domain. Since the semigroup preserves the domain, differentiating its integral against that probability proves invariance. This justifies using Fourier stationarity to characterize the unique invariant probability, including conditional probabilities arising later.

Finally, boundedness of the finitely many shell symbols gives decay of the invariant Fourier coefficients of order `sigma`. Once decay of order `r0` is known, the fixed shifts `k+-n_j` are comparable to `k` outside a fixed finite set, and the recurrence gives order `r0+sigma`. Iteration yields arbitrary polynomial decay and therefore a smooth density. All constants in this bootstrap may depend on the finite list, as they are allowed to do. The density is nonnegative because its associated measure is a probability. Smoothness on the compact circle implies finite entropy, including at possible zeroes because `z log z` extends continuously by zero.

## 3. Reconstruction of the product limit

Let the old list be fixed and let `n` tend to infinity through integers larger than twice the old maximum. A subsequential weak limit of the lifted probabilities exists on `T^2`.

At a fixed Fourier frequency `k`, the new-shell symbol tends to zero and all Fourier coefficients have modulus at most one. Passing to the limit in the stationary equation identifies the first marginal as a probability annihilating the old generator. The preceding core characterization and uniqueness identify that marginal with `mu_old`.

Next use frequency `k+ell n` and divide by `n^sigma`. Each old-shell symbol is bounded independently of `n`, because its own frequency is fixed. Its contribution therefore tends to zero, regardless of the oscillating Fourier coefficient multiplying it. The stable and new-shell symbols converge respectively to `c_sigma |ell|^sigma` and `q(ell)`. The remaining Fourier coefficients are precisely Fourier tests of the lifted probability and hence converge weakly. This gives equation (13).

After disintegration against `mu_old`, for each fixed integer `ell` define the bounded measurable function of the first coordinate obtained by integrating `M(e^{i ell y})` against the conditional law. Equation (13) says that this function, multiplied by `mu_old`, has every integer Fourier coefficient equal to zero. Density of trigonometric polynomials in continuous functions implies that this finite complex measure vanishes. Thus the function is zero `mu_old`-almost everywhere. Intersecting the exceptional-set complements over the countably many `ell` shows that almost every conditional probability annihilates the full trigonometric core of `M`. It must be the unique microscopic invariant probability `pi`.

Every subsequential limit is therefore `mu_old tensor pi`, proving the full weak limit. This step does not assume densities for the lifted measures, which in fact live on graphs.

## 4. Reconstruction of the entropy increase

The microscopic probability differs from Haar since the integral of `M(cos v)` against Haar is `-epsilon q(1)/2`, which is strictly negative. Consequently its finite entropy `delta` is strictly positive.

For a fixed continuous real function `Phi` on `T^2`, apply the entropy variational inequality on the original one-dimensional circle to `v -> Phi(v,nv)`. Its probability integral converges by the product limit. Its exponential reference integral converges because graph Haar probabilities converge weakly to product Haar: on each fixed Fourier monomial, the only eventually surviving relation `k+ell n=0` is `k=ell=0`.

Therefore the lower limit of the one-dimensional entropies is at least the product-probability dual expression for every fixed `Phi`. Taking the supremum *after* the limit gives its entropy. To see equality in the dual formula here without any positivity assumption, let `p` be the smooth product density and use `Phi_eta=log(p+eta)`. Then `int exp(Phi_eta)=1+eta`, and

\[
\int p\log(p+\eta)\to\int p\log p.
\]

For example, the nonnegative difference is bounded pointwise by `eta`, using `p log(1+eta/p)<=eta` where `p>0`. Thus the continuous dual functions achieve the entropy in the limit. Product entropy adds, since both factors are probability densities with finite entropy.

This establishes `liminf Ent(mu_n|H)>=Ent(mu_old|H)+delta`. Since `delta>0`, all sufficiently large new integers have entropy at least the old entropy plus `delta/2`. The separation inequality can be enforced at the same time. Induction gives one infinite sequence and `c=delta/2`. For the empty old list, there is simply no frequency-separation restriction; alternatively the first frequency can be taken to be `1`. No unavailable quantitative convergence rate is needed.

## 5. IM2: moment estimates and concentration

The microscopic recurrence at frequency one gives

\[
m=-\int\cos y\,d\pi
=\frac{\varepsilon q(1)}{2a_0c_\sigma}
 \int(1+\cos 2y)\,d\pi>0.
\]

The nonnegative integrand vanishes on a finite set only. A probability with a smooth density cannot be supported there. This verifies strict positivity, and `m<=1` follows from the chosen bounded observable.

For each prescribed final `N`, all tests required at one selection stage form a finite set of continuous functions. The two-scale limit supplies the newly introduced first and mixed moments, while convergence of the first marginal supplies preservation of old moments. Thus conditions (19)--(22) are simultaneous attainable conditions, not incompatible constraints.

With `eta=N^{-2}`, the final first-moment error is at most `N eta`. The final mixed second-moment error is bounded by `(2N+1)eta` as stated; this bound is loose but valid. Expanding a centered mixed moment adds at most `2N eta`, giving `(4N+1)eta<=5N eta`. The diagonal bound is `4`. Summing all diagonal and off-diagonal terms yields

\[
\int(S_N-m)^2\,d\mu_N\leq 4/N+5N\eta=9/N.
\]

Chebyshev gives `mu_N(E_N^c)<=36/(m^2N)` for `E_N={S_N>m/2}`. Under Haar, distinct positive integer cosine frequencies have zero means, zero pairwise correlations, and variance `1/2`. Hence `H(E_N)<=2/(m^2N)`. This establishes actual mass concentration on sets of vanishing Haar measure, which proves nonuniform integrability. It is stronger than merely observing unbounded entropy. The fixed-`p>1` consequence follows directly from Holder's inequality, and a uniform bound on any fixed increasing superlinear density functional would force uniform integrability by its tail growth.

## 6. IM3: real-space probability laws

The real-velocity interlacing construction exists for each finite list just as its circle projection does. Periodicity ensures that the projected process is the circle process. Starting with the circle invariant law placed in one real interval therefore keeps the projected law invariant at every time.

The real initial law has Lebesgue density `rho_N(v)/(2pi)` on `[0,2pi)`. Absolute continuity is preserved at every interlacing step: additive convolution preserves it, and for each proposed increment the acceptance/rejection kernel splits a density into bounded multiples and translates one piece. Integrating over proposal histories preserves absolute continuity. The density need not have a bound uniform in `N`.

The tail estimate also has the required uniformity. Split jumps at `R/2`. Larger jumps have expected count at most `C_sigma Lambda T R^{-sigma}`. The compensated sum of smaller jumps is a square-integrable martingale whose expected quadratic variation is at most `C_sigma Lambda T R^{2-sigma}`. Statewise increment evenness cancels the drift on every finite symmetric annulus. On the event of no larger jump, the process therefore equals `V0+M_t`. Since `|V0|<2pi`, Doob's inequality gives the claimed maximal tail bound for `R>8pi`. Neither the smallest shell radius nor the shell count appears in the bound.

Choose one `R` making that tail bound at most `1/4`, and intersect the periodic lift of `E_N` with `[-R,R]`. The Lebesgue measure of this intersection is at most a fixed constant times `H(E_N)`, while its probability is at least `mu_N(E_N)-1/4`. This yields the uniform-in-time lower bound `1/2` for all sufficiently large `N`.

Finally, starting position uniformly and independently on a spatial circle makes the position uniform even after conditioning on the entire velocity path. The joint law is therefore `H_x tensor nu_{N,t}` and has literal real velocity in the transport. This validates the finite-mass kinetic interpretation, subject to the explicitly stated dependence on initially concentrated laws. It supplies no violation of a bounded backward-solution Holder estimate.

## Audit conclusion

IM1, IM2, and IM3 are supported by the written proofs at the identified frozen version. Their strongest established implication is an obstruction to uniform density/entropy bounds for the indicated adjoint receiving distributions, with IM3 restricted to arbitrary initial probability laws. No remaining repair is needed for these auxiliary statements. A separate argument is still required to settle the exact target or to connect these constructions to any particular localized adjoint estimate.
