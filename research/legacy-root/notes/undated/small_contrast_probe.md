# Small-contrast resolvent perturbation: an exact endpoint obstruction

**Post-audit ledger.** `small_contrast_audit.md` (blob `6eca353d361db9fea9524e3e2ce96b1491d6cd54`) records the parent worker's independent written **NO_GAP_FOUND** reconstruction of SC1–SC4 at frozen proof `8bc4788423edf68141360754e1a82c54b9efb157`. Its scope is precisely the stated linear perturbation/graph-norm obstruction, not a Holder verdict. This is a written separate-worker check with inherited context, not formal verification. The proof below is unchanged; this ledger is the only edit after the audited version.

**Status: SELF-CHECKED auxiliary counterexample, 2026-10-24.** This refutes a specific uniform perturbation bound needed by a direct fractional-Sobolev/Cordes argument. It does not refute Holder continuity for small contrast or for the full target. The exact target and the full research procedure were read; the procedure hash is `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

Write `sigma=2s in (0,2)`. All constructions below already work in one velocity dimension, with coefficients independent of time and position. They retain arbitrary allowed dependence on the base velocity and the increment radius.

## SC1 — The perturbation norm actually furnished by ellipticity

Let

\[
 L_0u(v)=\frac12\int_{\mathbb R}\delta_wu(v)|w|^{-1-\sigma}\,dw,
 \qquad \delta_wu(v)=u(v+w)+u(v-w)-2u(v).
\]

For `k(v,w)=1+epsilon a(v,w)`, with `|a|<=1` and a even in w, the remainder is

\[
 R_au(v)=\frac{\varepsilon}{2}\int\delta_wu(v)a(v,w)
                  |w|^{-1-\sigma}\,dw.
\]

For every `1<=p<=infinity`, Minkowski gives the valid bound

\[
 \|R_au\|_p\leq\frac{\varepsilon}{2}\mathcal B_{\sigma,p}(u),
 \qquad
 \mathcal B_{\sigma,p}(u)
 :=\int\|\delta_wu\|_p|w|^{-1-\sigma}\,dw.
 \tag{SC1.1}
\]

This is the second-difference Besov norm with radial summability exponent one. It is stronger than the fractional Sobolev norm normally supplied by an Lp constant-coefficient resolvent. That difference is material: SC2 proves there is no constant C for which

\[
 \|R_au\|_p\leq C\varepsilon
       (\|L_0u\|_p+\|u\|_p)
 \tag{SC1.2}
\]

holds uniformly over admissible a and smooth compactly supported u, for any finite p. Thus even arbitrarily small fixed epsilon cannot be absorbed through (SC1.2).

## SC2 — Exact lacunary functions and kernels selecting the second-difference sign

Fix a finite `1<=p<infinity`, and choose an integer `m>=1` with `2m>=p`. Choose a positive integer q sufficiently large, depending only on sigma and p, such that `q>2m+1`, `q>2`, and the geometric-tail condition below holds. Put

\[
 u_N(v)=\sum_{j=1}^Nq^{-j\sigma}\cos(q^jv).
 \tag{SC2.1}
\]

Initially regard these as `2 pi`-periodic functions, with normalized Haar measure. Their supremum norms are bounded independently of N. Their reference fractional diffusion is

\[
 L_0u_N=-a_\sigma\sum_{j=1}^N\cos(q^jv),
 \qquad
 a_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}\,dw\in(0,\infty).
 \tag{SC2.2}
\]

The lacunary sum obeys

\[
 \left\|\sum_{j=1}^N\cos(q^jv)\right\|_p\leq C_p\sqrt N.
 \tag{SC2.3}
\]

Here is an elementary proof, so no multiplier or lacunary-series theorem is needed. Expand its `2m`-th moment into exponentials. A surviving term has an integer relation `sum_j c_j q^j=0` with `sum_j |c_j|<=2m`. If a largest nonzero coefficient occurs at J, its contribution has magnitude at least `q^J`, whereas all lower terms have magnitude at most `2m sum_(j<J)q^j<q^J`, since `q>2m+1`. Hence every c_j is zero. Each surviving tuple can therefore be paired into equal-frequency opposite signs. Counting pairings and at most N choices for each of m pairs bounds the moment by `C_m N^m`. Monotonicity of normalized Lp norms proves SC2.3.

Define the nonnegative absolute-difference operator

\[
 \mathcal A_\sigma u(v)=\frac12\int_{\mathbb R}
               |\delta_wu(v)|\,|w|^{-1-\sigma}\,dw.
\]

For every j use the disjoint positive annulus

\[
 I_j=[q^{-j},2q^{-j}].
\]

On this interval the j-th term of the second difference is

\[
 -4q^{-j\sigma}\sin^2(q^jw/2)\cos(q^jv),
\]

whose normalized L1 norm is at least

\[
 c_0q^{-j\sigma},\qquad c_0=\frac8\pi\sin^2(1/2)>0.
\]

The sum of all lower-frequency second differences has supremum at most

\[
 4q^{-j\sigma}\frac{q^{-(2-\sigma)}}{1-q^{-(2-\sigma)}},
\]

because `|delta_w cos(q^l v)|<=q^(2l)w^2`. The higher frequencies have supremum at most

\[
 4q^{-j\sigma}\frac{q^{-\sigma}}{1-q^{-\sigma}}.
\]

Choose q large enough that the sum of these two coefficients is at most `c0/2`. The reverse triangle inequality gives, uniformly for `w in I_j`,

\[
 \|\delta_wu_N\|_1\geq\tfrac12c_0q^{-j\sigma}.
\]

Integrating over the N annuli and using evenness in w proves

\[
 \|\mathcal A_\sigma u_N\|_1
 \geq\frac{c_0(1-2^{-\sigma})}{2\sigma}\,N
 =:c_1N.
 \tag{SC2.4}
\]

Consequently its normalized Lp norm is at least c1 N for every `p>=1`.

Now select

\[
 a_N(v,w)=\operatorname{sign}(\delta_wu_N(v)),
 \qquad k_N(v,w)=1+\varepsilon a_N(v,w),
 \quad 0<\varepsilon<1.
 \tag{SC2.5}
\]

Use sign(0)=0. The coefficient is Borel, even in w, and lies in `[1-epsilon,1+epsilon]`. For this smooth finite sum all the integrals converge absolutely, and

\[
 (L_{k_N}-L_0)u_N=\varepsilon\mathcal A_\sigma u_N.
 \tag{SC2.6}
\]

Thus the remainder has Lp norm at least `c epsilon N`, whereas `||L0u_N||p+||u_N||p<=C sqrt(N)`. This already refutes the proposed absorption in the periodic test setting. SC3 removes periodicity from the test function.

## SC3 — Compactly supported real-line tests, and finite small-jump cutoffs

Choose a fixed smooth compactly supported chi, equal to one on `[-2pi,2pi]`, and put

\[
 \phi_N(v)=\chi(v)u_N(v).
\]

For bases `v in [-pi,pi]` and increments in the annuli I_j, all receiving points remain in the region chi=1. The calculation giving SC2.4 therefore proves

\[
 \|\mathcal A_\sigma\phi_N\|_{L^p(\mathbb R)}\geq c_pN.
 \tag{SC3.1}
\]

On the other hand,

\[
 \|L_0\phi_N\|_{L^p(\mathbb R)}+\|\phi_N\|_{L^p(\mathbb R)}
 \leq C_p\sqrt N.
 \tag{SC3.2}
\]

To verify the localization error, take `alpha=sigma/2 in (0,1)`. The family u_N has a uniform C^alpha seminorm, because

\[
 |u_N(v+w)-u_N(v)|
 \leq C|w|^\alpha\sum_{j=1}^Nq^{-j(\sigma-\alpha)}
 \leq C|w|^\alpha.
\]

The product identity is

\[
 L_0(\chi u_N)=\chi L_0u_N+u_NL_0\chi
 +\int [\chi(v+w)-\chi(v)]
        [u_N(v+w)-u_N(v)]|w|^{-1-\sigma}\,dw.
\]

The final integral is bounded uniformly on compact v sets: its small-increment integrand is at most `C |w|^(1+alpha)|w|^(−1−sigma)`, which is integrable since `alpha>sigma-1` for sigma<2. The large-increment integral is bounded by the uniform supremum norms. Outside a fixed larger compact interval it decays at least as `C(1+|v|)^(−1−sigma)`, because chi(v)=0 and chi(v+w) restricts w to a fixed-length translated compact set. The same tail bound holds for L0 chi. These errors are uniformly bounded in Lp. The first term is bounded by SC2.3 on finitely many periods, proving SC3.2.

Use the same sign selection (SC2.5), now for phi_N. It yields the contradiction to SC1.2 on the real line, with a compactly supported smooth test.

The obstruction even belongs to the explicitly constructible finite-perturbation class: set `a_N(v,w)=0` for `|w|<q^(-N)/2` and use the sign selection above that cutoff. All annuli I_j remain unchanged, so SC3.1 still gives the same lower bound on the remainder. The coefficient is exactly one below a positive cutoff. The failed perturbation estimate is therefore not an artifact of an unconstructed infinite-activity state-dependent process.

If base smoothness is desired as a diagnostic, replace sign(r) by tanh(ell*r). For fixed N, dominated convergence as ell tends to infinity recovers the same lower bound up to a factor two. Smoothness constants need not be uniform. None is allowed in the target estimate anyway.

## SC4 — Exact implication for the proposed resolvent route

Let `F_N=(I-L_0)phi_N`. Then `||(I-L0)phi_N||p<=C_p sqrt(N)`, while the variable-coefficient remainder has norm at least `c_p epsilon N`. Thus the norm of

\[
 R_{a_N}(I-L_0)^{-1}:L^p\longrightarrow L^p
\]

is unbounded uniformly over admissible even coefficients, for every fixed epsilon>0 and finite p, on the range tested by these smooth functions. This assertion needs no existence theorem for the resolvent: the inequality is evaluated on the explicitly constructed pair F_N,phi_N.

The same failure holds for compactly supported tests in all kinetic variables. Fix nonzero smooth compactly supported factors eta(t), zeta(x), and set `U_N(t,x,v)=eta(t)zeta(x)phi_N(v)`. Its transport derivative has uniformly bounded Lp norm, since phi_N and v*phi_N do and the support in v is fixed. Therefore

\[
 \|(\partial_t+v\partial_x-L_0)U_N\|_p+\|U_N\|_p
 \leq C_p\sqrt N,
 \qquad
 \|R_{a_N}U_N\|_p\geq c_p\varepsilon N.
 \tag{SC4.1}
\]

The time cutoff may be supported strictly inside (0,1), so the test has zero initial trace. Adding a fixed positive resolvent parameter does not change the upper bound. Thus adding the kinetic derivative to the proposed controlling graph norm does not repair the absorption estimate.

The valid Besov difference norm in SC1 has size comparable to N on these tests. The lower bound follows from the same annuli; for an upper bound, sum the separate frequency estimates

\[
 \int_\mathbb R q^{-j\sigma}
       \min(q^{2j}|w|^2,4)|w|^{-1-\sigma}\,dw\leq C_\sigma
\]

and include the uniformly bounded localization error. Hence an Lp source estimate into this endpoint norm would itself fail for the reference resolvent: its left side grows as N and its source norm only as sqrt(N).

This leaves possible genuinely different small-contrast methods open: nonlinear oscillation estimates, viscosity comparison exploiting the actual equation, or an estimate in a different function space with a proven closed perturbation mapping. Merely replacing the Sobolev norm by the endpoint Besov norm supplies no such mapping from the original bounded source hypothesis.

Finally, these phi_N are not a family of target solutions with uniformly bounded h that defeats every Holder exponent. Defining h through the perturbed operator makes the source large; that does not violate the requested estimate. The conclusion is only the refutation of the specific uniform linear absorption inequality SC1.2, even for arbitrarily small contrast and kernels constant below a positive cutoff.
