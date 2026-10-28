# Closure of the frozen stable Liouville route

27 October 2026. This note records the justification behind `work/ext_fixed_order.tex`. It supersedes the conditional status of Section 7 in `work/extension_kernel_notes.md` for the frozen homogeneous spectral class.

## Results established

1. For every fixed 0<sigma<=2 and every frozen even homogeneous stable spectral measure with finite angular mass and positive definite angular second moment, every continuous ancient viscosity solution with kinetic growth O(R^alpha), 0<alpha<min(1,sigma), is constant. No finite global Hölder seminorm is assumed.
2. For every sigma_min>0, angular covariance class aI<=S_m<=AI, and alpha<min(1,sigma_min), there exist epsilon_0>0 and C uniformly over sigma in [sigma_min,2), all frozen angular measures m in that class, and all variable even receiving measures satisfying (1-epsilon_0)nu_{sigma,m}<=nu_z<=(1+epsilon_0)nu_{sigma,m}, such that the original classical weighted Hölder estimate holds with exponent alpha and constant C. Pointwise norms are used for singular receiving measures.
3. If sigma_min>1, the same perturbative theorem holds for non-even frozen and variable measures using full all-increment compensation. A bounded velocity drift is allowed as well.
4. For polar receiving measures nu_z(dw)=r^(-1-sigma)dr m_{z,r}(dtheta), relative domination can be replaced by uniformly small bounded-Lipschitz distance of the angular measure m_{z,r} to a frozen angular reference at every base and radius. This allows small measurable rotations of atomic frames, including radius dependence.

The isotropic fixed-order small-contrast regime already appears in the repository. The additional scope here is singular and anisotropic spectral references, a uniform compact order interval up to two, any exponent below min(1,sigma_min), and a direct continuous-viscosity Liouville input rather than the finite-block coupling proof.

## Frozen heat kernel: why angular atoms cause no gap

For an even spectral measure m, the velocity characteristic exponent is

psi(zeta)=(2-sigma)c_sigma integral |theta.zeta|^sigma m(dtheta),

where c_sigma=integral_0^infinity (1-cos r)r^(-1-sigma)dr>0. Since |theta.e|<=1 and sigma<2, |theta.e|^sigma>=|theta.e|^2. The angular covariance lower bound therefore implies psi(zeta)>=c|zeta|^sigma. The kinetic endpoint exponent is integral_0^1 psi(eta+s xi)ds. This is bounded below by c|(xi,eta)|^sigma, because the integral is positive on the compact unit sphere in R^(2d).

Split velocity jumps at size one. Removing large jumps changes the real exponent by a bounded amount. For the small-jump endpoint exponent Phi_0, derivatives of order k>=2 are bounded by the finite integral of r^(k-1-sigma). Its first derivative grows at most linearly by the sine bound. Every derivative of exp(-Phi_0) is thus a polynomially bounded factor times exp(-c|frequency|^sigma+C). Hence the characteristic function is Schwartz, and so is the small-jump endpoint density q.

The large-jump endpoint is compound Poisson, with a mark of the form (s w,w), s in [0,1]. It has every phase-space moment p<sigma. Therefore p_1=q*mu has weighted L1 derivatives of every order with weight 1+|z|^p. This argument works even when m is a finite sum of angular atoms.

For non-even measures at sigma>1, use the fully compensated characteristic exponent. Its real part is unchanged. The complex small-jump first derivative contains w(1-exp(i frequency.w)), so it still grows at most linearly; higher derivatives are bounded. The removed large-jump component is compound Poisson plus finite deterministic centering, which preserves all moments p<sigma. The same smoothing proof follows.

## Exact moving-coordinate signs

The correct transform is w(t,y,v)=u(t,y+t v,v), equivalently y=x-t v. Thus w_t=Tu. An original jump in v at fixed x sends (y,v) to (y-t h,v+h). The moving-coordinate operator has jump map C_t h=(-t h,h).

Its evolution is convolution with the law of the additive process Y_{s,t}=integral_s^t C_tau dL_tau. The characteristic exponent is integral_s^t psi(eta-tau xi)d tau. This has the same positive full-frequency lower bound on every positive interval [s,t]. The coefficients of C_tau are bounded on each finite slab.

## Time regularity without a missing alpha+1 moment

Do not differentiate the scaled heat kernel formula in time: a naive version of that calculation can introduce an unnecessary extra moment. Instead first evolve the initial function for a positive time to obtain a smooth function g with all phase derivatives growing no faster than 1+|z|^alpha.

For alpha<p<min(1,sigma), the additive process has a finite p-moment of its path supremum on a finite slab. The bounded-jump compensated martingale has a finite L2 maximal moment. The finite-rate large-jump part has a finite p-moment of the sum of absolute marks; for p<1 use subadditivity. Deterministic centering in the non-even sigma>1 case is harmless.

The stopped jump formula for g can therefore be passed to the limit as the stopping balls grow: g and its generator grow only like |z|^alpha, so the p-moment provides uniform integrability. Since all phase generators are translation invariant, they commute with convolution. This gives

W(t)-W(t_1)=integral_{t_1}^t A_tau W(tau)d tau.

The integrand is continuous by the local second-difference bound and the integrable growth tail, proving W_t=A_t W classically for t>s. Only moments strictly below sigma occur.

## Viscosity comparison is proved directly

The ancient growth hypothesis yields w(t,z)=O(1+|z|^alpha) uniformly on any fixed time slab. The convolution solution W has the same growth and converges locally uniformly to the initial continuous data. Local convergence follows from convergence of the increments to zero in probability and a p-moment with p>alpha for tail uniform integrability.

Set Psi(z)=(1+|z|^2)^(p/2). Small jumps are controlled by its Hessian and large jumps by the p-moment, so |A_t Psi|<=C Psi on a finite slab. Choose K>=C+1; Phi=e^(K(t-s))Psi satisfies (partial_t-A_t)Phi>=Phi.

If w-W is positive at an interior later point, choose T' later than that point but below zero and take sufficiently small epsilon,eta>0. A positive maximum of

w-W-epsilon Phi-eta/(T'-t)

occurs strictly after the initial time, at finite phase point, and strictly before T'. The spatial penalty grows faster than w and W; the time pole handles the upper-time endpoint. The smooth test at that maximum is global in phase variables. Positivity of the receiving measure bounds its patched integral by the full test integral, contradicting the strictly positive value of (partial_t-A_t) of the barrier. Apply the same argument to -w. This proves the semigroup representation in the continuous viscosity class without presupposing a general viscosity/distribution equivalence or a Hölder estimate.

## Scaling and the ancient limit

For u_R(t,x,v)=R^(-alpha)u(R^sigma t,R^(1+sigma)x,Rv), the initial data at time -1 have uniformly bounded phase growth O(1+|z|^alpha). Apply the unit-lag representation and the weighted L1 kernel derivative bounds. The first x and v derivatives of u_R at time zero are uniformly bounded. Undoing scaling bounds D_v u by C R^(alpha-1) and D_x u by C R^(alpha-1-sigma), hence both vanish. Fixed Galilean translations preserve the frozen equation and the growth order, so this applies everywhere. Representation then removes time dependence. Time-cap derivatives are legitimate because comparison below zero extends by the continuous trace to the smooth semigroup expression at zero.

## Uniform perturbative compactness

If the theorem failed, choose epsilon_n->0 with normalized functions whose weighted seminorms tend to infinity. Pair selection works uniformly for sigma in [sigma_min,2), provided alpha<min(1,sigma_min). Classical derivatives imply finiteness because the Euclidean increment is O(d_sigma^min(1,sigma)). Rescaled sources vanish because sigma-alpha is uniformly positive.

The angular measures have uniformly bounded total mass, since their mass equals the trace of their covariance; pass weakly to m_0. The covariance inequalities pass to the limit. Their reference measures remain exactly invariant under selected kinetic dilations.

If sigma_n->sigma_0<2, the operator error is bounded by epsilon_n times the absolute patched second-difference integral. Fixed-patch bounds, growth alpha<sigma_min, and the weighted far exterior bound make this uniformly controlled. Weak convergence of m_n and local uniform convergence of functions give the frozen limit. Tails beyond R have size O(R^(alpha-sigma_n)); the amplified outer remainder is O(M_n^(-1)R_n^(alpha-sigma_n)). The fixed-order frozen viscosity Liouville theorem applies.

If sigma_n->2, the covariance of the reference inside a fixed radius eta is eta^(2-sigma_n)S_{m_n}/2. Because epsilon_n->0, every admissible covariance converges to the same constant matrix S_{m_0}/2. The limit is therefore a constant-coefficient Gaussian kinetic equation, not merely a rough Pucci sandwich. This is why the exponent may be any alpha<min(1,sigma_min), without the rough-coefficient local exponent restriction.

Above order one, full compensation adds a gradient tail O(R^(1-sigma)/(sigma-1)), uniformly tight for sigma>=sigma_min>1. A bounded velocity drift scales as r_n^(sigma_n-1) and vanishes. This proves the stated non-even corollary.

## Independent audit status

The nonlinear branch independently reconstructed the core proof and audited the actual LaTeX part. It reported no substantive mathematical gap. Two minor corrections were incorporated: K>=C+1 in the strict Lyapunov inequality, and a missing LaTeX backslash in the source supremum. It subsequently audited the appended nonsymmetric corollary and confirmed the centering, real-part coercivity, moment and drift arguments. These are internal mathematical reconstructions, not formal proof checking or external peer review.

## Weak angular variation

Define d_BL on finite measures on the sphere by testing functions with supremum plus Lipschitz norm at most one. If d_BL(m_{z,r},m)<=epsilon uniformly in base and radius, the constant test controls mass and the quadratic tests control covariance differences by C_d epsilon. A blowup replaces m_{z,r} by m_{Z_n(z),r_n r}, which remains uniformly epsilon-close to the same frozen reference.

At a fixed patched smooth contact, the inner angular second difference has Lipschitz norm at most C_phi r^2. Its normalized radial integral is at most C_phi epsilon eta^(2-sigma), uniformly near two. On a fixed annulus eta<=r<=R, the pair-selection-provided C^alpha bound gives uniformly bounded equicontinuous angular integrands. Approximate those uniformly by Lipschitz functions, apply the d_BL estimate, then send the approximation error to zero. The tails beyond R use the controlled total angular mass and alpha<sigma_min. This gives the same frozen limit below two. Near two the angular covariance error C_d epsilon vanishes directly. This closes the weak-angular corollary without relative measure domination.

For an orthogonal pushforward m_{z,r}=(R_{z,r})_#m, d_BL(m_{z,r},m)<=m(S) ||R_{z,r}-I||. Thus small rotations of atomic directions are allowed, even though the rotated and unrotated measures need not dominate each other. Uniform comparison at every radius is expressly required; comparison at a single radius is not sufficient. The nonlinear branch independently checked this radial extension as well: every angular estimate is made before radial integration, and the rescaling preserves the uniform hypothesis.

