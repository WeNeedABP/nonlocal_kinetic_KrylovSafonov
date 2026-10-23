# Source checks and the nonlocal entropy interface

Date: 2026-10-23. Worker: `/root/theorem_interface`. Procedure and exact target read in full. This file records inspected source interfaces and independent calculations, not a resolution of the target.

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

## Exact unresolved bridge and next test

**Status: IDEA / unresolved.** Prove an L^q spacetime density estimate, q>1 depending only on d,s,λ,Λ, for the kinetic jump process (or a deterministic dual analogue), without differentiating coefficients. S3 suggests testing an entropy inequality restricted to the smoothed posterior family a=(aμ)*p/(μ*p), where p is a kinetic stable smoothing kernel; N3 does not refute this restricted statement. One must also replace the Gaussian convolution-order step used for logarithmic telescoping, since N5 refutes its literal analogue. A successful new inequality could supply the occupation estimate required by a jump-process Krylov–Safonov argument. A weaker uniform LlogL bound would already give a small-set occupation modulus tending to zero, potentially sufficient for fixed-threshold oscillation reduction; that route is being investigated by the proof worker. Failure of a naive weighted comparison does not settle the target.
