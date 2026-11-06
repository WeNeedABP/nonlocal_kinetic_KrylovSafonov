# Independent audit of the finite-time adjoint entropy construction

CANDIDATE_VERSION: Section N8 of `source_checks.md`, including N8a–N8c and equations N8.1–N8.5, at the section hash recorded below.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written mathematical review by the separate `/root/finite_time_audit` agent, assigned by `/root`. The reviewer read `mathematical_research_goal.md` in full, the exact target and contract in `checkpoint.md`, N8 in full, and the necessary operator/process/core/microscopic-invariant-measure arguments in `invariant_measure_probe.md`. The review reconstructed the limiting and entropy calculations rather than using the files' status labels or the earlier stationary-audit verdict. No formal proof assistant or numerical certificate was used. A proposed narrower delegation could not start because all agent slots were occupied; no second additional reviewer is claimed.

Review timestamp: 2026-10-23T12:41:02Z (UTC), with the audit written immediately afterward.

## Frozen-source provenance

The following are Git blob hashes, obtained with `git hash-object --no-filters`:

| Source | Hash |
| --- | --- |
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` |
| `checkpoint.md` | `e8579ff43849f6f1b0240c342d22cd8875721d6d` |
| `source_checks.md`, first read | `fa35b6231f116cae03e76423c8f1efcb5caa4549` |
| `source_checks.md`, reread before writing | `38e53f13088a79aaea8e8b1d17050d358da72de0` |
| `invariant_measure_probe.md` | `7dac3e18f5acef5de28ac13b1845843d4e3a95c0` |

`source_checks.md` changed outside N8 during review. N8 was reread in full after this change. To identify the actual reviewed candidate independently of unrelated edits, its exact byte span starts at `## N8 —` and ends immediately before `## N9 —`, including the intervening final blank line. Its length is 7864 bytes, its Git blob hash is `08b80cbf34838259706d6f3121e8ff560bf253a0`, and its SHA-256 is `e0b54d844b01ca3c9de034054d36ace5322722b9cb718ff8de7d48f8633ff172`.

The dependency span from the beginning of `invariant_measure_probe.md` through immediately before `## 4. Adding` is 7119 bytes, Git blob hash `2e74de14f2ec929324bf7b259983a1a3f5cb2a8d`, SHA-256 `0cae330eccae7a4db3f19e0429caed050cf21951ba930d2d43d15bcebc5d4908`. Sections 4–6 and IM3 were also inspected for the referenced identities and transfer conventions; N8 does not require the stationary non-uniform-integrability conclusion of IM2.

## Scope and verdict

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the finite-time, common-bounded-initial-density entropy divergence for fixed `0 <= tau < T < infinity`, `0 < sigma < 2`, and `0 < lambda < Lambda`, in velocity dimension one. Checked finite-shell admissibility, the process and microscopic-invariant-measure dependencies, forward weak uniqueness, the spacetime two-scale limit, the varying-test entropy limit, induction over shells, real kinetic density existence/boundedness for each finite list, the uniform low-order moment, and the folding entropy lower bound.

The exact target in `checkpoint.md` asks for uniform interior Euclidean Hölder estimates for bounded classical **backward** kinetic solutions with increment-even, measurable kernels. N8 concerns receiving-variable densities of **forward** laws. This audit does not establish or refute that target, does not establish finite-time failure of uniform integrability, and does not audit the unrelated N1–N7 arguments or a local boundary-value entropy estimate with additional terms.

VERDICT: **NO_GAP_FOUND in the stated auxiliary N8 result.**

ISSUES: No material mathematical gap was found. One notation correction is appropriate: the constant in N8.5 should display its dependence on `sigma`, namely `C_{T,p,sigma,Lambda}`, or explicitly say that the fixed `sigma` is suppressed. The reconstructed moment bound below has factors `(2-sigma)^{-p/2}` and `(sigma-p)^{-1}`. This does not affect the claimed fixed-parameter obstruction.

## Dependency checks

Write `a0=(lambda+Lambda)/2`, `epsilon=(Lambda-lambda)/2`, and use the real increment shells `[1/n_j,2/n_j)` in absolute value. Requiring `n_{j+1}>2n_j` makes the shells disjoint, so the coefficient is between `lambda` and `Lambda` and is even in the increment for every finite list. There is no loss of ellipticity as the list grows.

For any fixed finite list, the jump coefficient equals the constant `a0` below the strictly positive smallest shell radius. The small jumps can therefore be constructed by a symmetric additive Lévy process, and the remaining proposals have a finite dominating rate. Accepting at the specified state-dependent probability gives the stated process. On the circle the finite large-jump operator is bounded on continuous functions, and its coefficients are continuous. This gives the Feller semigroup used in the argument.

The trigonometric core assertion has a direct justification. If `A` is the small-jump convolution generator and `f` is in its domain, Fejér convolution commutes with its semigroup and generator. Therefore the Fejér polynomials approximate both `f` and `Af` uniformly. Adding the bounded remaining operator preserves the domain and the core. Thus a measure annihilating the generator on trigonometric polynomials annihilates it on its full domain and is invariant.

For the one-shell microscopic process, the real jumps in `[2*pi,4*pi)` are outside the modified shells and their periodization dominates a fixed positive multiple of Haar measure. This supplies the stated reset component and uniqueness of the invariant probability `pi`. The invariant Fourier equation has the denominator `a0*c_sigma*|k|^sigma` and a finite sum of uniformly-in-`k` bounded shell symbols. Its iterative decay argument gives arbitrarily high polynomial decay of Fourier coefficients, and hence a smooth density. Finally,

\[
\int \mathscr M(\cos v)\,dH=-\varepsilon q(1)/2<0,
\]

so Haar is not invariant and `delta=Ent(pi|H)>0`. All these dependencies are used for a fixed microscopic operator, independently of the later shell list.

## Most fragile step reconstructed: finite-time two-scale limit

Fix an old finite shell list. For each fixed integer `k`, the forward equation N8.2 gives a derivative bound independent of the new frequency `n`: all old multipliers are fixed, all characteristic-function values have modulus at most one, and

\[
q_n(k)\le C_\sigma k^2n^{\sigma-2}\longrightarrow0.
\]

Diagonal Arzelà–Ascoli extraction therefore produces uniform convergence on `[0,T]` of all fixed Fourier modes. The limits are the Fourier modes of probability measures, since positivity of finite trigonometric quadratic forms and normalization pass to the limit. Uniform approximation by trigonometric polynomials gives a weakly continuous probability curve and convergence uniform in time against each continuous spatial function. Passing to the integrated Fourier equation identifies the old forward equation with its original Haar initial condition.

The cited weak uniqueness can be made explicit. Let `G` be the old generator and `P_t` its Feller semigroup. The weak equation extends from the trigonometric core to `D(G)` by graph-norm approximation. For `phi in D(G^2)` and a fixed final time `b`, the function

\[
u(t)=P_{b-t}\phi
\]

is continuously differentiable in the graph norm on `D(G)` and satisfies `u'=-Gu`. Applying the weak equation to a time partition and passing to the limit gives

\[
\frac d{dt}\int u(t)\,d\mu_t=0.
\]

Consequently `mu_b(phi)=mu_0(P_b phi)`. The domain `D(G^2)` is dense: the twice time-averaged functions

\[
\frac1{h^2}\int_0^h\int_0^hP_{r+s}f\,dr\,ds
\]

belong to it and tend uniformly to `f` as `h` decreases to zero. This proves uniqueness on all continuous tests. Hence the macroscopic marginal is indeed `dt mu_old,t`, with no uniqueness assumption missing.

Now let a subsequence of the graph measures converge weakly, and test N8.2 at the moving frequency `k+ell*n` with `chi in C_c^infinity((tau,T))`. After integration by parts and division by `n^sigma`, the time derivative is bounded in absolute value by

\[
n^{-\sigma}\|\chi'\|_{L^1}.
\]

Every old-shell term is bounded by a fixed constant times `n^{-sigma} ||chi||_1`. For the two surviving coefficients,

\[
|k+\ell n|^\sigma/n^\sigma\to|\ell|^\sigma,
\qquad q_n(k+\ell n)/n^\sigma=q(\ell+k/n)\to q(\ell).
\]

Thus the limit `M` satisfies

\[
\int\chi(t)e^{ikv}
\left[a_0c_\sigma|\ell|^\sigma e^{i\ell y}
+\frac{\varepsilon q(\ell)}2
 (e^{i(\ell+1)y}+e^{i(\ell-1)y})\right]dM=0.
\]

Disintegrate `M(dt,dv,dy)=dt mu_old,t(dv) nu_{t,v}(dy)`. For each `ell`, products of the time cutoffs and the spatial Fourier functions determine signed measures on the interior time interval times the circle. The bracket therefore has conditional mean zero for almost every `(t,v)`. Intersect the countably many full-measure sets in `ell`: the conditional probability annihilates the microscopic generator on all trigonometric polynomials, so the core and uniqueness arguments give `nu_{t,v}=pi`.

Every graph measure has time marginal exactly `dt`; so does the limit. The endpoint times have zero mass. This closes the argument when `tau=0` as well: no equilibrium assertion at the single initial time is required. All weak subsequential limits are the same, proving N8.3 for the full sequence.

## Entropy limit and induction

Let `u(dt)=dt/(T-tau)`. The spacetime law `P_n=u(dt)mu_n,t(dv)` has relative entropy

\[
D(P_n\Vert uH)=\frac1{T-\tau}\int_\tau^T
\operatorname{Ent}(\mu_{n,t}\mid H)\,dt.
\]

For a fixed continuous real function `Phi(t,v,y)`, apply the entropy variational inequality on `(t,v)` with the test `Phi(t,v,nv)`. Its law integral converges by the preceding graph limit. Its reference exponential integral converges to the product-Haar integral: on products of continuous time functions and spatial Fourier monomials, the integral over `v` vanishes unless `k+ell*n=0`, and for fixed `k,ell` this eventually leaves only `k=ell=0`. Uniform approximation extends this to every continuous test, including `exp(Phi)`.

Taking a lower limit for each fixed `Phi` and only then taking the supremum yields

\[
\liminf_nD(P_n\Vert uH)
\ge D\bigl(u(dt)\mu_{\mathrm{old},t}(dv)\pi(dy)
\Vert u(dt)H(dv)H(dy)\bigr).
\]

The right side is the averaged old entropy plus `delta`, by the density product and Fubini. The compact-space continuous-test variational formula applies even if the time-dependent density is merely measurable. It follows by truncating the log density and approximating bounded measurable tests simultaneously in the finite law and reference measures by continuous tests. No continuity of that log density is being silently assumed.

For a fixed finite list the adjoint perturbation is

\[
B^*r=\varepsilon\sum_j L_{n_j}\bigl(\cos(n_jv)r\bigr).
\]

Every summand is bounded on both `L^1` and `L^infinity`; for example its norm is at most twice its shell jump mass times `epsilon`. Duhamel iteration from density one gives a finite list-dependent `L^infinity` bound on `[0,T]`. Positivity and mass conservation are supplied by the process construction. Thus the old entropy integral is finite at every induction stage. The lower-limit inequality permits an integer new frequency larger than twice all old frequencies whose entropy integral increases by at least `(T-tau)*delta/2`. Starting from the constant generator proves N8.1. Frequencies may depend on the fixed time interval; no simultaneous choice over all time intervals is claimed.

## Euclidean kinetic transfer and folding

The literal process is `X_t=X_0+integral_0^t V_r dr`, with `X_0,V_0` independent and uniform on `[0,2*pi)`. Càdlàg velocity paths are bounded on every compact time interval, so this integral exists pathwise even when a first velocity moment is unavailable.

For completeness, existence and finite-list boundedness of the joint density do not require strong continuity on all of `L^infinity`. One can use the finite-proposal construction directly. Between proposals the constant small-jump kinetic evolution is a random affine map of the initial `(x,v)` with determinant one; its forward action is a contraction on `L^1` and `L^infinity`. At a proposed increment `w`, acceptance with probability `p(v,w)` changes a density by

\[
r(x,v)\longmapsto
(1-p(v,w))r(x,v)+p(v-w,w)r(x,v-w).
\]

This positive mass-preserving update has `L^infinity` norm at most twice the previous norm. The number of proposals on `[0,T]` is Poisson with a finite list-dependent rate `R_N`; hence its average density is bounded by `exp(R_N*T)` times the initial supremum. This also verifies the density assertion made via bounded perturbations in N8c.

Fix `0<p<min(1,sigma)`. Decompose velocity into its initial value, the compensated jumps of size at most one, and its uncompensated larger jumps. Evenness makes the finite-annulus drift exactly zero. For the small-jump martingale `M`,

\[
\mathbb E\sup_{t\le T}|M_t|^p
\le\left(\frac{8T\Lambda}{2-\sigma}\right)^{p/2}.
\]

For the large jumps,

\[
\mathbb E\sum_{t\le T,\,|\Delta V_t|>1}
|\Delta V_t|^p\le\frac{2T\Lambda}{\sigma-p}.
\]

Subadditivity of the `p`-power gives the explicit uniform estimate

\[
\mathbb E\sup_{t\le T}|V_t|^p
\le (2\pi)^p+
\left(\frac{8T\Lambda}{2-\sigma}\right)^{p/2}
+\frac{2T\Lambda}{\sigma-p}.
\]

Also `sup |X_t|^p <= (2*pi)^p+T^p sup |V_t|^p`. Neither estimate depends on the list length or frequencies.

Let `L=2*pi`, `Z_t=(X_t,V_t) mod L`, and let `C_t in Z^2` be the integer cell index. The moment estimate bounds `E|C_t|^p` uniformly. For

\[
q(c)=Z_p^{-1}(1+|c|)^{-2-p/2},
\]

the normalizer is finite in dimension two and `E[-log q(C_t)]` is uniformly finite, since `log(1+r)<=C_p(1+r^p)`. The countable Gibbs inequality, or its finite-partition limit, gives `H(C_t)<=E[-log q(C_t)]`.

Conditioning on the entire velocity path leaves `X_0 mod L` Haar and independent. Therefore `Z_t` has folded density

\[
g_t(x,v)=L^{-2}\,r_t(v),
\]

where `r_t` is the density of `mu_N,t` with respect to normalized Haar. In particular,

\[
\int_{[0,L)^2}g_t\log g_t
=\operatorname{Ent}(\mu_{N,t}\mid H)-2\log L.
\]

For the real density `rho_t`, write `rho_c(z)=rho_t(z+Lc)` and `theta_c(z)=rho_c(z)/g_t(z)`. The exact identity is

\[
\int_{\mathbb R^2}\rho_t\log\rho_t
=\int_{[0,L)^2}g_t\log g_t-H(C_t\mid Z_t).
\]

As `H(C_t|Z_t)<=H(C_t)`, this gives N8.5 with the indicated dependence on `sigma`. Both sides are well-defined: boundedness controls the positive entropy part, while a finite `p`-moment controls the negative part by comparison with a normalized polynomial-tail reference density. For example, the inequality `-a log(a/b)<=b/e` bounds that negative part by an integrable reference term plus `rho_t log(1/b)`. Finite-cell truncation then justifies the identity without an exchange of divergent signed integrals.

Integrating the lower bound and using N8.1 yields

\[
\int_\tau^T\int_{\mathbb R^2}\rho_{N,t}\log\rho_{N,t}
\ge (T-\tau)\left(\frac{N\delta}{2}-2\log(2\pi)
-C_{T,p,\sigma,\Lambda}\right)\longrightarrow+\infty.
\]

The initial density is the same `L^{-2} 1_[0,L)^2` for every member of the family, with fixed mass, entropy and supremum norm. Since the nonnegative entropy integral dominates the signed one, its time integral is unbounded as well.

## Source and hypothesis checks; exact implication

SOURCE_AND_HYPOTHESIS_CHECKS: All load-bearing candidate dependencies used here were inspected in the two supplied source files and reconstructed above. No external regularity theorem, literature-status claim, stationary entropy bound, previous reviewer label, or numerical experiment is needed for this conclusion. The assumptions `sigma<2`, `p<sigma`, fixed old frequencies before each new-frequency limit, and `lambda<Lambda` each have an explicit role.

The result rules out a uniform full-space forward `L log L` estimate whose right side is controlled solely by these fixed parameters, the indicated time interval, mass, the common initial boundedness/entropy, and the low-order moment proved here. It also rules out such a uniform `L^q` spacetime density bound for any fixed `q>1`, since `r log_+ r` is bounded by a constant times `r^q` at large `r`.

No implication to backward Hölder failure has been supplied. No local entropy estimate with uncontrolled boundary, source, stopping, or localization terms is contradicted by this audit alone. The auxiliary obstruction is valid within its stated scope, while the exact target remains unresolved by N8.

## Addendum: finite-time failure of uniform integrability, FT1–FT2

CANDIDATE_VERSION: `finite_time_nonconcentration.md` in full, Git blob hash `c61cb509a30b2a45da5fbd0838e5cfbb09bc8dc0`. This is a separate, stronger auxiliary candidate assigned after the N8 audit above was written. Its additional dependency is IM2 in `invariant_measure_probe.md` at the unchanged whole-file hash `7dac3e18f5acef5de28ac13b1845843d4e3a95c0`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The same independent audit agent read FT1–FT2 and its exact consequence in full, then read IM2 in full and reconstructed its bias, finite-test selection, and moment recursion. The N8a proof and the real-velocity tail calculation were checked as above. The author status labels were not used as evidence.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked concentration for time-averaged circle laws from Haar, its real-velocity lift from the single fixed uniform density, and its literal full-space kinetic lift from the single fixed uniform rectangle density. Checked the claimed fixed compact receiving box and failure of spacetime uniform integrability. No pointwise-in-time concentration assertion or target Hölder verdict is established.

VERDICT: **NO_GAP_FOUND for FT1–FT2 and the stated fixed-compact-box non-uniform-integrability consequence.**

ISSUES: No material issue found in this extension. It does not depend on entropy folding, so it also avoids that transfer interface entirely.

### Positive microscopic bias and selection

The microscopic stationarity identity at frequency one gives

\[
m=-\int\cos y\,d\pi
=\frac{\varepsilon q(1)}{2a_0c_\sigma}
\int(1+\cos 2y)\,d\pi>0.
\]

The last integrand is `2 cos^2 y`. Its zero set on the circle is finite, and a probability with a smooth density cannot be supported there. Also `m<=1`. Thus the fixed positive constant used by the moment construction is justified independently of any concentration conclusion.

For each fixed old list, averaging N8.3 over the specified time interval gives

\[
(v\mapsto(v,nv))_\#\overline\mu_n
\rightharpoonup\overline\mu_{\mathrm{old}}\otimes\pi.
\]

All processes in this statement start from Haar. Hence, at stage `j`, the four types of IM2 conditions are genuine convergence consequences for the averaged laws: the new mean uses the test `psi(y)`; a new-old pair uses `psi_i(v)psi(y)`; old means and pairs use tests independent of `y`. There are finitely many such tests at each stage. Taking the new integer frequency sufficiently large satisfies all the tolerances and also keeps every shell disjoint. The final desired `N` is fixed before choosing `eta=N^{-2}`, so no uniform convergence rate in the growing list is needed.

### Moment recursion reconstructed

Write `a_i^j=integral psi_i d bar_mu_j` and `b_ik^j=integral psi_i psi_k d bar_mu_j`. Creation and later preservation give

\[
|a_i^N-m|\le(1+N-i)\eta\le N\eta.
\]

For `i<j`, the creation of the pair gives

\[
|b_{ij}^{j}-m^2|
\le\eta+m|a_i^{j-1}-m|\le(N+1)\eta.
\]

There are at most `N` later preservation errors, so the deliberately loose bound in IM2 is valid:

\[
|b_{ij}^N-m^2|\le(2N+1)\eta.
\]

Subtracting the two mean contributions gives

\[
\left|\int(\psi_i-m)(\psi_j-m)\,d\overline\mu_N\right|
\le(4N+1)\eta\le5N\eta.
\]

The diagonal terms are at most four. Therefore

\[
\int(S_N-m)^2\,d\overline\mu_N
\le\frac{4N+N(N-1)5N\eta}{N^2}
\le\frac4N+5N\eta=\frac9N.
\]

For `E_N={S_N>m/2}`, its complement has averaged mass at most `36/(m^2 N)`. Distinct nonzero integer cosine frequencies are orthogonal under Haar, giving `integral S_N^2 dH=1/(2N)` and `H(E_N)<=2/(m^2 N)`. Thus the same small set receives a fixed positive fraction of the averaged mass, and no issue involving time-dependent receiving sets arises.

### Compact localization and exact consequence

The IM3 velocity-tail proof only uses the initial support bound `|V_0|<=2*pi`, increment evenness, and the upper jump bound. It does not require that the initial modulo law be invariant. It therefore applies to the fixed uniform initial law used here. More explicitly, for `R>8*pi`, jumps larger than `R/2` have occurrence probability at most `C_sigma Lambda T R^{-sigma}`, and the compensated remaining martingale has second moment at most `C_sigma Lambda T R^{2-sigma}`. On the event of no larger jump, an excursion past `R` forces a martingale excursion of order `R`. Doob's inequality gives the asserted tail bound uniformly over all selected shell lists.

Choose `R_v` so this single excursion event has probability at most `1/4`, and set `R_x=2*pi+T R_v`. Outside that event, both `|V_t|<=R_v` and `|X_t|<=R_x` hold at every time in `[0,T]`. Thus, at each time,

\[
\mathbb P((X_t,V_t)\in B_N)
\ge\mu_{N,t}(E_N)-\mathbb P(\sup_{r\le T}|V_r|>R_v).
\]

Averaging proves FT4 with only one `1/4` loss; a separate spatial-tail loss is unnecessary. The box containing all `B_N` is fixed independently of `N`, and

\[
|B_N|\le 2R_x\,C_{R_v}H(E_N)\longrightarrow0.
\]

The finite-list joint density assertion is justified either by the density construction above or by conditional absolute continuity. The latter argument is valid: given the whole velocity path, `X_t` has a translated uniform density because `X_0` is independent; the marginal of `V_t` is absolutely continuous. Fubini on sections of a Lebesgue-null subset of the plane then yields absolute continuity of the joint law.

For the spacetime sets `[tau,T] x B_N`, their reference Lebesgue measures tend to zero while their forward-law masses are at least `(T-tau)/2`. This is precisely a failure of uniform integrability, even on that fixed compact receiving region, from the common initial density. Any uniform nonnegative superlinear density-functional bound there would imply uniform integrability by splitting into density values below and above a fixed threshold, so the stated exclusion follows.

The extension is stronger than the entropy-only conclusion of N8. Its time-average quantifier is preserved throughout. It still does not produce a backward solution violating the target interior Hölder estimate, and no such conclusion is licensed by this addendum.
