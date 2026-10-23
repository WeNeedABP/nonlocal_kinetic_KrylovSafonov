# Finite-time forward concentration from one fixed bounded initial density

**Post-audit status:** FT1–FT2 received NO_GAP_FOUND in `finite_time_audit.md` at frozen source blob `c61cb509a30b2a45da5fbd0838e5cfbb09bc8dc0`. The proof below is unchanged; its original pre-audit status line is retained as provenance. This is an auxiliary result, not a resolution of the target.

**Status: CANDIDATE AUXILIARY RESULT — written consequence of N8a in \`source_checks.md\` and IM2–IM3 in \`invariant_measure_probe.md\`; pending independent audit.** The present worker read N8a–N8c and checked the two-scale/moment transfer below. This is not a refutation of the target backward Hölder estimate.

## FT1 — Concentration of circle spacetime laws

Fix \(\sigma\in(0,2)\), \(0<\lambda<\Lambda\), and \(0\leq\tau<T<\infty\). For each sufficiently large integer \(N\), there is an admissible finite-shell kernel of the form (1) in \`invariant_measure_probe.md\`, and a Borel set \(E_N\subset\mathbb T\), such that its velocity process started from the same Haar probability \(H\) has laws \(\mu_{N,t}\) satisfying
\[
H(E_N)\leq\frac{2}{m^2N},\qquad
\frac1{T-\tau}\int_\tau^T\mu_{N,t}(E_N)\,dt
\geq1-\frac{36}{m^2N},
\tag{FT1}
\]
where \(m>0\) depends only on \(\sigma,\lambda,\Lambda\). Thus the normalized spacetime densities are not uniformly integrable relative to \(dt\,dH\).

### Proof

Use the fixed microscopic invariant law \(\pi\) from IM1 and set
\(\psi(y)=-\cos y\), \(m=\int\psi\,d\pi>0\), as proved in IM2 (18).

For a fixed old list of frequencies, define the averaged law
\[
\overline\mu_{\mathrm{old}}
=\frac1{T-\tau}\int_\tau^T\mu_{\mathrm{old},t}\,dt .
\]
N8a states that, after adding a new shell of frequency \(n\to\infty\),
\[
(v\mapsto(v,nv\bmod2\pi))_\#\overline\mu_n
\rightharpoonup\overline\mu_{\mathrm{old}}\otimes\pi.
\tag{FT2}
\]
Indeed this is its spacetime convergence (N8.3) tested against functions independent of time. The fact that every process starts from Haar is part of N8a; it is not replaced by stationary initial data.

Fix the final number \(N\), let \(\eta=N^{-2}\), and choose frequencies successively. At every stage choose the new integer frequency large enough that inequalities (19)–(22) of IM2 hold with every invariant measure \(\mu_j\) replaced by the averaged forward law \(\overline\mu_j\). All these are finitely many fixed continuous test functions under (FT2), so the selection is possible. The empty list has \(\overline\mu_0=H\).

The same moment recursion gives
\[
\left|\int\psi(n_iv)\,d\overline\mu_N-m\right|\leq N\eta,
\]
\[
\left|\int[\psi(n_iv)-m][\psi(n_jv)-m]\,d\overline\mu_N\right|
\leq5N\eta\quad(i\ne j).
\]
Consequently, for \(S_N=N^{-1}\sum_{i=1}^N\psi(n_iv)\),
\[
\int(S_N-m)^2\,d\overline\mu_N\leq9/N.
\]
The set \(E_N=\{S_N>m/2\}\) therefore has averaged probability at least
\(1-36/(m^2N)\). Distinct integer cosine frequencies have zero Haar means and pair correlations, so \(\int S_N^2\,dH=1/(2N)\), giving \(H(E_N)\leq2/(m^2N)\). This proves (FT1).

**Time quantifier.** The conclusion concerns average mass on the fixed interval \([\tau,T]\). It does not assert concentration at every individual time or identify a common exceptional-time set for all \(N\).

## FT2 — Real-velocity and full kinetic probability laws

Lift each periodic coefficient to real velocities. Start every real velocity process from the fixed density
\[
g_0(v)=\frac1{2\pi}\mathbf 1_{[0,2\pi)}(v).
\]
Its modulo law equals the circle law in FT1. The uniform tail estimate IM3 (29) yields a fixed \(R_v\), independent of \(N\), such that
\[
\sup_N\mathbb P\left(\sup_{t\leq T}|V_t|>R_v\right)\leq1/4.
\tag{FT3}
\]
Let
\[
A_N=\{v\in[-R_v,R_v]:v\bmod2\pi\in E_N\}.
\]
Then \(|A_N|\leq C_{R_v}H(E_N)\to0\), while
\[
\frac1{T-\tau}\int_\tau^T\mathbb P(V_t\in A_N)\,dt
\geq1-\frac{36}{m^2N}-\frac14\geq\frac12
\]
for all sufficiently large \(N\). Thus real-velocity spacetime laws from one fixed bounded compactly supported initial density are not uniformly integrable.

For a literal full-space kinetic construction, also let \(X_0\) be uniform on \([0,2\pi)\), independent of \(V_0\) and all jump noise, and put
\[
X_t=X_0+\int_0^t V_r\,dr.
\]
On the event in (FT3) of no velocity excursion beyond \(R_v\), one has
\(|X_t|\leq2\pi+TR_v=:R_x\) for all \(t\leq T\).
Define
\[
B_N=[-R_x,R_x]\times A_N\subset\mathbb R_x\times\mathbb R_v.
\]
Its Lebesgue measure tends to zero. The loss from either \(|V_t|>R_v\) or
\(|X_t|>R_x\) is contained in the single event in (FT3), so
\[
\frac1{T-\tau}\int_\tau^T\mathbb P((X_t,V_t)\in B_N)\,dt
\geq1-\frac{36}{m^2N}-\frac14\geq\frac12.
\tag{FT4}
\]
The initial density for every \(N\) is exactly
\((2\pi)^{-2}\mathbf 1_{[0,2\pi)^2}\).
Existence of the joint densities follows from the constant stable kinetic semigroup plus the finite sum of bounded shell adjoint perturbations, as explained in N8c. Alternatively, conditional on a velocity path, \(X_t\) is a translate of the independent uniform \(X_0\), and finite-shell interlacing preserves absolute continuity of \(V_t\).

The kernels are increment-even, satisfy the same global bounds \(\lambda|w|^{-1-\sigma}\leq K_N\leq\Lambda|w|^{-1-\sigma}\), and are independent of \(t,x\). The actual transport coefficient is \(v\); no velocity-torus convention is used in this full-space statement.

## Exact consequence and limitation

FT4 excludes a universal superlinear-integrability bound for these forward kinetic spacetime densities, even on a fixed compact receiving region, from a fixed bounded compactly supported initial density and fixed ellipticity constants. Indeed any such bound would imply uniform integrability, contradicting (FT4).

It also excludes any universal estimate of the form
\[
\int_\tau^T\!\int_A \rho_N(t,x,v)\,dx\,dv\,dt
\leq\omega(|A|),\qquad \omega(r)\to0,
\]
uniformly over this family and measurable \(A\) in the fixed box. It does not automatically exclude estimates with extra source, boundary-flux, or coefficient-regularity quantities that may be unbounded for these kernels.

The conclusion is about **receiving-variable concentration of forward laws**. It neither constructs a bounded classical backward solution with poor Hölder modulus nor proves that such a solution exists. The target remains unresolved.

## Dependency audit checklist

- N8a: fixed-old-list spacetime two-scale limit from Haar initial data.
- IM2: positivity of \(m\), simultaneous finite-test frequency choice, and the first/pair-moment recursion.
- IM3: uniform real-velocity tail probability independent of the shell frequencies.
- N8c: existence of full-space kinetic densities for each finite list.

The only new step here is applying the IM2 finite-moment recursion to the time-averaged laws supplied by N8a and then localizing the receiving sets using the uniform tail event.

