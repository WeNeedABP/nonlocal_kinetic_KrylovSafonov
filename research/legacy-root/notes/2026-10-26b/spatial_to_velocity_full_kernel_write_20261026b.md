# A full-kernel spatial-to-velocity write and the residence cost of its readout

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Status: proved finite-stage construction and scoped branch-residence obstruction. No fixed-horizon memory relay or Hölder counterexample is claimed.

Provenance and dependencies: IM1–3 in `invariant_measure_probe.md` (frozen `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`) supply finite-shell invariant measures and the uniform torus reset rate. KTP in `kinetic_terminal_position_concentration_20261026b.md` (`90a2d075c42fe72debdf0b5be9a153866b6876d0`) supplies the complementary ballistic-position focus and its stopped-branch interface. The existing `radial_relay_probe.md` (`c6d2ee13d55044886d25bfdcab9746a19d971b17`) already excludes a common position-independent velocity latch lasting much longer than its write. The parent `/root/clock_hessian` proposed testing an actual alternating X→V→X relay; this note isolates its X→V write and a more specific residence obstruction valid even during a position-dependent read.

## XVW1. Fixed microscopic inputs

Fix `sigma in (0,2)` and `0<lambda<Lambda`. IM2 gives smooth-base finite-shell coefficients

    b_N(z,u)=a_0+eta sum_j 1_(1/n_j<=|u|<2/n_j) cos(n_j z),
    lambda<=b_N<=Lambda,

whose circle invariant probability `mu_N` and Borel set `E_N` obey

    H(E_N)<=C/N,       mu_N(E_N^c)<=C/N.             (XVW1.1)

Here `H` is normalized Haar measure. Its full phase semigroup `Q_N` satisfies, uniformly in the starting phase,

    ||Q_N(s,z,.)-mu_N||_TV <=2 exp(-gamma s),        (XVW1.2)

with one structural `gamma>0`. This is the actual uniform phase-reset coupling from IM1, not a convergence assertion for a finite-activity truncation.

Choose a shift `theta_N` such that

    mu_N(E_N-theta_N)<=H(E_N).                      (XVW1.3)

Such a shift exists by averaging over Haar shifts. The translated generator with coefficient `b_N(z-theta_N,u)` has invariant law `mu_N` translated by `theta_N`. Its probability of `E_N` is the left side of (XVW1.3).

## XVW2. One spatially selected original kernel writes the bit

Let two initial states be `(X_0,V_0)=(0,0)` and `(a,0)`, where `0<a<=1/8`. Choose a write duration `tau>0` and a velocity microperiod parameter `rho>0`. Let smooth cutoffs `chi_0,chi_1` have disjoint supports in the radius-`a/3` neighborhoods of `0,a`, and equal one in their radius-`a/4` cores. Define the ONE coefficient

    B_N(x,v,w)
       =chi_0(x)b_N(v/rho,w/rho)
          +chi_1(x)b_N(v/rho-theta_N,w/rho)
          +(1-chi_0(x)-chi_1(x))a_0,               (XVW2.1)

and use the original kinetic dynamics `X'=-V` with

    K_N(x,v,v+w)=B_N(x,v,w)|w|^(-1-sigma).

It is increment-even, has the same fixed stable bounds, and is smooth in the base variables. Since every nonconstant shell is outside `|w|>=rho/n_N`, the actual process is constructed by an additive constant small-jump stable component and finitely many accepted proposals for the remainder. All jump sizes are retained. There is no conditioning on a special stable-clock event.

For comparison only, extend each of the two branch formulas to all spatial positions. Its velocity phase `V/rho mod 2pi` is exactly the IM phase process at clock speed `rho^(-sigma)`. Therefore the auxiliary branch laws at time tau have classification errors bounded by

    C/N+2 exp(-gamma tau rho^(-sigma)).             (XVW2.2)

The two auxiliary kernels are not substituted for the actual common kernel. Couple each auxiliary process to the common-kernel process using the same additive driver and proposals; they agree until the actual position leaves its own spatial core.

The full stable maximal estimate gives, uniformly for every admissible even kernel,

    P(sup_(r<=tau)|V_r|>=R)<=min(1,C tau R^(-sigma)).

Since `|X_r-x_i|<=tau sup_(u<=tau)|V_u|`, the probability of leaving the spatial core by tau is at most

    C tau^(1+sigma) a^(-sigma).                     (XVW2.3)

This uses the zero initial velocity; with a deterministic velocity v0, the same conclusion holds if `tau|v0|<=a/8`, after changing the constant. For an initial velocity law supported in a fixed bounded interval, impose this drift condition with its support radius.

For the actual two populations under (XVW2.1), put

    A_(N,rho)={v: v/rho mod2pi in E_N},
    e_N=C/N+2exp(-gamma tau rho^(-sigma))
                           +C tau^(1+sigma)a^(-sigma).

Then

    P_0(V_tau notin A_(N,rho))<=e_N,
    P_1(V_tau in A_(N,rho))<=e_N.                   (XVW2.4)

In particular their velocity laws have overlap at most `2e_N`, although the initial velocities coincide and the initial positions are separated by only a.

An explicit accuracy choice is: for a desired `0<e<1/10`, choose `N>=C/e`, then

    tau <= c e^(1/(1+sigma)) a^(sigma/(1+sigma)),
    rho^sigma <= c tau/log(C/e).                    (XVW2.5)

The write error is at most e after adjusting structural constants. There is no lower bound on the available microscopic period rho. The necessary finite list of shell frequencies and its proposal rate may be very large; no complexity bound independent of N is asserted.

## XVW3. A genuine smooth zero-source predictor exists for this short write

This finite-stage construction also admits an actual bounded classical solution color. Both invariant phase laws have smooth densities. Approximate the indicator of `E_N^c` by a smooth periodic function `phi_N in [0,1]` in their combined L1 norm. With approximation error at most e, it satisfies

    integral phi_N dmu_N<=C/N+e,
    integral (1-phi_N) d(mu_N translated by theta_N)<=C/N+e.

The mixing and spatial-core comparison above then give the analogous near-pure terminal expectations for `phi_N(V_tau/rho)` under the ONE common kernel.

Define, on the write interval,

    F(r,x,v)=E_(r,x,v)[phi_N(V_tau/rho)].            (XVW3.1)

For each finite N and rho, the coefficient in (XVW2.1) has bounded derivatives of every order in the base variables. Its small-jump part is additive and its remaining jump operator has finite rate and bounded derivatives on smooth bounded tests. Here is the precise regularity argument. The additive small-jump kinetic semigroup is expectation after an affine map of `(x,v)`; it maps every `C_b^k` into itself with a norm bound depending only on k and the time horizon. The remaining finite-rate operator B is bounded on every `C_b^k`, by differentiating its smooth base coefficient and translated test inside the finite measure. Its Dyson series consists of time-ordered products `S B S ... B S`; the k-th norm of its n-th term is bounded by `C_k^(n+1) t^n/n!` times the terminal `C_b^k` norm. Thus the series and all fixed-order phase derivatives converge uniformly, with time-continuous derivatives. All constants may depend on the individual N and rho.

The pointwise generator identity then supplies the time derivative. For a smooth bounded phase function with bounded phase derivatives, the small-time difference quotient of the semigroup converges locally to `-v partial_x+L_K`. One can check this by stopping on a large compact velocity set, using the ordinary smooth-test formula there, and then bounding the divided-by-time contribution of jumps to its complement by the integrable stable tail. This avoids imposing a global boundedness condition on `v partial_x`. The generator expression is continuous on each phase compact, because the kernel's base dependence is continuous in the appropriate finite-rate norm and the additive small-jump integral is dominated by the velocity Hessian. The semigroup identity and this continuous local right derivative give C1 time regularity. Hence (XVW3.1) has the repository's local C1(time,position)/C2(velocity) classical regularity. Discontinuities at shell boundaries concern only the increment variable and do not invalidate the finite-rate derivative argument.

Consequently `0<=F<=1` and

    (partial_r-v partial_x+L_K)F=0,
    F(tau,x,v)=phi_N(v/rho).                        (XVW3.2)

The initial values at `(0,0)` and `(a,0)` are close to opposite endpoints. The exact original-kernel martingale identity gives

    E_i integral_0^tau Gamma_K F(r,X_r,V_r)dr
       =Var_i(phi_N(V_tau/rho))<=C e,              (XVW3.3)

under the accuracy choices above. Thus the write has a true zero physical source and small original color energy, not merely an externally attached decoder.

This statement concerns a shrinking write horizon. For `a->0`, (XVW2.5) makes `tau->0`, and the initial separation is large relative to the intrinsic position scale `tau^(1+1/sigma)` when e is small. There is no uniform positive time buffer, and hence this short write is not a counterexample to the target's fixed interior estimate. Extending (XVW3.1) through a fixed read horizon while preserving its opposite initial values is precisely the missing memory problem.

## XVW4. A static periodic velocity selector has a compulsory reset hazard

The following bound concerns ANY subsequent actual kinetic kernel with the same lower stable bound, including arbitrary time and position dependence. Fix a period `P=2pi rho`, and a periodic velocity branch

    A={v:v/rho mod2pi in E},     E subset T.

The original kernel contains a constant-rate component which, at a proposed mark, replaces the velocity phase by an independent Haar phase. One explicit choice uses positive increments in `[P,2P)`: conditional on the current velocity, take a uniform increment in this interval. The destination phase is uniform independently of the prestate, and the increment density of this component is

    gamma_rho/P <= lambda (2P)^(-1-sigma),
    gamma_rho=lambda 2^(-1-sigma) P^(-sigma).

Subtracting this nonnegative component leaves a legitimate residual kernel, interpreted with the same original principal-value convention (or the equivalent compensating drift for its asymmetric finite annulus). The component itself need not be increment-even; only the sum is the prescribed even original kernel. Its constant-rate marks can be interlaced independently with the residual dynamics. This is a decomposition of the SAME full kernel and does not change its law.

At each such mark, the probability that the new phase lies outside E is `1-H(E)`, independently of the past. If the path is required to remain in A throughout a read interval of length t, every mark landing outside E forces failure. Poisson thinning gives the exact upper bound

    P(V_r in A for every 0<=r<=t)
           <=exp[-gamma_rho(1-H(E))t].             (XVW4.1)

The estimate is valid from every initial state in A and under arbitrary current-phase branch selection. It does not require the entire read kernel to be independent of position.

For the IM2 small-Haar set, `H(E_N)<=C/N`. For N sufficiently large and a survival requirement at least `1-e`, with `0<e<=1/2`, (XVW4.1) forces

    t <= C rho^sigma [-log(1-e)] <= C e rho^sigma. (XVW4.2)

Combining this with the sufficient high-accuracy write scale in (XVW2.5) gives

    t_read <= C e tau_write/log(C/e)               (XVW4.3)

for a readout whose validity relies on never leaving that static velocity branch. This is the relevant limitation of applying KTP's stopped branch-agreement argument directly to the newly written microscopic velocity code: its assured residence time is much shorter than the write clock.

The uniform phase-reset event may be followed by later recovery of the code using information still retained in position. Equation (XVW4.1) counts the first exit and does not estimate final classification after such recovery. It is therefore a branch-residence theorem, not a general data-processing bound for the full kinetic state.

## XVW5. Exact remaining relay obligation

The unconditioned write is available at arbitrary accuracy, at the cost of a shrinking physical duration and much finer velocity structure. A simple V→X stage that assumes the current velocity remains in its assigned microscopic branch has the quantitative loss (XVW4.1). RRP1 separately covers every position-independent velocity-only latch, even with a more general decoder and without a branch-residence requirement.

An almost-lossless relay over a fixed horizon would have to retain and reuse correlated spatial information while these compulsory phase resets occur, or prove an alternative branch-transfer mechanism that does not require static velocity residence. The existing RRP3 cancellation rules out one independently biased chirped architecture but not all correlated arrays. Neither the present write nor the reset hazard constructs or excludes that stronger same-kernel relay. The complete target remains open.
