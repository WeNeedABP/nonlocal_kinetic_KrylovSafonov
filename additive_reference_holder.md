# Holder estimates near a fixed additive reference kernel

**Status: CHECKED PARTIAL THEOREM.** `additive_reference_audit.md` reports NO_GAP_FOUND for AR1–AR4 at frozen proof blob `52bca3182baa9a51b2a881753d25ed247f6e2272`. This post-audit update changes status text only. The separate written review is not formal verification. The time-dependent extension is now proved and separately reviewed in `time_dependent_reference_holder.md`; AR5 below records the boundary of this fixed-reference proof. This extends the audited small-contrast argument to perturbations of a fixed, possibly highly anisotropic and radially irregular, additive reference. It does not establish the target estimate for every ellipticity ratio. The reference in this note is independent of time, position and velocity; no theorem with a time-dependent reference is asserted.

The dependencies are SH1–SH6 in the frozen proof `small_contrast_holder.md`, Git blob `4962c5331f142199a498714e2e0ec9a2bd78e2bb`, and SCC1–SCC4 in `small_contrast_coupling_lemma.md`, blob `6b5f84f0efb856192bf0f1fa46554a55ecce124a`. Both are covered by the independent review `small_contrast_independent_audit.md`, blob `4176efe66d8c2d2ed047a287c9c049930e76fc2f`. The changed analytic inputs are proved below; the exact uses of the unchanged block construction are identified in AR4.

## AR1 — Statement and normalization

Put `sigma=2s` and `nu(dw)=|w|^(-d-sigma)dw`. Fix a Borel even function k0 on nonzero increments satisfying

\[
 0<\lambda_0\leq k_0(w)\leq\Lambda_0<\infty,
 \qquad k_0(-w)=k_0(w).
 \tag{AR1.1}
\]

There is a number `epsilon_*(d,sigma,Lambda0/lambda0)>0` with the following property. If the target kernel has the form

\[
 K(t,x,v,v+w)=k(t,x,v,w)|w|^{-d-\sigma},
 \qquad
 |k(t,x,v,w)-k_0(w)|\leq\varepsilon\lambda_0,
 \quad 0\leq\varepsilon\leq\varepsilon_*,
 \tag{AR1.2}
\]

and k is measurable and even in w, then the target Holder bound holds, with constants depending only on `d,s,lambda0,Lambda0`. Dependence on epsilon can be suppressed by taking the supremum over the stated interval. There is no regularity or finite-rank condition on k0 or on the dependence of the perturbation on any of its variables.

The classical domain is the explicit local C1(t,x)/C2(v) domain used in SH1: the relevant derivatives are continuous on compact interior sets, and exterior velocity values are bounded measurable. Both norms on the right side of the target remain essential norms. This precise partial theorem retains all target quantifiers except for the additional hypothesis AR1.2.

Set `R=Lambda0/lambda0`. The transformation `t'=lambda0 t`, `x'=lambda0 x`, `v'=v` divides the coefficient and source by lambda0. Fixed interior time and space margins change by structural amounts. We therefore prove the local assertion with lambda0=1, `1<=k0<=R`, and ε<=1/2, and restore that normalization at the end.

Fix `gamma=min(1,sigma)/2` and

\[
 d_*(z,z')=|v-v'|+|x-x'|^{1/(1+\sigma)},
 \qquad c(z,z')=d_*(z,z')^\gamma,
 \qquad q=\frac{\gamma}{\sigma(1+\sigma)}.
 \tag{AR1.3}
\]

The function c is a metric, and all coupling comparisons use two endpoints at the same physical time.

## AR2 — A uniform additive-density lemma without homogeneity

Define the reference baseline

\[
 b(w)=k_0(w)-\varepsilon,
 \qquad \tfrac12\leq b(w)\leq R.
 \tag{AR2.1}
\]

It is an even Levy coefficient. Its additive velocity process exists by the usual Levy construction because `int (1 wedge |w|^2)b(w)nu(dw)<infinity`; it has zero symmetric finite-annulus drift. Its integrated position process has drift +V or -V according to the chosen time direction.

Consider the endpoint noise over duration tau>0 and rescale it by

\[
 (x,v)=(\tau^{1+1/\sigma}X,\tau^{1/\sigma}V).
\]

The rescaled unit-time additive coefficient is

\[
 b_\tau(w)=b(\tau^{1/\sigma}w),
 \qquad \tfrac12\leq b_\tau(w)\leq R.
 \tag{AR2.2}
\]

In particular the rescaled density can depend on tau. No equality with a single self-similar density is needed or asserted.

Here is a uniform lemma for every even coefficient a with `1/2<=a<=R`. Let p_a be the unit-time density of its integrated additive process started at zero. Then

\[
 \int_{\mathbb R^{2d}}
       (1+d_*(z,0)^\gamma)|\nabla p_a(z)|\,dz
 \leq C(d,\sigma,\gamma,R).
 \tag{AR2.3}
\]

To prove this, the characteristic exponent of the full endpoint law is

\[
 \Psi_a(\xi,\eta)
 =\int_0^1\int_{\mathbb R^d}
   [1-\cos((\eta\mathbin{\pm}r\xi)\cdot w)]a(w)\nu(dw)\,dr.
\]

The lower coefficient bound and the raw stable normalization give

\[
 \Psi_a(\xi,\eta)
 \geq \tfrac12 c_{d,\sigma}
       \int_0^1|\eta\mathbin{\pm}r\xi|^\sigma\,dr
 \geq c(d,\sigma)| (\xi,\eta)|^\sigma.
 \tag{AR2.4}
\]

The last inequality follows by homogeneity and the positive minimum of the continuous integral on the Euclidean unit sphere: the affine function of r cannot vanish almost everywhere unless xi=eta=0.

Split the driving marks into `|w|<=1` and `|w|>1`. The exponent of the latter is bounded by `C R`. Thus the bounded-mark characteristic function has exponential decay `C exp(-c|(xi,eta)|^sigma)`. Its exponent is smooth. A first frequency derivative is bounded polynomially using sine cancellation and `int_(|w|<=1)|w|^2 nu(dw)<infinity`; every derivative of order at least two is bounded by the corresponding bounded-mark moment. These bounds are uniform in a. Differentiating the characteristic function therefore proves that it and every derivative are rapidly decreasing, uniformly with any fixed polynomial weight. Fourier inversion gives a Schwartz density p_small and uniformly bounded weighted L1 norms of all its first derivatives.

The large-mark component is compound Poisson, with rate at most `C R`. Each endpoint mark is `(±r w,w)`, r in [0,1]. Its c-distance to zero has finite integral against the large-mark Levy measure, uniformly in a, because `gamma<sigma`. The triangle inequality for c bounds the corresponding moment of the compound-Poisson sum. Convolving p_small with this probability law and using

\[
 1+c(y+z,0)\leq 1+c(y,0)+c(z,0)
\]

proves AR2.3. In particular all its constants apply uniformly to the family a=b_tau from AR2.2. This family's density is jointly Borel in (tau,z): the Borel function `b(tau^(1/sigma)w)` gives a jointly Borel characteristic exponent, and Fourier inversion has an integrable dominating function `exp(-c|(xi,eta)|^sigma)` uniform in tau. The same statement holds after translation and kinetic scaling. Thus the duration-dependent density family used below supplies a Borel probability kernel, not merely a collection of separate density bounds.

For a normalized Euclidean translation vector a0 of bounded size, explicit maximal coupling of p_a and its translate has expected c-cost at most `C|a0|`. Couple the common minimum identically; couple the residual densities independently. The triangle inequality bounds the residual cost by the c-weighted L1 difference of the two densities. Integration of their first derivatives along the translating segment, using AR2.3 and subadditivity of c, gives the asserted bound uniformly in the coefficient a. This construction is Borel measurable in the translation and the family of endpoint densities.

Let `r=d_*(z1,z2)>0` and `tau=A r^sigma`, A>=1. The normalized difference of the two translated additive endpoint laws is

\[
 \left(
 \frac{x_1-x_2\mathbin{\pm}\tau(v_1-v_2)}{\tau^{1+1/\sigma}},
 \frac{v_1-v_2}{\tau^{1/\sigma}}
 \right),
\]

whose Euclidean magnitude is at most `C A^(-1/sigma)`. Since c scales by `tau^(gamma/sigma)`, AR2.3 yields

\[
 W_c(P_b^\tau(z_1),P_b^\tau(z_2))
 \leq C_0(d,\sigma,R)A^{(\gamma-1)/\sigma}r^\gamma.
 \tag{AR2.5}
\]

This is precisely the free-law input required by SH2, proved uniformly without homogeneity of k0.

## AR3 — Finite perturbations and the two-kernel contraction

Take any two Borel even coefficient fields k_i satisfying `|k_i(z,w)-k0(w)|<=epsilon`. For delta>0 replace them by b(w) on `|w|<delta`, obtaining k_i,delta. Globally extend the original fields by b outside the required comparison region before this replacement.

Construct each actual process from the full additive baseline b(w)nu(dw), together with independent proposals of intensity

\[
 2\varepsilon 1_{\{|w|\geq\delta\}}\nu(dw).
\]

At a proposal accept with probability `(k_i(z,w)-b(w))/(2epsilon)`. This number lies in [0,1], and the epsilon=0 case has no residual proposals. There are finitely many proposals over each finite interval. Interlacing with the additive Levy path therefore gives a Borel path law for arbitrary Borel base dependence. The resulting coefficient is exactly k_i,delta, including its even predictable jump compensator. No limiting process for a rough infinite-activity perturbation is used.

Sharing the baseline between an actual process and its additive reference, their velocity discrepancy R_t is the accepted residual sum, with predictable intensity at most `2epsilon nu`. Its finite-annulus drift vanishes. The large-/small-jump argument in SH2.1 applies without change:

\[
 \mathbb E\sup_{u\leq\tau}|R_u|^p
 \leq C_p(\varepsilon\tau)^{p/\sigma},
 \qquad 0<p<\sigma.
 \tag{AR3.1}
\]

Their position discrepancy is the signed time integral of R. Taking p=gamma and p=gamma/(1+sigma) gives

\[
 W_c(P_{i,\delta}^\tau(z),P_b^\tau(z))
 \leq C_1(d,\sigma)\varepsilon^q\tau^{\gamma/\sigma}.
 \tag{AR3.2}
\]

Gluing this coupling to the maximal coupling of the two additive endpoints, AR2.5, yields

\[
 \mathbb E c(Z_1',Z_2')
 \leq\left[
 C_0(d,\sigma,R)A^{(\gamma-1)/\sigma}
 +2C_1(d,\sigma)\varepsilon^q A^{\gamma/\sigma}
 \right]r^\gamma.
 \tag{AR3.3}
\]

Choose A, depending only on d,sigma,R, so that the first summand is at most 1/4. Then choose `epsilon_*(d,sigma,R)<=1/2` so that the second is at most 1/4. This gives the same uniform contraction theta<=1/2 as SH2.5.

As in SH2 and SCC4, retain full actual block paths by disintegrating each actual/reference joint path law over its reference endpoint, coupling the two reference endpoints, and sampling the two conditional actual paths. The construction is jointly measurable in initial states, absolute time and positive duration, using standard Borel rescaled path space. Each actual marginal retains its full prescribed block path law. No coadaptedness in the combined within-block filtration is asserted or needed.

All processes in this section also satisfy the stable upper bound `k_i,delta<=R+1/2`. Consequently their uniform full-process fractional maximal estimates and smooth Lyapunov generator bounds are exactly those used in SH3, with constants now depending on R.

## AR4 — Exact classical comparison and localization interface

We verify the essential-norm and operator steps explicitly, since they distinguish this result from an informal perturbation claim. Let `M=ess sup_D|f|` and `H=ess sup_Q|h|`. Clip exterior velocity values to [-M,M]. Interior continuity leaves interior values unchanged and Fubini preserves the equation almost everywhere. Choose a compact velocity cutoff chi, equal to one on a neighborhood of all comparison velocities and supported strictly inside B1, and set G=chi f. Then G is globally classical in velocity on the relevant compact time-space region and |G|<=M everywhere. The difference of the original and cutoff collision terms is bounded by `C(R+1)M` on comparison bases.

For the fixed reference define

\[
 L_0G(z)=\frac12\int\delta_w^2G(z)k_0(w)\nu(dw),
 \qquad
 \mathcal M_0^\pm G(z)
 =L_0G(z)\mathbin{\pm}\frac{\varepsilon}{2}
                      \int|\delta_w^2G(z)|\nu(dw),
 \tag{AR4.1}
\]

where `delta_w^2G=G(t,x,v+w)+G(t,x,v-w)-2G(t,x,v)`. These are the exact upper and lower extrema for the interval `[k0(w)-epsilon,k0(w)+epsilon]` at each increment. Almost everywhere in the comparison region,

\[
 TG-\mathcal M_0^+G\leq H_0,
 \qquad TG-\mathcal M_0^-G\geq-H_0,
 \qquad H_0=H+C(R+1)M.
 \tag{AR4.2}
\]

Both operators in AR4.1 are continuous in (t,x,v): use the fixed bounded coefficient k0, the locally uniform second-difference bound near zero, and bounded compact-velocity tails for dominated convergence. TG is continuous. Thus AR4.2 holds at every comparison base. No assertion that a rough process avoids a Lebesgue-null source set is required.

Select the exact Borel even maximizing and minimizing fields

\[
 k_\pm(z,w)=k_0(w)\mathbin{\pm}
             \varepsilon\operatorname{sgn}(\delta_w^2G(z)),
 \tag{AR4.3}
\]

with any choice at a zero second difference. Extend them by b outside the comparison region. Replace their values for `|w|<delta` by b(w). These are precisely the two finite-perturbation fields constructed in AR3. Their operator errors on compact comparison bases satisfy

\[
 |L_{k_\pm,\delta}G-\mathcal M_0^\pm G|
 \leq C\varepsilon\|D_v^2G\|_{\infty,\mathrm{compact}}
               \delta^{2-\sigma}
 =:e_\delta\longrightarrow0.
 \tag{AR4.4}
\]

Only the individual classical test enters this temporary error. Thus the pointwise comparisons needed for backward Dynkin are

\[
 TG-L_{k_+,\delta}G\leq H_0+e_\delta,
 \qquad
 TG-L_{k_-,\delta}G\geq-(H_0+e_\delta).
 \tag{AR4.5}
\]

At this point every hypothesis used in SH3–SH6 has been verified, with constants uniform over k0 in AR1.1 and over the perturbation in AR1.2:

1. AR3.3 gives a contraction of c for two potentially different comparison processes at duration `tau=A r^sigma`.
2. AR3 supplies full marginal block path laws, the stable maximal estimate, and the uniform smooth Lyapunov bound. SH3 therefore bounds total expected planned duration and all three failure probabilities by `C r0^gamma`, with the same noncoadapted own-exit stopping argument. The closed backward allowance remains strictly inside the original time region.
3. AR4.5 supplies the upper comparison for the first process and lower comparison for the second. For each finite block each marginal is stopped at its own exit or the deterministic block duration. Failed branches cost at most 2M. SH5 telescopes these inequalities at synchronized endpoints, not at a joint within-block stopping time. The residual endpoint difference tends to zero on an infinite successful chain by compact uniform continuity and contraction.

It follows, exactly as in SH5.2, that

\[
 |f(t,z_1)-f(t,z_2)|
 \leq C(M+H+e_\delta)d_*(z_1,z_2)^\gamma.
\]

For the fixed function and fixed comparison geometry send delta to zero. This removes all Hessian dependence from the final constant. Covering fixed interior boxes gives the uniform equal-time estimate. The one-process, own-exit time comparison in SH6 uses only AR4.5 and the same stable maximal and Lyapunov bounds, hence also applies. With

\[
 \alpha=\frac{\gamma}{1+\sigma}\in(0,1),
\]

it gives the target Euclidean Holder norm estimate. Undoing lambda0 normalization proves AR1, with constants depending only on d,s,lambda0,Lambda0. This conclusion is uniform over all fixed reference functions k0 satisfying AR1.1; neither a modulus of continuity nor the radial complexity of k0 enters.

## AR5 — Scope and the time-dependent-reference boundary

The result includes high-contrast references with arbitrary radius and angular dependence. The perturbation must nevertheless be uniformly small about one such fixed reference, so it does not cover an arbitrary measurable target kernel with a given large ellipticity ratio.

The additive-density and finite-proposal parts themselves also have time-inhomogeneous versions: uniform bounds on a time-dependent additive coefficient preserve AR2.4, the bounded-mark Fourier estimates and the residual moment estimate. However, if k0=k0(t,w) is only measurable in t, the reference term L0(t)G need not be continuous in t. Therefore the almost-everywhere to everywhere upgrade immediately after AR4.2 is not supplied by this proof. An occupation-absolute-continuity argument for the finite-perturbation paths could provide a different interface, but it is not established or used here. No time-dependent-reference extension is included in AR1.
