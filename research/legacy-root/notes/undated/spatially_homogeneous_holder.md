# Holder continuity for kernels independent of position

Status: new complete-candidate consequence of the companion Fourier lemma, written by root on2026-10-24; independent audit pending. This is a proper subclass of the target. The coefficient may depend arbitrarily measurably on time, base velocity and the entire increment, with arbitrary fixed ellipticity contrast, but is independent of x. No assertion for the unrestricted target is made here.

## XH1 — Exact partial theorem and dependency

Let d>=1, sigma=2s in(0,2), and 0<lambda<=Lambda. Assume every hypothesis of the target, with the additional condition

\[
 K(t,x,v,v+w)=k(t,v,w)|w|^{-d-\sigma},\qquad
 k(t,v,w)=k(t,v,-w),\qquad \lambda\le k\le\Lambda.
 \tag{XH1.1}
\]

Then there are alpha in(0,1) and C<infinity, depending only on d,s,lambda,Lambda, for which the displayed target interior Euclidean Holder estimate holds. No modulus of continuity of k, finite radial partition, small contrast, or velocity translation invariance is imposed.

The classical domain is the one explicitly used in CB7/TR4: local C1 regularity in t,x and C2 in v, with the corresponding derivatives continuous on compact interior sets. The proof uses locally uniform absolute second-difference control. It does not silently extend to a broader meaning of classical allowing only conditionally convergent principal values without that control. Both data norms below are essential norms; exterior receiving velocities are only assumed bounded measurable as in the target.

The new mathematical dependency is the complete block-cancellation and iteration theorem in `spatially_homogeneous_fourier.md`. Its required conclusion is: for every actual cutoff process of XH2 and every positive elapsed time r, the spatial Fourier operator

\[
 P^{\xi}_{t,t+r}\varphi(v)
 =\mathbb E_{t,v}\left[
 e^{i\xi\cdot\int_0^r V_u du}\varphi(V_r)\right]
\]

satisfies, for complex bounded Borel phi,

\[
 \|P^{\xi}_{t,t+r}\|_{\infty\to\infty}
 \le C_0\exp\{-c_0r|\xi|^{\sigma/(1+\sigma)}\}.
 \tag{XH1.2}
\]

The constants are structural and independent of the cutoff, starting time and velocity, and the measurable coefficient. The same statement holds with spatial drift -V. The companion proof, rather than a regularity theorem for rough transition densities, supplies this estimate.

## XH2 — Actual cutoffs, Borel repair and qualitative null-set avoidance

Extend k outside the equation velocity range by the constant lambda, and extend in time as needed. This can be done independently of x. Choose a Borel representative in(t,v,w), symmetrize in w, and clip it to[lambda,Lambda]. It agrees with the given coefficient jointly almost everywhere; Fubini preserves the equation almost everywhere at bases. The second-difference integrands are locally absolutely integrable for the classical tests used below. This is the same representative repair as TR1, preserving the present subclass.

For delta>0 define

\[
 k_\delta(t,v,w)=\lambda\quad(|w|<\delta),\qquad
 k_\delta(t,v,w)=k(t,v,w)\quad(|w|\ge\delta).
 \tag{XH2.1}
\]

Use a full additive lambda-stable velocity process and an independent finite Poisson proposal process of intensity

    (Lambda-lambda) 1_{|w|>=delta}|w|^{-d-sigma}dw dt.

Accept a proposal with its measurable probability(k-lambda)/(Lambda-lambda), using an independent uniform mark. Omit proposals when Lambda=lambda. Interlacing constructs the actual Borel Markov path law and its conditional restarts, with no coefficient continuity. Both marginals in the companion coupling are these actual laws.

For every deterministic positive elapsed time the full phase-space endpoint law is absolutely continuous. Here is the last-proposal argument from TR3, included to identify the exact source interface. Condition on the complete finite proposal configuration up to that time. Its last proposed time q is strictly earlier almost surely. The state just after q depends only on the additive baseline up to q and the conditioned proposal data. The baseline increments after q are independent of this past and of the proposal configuration. There are no further proposals, so the final state is a deterministic transport of the post-q state plus an independent full kinetic lambda-stable endpoint noise. That noise has a density: its characteristic exponent is bounded below, after kinetic scaling, by c(|xi|^sigma+|eta|^sigma), since the affine forms eta+u xi on a positive interval cannot all vanish. Fourier inversion applies. Averaging these convolutions proves the qualitative absolute continuity assertion.

It follows by Tonelli that the full and stopped occupation measures avoid every spacetime Lebesgue-null set. This is uniform as a qualitative statement from every deterministic start; no endpoint density constant uniform in delta is inferred from this argument. It applies to backward physical time as well.

## XH3 — Uniform projected density and occupation

For a deterministic initial phase point(x,v), take phi=1 in XH1.2. The spatial characteristic function is integrable, so the spatial law at elapsed time r has a density rho_r satisfying

\[
 \|\rho_r\|_\infty
 \le (2\pi)^{-d}\int_{\mathbb R^d}
 C_0e^{-c_0r|\xi|^{\sigma/(1+\sigma)}}d\xi
 \le C r^{-\nu},\qquad
 \nu=\frac{d(1+\sigma)}{\sigma}.
 \tag{XH3.1}
\]

The initial position only supplies a unit-modulus Fourier factor. This conclusion does not assert a uniform joint density in(x,v); the velocity marginal may have the concentration already exhibited elsewhere in the repository.

Let B be a Borel time-position set in an interval of length T<=1, and let tau be any stopping time. The killed spatial measure at each deterministic time is bounded by the unrestricted one. For 0<a<=1,

\[
 \mathbb E\int_0^{T\wedge\tau}1_B(r,X_r)dr
 \le a+C a^{-\nu}|B|.
 \tag{XH3.2}
\]

Indeed the time portion r<a costs at most a, and XH3.1 bounds the remainder. For0<|B|<=1 choose a=|B|^(1/(1+nu)); for larger sets use the trivial bound1. Thus the PO premise of CB1 holds with the structural modulus

\[
 \Omega(u)=\min\{1,C' u^{1/(1+\nu)}\}.
 \tag{XH3.3}
\]

There is no lower bound on the starting time and no spatial density assumption on the initial point. Forward and backward drift signs are both covered. Kinetic scaling, Galilean translation and time reversal preserve position independence, so the identical normalized modulus is available in every comparison cylinder required by CB2–CB6.

## XH4 — Supersolution comparison uses the original kernel

The minimizing extremal kernel in CB7b generally depends on x, even when k does not. It cannot be used here. Instead the actual-kernel absolute continuity in XH2 allows the following replacement.

Let u be a normalized classical solution with |u|<=1 on the full receiving-velocity strip and essential source norm H. Such pointwise boundedness is obtained from the original essential norm exactly as in CB7b/TR4: interior continuity gives the pointwise bound inside the equation domain; clipping exterior values changes them only on a joint null set and preserves the equation almost everywhere by Fubini. For either sign put

\[
 g=1\mathbin{\pm}u+H(t+1)
\]

on the normalized time interval[-1,0]. It is nonnegative at every receiving velocity, and Tg-L_k g>=0 almost everywhere on equation bases.

Choose a smooth velocity cutoff0<=chi<=1, equal to one on a neighborhood of the closed ballB_(3/4), supported insideB_(9/10), and set G=chi g. Fix the finite comparison geometry in CB2–CB6 strictly withinB_(3/4). There G=g and TG=Tg, while nonnegativity gives

\[
 L_kG\le L_kg.
\]

Therefore TG-L_kG>=0 almost everywhere in all comparison regions. The cutoff error is bounded there by

\[
 |L_{k_\delta}G-L_kG|
 \le C_{d,\sigma}(\Lambda-\lambda)
 \|D_v^2G\|_{\infty,\mathrm{compact}}\delta^{2-\sigma}
 =:e_\delta\longrightarrow0.
 \tag{XH4.1}
\]

The derivative constant may depend on this particular solution; it is sent to zero before the final uniform conclusion. The function

\[
 G_\delta=G+e_\delta(t+1)
\]

is nonnegative on the full receiving-velocity strip and satisfies

\[
 TG_\delta-L_{k_\delta}G_\delta\ge0
 \quad\hbox{almost everywhere on the comparison bases}.
 \tag{XH4.2}
\]

For each fixed delta the expression is bounded Borel on every compact comparison region. XH2 gives zero actual occupation of its exceptional set. The classical stopped jump formula therefore gives the supersolution comparison from every interior start for the actual k_delta law, stopped at its own exit or earlier stopping time. Smooth nonnegative spatial cutoffs and time extensions equal to one on all comparison regions justify global testing; they do not change the operator there. Velocity overshoots see G=0 and the nonnegative added constant. No exterior differentiability or pointwise bound for a chosen representative of h is used.

All support, confinement, large-set hitting and covering steps CB2–CB5 now apply to G_delta with XH3's PO modulus. They use only the full ellipticity bounds, actual Markov restarts and this comparison. Their constants do not depend on delta. If the chosen sign has at least half of the early cylinder above level one, the conclusion is G_delta>=c_* on the late cylinder, where c_*>0 is structural. The cutoff is one there. Letting delta decrease to zero gives

    1 +/- u >= c_* - H

on that late cylinder. Taking H<=c_*/2 proves the one-scale oscillation reduction OS for precisely the subclass XH1.1.

## XH5 — Tail iteration, scaling and final scope

Apply NB2's proved nonlocal tail-clipping and nested-cylinder iteration to this OS. Clipping only changes the source; it does not select or change the coefficient. Galilean rescaling replaces k(t,v,w) by k(t0+r^sigma t,v0+rv,rw), still independent of the rescaled position. Every step therefore stays within XH1.1. Choose the intrinsic exponent beta0 in(0,min(1,sigma)) as in NB2, small enough to control the geometric tail source. This gives a uniform intrinsic oscillation bound Cr^beta0.

The fixed interior-cylinder construction and Euclidean conversion at the end of NB2 apply verbatim. With alpha=beta0/(1+sigma) in(0,1), they give

\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr),
 \tag{XH5.1}
\]

with constants only d,s,lambda,Lambda. This consequence uses no limiting rough process: each cutoff gives the same oscillation constant and only the test-dependent error e_delta is sent to zero.

The added hypothesis is position independence of the kernel, not of the solution or the source. Both f and h may depend on all variables. This hypothesis is essential to the companion velocity-forgetting argument; after two steering branches have different positions, a general position-dependent kernel need not give the same future velocity law. The unrestricted target remains unresolved.
