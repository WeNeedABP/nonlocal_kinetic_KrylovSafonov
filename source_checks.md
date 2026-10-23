# Source checks and the nonlocal entropy interface

Date: 2026-10-23. Worker: `/root/theorem_interface`. Procedure and exact target read in full. This file records inspected source interfaces and independent calculations, not a resolution of the target.

## Current audit ledger — supersedes historical candidate labels below

The following audited byte spans are preserved unchanged so that their independent reviews remain tied to exact candidates. Historical phrases such as “pending a second-worker audit” inside those spans describe their submission state, not their current status.

- **N8: NO_GAP_FOUND**, independent review in `finite_time_audit.md`. The exact span from `## N8 —` through immediately before `## N9 —` is 7864 bytes, Git blob `08b80cbf34838259706d6f3121e8ff560bf253a0`. It establishes a finite-time forward entropy obstruction from common bounded initial data. The displayed moment constant suppresses its fixed σ-dependence; the audit records this notational clarification.
- **FT1–FT2: NO_GAP_FOUND**, addendum in `finite_time_audit.md`, reviewing `finite_time_nonconcentration.md` at Git blob `c61cb509a30b2a45da5fbd0838e5cfbb09bc8dc0`. This is the stronger forward spacetime non-uniform-integrability conclusion, with a fixed compact receiving box.
- **N10.1–N10.5: NO_GAP_FOUND**, independent review in `focusing_audit.md`. The exact N10 span through immediately before N11 is 6055 bytes, Git blob `44d0fe0c8a010ef11947d7846560613621e8a0bb`. Its conclusion concerns spatial marginals at one common terminal time. The audit interprets the drift cancellation pathwise and the endpoint law as equality of measures. It does not audit N10d's external source attribution or assert spacetime projected concentration.
- **S7/N13: NO_GAP_FOUND in the source interface and convolution reduction**, independently checked by the root worker against Hou–Zhang arXiv2410.18614v2, Theorem 1.1 and Remark 1.3, on 2026-10-23. The root opened the primary source and inspected its global derivative/density ratios and the nonnegative remainder Lévy exponent used here. This is a written mathematical check, not formal verification. The result concerns the auxiliary smoothing density, not a rough-coefficient transition density.
- **N15: NO_GAP_FOUND**, independent review in `finite_rate_focus_audit.md`, Git blob `c54724cf1d7dc142278e7602c4bce57b061bca62`. The exact N15 span through immediately before `## Exact unresolved` is 3886 bytes, Git blob `5bc1718120b9c68d356ae4331dfcd11f5d5bbcc6`. It covers an independent Poisson proposal process with state-independent additive marks and arbitrary state-dependent acceptance. The exponential constant depends on the total proposal rate; it is not uniform over a diverging hierarchy of additional focal shells.

None of these auxiliary audit verdicts establishes or refutes the exact backward Hölder target. The final unresolved-bridge paragraph uses their current scope.

## S1 — Imbert–Silvestre does not apply from the supplied hypotheses alone

**Status: CHECKED source interface.** Primary source: Cyril Imbert and Luis Silvestre, *The weak Harnack inequality for the Boltzmann equation without cut-off*, arXiv:1608.07571v3, 21 February 2019; [PDF](https://arxiv.org/pdf/1608.07571), Section 1.1, Theorem 1.5, pp. 3–4 of the manuscript (published JEMS 22 (2020), 507–592).

Theorem 1.5 supplies the desired type of local estimate under coercivity (1.3), both row and column tail bounds (1.5), and bounded zeroth antisymmetric cancellation (1.6). It additionally assumes (1.7), a first-moment antisymmetric cancellation bound, when s≥1/2; for s<1/2 it assumes directional nondegeneracy (1.4). These conditions concern K(v,v')−K(v',v), not K(v,v+w)−K(v,v−w). Pointwise upper/lower bounds give the tail and directional conditions, but do not automatically give antisymmetric cancellation or the displayed operator coercivity. Therefore this theorem is not a checked application to the target. The source's discussion in Section 1.3.1 says increment-evenness simplifies its barriers; it does not remove all coercivity/cancellation hypotheses.

The root worker's independent oscillating scalar-kernel computation supplies a concrete failure of any uniform implication to (1.6); see the corresponding probe artifact rather than replacing this interface check with an unsupported inference.

## S2 — Exact historical conjecture, not a present-day impossibility claim

**Status: CHECKED identification only.** Luis Silvestre, *Regularity estimates and open problems in kinetic equations*, arXiv:2204.06401v1, 13 April 2022; [PDF](https://arxiv.org/pdf/2204.06401), Section 8.2, Conjecture 8.2, manuscript p. 25.

Conjecture 8.2 has the same equation, domains, increment-evenness, two-sided fractional kernel bounds, and bounded-source Hölder conclusion as the current target. Its predecessor Conjecture 8.1 concerns second-order velocity diffusion in nondivergence form. The 2022 source described both as open at that time. This identification does not prove or refute the present target and does not certify its current literature status. It explains why changing kernel symmetry would change the mathematical problem.

## S3 — New local kinetic Krylov estimate and its limited scope

**Status: CHECKED statement and mechanism inspection; not a proof audit or target application.** Zimo Hao and Xicheng Zhang, *Harnack estimates for nondivergence kinetic equations*, arXiv:2609.15534v1, 14 September 2026; [PDF](https://arxiv.org/pdf/2609.15534). Inspected Theorem 1.1 and Section 2.1, Lemmas 2.1–2.5, Theorems 2.7–2.8, equations (2.6)–(2.25).

The operator in (1.1) is backward parabolic, ∂t+v·∇x+a:D²v+b·∇v+c; the diffusion matrix is uniformly elliptic and Borel measurable. Theorems 2.7–2.8 concern kinetic Itô processes with continuous Brownian velocity noise and bounded progressively measurable coefficients. They obtain a spacetime L^q density for some q>1, then an L^p occupation estimate. The proof shears X_t to Y_t=X_t−tV_t, convolves the law with an explicit Gaussian covariance, and combines coefficient-energy and smoothing-entropy inequalities. A matrix inequality and monotonicity under increasing covariance enable a logarithmic telescoping argument and absorption with q close to 1. These are local second-order statements; the paper does not establish the required stable-jump analogue. Applying its conclusion directly, or replacing Brownian motion by a stable process without proving the new estimates, would be a gap.

## N1 — Exact shear for the jump problem

**Status: CHECKED direct calculation, assuming a process realizing the indicated generator exists.** The calculation is a conditional process identity, not an existence theorem.

Write σ=2s∈(0,2). Suppose dX_t=V_t dt and V has jumps w with predictable even intensity k_t(w)|w|^{-d-σ}dw, λ≤k_t(w)≤Λ. Set Y_t=X_t−tV_t and Z_t=(Y_t,V_t). Integration by parts gives dY_t=−t dV_t, hence a velocity jump w produces the full-space jump

\[
L_tw=(-tw,w)\in\mathbb R^{2d}.
\]

For smooth compactly supported φ the sheared generator is

\[
\mathcal A_t\phi(z)=\frac12\int_{\mathbb R^d}
 [\phi(z+L_tw)+\phi(z-L_tw)-2\phi(z)]
 a_t(z,w)|w|^{-d-\sigma}\,dw,
\]

where a conditional expectation of k_t given Z_t=z remains in [λ,Λ]. Thus the adjoint equation can be written weakly as

\[
\partial_t\mu_t=\frac12\int\delta_{L_tw}\big(a_t(\cdot,w)\mu_t\big)|w|^{-d-\sigma}\,dw.
\]

This has an entire family of coefficient measures indexed by w, instead of the finite matrix-valued measure in S3.

## S4 — Auxiliary hypocoercive smoothing and LlogL

**Status: CHECKED primary-source interface; local second-order scope only.** Amélie Loher, Connor Mooney, Clément Mouhot, Lukas Niebel, Luis Silvestre, Yuzhe Zhu, *An Aleksandrov estimate for kinetic equations with rough coefficients*, arXiv:2610.13921v1, 9 October 2026; [HTML](https://arxiv.org/html/2610.13921v1), Sections 2 and 7, equations (32)–(42).

Section 2 explains that a uniform superlinear-integrability estimate for adjoint solutions, including LlogL, suffices for the nonconcentration step in a Harnack proof. Section 7 uses an auxiliary Gaussian smoothing flow with a cross-diffusion term. Its commutator with transport produces favorable position diffusion. Two positive matrix comparisons control both the smoothing entropy and the derivatives of the averaged coefficients. The source treats second-order velocity diffusion; it gives no direct result for the target kernel family. Its mechanism motivates N7 below, an independent nonlocal construction. The coefficient-energy comparison remains essential and must not be omitted.

## N2 — Unweighted Fourier comparison survives

**Status: CHECKED direct proof.** For σ∈(0,2), there is cσ>0 such that for a,b∈R^d,

\[
\int_0^1|a-rb|^\sigma dr\ge c_\sigma |a|^\sigma.
\]

If a=0 this is immediate. Otherwise scale |a|=1 and project onto a: the integral is at least ∫₀¹|1-rβ|^σdr with β=a·b. For |β|≤2, |1-rβ|≥1/2 for 0≤r≤1/4, giving 2^{-σ}/4. For β>2, the interval r∈[3/4,1] has |1-rβ|≥1/2, giving the same bound. For β<−2, |1-rβ|≥1 everywhere. Therefore cσ=2^{-σ}/4 works.

Replacing a by η-uξ and b by (t−u)ξ yields

\[
|\eta-u\xi|^\sigma\le\frac{4\,2^\sigma}{t-u}
\int_u^t|\eta-r\xi|^\sigma dr.
\]

Plancherel gives the corresponding unweighted L² comparison between the fixed-time jump energy and the average future-time jump energy for smooth compactly supported functions. This does not give the weighted posterior-coefficient inequality needed by S3.

## N3 — Generic weighted replacement of the matrix inequality is false

**Status: CHECKED counterexample to an auxiliary inequality only.** This is not a counterexample to the target and does not rule out inequalities restricted to smoothed posterior coefficients.

Already in d=1 let L_rw=(-rw,w) in R² and choose nonnegative smooth weights Pε of total integral 1 supported in B_{ε²}(0). Choose smooth aε, 0≤aε≤1, supported in Bε((0,1)) and equal to 1 on B_{ε/2}((0,1)). Define

\[
E_r(P,a)=\int_{\mathbb R^2}P(z)\int_{\mathbb R}
|a(z+L_rw)-a(z)|^2|w|^{-1-\sigma}\,dw\,dz.
\]

For small ε, aε(z)=0 on the weight support. At r=0, every |w−1|≤ε/4 lands in the plateau for all z in that support, so E₀(Pε,aε)≥cε. If aε(z+L_rw)≠0 for 0≤r≤1, then |w−1|≤2ε and r≤Cε. The integrand is bounded by 1 and |w| stays uniformly bounded away from zero. Consequently ∫₀¹E_r(Pε,aε)dr≤Cε². Thus no uniform constant can satisfy

\[
E_0(P,a)\le C\int_0^1E_r(P,a)dr
\]

for arbitrary smooth bounded a and smooth nonnegative P. Adding a constant to a puts it in any prescribed interval [λ,Λ] with λ<Λ; both energies scale by the same factor. A symmetric energy weight P(z)+P(z+L_rw) gives twice this energy by evenness and a change of variables, so that variant also fails.

Unlike matrix domination, domination of fixed-direction Lévy measures by their time average is unavailable: the fixed-time measure lives on a d-dimensional subspace, which the average assigns measure zero away from the origin. N2 and N3 pinpoint the distinction between the unweighted Fourier comparison and the desired entropy comparison.

## N4 — Why direct subordination is not a transfer theorem

**Status: CHECKED structural obstruction.** For constant coefficients, Brownian velocity subordinated by an independent stable clock gives stable velocity noise. If X_t=∫₀ᵗV_rdr is then defined using physical time, the resulting process is indeed a kinetic stable process, but it is not the full kinetic Brownian process evaluated at that clock. Subordinating the full kinetic Brownian semigroup also changes X over clock jumps and produces spatial jumps, whereas the target operator jumps only in v. Time-changing the Brownian occupation estimate therefore does not supply the required physical-time occupation estimate for the target. General kernels depending measurably on (t,x,v,w) are also not covered by an independent scalar clock representation.

## N5 — Kinetic stable smoothing lacks the Gaussian convolution order

**Status: CHECKED auxiliary obstruction, using uniqueness in the Lévy–Khintchine representation.** Fix σ∈(0,2) and define the constant-coefficient sheared stable law G_R by

\[
\widehat G_R(\xi,\eta)=\exp\{-\Psi_R(\xi,\eta)\},\qquad
\Psi_R(\xi,\eta)=\int_0^R|\eta-r\xi|^\sigma dr.
\]

For every R>1, there is no probability measure ρ with G_R=G_1*G_1*ρ. Indeed a putative remainder has characteristic function exp(−Φ), Φ=Ψ_R−2Ψ₁. Homogeneity gives exp(−Φ/n)=exp(−Φ(n^{-1/σ}·)); if the original function were characteristic then these are characteristic for all positive integers n. Thus ρ would be infinitely divisible. But its Lévy measure, by uniqueness, would be ν_[1,R]−ν_[0,1], where ν_I is the pushforward of dr |w|^{-d-σ}dw on r∈I by (r,w)↦(−rw,w). This signed measure is strictly negative on any finite annular portion with r∈(0,1). The map determines r uniquely when w≠0, so later times cannot contribute positive measure there. This contradicts positivity of a Lévy measure.

Consequently extending the future time interval is not a convolution enlargement of increasing the old interval's noise intensity, even though N2 gives comparable Fourier symbols. The Gaussian covariance-order step in S3 therefore has no literal stable replacement of this form. This does not exclude another smoothing family or a different entropy argument.

## N6 — Artificial full-space smoothing creates an extra term with the wrong sign

**Status: CHECKED algebraic interface; existence of a compensating estimate remains unresolved.** Let A_u^0 denote the uniform sheared stable generator at time u. Add a symmetric full-space jump generator E_u and let the future smoothing density have generator σ₀(A_u^0+E_u), where 0<σ₀<λ. For p_{u,t}=μ_u*g_{u,t}, differentiating the lower endpoint gives, formally for smooth compactly supported approximations,

\[
\partial_u p_{u,t}
= (\mathcal A_u^*\mu_u)*g_{u,t}
-\sigma_0 A_u^0p_{u,t}-\sigma_0 E_up_{u,t}.
\]

The A_u^0 term can combine with the actual operator by decreasing its coefficient lower bound from λ to λ−σ₀. The E_u term has the opposite sign of a diffusion and has no supplied counterpart in the equation. For convex Φ and a symmetric jump measure ν_E,

\[
-\int\Phi'(p)E_up
=\frac12\iint[\Phi'(p(z+h))-\Phi'(p(z))]
 [p(z+h)-p(z)]\,\nu_E(dh)\,dz\ge0.
\]

Thus artificial extra smoothing adds a positive entropy-production term. Absorbing it requires a new estimate linking unsupported directions to velocity jumps and transport. For arbitrary weights and functions N3 already blocks the most direct fixed-time comparison. Replacing stable smoothing with anisotropic Gaussian smoothing also introduces a backward second-order operator, which the order-σ velocity operator does not directly dominate when σ<2.

## N7 — A triangular spectral smoothing with a favorable transport commutator

**Status: CHECKED Fourier and Lévy-measure calculations for smooth approximations.** This repairs the sign issue in N6 for a specially chosen auxiliary flow, but not yet its coefficient-energy issue. Let σ=2s, write z=(x,v) and dual variables (ξ,η), and normalize the symmetric stable measure ν(dw) so that its velocity generator has Fourier symbol −|η|^σ. Constants can be restored by multiplying λ,Λ by the fixed normalization factor. Define

\[
\psi_r(\xi,\eta)=|\eta-r\xi|^\sigma,\qquad
\Phi_h=c\int_0^h(1-r/h)\psi_r\,dr,\quad 0<c<\lambda.
\]

The multiplier exp(−Φ_h) is a probability convolution kernel S_h, since Φ_h is an integral of stable characteristic exponents with nonnegative weights. Put A_r for the symmetric generator with Fourier symbol −ψ_r. Differentiating in h gives the auxiliary generator

\[
B_h=\frac c{h^2}\int_0^h r A_r\,dr,
\qquad \partial_h S_h=B_hS_h.
\]

In Fourier variables v·∇x is −ξ·∇η. Hence, for T=∂t+v·∇x,

\[
S_h(Tg)=T(S_hg)-(\xi\cdot\nabla_\eta\Phi_h)(D)S_hg.
\]

The derivative is interpreted as a Fourier multiplier and can first be verified off η=rξ, then distributionally; |·|^σ is locally integrable with its first weak derivative. Integration by parts in r yields

\[
\xi\cdot\nabla_\eta\Phi_h
=c\psi_0-\frac c h\int_0^h\psi_r\,dr.
\]

Consequently

\[
\lambda\psi_0-\xi\cdot\nabla_\eta\Phi_h
=(\lambda-c)\psi_0+\frac c h\int_0^h\psi_r\,dr.
\]

Both terms on the right are positive characteristic exponents. Moreover the uniform-mixture Lévy measure c h^{-1}∫₀ʰν_rdr dominates the auxiliary measure c h^{-2}∫₀ʰrν_rdr, simply because r≤h. This is genuine measure domination, not only the Fourier comparison N2.

To apply this to the adjoint problem, write the normalized kernel a(z,w)∈[λ,Λ] as c+b(z,w). For a nonnegative smooth adjoint density ρ satisfying Tρ=\(\frac12\int\delta_{(0,w)}(a(\cdot,w)\rho)\nu(dw)+F\), set p=S_hρ and b_h(z,w)=S_h(b(\cdot,w)ρ)/p. Then b_h∈[λ−c,Λ−c], and the exact flowed equation is

\[
Tp=\frac12\int\delta_{(0,w)}(b_h(\cdot,w)p)\,\nu(dw)
+\frac c h\int_0^h A_rp\,dr+S_hF.
\]

The stable baseline cA₀ and the transport commutator combine to create the extra positive mixture diffusion. Thus entropy dissipation of B_h is controlled by an actual diffusion term in the flowed equation. The unresolved term is the variation of b_h(z,w) along the original vertical jump (0,w). The auxiliary B_h has no mass on the vertical jump subspace itself. A two-solution variance identity under B_h controls variations along the averaged sheared directions, so an additional restricted-posterior comparison is needed.

The scaling is correct: changing r=hτ gives Φ_h(ξ,η)=ch∫₀¹(1−τ)|η−hτξ|^σdτ. The characteristic scales are v∼h^{1/σ}, x∼h^{1+1/σ}. No coefficient regularity was used in these algebraic identities.

### N7a — Exact two-direction path and the repaired minimum-weight estimate

For r>0,

\[
(0,w)=L_r(2w)+L_{2r}(-w).
\]

The triangle inequality with the original one-sided weight p(z) introduces a shifted weight on the second segment; N3 blocks a generic comparison of that form. However the proof worker found a stronger usable identity for the *minimum endpoint weight*. If z₂=z₀+(0,w) and z₁=z₀+L_r(2w), then

\[
\min(p(z_0),p(z_2))|a(z_2)-a(z_0)|^2
\le2p(z_0)|a(z_1)-a(z_0)|^2
+2p(z_2)|a(z_2)-a(z_1)|^2.
\]

Integrating and reversing the second edge removes the shifted weight. Average r∈[h/4,h/2] and change jump variables 2w→w in the first edge. For a single coefficient function a, independent of the jump label w, this proves

\[
\int\!\int\min(p(z),p(z+(0,w)))|a(z+(0,w))-a(z)|^2\,\nu(dw)dz
\le\frac{32\,2^\sigma}{c}
\int p(z)\int|a(z+u)-a(z)|^2\,\nu_{B_h}(du)dz.
\]

The constant displayed is a safe upper bound: on r∈[h/4,h], the density cr/h² of ν_B is at least c/(4h). No translation-ratio estimate or small/large-jump split is needed. The same pointwise path inequality holds for each a_w, but after changing w variables the coefficient labels remain w-dependent. Thus the full kernel family still needs control of a diagonal integral over infinitely many coefficient functions. The root worker has a separate dyadic-shell example showing that a universal bounded-variance estimate of that form fails for arbitrary priors. This is a failure of an auxiliary entropy estimate, not a target counterexample.

### N7b — Kernel, scaling, and low-order justifications

**Status: CHECKED direct estimates.** For every σ∈(0,2),

\[
\int_0^1(1-r)|\eta-r\xi|^\sigma dr
\ge c_\sigma(|\eta|^\sigma+|\xi|^\sigma).
\]

For the η term restrict to [0,1/2], where the weight is at least 1/2, and use N2 after rescaling. For the ξ term project onto ξ/|ξ| and use
\(\inf_\beta\int_0^{1/2}|\beta-r|^\sigma dr=2^{-2\sigma-1}/(\sigma+1)\).
Combining these two bounds gives a positive cσ. Hence

\[
\Phi_h\ge c c_\sigma h(|\eta|^\sigma+h^\sigma|\xi|^\sigma).
\]

All polynomial frequency weights times exp(−Φ_h) are integrable. Fourier inversion therefore gives a smooth bounded density g_h, tending to zero at infinity. It is nonnegative with total mass one because exp(−Φ_h) is a Lévy characteristic function. Its scaling and supremum estimate are

\[
g_h(x,v)=h^{-d(1+2/\sigma)}g_1(h^{-1-1/\sigma}x,h^{-1/\sigma}v),
\quad \|g_h\|_\infty\le C_{d,\sigma,c}h^{-d(1+2/\sigma)}.
\]

Thus, if ρ is a nonnegative finite measure of mass at most one, p_h=S_hρ has the same upper bound. In particular the source factor log₊||p_h||∞ is integrable over h∈(0,1]. If ρ is compactly supported, p_h tends uniformly to zero as |(x,v)|→∞. The derivative of the truncated entropy η(p)=(p logp−p+1)1_{p>1} is then compactly supported in (x,v) for each fixed h. Integrating its transport term does not require a finite first velocity moment, which is important when σ≤1.

The commutator identity in N7 can be justified in tempered distributions: although ∇η|η−rξ|^σ may be singular for σ≤1, integration by parts in r gives the continuous multiplier cψ₀−(c/h)∫₀ʰψ_rdr. Apply it first to smooth compactly supported ρ and then test against compactly supported functions. The two-solution variance identity used by the scalar route is a Markov-convolution identity and can be justified by truncating the jump measure and passing to the nonnegative dissipation limit; it does not require first moments either.

## S5 — Additional current nonlocal DGNM paper: pair symmetry excludes the full target

The primary PDF *De Giorgi–Nash–Moser theory for kinetic equations with nonlocal diffusions*, F. Anceschi, G. Palatucci and M. Piccinini, retrieved 2026-10-23 at https://cvgmt.sns.it/media/doc/paper/6687/APP25_Nonlocal-kinetic-DGNM.pdf, assumes on page 1, immediately after equation (1.2), that the kernel is symmetric in its two velocity variables. Equation (1.3) supplies pointwise fractional ellipticity. Theorem 1.1 is a local L²–L∞ estimate with an Lᵖ velocity-tail term, and Theorem 1.5 supplies the paper's Harnack result under those standing assumptions. Pair symmetry is stronger than increment-evenness and is not implied by the target. Thus this source does not close the gap. Its discussion of failures of strong Harnack under insufficient tail control also does not refute the requested bounded-solution Hölder estimate.

## S6 — A relative-measure Fourier route, with a decisive coefficient restriction

Loher–Mooney–Mouhot, *Döblin–Fourier cancellation and kinetic Aleksandrov estimates*, arXiv2610.03083v2 (7 October 2026), https://arxiv.org/html/2610.03083v2, treats local diffusion with restricted coefficients (Theorem 1.1). Sections 2.4–2.6 use opposite spatial phases and a kernel-dependent common minorant of velocity marginals. Section 1.3 obstructs that Fourier estimate for general position dependence; see N10d for its precise scope.

**Inference:** relative-measure cancellation might survive adjoint concentration for position-independent jump kernels, subject to proving tube survival and a nonlocal Harnack comparison. It does not currently cover arbitrary (t,x,v,w)-dependence.

## N8 — Finite-time adjoint entropy obstruction from bounded initial data

**Status: CANDIDATE AUXILIARY RESULT; direct proof below, pending a second-worker audit.** This strengthens the invariant-measure construction in `invariant_measure_probe.md`; it does not refute the target Hölder estimate. Write σ=2s∈(0,2), assume λ<Λ, and use that file's notation a₀, ε, L₀, Lₙ, q, cσ and microscopic invariant probability π. The latter is smooth, unique and non-Haar, so δ=Ent(π|H)>0.

For every fixed 0≤τ<T<∞ and every integer N, one can choose N disjoint shell frequencies so that the velocity process started from Haar probability H on the circle has laws μ_{N,t} satisfying

\[
\int_\tau^T\operatorname{Ent}(\mu_{N,t}\mid H)\,dt
\ge \tfrac12 N(T-\tau)\delta.
\tag{N8.1}
\]

All processes have exactly the same ellipticity constants. This is a bound on actual forward solutions from the fixed bounded initial density 1, not on arbitrary stationary initial data.

### N8a — Spacetime two-scale limit

Fix an old finite list of frequencies and let μ_{old,t} be its process law from H. Add the shell εcos(nv)Lₙ, where n tends to infinity through integers, and call the new laws μ_{n,t}. For k∈Z put m_n(t,k)=∫e^{ikv}dμ_{n,t}. Their forward Fourier equations are the time-dependent version of (6) in `invariant_measure_probe.md`:

\[
\partial_t m_n(t,k)=-a_0c_\sigma|k|^\sigma m_n(t,k)
-\frac\varepsilon2\sum_{j\in\mathrm{old}}q_{n_j}(k)
 [m_n(t,k+n_j)+m_n(t,k-n_j)]
-\frac\varepsilon2q_n(k)[m_n(t,k+n)+m_n(t,k-n)].
\tag{N8.2}
\]

For each fixed k these are uniformly bounded and equicontinuous on [0,T], because |m_n|≤1 and qₙ(k)≤Ck²n^{σ−2}→0. A diagonal Arzelà–Ascoli extraction gives uniform-in-time convergence of every fixed Fourier mode. The limit probability curve solves the old forward equation from H. Its uniqueness follows from the Feller semigroup and the trigonometric-polynomial core established in the invariant-measure file: extend the weak equation to the generator domain in graph norm, then test against the backward semigroup of a function in the domain of the generator squared. This proves μ_{n,t}⇀μ_{old,t} uniformly in t against every continuous spatial test function.

Consider the finite spacetime measures

\[
\widetilde M_n(dt,dv,dy)=dt\,\mu_{n,t}(dv)\,
\delta_{nv\bmod2\pi}(dy),\qquad t\in[\tau,T].
\]

They converge weakly to

\[
dt\,\mu_{\mathrm{old},t}(dv)\,\pi(dy).
\tag{N8.3}
\]

To prove this, take any weakly convergent subsequence. Its (t,v) marginal is the measure just identified. Test (N8.2) at frequency k+ℓn, multiply by a smooth time cutoff compactly supported in (τ,T), integrate in time, and divide by n^σ. The time-derivative term tends to zero, as do all old-shell terms. The remaining terms give (13) of the invariant-measure file with an arbitrary time cutoff. Disintegrating with respect to dt μ_{old,t}(dv), and using countably many k,ℓ and a countable dense collection of time cutoffs, shows that almost every conditional y-measure annihilates the microscopic generator a₀L₀+εcos(y)L₁. Its uniqueness makes that measure π. Endpoint times have zero limiting mass, since every time marginal is exactly Lebesgue measure; thus interior cutoffs suffice even if τ=0.

### N8b — Entropy increase

Normalize time on [τ,T] by dt/(T−τ). Apply the relative-entropy variational inequality to a continuous real test Φ(t,v,nv) for the measure dt μ_{n,t}(dv)/(T−τ) against dt H(dv)/(T−τ). Its first term converges by (N8.3). Its exponential reference integral converges to the corresponding integral against dt H(dv)H(dy)/(T−τ): this follows first for temporal continuous functions times spatial trigonometric monomials, then by uniform approximation. Taking the supremum over Φ yields

\[
\liminf_{n\to\infty}\int_\tau^T
 \operatorname{Ent}(\mu_{n,t}\mid H)\,dt
\ge\int_\tau^T\operatorname{Ent}(\mu_{\mathrm{old},t}\mid H)\,dt
 +(T-\tau)\delta.
\tag{N8.4}
\]

For each finite frequency list the densities are bounded on each finite time interval. Indeed the adjoint generator is a₀L₀ plus a bounded operator on L¹ and L∞, namely the finite sum εL_{n_j}(cos(n_jv)·); the bounded-perturbation/Duhamel construction from initial density 1 gives an L∞ bound depending on that finite list. Positivity and conservation agree with the process construction. Thus the entropies above are finite; no uniform density bound is asserted. Start with the empty list, whose laws are H, and choose each successive frequency sufficiently large for an increase of at least (T−τ)δ/2. This proves (N8.1).

### N8c — Transfer to Euclidean kinetic laws

The same obstruction holds for full-space kinetic forward densities in dimension d=1, started from a fixed bounded, compactly supported probability density. Let V₀ and X₀ be independent and uniform on [0,2π), let V_t have the periodic velocity kernel from N8, and set X_t=X₀+∫₀ᵗV_rdr. For each finite list this process is defined by the same small-jump Lévy process plus accepted finite-rate large-jump proposals as in the invariant-measure file. The joint law has a density ρ_{N,t}: the constant stable kinetic semigroup, perturbed by the finite sum of bounded shell adjoint operators, acts on L¹∩L∞. For each fixed N and finite T its density stays bounded.

The folded law of (X_t,V_t) modulo 2π is H_x⊗μ_{N,t}. Indeed conditional on the whole velocity path, X₀+∫₀ᵗV_rdr modulo 2π is Haar, independently of that path. The folded V-law is the circle process started from H.

There is a uniform bound, independent of N, on E[sup_{t≤T}(|X_t|^p+|V_t|^p)] for any fixed 0<p<min(1,σ). To verify it, split V−V₀ into the compensated martingale of jumps |w|≤1 and the uncompensated jumps |w|>1. Increment-evenness gives zero truncated drift. The martingale has quadratic variation expectation at most TΛ∫_{|w|≤1}|w|²|w|^{-1−σ}dw; Doob's L² inequality bounds its p-moment. The expected sum of p-th powers of large jumps is at most TΛ∫_{|w|>1}|w|^p|w|^{-1−σ}dw<∞. Since p≤1, these estimates bound the supremum p-moment of V, and the definition of X bounds that of X.

Let C_t∈Z² be the two integer cell indices. Their discrete Shannon entropy is uniformly bounded: compare their distribution with the normalized mass q(k) proportional to (1+|k|)^{-2-p/2}, and use the preceding moment bound to bound E[−log q(C_t)]. The differential/discrete entropy chain rule for folding therefore gives

\[
\int_{\mathbb R^2}\rho_{N,t}\log\rho_{N,t}\,dx\,dv
\ge\operatorname{Ent}(\mu_{N,t}\mid H)-2\log(2\pi)-C_{T,p,\Lambda}.
\tag{N8.5}
\]

The chain rule is legitimate here: each density is bounded and has a finite p-moment, which makes its positive and negative entropy parts finite. Equivalently, approximate by finitely many cells and use the uniform discrete entropy bound. Integrating (N8.5) and using (N8.1) proves unbounded finite-time Euclidean kinetic entropy from the same initial density (2π)^{-2}1_{[0,2π)^2}. Its initial entropy and supremum norm are fixed. The nonnegative entropy ∫ρlog₊ρ is at least the signed entropy, so it too is unbounded.

**Scope warning.** N8 refutes a universal full-class adjoint LlogL estimate with a right side depending only on ellipticity, σ, time interval, mass, initial boundedness/entropy, and the uniform moment just controlled. It does not alone refute uniform integrability: diverging entropy can be carried by a vanishing amount of mass. It also does not contradict a theorem with extra localized boundary/source terms unless those terms are controlled for this construction. Most importantly, it does not refute Hölder continuity of backward solutions in their starting variables. Such regularity and concentration of forward laws in their receiving variables are distinct properties.

## N9 — Independent audit of the stationary construction

**Scope:** Sections IM1–5 of `invariant_measure_probe.md` at source hash `6a4cfb6507f71fc2a4edf9dae26f977c5edc2f65`, inspected by the theorem-interface worker after the independent counterexample worker wrote them. **Verdict: NO_GAP_FOUND within that auxiliary scope.** This is not a whole-target audit.

The finite-shell kernel is nonnegative, increment-even and uniformly elliptic because the shells are disjoint. For the finite-shell generator, the truncated small-jump convolution generator has trigonometric polynomials as a core, justified by Fejér convolution in graph norm; the remaining operator is bounded on C(T). A positive constant periodized large-jump component gives a uniform reset, so invariant probability is unique. The Fourier bootstrap gives a smooth invariant density without needing ellipticity regularity theorems. In the two-scale limit the old frequency list is fixed, all old shell symbols are bounded, and the new low-frequency multiplier tends to zero because σ<2; these are exactly the quantifiers needed for the first marginal and conditional microscopic stationarity. The entropy argument correctly takes fixed continuous test functions before the limit and uses equidistribution of the reference Haar graph measures. It therefore avoids an invalid direct lower-semicontinuity statement with a fixed reference measure. The conclusion is unbounded entropy of invariant densities, not a target counterexample.

## N10 — Exact terminal focusing of microscopic concentration into position

**Status: CANDIDATE AUXILIARY RESULT; direct reduction below, dependent on FT1 in `finite_time_nonconcentration.md`.** For every σ∈(0,2) and 0<λ<Λ, there are globally admissible, time- and position-dependent kernels in dimension one, a fixed terminal time T₀=3/4, a fixed bounded compactly supported initial probability density, and spatial sets A_N in one fixed bounded interval with |A_N|→0, such that

\[
\mathbb P(X_{T_0}\in A_N)\ge\tfrac12.
\tag{N10.1}
\]

This refutes uniform integrability of the *fixed-time spatial marginals* over the full kernel class. It does not refute an occupation estimate integrated in time, or the target backward Hölder estimate.

### N10a — Kernel and exact time change

Choose strict interior bounds λ<λ̄<Λ̄<Λ, and then δ∈(0,1/2) so small that

\[
(1-\delta)\bar\lambda\ge\lambda,
\qquad(1+\delta)\bar\Lambda\le\Lambda.
\]

Let q₀=T₀^{1+σ}/(1+σ). Apply FT1 with ellipticity bounds λ̄,Λ̄ and the fixed microscopic time interval I=[(1−δ)q₀,(1+δ)q₀]. It supplies finite-shell coefficients b_N(y,u), even in u and periodic in y, and circle sets E_N with H(E_N)→0, such that the corresponding microscopic process Z, started from H, satisfies

\[
\frac1{|I|}\int_I\mathbb P(Z_q\in E_N)\,dq\longrightarrow1.
\]

For each N select q_N∈I with P(Z_{q_N}∈E_N) at least this average, and put c_N=q_N/q₀∈[1−δ,1+δ]. Define for 0≤t<T₀

\[
K_N(t,x,v,v+w)
=c_N b_N\bigl(x+(T_0-t)v,(T_0-t)w\bigr)|w|^{-1-\sigma}.
\tag{N10.2}
\]

For t≥T₀ define K_N=c_Na₀|w|^{-1−σ}, where a₀ is the baseline of b_N. The coefficient remains measurable, increment-even, and between λ and Λ. Its finite nonconstant shell list stays away from w=0 uniformly over t∈[0,T₀], since its smallest possible shell radius is 1/(n_{max}T₀). Thus the process is constructed from one constant small-jump Lévy process and accepted finite-rate large-jump proposals, exactly as before. The integrated perturbation rate is finite for each N. Its initial law below is fixed; only the kernel varies.

Let dX_t=V_tdt and let V have this kernel. Set Y_t=X_t+(T₀−t)V_t. Between jumps the two drift terms cancel, and a velocity jump w gives a Y-jump (T₀−t)w. For any smooth periodic φ, the generator of Y alone is therefore

\[
\begin{aligned}
&c_N\int[\varphi(Y+(T_0-t)w)-\varphi(Y)]
 b_N(Y,(T_0-t)w)|w|^{-1-\sigma}dw\\
&\hspace{18mm}=c_N(T_0-t)^\sigma\,\mathscr L_{b_N}\varphi(Y).
\end{aligned}
\tag{N10.3}
\]

For σ≥1 the formula is read in compensated/PV form; symmetry eliminates the drift introduced by changing the symmetric truncation radius. Consequently Y modulo 2π has exactly the microscopic law at time

\[
q(t)=c_N\int_0^t(T_0-r)^\sigma dr
=\frac{c_N}{1+\sigma}
 \bigl[T_0^{1+\sigma}-(T_0-t)^{1+\sigma}\bigr].
\tag{N10.4}
\]

Choose X₀,V₀ independently uniform on [0,2π), independent of the jump noise. This is the same joint density (2π)^{-2}1_{[0,2π)^2} for every N. Conditional on V₀, the variable Y₀ modulo 2π is Haar, so the microscopic initial law in (N10.4) is exactly H. At t=T₀, Y_{T₀}=X_{T₀} and q(T₀)=q_N. Hence

\[
\mathbb P(X_{T_0}\bmod2\pi\in E_N)\longrightarrow1.
\tag{N10.5}
\]

### N10b — Fixed compact receiving sets and density interpretation

The uniform moment/tail estimates in N8c use only the upper kernel bound and increment-evenness, so they also hold for (N10.2). Choose R independent of N with P(|X_{T₀}|>R)≤1/4. Set

\[
A_N=\{x\in[-R,R]:x\bmod2\pi\in E_N\}.
\]

Then |A_N|≤C_RH(E_N)→0 and (N10.5) gives (N10.1) for all sufficiently large N. For each finite N the full kinetic density exists and is bounded on the finite time interval: the constant kinetic stable semigroup is perturbed by a time-dependent bounded shell adjoint operator, with a finite time-integrated L¹ and L∞ norm. The coefficients in the base variables are smooth for t<T₀; no uniform derivative bound is required or claimed. Thus (N10.1) is an obstruction for actual spatial density functions, not merely abstract singular measures.

### N10c — What this does and does not say about projected spacetime occupation

The focusing time in (N10.2) is fixed in advance. Away from it, Y_t=X_t+(T₀−t)V_t, so concentration of Y does not imply concentration of X after integrating out V. FT1 supplied only an averaged microscopic time statement; selection of q_N and the harmless factor c_N above are what turn it into the fixed-time conclusion. They do not supply a time interval of projected concentration with length bounded below independently of N.

A first repeated-focusing test also fails at the scaling level. For a spatial oscillation of frequency n, a linear shear interval of duration ℓ has microscopic vertical frequency of order nℓ and relaxation time of order (nℓ)^{-σ}. To create order-one microscopic relaxation within one interval one needs n^σℓ^{1+σ} at least a fixed positive number, hence ℓ at least a constant times n^{-σ/(1+σ)}. For a velocity range of fixed macroscopic width, a purely spatial phase is retained only within a terminal layer of order n^{-1}. Its relative length is at most a constant times n^{-1/(1+σ)}, which vanishes. This is a diagnostic for that particular sawtooth/shear construction, not a theorem excluding more elaborate time-dependent kernels. The proposed projected-spacetime occupation estimate remains unproved and unrefuted here.

### N10d — Precise scope of the published Fourier counterexample

Section 1.3 of S6 uses a local adjoint density of the form u_N=g_{t+2}(v)+εsin(Nx)q_N'''(v), with rapidly decaying q_N. Integrating q_N''' over v gives zero. Therefore its spatial marginal is exactly uniform at every time: the example only obstructs decay of the *velocity-total-variation norm* of the spatial Fourier transform, not projected spacetime uniform integrability. N10 is a separate nonlocal focusing construction and has the narrower fixed-terminal-time limitation explained above.

## N11 — Global velocity slab control does not by itself give projected spacetime uniform integrability

**Status: CHECKED elementary auxiliary counterexample.** This tests an abstract averaging step, not the admissible diffusion equation. Choose a compact Lebesgue-null Cantor set C⊂[1,2] carrying a probability ν with ν([a−r,a+r])≤Cr^β for some β∈(0,1), all a∈R and 0<r≤1; the usual middle-thirds Cantor probability, translated into [1,2], has this property by counting the basic intervals at scale 3^{-k}.

Let V have law ν and let X_t=tV. On any fixed interval [τ,T] with τ>0 the positive kinetic measure

\[
\mu(dt,dx,dv)=dt\,\delta_{tv}(dx)\nu(dv)
\]

solves (∂t+v∂x)μ=0 in the interior. It has bounded mass and every velocity moment, and its occupation in each fixed velocity slab is at most C(T−τ)r^β. Nevertheless its projected (t,x) measure is supported on

\[
E=\{(t,tv):\tau\le t\le T,\ v\in C\}.
\]

Each time slice tC has one-dimensional Lebesgue measure zero, so |E|=0 by Fubini. The projected measure has mass T−τ on E.

There is also a smooth-density version of the same obstruction. For a nonnegative compactly supported smooth probability mollifier η_ε, set

\[
f_\varepsilon(t,x,v)=(\nu*\eta_\varepsilon)(v)\,
\eta_\varepsilon(x-tv).
\]

Then f_ε≥0, ∫f_εdx dv=1, and (∂t+v∂x)f_ε=0 exactly. Their global velocity slab bounds are uniform in ε. For r≥ε this follows directly from the Frostman bound after enlarging the interval; for r<ε use ||ν*η_ε||∞≤Cε^{β−1} and rε^{β−1}≤r^β. On [τ,T] the projected measures converge weakly to the singular measure above. Consequently their projected densities cannot be uniformly integrable on their common compact support: uniform integrability would force every weak measure limit to be absolutely continuous.

Thus positivity, a bounded transport source (even zero), velocity compactness, and global power-law nonconcentration in every fixed velocity slab do not suffice for the desired projected-spacetime averaging conclusion. The missing ingredient must use the actual positive lower diffusion bound, a stronger conditional nonconcentration estimate, or equivalent additional structure. The f_ε do not satisfy the target equation with a uniformly bounded forcing for an admissible elliptic kernel; no such assertion is made.

## N12 — Projecting the auxiliary smoothing cancels its apparent spatial diffusion

**Status: CHECKED Fourier calculation; no projected entropy estimate obtained.** Let m(x)=∫ρ(x,v)dv and let S_h be N7's triangular smoother. Its projected density is

\[
m_h=G_{a_h}*m,\qquad
a_h=\frac{c h^{1+\sigma}}{(1+\sigma)(2+\sigma)},
\]

where G_a is the spatial stable density with multiplier exp(−a|ξ|^σ). Integrating the smoothed equation over velocity eliminates the collision term but leaves

\[
\partial_t m_h+\operatorname{div}_x J_h
=d_h A_xm_h+\overline{S_hF},\qquad
d_h=\frac{c h^\sigma}{1+\sigma},\quad
A_x=-(-\Delta_x)^{\sigma/2}.
\tag{N12.1}
\]

The apparent favorable diffusion in (N12.1) is exactly canceled by the cross part of its flux. Indeed, using Fourier convention exp(−i(x·ξ+v·η)),

\[
\nabla_\eta\Phi_h(\xi,0)
=-d_h\xi|\xi|^{\sigma-2},
\quad
\widehat J_h
=e^{-a_h|\xi|^\sigma}\widehat j
+i d_h\xi|\xi|^{\sigma-2}\widehat m_h,
\]

where j=∫vρdv when this moment exists. Consequently div(J_h−G_{a_h}*j)=d_hA_xm_h, and (N12.1) reduces to the convolution of the original continuity equation. For σ≤1 the displayed fluxes need not be absolutely integrable in velocity; interpret this calculation distributionally away from ξ=0, or first for data and regularizations with finite moments. The cancellation identity for the continuity equation is distributional and does not assert an unavailable first moment.

Thus direct projection of the triangular-flow entropy does not retain its auxiliary spatial dissipation. The remaining entropy flux involves (G_{a_h}*j)·∇log m_h. No bound for that expression follows here from the velocity collision term. A projected entropy argument would need a further conditional-velocity estimate using the positive jump structure.

## S7 — A source that does apply to the auxiliary smoothing kernel

**Status: CHECKED primary-source interface.** Haojie Hou and Xicheng Zhang, *Heat kernel estimates for nonlocal kinetic operators*, [arXiv2410.18614v2](https://arxiv.org/html/2410.18614v2), 4 December 2024, Theorem 1.1 and Remark 1.3, establish global logarithmic gradient bounds for the kinetic density generated by a fixed Lévy kernel κ(w)|w|^{-d−σ}, with bounded positive κ and spherical first-moment cancellation. The coefficients are independent of the state and time; Remark 1.2 does not claim the general inhomogeneous extension. This source is used only for the constant reference density in N13.

## N13 — Global logarithmic gradient and shift-ratio bounds for triangular smoothing

**Status: CHECKED reduction to S7.** For N7's g_h, there is C=C(d,σ,c) such that

\[
|\nabla_xg_h|\le C h^{-1-1/\sigma}g_h,
\qquad
|\nabla_vg_h|\le C h^{-1/\sigma}g_h.
\tag{N13.1}
\]

To prove this, split its characteristic exponent as

\[
\Phi_h(\xi,\eta)
=\frac c2\int_0^{h/2}|\eta-r\xi|^\sigma dr+\Psi_h(\xi,\eta).
\]

The remainder Ψ_h is a Lévy exponent: its jump weights are c(1−r/h)−c/2 on [0,h/2] and c(1−r/h) on [h/2,h], both nonnegative. Let R_h be the probability with characteristic function exp(−Ψ_h). The first exponent is the characteristic exponent of the constant-intensity kinetic stable law at time h/2, reflected in x. Denote its strictly positive smooth density by k_h. S7 gives |∇x k_h|≤C h^{−1−1/σ}k_h and |∇v k_h|≤C h^{−1/σ}k_h. Since g_h=k_h*R_h, differentiation under the probability convolution transfers both inequalities, proving (N13.1). This step requires no time-dependent extension of S7.

If μ is any nonzero finite positive measure, p_h=g_h*μ is strictly positive and satisfies the same differential bounds. Integration along a segment gives the global ratio

\[
e^{-C\mathfrak n_h(u)}
\le\frac{p_h(z+u)}{p_h(z)}
\le e^{C\mathfrak n_h(u)},
\qquad
\mathfrak n_h(u)=h^{-1-1/\sigma}|u_x|+h^{-1/\sigma}|u_v|.
\tag{N13.2}
\]

In particular intrinsic shifts with |u_v|≤h^{1/σ} and |u_x|≤h^{1+1/σ} have a uniform density ratio, for every μ. The estimate is useful for short-jump weighted path comparisons. Its exponential right side is not integrable against large stable jumps, so it does not by itself resolve the full angular-coefficient entropy comparison.

## S8 — Singular-axis support methods still need a nonconcentration seed

**Status: CHECKED source interface; no transfer to the target.** Jamil Chaker, *Regularity of solutions to anisotropic nonlocal equations*, [arXiv1607.08135v3](https://arxiv.org/pdf/1607.08135), assumptions on manuscript p. 2, requires a bounded continuous invertible matrix field with bounded continuous inverse, and uniqueness of the martingale problem. Theorem 1.2 explicitly allows dependence on its modulus of continuity. Theorem 3.5 and Corollary 3.6 provide path-tube and interior-rectangle hitting. Theorem 3.8's subsequent measurable-set covering argument starts with a positive large-measure hitting seed; a tube statement alone is not that seed for the present class.

The precise earlier mechanism is visible in Richard Bass and Zhen-Qing Chen, *Regularity of harmonic functions for a class of singular stable-like processes*, [arXiv0904.3518v1](https://arxiv.org/html/0904.3518v1). Proposition 2.2 requires small oscillation of the matrix field and establishes a stopped occupation bound by C|E|^{1/p₀}. Its proof freezes the generator, controls the perturbation-resolvent norm, and sums a Neumann series. Theorem 2.9 explicitly uses this proposition as well as the support theorem. Therefore this singular-axis proof does not remove the nonconcentration obligation; it obtains it perturbatively under continuity. Our sheared jump planes rotate in time and jointly span phase space, but importing their geometric support argument leaves the same unproved arbitrary-measurable-set seed. No failure of either cited theorem is asserted.

## N14 — The shear-projection family and its exact auxiliary flow

**Status: CHECKED algebra and auxiliary failure test; no full-class trace estimate.** For a forward kinetic law μ_t, write M_{t,a} for the law of X_t+aV_t. In the weak sense,

\[
(\partial_t-\partial_a)M_{t,a}
=|a|^\sigma\overline{\mathscr L}_{t,a}^{\,*}M_{t,a},\qquad a\ne0.
\tag{N14.1}
\]

The conditional increment coefficient of the operator on the right is

\[
\bar k(t,a,y,u)
=\mathbb E[k(t,X_t,V_t,u/a)\mid X_t+aV_t=y],
\]

and remains even in u and between λ and Λ. Testing φ(X+aV) shows that the physical transport contribution and the a derivative cancel; substituting u=aw gives |a|^σ. For σ≤1 one must make this cancellation pathwise before taking expectations, or use localized weak tests, since the individual flux moments need not exist. The weak collision test is bounded by C|a|^σ for bounded C² test functions, using the upper stable bound. Conditional kernels for different a arise from the same μ and k and cannot be chosen independently. Their consistency includes

\[
\widehat M_{t,a}(\xi)=\widehat\mu_t(\xi,a\xi).
\]

Projecting the triangular smoother gives P_{h,a}=G_{\tau_h(a)}*M_a, where

\[
\tau_h(a)=c\int_0^h(1-r/h)|a-r|^\sigma\,dr,
\quad
\partial_h\tau_h(a)=\frac c{h^2}\int_0^h r|a-r|^\sigma dr.
\]

Let Q_{h,a,w} be the same projected smoothing of (k_w−c)μ. The exact flowed equation is

\[
(\partial_t-\partial_a)P_{h,a}
=\frac12\int\delta_{aw}Q_{h,a,w}\,\nu(dw)
+\frac c h\left(\int_0^h|a-r|^\sigma dr\right)A_yP_{h,a}.
\tag{N14.2}
\]

Here the normalization of A_y matches A₀ and ν. The identity follows from
`∂a τ_h=c|a|^σ−(c/h)∫₀ʰ|a−r|^σdr`. Its final coefficient dominates the h-flow coefficient. At a=0 the collision term vanishes, but the normal a derivative still contains the cross flux responsible for N12's cancellation. Thus restricting (N14.2) to a=0 does not automatically leave a coercive spatial equation.

Radon consistency plus global velocity slab control alone does not repair this gap. In N11's free-transport example X_t=tV with V a null-set Frostman probability, M_{t,a} is the law of (t+a)V, singular for almost every (t,a). Averaging over a does not make the joint (t,a,y) measure absolutely continuous, by Fubini. The smooth N11 approximations therefore also fail uniform integrability after this extra shear averaging. They are not positive-elliptic forward solutions. Any successful trace argument must use that additional diffusion structure quantitatively.

## N15 — A finite-rate perturbation preserves single-focus spacetime nonconcentration

**Status: CANDIDATE AUXILIARY RESULT; written proof, independent audit pending.** This extends SF1–SF2 of `spacetime_focus_probe.md` within a finite-rate scope. Keep its fixed independent uniforms X₀,V₀ on [0,P), focus τ∈(0,1), and time interval [0,τ]. Suppose the dynamics consists of a single-focus jump mechanism depending only on θ=(X+(τ−t)V) mod P, with the SF1 construction, together with arbitrary additional state-dependent accepted proposals. The extra proposal times form an independent inhomogeneous Poisson process of deterministic integrable rate R(t). Their proposed additive velocity increments are measurable functions only of the proposal time and independent external marks, with no state-dependent transformation of the increments. Acceptance probabilities lie in [0,1] and may depend on the full current state and hence on other focal phases. Put R_* =∫₀^τR(t)dt.

Then, for t<τ, the real spatial law satisfies

\[
\|\rho_t^x\|_\infty
\le\frac{\exp(\int_0^tR(r)dr)}{P(\tau-t)}.
\tag{N15.1}
\]

Consequently every spacetime Borel set E⊂[0,τ]×R satisfies

\[
\mathbb E\int_0^\tau\mathbf1_E(t,X_t)dt
\le\min\{\tau,\ 2\sqrt{e^{R_*}|E|/P}\}.
\tag{N15.2}
\]

**Proof.** Keep all proposal times, increments, initial variables, and single-focus external noise, but replace every extra acceptance decision by an independent fair coin. Under this reference law, the extra accepted increments are additive noise. Therefore the entire pair (θ,J), J=V−V₀, remains a measurable function of θ₀ and external noise, independently of V₀, just as in SF1. This independence still holds conditional on all extra proposal times and marks, including their count N_t. The conditional modulo spatial density is bounded by 1/[P(τ−t)].

For a realization of the external proposals and the successive extra acceptance outcomes, the original law relative to this reference law has likelihood

\[
L_t=\prod_{j\le N_t}
[2p_j]^{b_j}[2(1-p_j)]^{1-b_j}\le2^{N_t}.
\]

Here p_j is the original acceptance probability evaluated on the state generated by the preceding outcomes, and b_j∈{0,1}. Its dependence on V₀ is allowed: only the deterministic upper bound is used. This conditional change of measure leaves the single-focus noise law unchanged and is valid even for p_j=0 or 1. Hence for every real Borel set A,

\[
\mathbb P(X_t\in A)
\le\mathbb E_{\rm ref}[2^{N_t}\mathbf1_{\{X_t\in A\}}]
\le\frac{|A|}{P(\tau-t)}\mathbb E[2^{N_t}]
=\frac{e^{\int_0^tR}}{P(\tau-t)}|A|.
\]

The middle step conditions on the extra proposals, uses the retained independence of V₀, and uses the same modulo-to-real set bound as SF1. The final equality is the Poisson exponential-moment formula. This proves (N15.1). Splitting off a terminal layer of width h and optimizing `h+e^{R_*}|E|/(Ph)` proves (N15.2).

There is also a cutoff formulation suitable for signed shell perturbations. If all departures from single-focus dependence occur only for |w|≥r₀ with a fixed positive r₀, remove those increments from the focus-only reference mechanism and treat the *entire* actual jump kernel above r₀ as accepted extra proposals. The upper bound supplies the deterministic rate `Λ∫_|w|≥r₀ |w|^{−1−σ}dw`, so no representation of a negative perturbation as a positive jump intensity is needed. Below r₀ the focus-only construction remains unchanged.

Thus a second focal family with fixed finite proposal-rate bound cannot defeat spacetime uniform integrability by adding arbitrarily fine shells within the first focal mechanism. The estimate is not uniform as R_* tends to infinity. In a hierarchy, the older shell rates can grow like n_old^σ, so N15 does not control the proposed joint phase inheritance as all scales vary. That is its exact remaining limitation.

## Exact unresolved bridge and next test

The earlier proposal to prove a universal full-class adjoint LlogL (or L^q, q>1) bound is obstructed by the independently audited N8; FT1–FT2 additionally obstruct uniform integrability of the full forward spacetime laws in their stated fixed-data scope. A proof of the target must either use a more restricted localized adjoint estimate whose extra terms escape these constructions, use a reference measure adapted to the kernel, or obtain oscillation reduction without full-joint Lebesgue-relative adjoint bounds. N10 also excludes uniform integrability of fixed-terminal-time spatial marginals, but leaves projected spacetime occupation unresolved. The scalar-increment subclass a(z)|w|^{-d−σ} remains compatible with the N7 entropy route; N8 depends essentially on assigning different base-variable oscillations to different jump shells. None of these auxiliary statements settles the target.
