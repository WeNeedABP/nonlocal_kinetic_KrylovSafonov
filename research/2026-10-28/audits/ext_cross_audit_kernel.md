# Independent cross-checks by the kernel branch

27 October 2026. These are mathematical reconstruction checks, not formal verification or an assertion of independent external peer review.

## Nonlinear branch

Read `work/extension_nonlinear_notes.md`, Sections 1–8. No substantive mathematical gap found in Sections 1–7.

- All-increment compensation is absolutely integrable for bounded locally C2 functions at orders greater than one and scales exactly.
- The bounded velocity drift coefficient scales as r^(sigma-1), and the test-gradient tail delta/(sigma-1) eta^(1-sigma) vanishes near order two.
- The angular quadratic limit has exactly the original local ellipticity constants c_d lambda and c_d Lambda, even for non-even kernels.
- The tanh counterexample to deleting symmetry from an uncompensated PV equation is exact. Its denominator diverges uniformly on the whole base velocity ball, its tuned skew amplitude stays inside the prescribed positive ellipticity interval, and the skew is cut off below a positive radius so each PV is classically well-defined. It disproves every structural positive Hölder estimate at every fixed sigma>=1 with strict ellipticity contrast, even if the skew amplitude is arbitrarily small.
- Positive lower-order jump terms disappear after blowup with the stated three cases tau<alpha, tau=alpha, tau>alpha. The amplified exterior term and compensation drifts have the stated powers.
- The Lp source scaling obstruction and compactly supported smooth counterexamples are valid. The note correctly leaves sufficiency above the scaling threshold unresolved.
- For the nonlinear transport change of velocity, the algebra and drift are correct. Constants for fixed original spatial boxes must additionally allow the transport size on the base velocity region, since derivative and inverse bounds alone do not control a large constant b(0). This clarification was sent to the author.
- Clarify that the hidden PV drift is the small-increment first moment lim_{epsilon->0} integral_{epsilon<|w|<1} wK(dw), with the normalization factor delta when using normalized equations. This is notation rather than a mathematical obstruction.

## Quantitative branch

Read `work/extension_quantitative_notes.md`, Sections 1–5 and the later Section 3.6. No substantive mathematical gap found.

- The sharpened fast-diffusion intrinsic distance and the Euclidean upper power delta^(-beta) follow from the exact original normalization.
- The complex local exponential construction gives a real bounded solution with uniformly bounded source and temporal oscillation on scale delta, proving that upper power is sharp for any available beta.
- For the locally elliptic hybrid theorem, fixed parabolic scaling is correct. The q=r^(2-sigma) factor controls the intermediate and exterior tails even when alpha>=sigma; specifically q R^(alpha-sigma)<=C r^(2-alpha) in that case.
- If sigma tends below two, all jump contributions vanish. If sigma tends to two, their covariance is nonnegative and uniformly bounded above, preserving the positive local lower ellipticity.
- At sigma->0, the far-tail mass produces a real obstruction. The supplied exterior profile gives fast temporal oscillations with bounded source. To match the exact normalized base B3 directly, the zero and one radii should be shifted from B2/B3 to B4/B5. The author agreed to adjust this harmless geometry.
- A prefactor gamma_sigma<=min(1,sigma) cancels the outer 1/sigma loss and gives the stated all-order uniform hybrid result.
- Non-even cutoff-compensated jumps are valid too: the extra gradient term is bounded by delta r^(2-sigma) integral_eta^(1/r) rho^(-sigma) d rho. It vanishes by delta near two; below two use q log(1/r) when sigma>=1 and r log(1/r) when sigma<=1.
- The density-based hybrid proof extends to singular positive measures satisfying the annular mass upper bound, without any jump covariance lower assumption, using the same dyadic estimates and the pointwise representative convention.

## Spatial-drift obstruction proposed by the parent

Verified: c(v)=-v on the equation velocity region, extended boundedly outside, cancels transport. Thus f_N(t,x,v)=sin(Nx_1) is a smooth bounded h=0 solution for any collision kernel, disproving a general bounded spatial-drift extension.

Stronger verified variant: even an arbitrarily small L-infinity bound on c is insufficient when bounded sources are allowed. Choose a fixed smooth velocity cutoff chi supported in B_{epsilon/2}, and choose c=-v on its support with a bounded smooth extension of size at most epsilon. Then f_N=chi(v)sin(Nx_1) satisfies (T+c.D_x)f_N=0. For a fixed constant even stable operator, set h_N=-delta L chi(v)sin(Nx_1). Its supremum is bounded independently of N, while the spatial Hölder seminorm diverges. Derivative or bracket control is needed, not only a small coefficient amplitude.

## Kernel branch external cross-check

The nonlinear branch independently reconstructed Sections 1–5 of `work/extension_kernel_notes.md` and reported no gap. Its check included the dyadic covariance bound, sphere atoms, exact blowup covariance, all-increment compensation tails, singular receiving-point convention, and the exact finite-lattice counterexample.

## Frozen spectral Liouville and all-order perturbation

The final manuscript part `work/ext_fixed_order.tex` closes the previously conditional frozen spectral route. The nonlinear branch independently checked the actual proof, including moving-coordinate signs, viscosity comparison with a strict polynomial barrier, intermediate smoothing plus stopped Dynkin for time regularity, weighted derivative bounds for atomic angular laws, the constant-coefficient local endpoint, the compensated skew corollary above order one, and the bounded-Lipschitz angular extension. No substantive gap was found. Two minor corrections (K>=C+1 and a LaTeX backslash) were incorporated.

The weak-angular result allows measurable radius dependence m_{z,r}, provided closeness to the frozen angular reference holds uniformly at every base and radius. This preserves its precise hypothesis under blowup and is independently checked as well.

## Higher-order Campanato branch

Read the complete `work/ext_higher.tex` after its initial creation. No substantive mathematical gap found.

- Best velocity-affine approximants exist by finite-dimensional coefficient compactness, using the velocity slice contained in each backward ball.
- Comparing dyadic approximants controls slope differences by r^(gamma-1), a summable series for gamma>1, and identifies the classical velocity derivative. A larger backward ball at the later center contains both comparison balls, giving the gradient Hölder bound and the Taylor estimate for arbitrary ordered pairs.
- Individual C1(t,x)/C2(v) regularity gives approximation error O(r^2+r^sigma); gamma<sigma_min makes the weighted Campanato quantity finite without a uniform derivative assumption.
- The half-maximal choice forces the selected radius relative to the boundary weight to vanish. Subtracting a best affine approximation gives unit norm and distance one from the affine space on the unit ball. That unit quasi-ball is independent of sigma, although uniform convergence on a common compact would already suffice for the nonaffine witness.
- Dyadic affine comparisons on expanding balls give constant coefficients O(R^gamma), slopes O(R^(gamma-1)), and total growth O(R^gamma). Local Campanato comparison then supplies a uniform modulus and compactness.
- The rescaled source vanishes because sigma-gamma is uniformly positive.
- Even centered second differences cancel the subtracted affine function exactly in the entire exterior, retaining the amplified tail estimate M_n^(-1)R_n^(gamma-sigma_n). This cancellation is essential and is not silently assumed for skew kernels.
- The frozen polynomial Liouville theorem is valid: choose gamma<p<sigma<=2; bounded-jump L2 maximal moments and compound-Poisson p-moments justify comparison and representation. Weighted kernel derivative bounds force D_v^2u=D_xu=0; finite first moment and symmetry preserve the resulting affine velocity function between times.
- The fixed-order and local limits are the frozen operators, so the nonaffine witness contradicts that Liouville theorem.
- The immediate extension to the even weak-angular class is valid as well. Uniform local Lipschitz control after Campanato normalization supplies angular equicontinuity on fixed annuli; the small test patch uses its quadratic angular Lipschitz bound; uniform mass controls the growth tail; and evenness still cancels the exterior affine term. Uniform bounded-Lipschitz closeness at every radius survives rescaling.

The parent independently checked the same higher-order file. A clarification to choose the initial core radius within the weighted margin was requested and incorporated by its author.

