# A one-block coupling contraction at sufficiently small contrast

**Status: CHECKED LEMMA.** `small_contrast_independent_audit.md` independently reconstructs the complete SCC1–SCC4 proof at frozen blob `6b5f84f0efb856192bf0f1fa46554a55ecce124a` and reports NO_GAP_FOUND. This post-audit edit changes status text only; the review is not formal verification. This is a one-block transition-law statement for explicit finite-cutoff processes, including two different rough kernels. It is not by itself a localized Holder theorem. In particular the path coupling below need not be coadapted inside a block; the precise restart scope is stated in SCC4.

Fix `d>=1`, `0<sigma<2` and

\[
 0<\alpha<\min(1,\sigma),\qquad
 D((x,v),(x',v'))=|v-v'|+|x-x'|^{1/(1+\sigma)},
 \qquad c(z,z')=D(z,z')^\alpha.
\]

Both D and c are metrics. This follows from subadditivity of powers in (0,1], applied to the Euclidean distances. They are translation invariant, and under the kinetic dilation

\[
 \delta_R(x,v)=(R^{1+\sigma}x,Rv)
\]

one has `c(delta_R z,delta_R z')=R^alpha c(z,z')`.

## SCC1 — Statement and explicit processes

Let `0<epsilon<=1/2`, `a0=1-epsilon`, and let each of two fixed globally defined Borel kernels have an even normalized coefficient k_i with

\[
 a_0\leq k_i(t,x,v,w)\leq1+\varepsilon,
 \qquad k_i(t,x,v,w)=a_0\quad(0<|w|<\delta),
 \tag{SCC1.1}
\]

for some delta>0. The two kernels can otherwise be unrelated and arbitrarily measurable in all variables and increments. The stable measure is `nu(dw)=|w|^(-d-sigma)dw`. Run the corresponding kinetic processes with `dX=V dt`, no continuous velocity covariance and zero drift under symmetric compensation. They exist by the explicit finite-proposal construction below. The same proof permits different positive cutoffs for the two kernels.

There are constants A0,C0,C1 depending only on d,sigma,alpha such that, for every starting time, every pair of initial states z,z' with `r=D(z,z')>0`, every `A>=A0`, and

\[
 \tau=A r^\sigma,
\]

the two full path laws over this interval admit a measurable coupling satisfying

\[
 \mathbb E\,c(Z_\tau,Z'_\tau)
 \leq\left[C_0 A^{(\alpha-1)/\sigma}
       +C_1 A^{\alpha/\sigma}
          \varepsilon^{\alpha/[\sigma(1+\sigma)]}\right]r^\alpha.
 \tag{SCC1.2}
\]

All coefficient fields must be defined over this time interval; no assertion about unavailable future times is intended. Constants are independent of delta, starting velocities, base regularity and radial complexity. The zero-distance case is interpreted as the zero-length block and identical initial endpoints.

Consequently one may first choose one structural A large enough that the first term is at most 1/4, and then choose a structural positive epsilon_*<=1/2 small enough that the second is at most 1/4. For `epsilon<=epsilon_*`, the expected terminal cost is at most `r^alpha/2`.

The explicit process uses an additive symmetric stable baseline S of intensity a0*nu and, independently, finite-rate proposed marks with intensity `2 epsilon 1_(|w|>=delta)nu(dw)dt`, with independent uniform acceptance marks. Accept a proposal with probability `(k_i-a0)/(2epsilon)` evaluated at the current pre-jump state. Between proposals use the additive baseline and integrate V for X. This recursion is Borel and nonexplosive on bounded intervals. The coefficient's evenness cancels every finite annular compensation drift. Future driving noises restart independently, giving the usual time-inhomogeneous strong Markov property for each individual process.

## SCC2 — Uniform coupling of each rough law to its free baseline

Use exactly the same additive baseline S to define the free path

\[
 V_t^0=v+S_t,\qquad
 X_t^0=x+tv+\int_0^tS_sds.
\]

Then `M_t=V_t-V_t^0` is the sum of accepted residual jumps. Its predictable even intensity is bounded by `2 epsilon nu` and vanishes below delta. Its total number of jumps on a bounded interval is finite, though no moment of the far jump sizes is assumed. Also

\[
 X_t-X_t^0=\int_0^tM_sds.
\]

For any R>0, residual jumps larger than R occur before tau with probability at most `C epsilon tau R^(-sigma)`. The compensated residual jumps of size at most R have quadratic variation expectation at most `C epsilon tau R^(2-sigma)`. Their compensator integral is zero by evenness on the finite annulus; if R<delta this part is empty. The martingale maximal inequality therefore gives

\[
 \mathbb P\left(\sup_{s\leq\tau}|M_s|>C R\right)
 \leq\min\{1,C'\varepsilon\tau R^{-\sigma}\}.
\]

Integrating this tail, for every `0<p<sigma`, yields

\[
 \mathbb E\sup_{s\leq\tau}|M_s|^p
 \leq C_p(\varepsilon\tau)^{p/\sigma}.
 \tag{SCC2.1}
\]

This argument is valid for predictable state-dependent acceptance; no independence of the accepted residual process and the baseline is asserted. Applying SCC2.1 with p=alpha and p=alpha/(1+sigma), and using `alpha<1`, gives

\[
 \begin{split}
 \mathbb E\,c(Z_\tau,Z_\tau^0)
 &\leq C\left[(\varepsilon\tau)^{\alpha/\sigma}
       +\tau^{\alpha/(1+\sigma)}
           (\varepsilon\tau)^{\alpha/[\sigma(1+\sigma)]}\right]\\
 &\leq C\tau^{\alpha/\sigma}
          \varepsilon^{\alpha/[\sigma(1+\sigma)]}.
 \end{split}
 \tag{SCC2.2}
\]

The same estimate holds for each of the two kernels. This is a genuine coupling of its entire actual path with its free path, with the correct actual marginal.

## SCC3 — Weighted maximal coupling of the two free endpoint laws

### Reference density and weighted derivative estimate without a heat-kernel theorem

At time one, the free noise endpoint is

\[
 W=\left(\int_0^1S_sds,S_1\right).
\]

Its characteristic exponent is

\[
 \Phi(\xi,\eta)=a_0c_{d,\sigma}
       \int_0^1|\eta+r\xi|^\sigma dr.
\]

The integral is a positive continuous homogeneous function of degree sigma and vanishes only at `(xi,eta)=0`. Compactness of the Euclidean unit sphere gives

\[
 \Phi(\xi,\eta)\geq c(|\xi|^2+|\eta|^2)^{\sigma/2},
\]

uniformly for `a0 in [1/2,1]`.

Split the driving velocity marks into `|w|<=1` and `|w|>1`. The latter endpoint component is compound Poisson and has finite cost moment `E c(W_big,0)<=C`: each endpoint mark is `(r w,w)`, and

\[
 c((rw,w),0)\leq |w|^\alpha+|w|^{\alpha/(1+\sigma)},
\]

whose integral against the large-mark measure is finite because alpha<sigma. Subadditivity of c bounds the cost of the finite sum by the sum of its mark costs.

The bounded-mark exponent Phi_sm is smooth. Its derivatives of order at least two are bounded by the finite integrals of the corresponding powers of the bounded endpoint marks; its first derivative is at most C|zeta|, using symmetry and the second moment. The removed large-mark exponent is bounded, so

\[
 \Phi_{\rm sm}(\zeta)\geq c|\zeta|^\sigma-C.
\]

Every derivative of `exp(-Phi_sm)` is consequently a polynomially bounded function times `exp(-c|zeta|^sigma+C)`. It is a Schwartz function, uniformly in a0. Fourier inversion gives a nonnegative Schwartz probability density q for the bounded-mark endpoint law, with uniform Schwartz seminorms. The full endpoint density is

\[
 p=q*\pi_{\rm big}.
\]

Translation subadditivity of c and the finite cost moment of pi_big therefore give the weighted derivative estimate

\[
 \int_{\mathbb R^{2d}}[1+c(z,0)]\,|\nabla p(z)|dz\leq C.
 \tag{SCC3.1}
\]

No variable-coefficient density assertion is made. The argument concerns only the additive constant reference law. The existence of the bounded-mark law follows directly from compensated small-jump Poisson approximation; its characteristic function above identifies its density.

### Explicit coupling of a density and its small translate

For a Euclidean displacement h with |h|<=1, maximally couple p(z)dz and p(z-h)dz by their common part `min(p(z),p(z-h))dz`. On the residual mass, use the independent product of the normalized residual densities. If the residual mass is zero, use the diagonal coupling. Subadditivity of the cost bounds its expectation by

\[
 \int c(z,0)|p(z)-p(z-h)|dz.
\]

The fundamental theorem of calculus and SCC3.1 give

\[
 \int c(z,0)|p(z)-p(z-h)|dz
 \leq |h|\int_0^1\int c(w+sh,0)|\nabla p(w)|dwds
 \leq C|h|.
 \tag{SCC3.2}
\]

Indeed `c(w+sh,0)<=c(w,0)+c(sh,0)`, and the second term is uniformly bounded when |h|<=1. This coupling is Borel measurable in the translation parameter; the explicit minimum, residual densities and residual-mass normalization provide such a kernel, with the zero-mass case specified separately.

### Kinetic scaling and the transport shift

The free endpoint law from `(x,v)` at time tau is the law of

\[
 (x+\tau v,v)+\delta_{\tau^{1/\sigma}}W.
\]

For initial states at D-distance r and `tau=A r^sigma`, the difference of deterministic centers is `(Delta x+tau Delta v,Delta v)`. In the normalized noise coordinates its Euclidean magnitude is at most

\[
 |h|\leq C\left(A^{-(1+\sigma)/\sigma}+A^{-1/\sigma}\right)
 \leq C' A^{-1/\sigma}.
\]

Choose A0 so this is at most one. Applying SCC3.2 and scaling the metric gives a measurable free-endpoint coupling with

\[
 \mathbb E\,c(Z_\tau^0,Z_\tau^{\prime0})
 \leq C\tau^{\alpha/\sigma} A^{-1/\sigma}
 =C A^{(\alpha-1)/\sigma}r^\alpha.
 \tag{SCC3.3}
\]

The possibly large common velocity does not affect the estimate: it is a common translation of the endpoint centers, and the cost is translation invariant.

## SCC4 — Measurable gluing, full path marginals and the exact filtration limitation

For each actual process, SCC2 defines a joint law of its actual block path and its free endpoint. Rescale time to [0,1], so the path space is the fixed standard Borel Skorokhod space. The finite-proposal recursion makes these laws Borel probability kernels in the starting state, starting time and positive block length. The kernels themselves are fixed Borel fields; no measurable parameterization of the space of all coefficient fields is required.

Disintegrate each such joint law conditional on its free endpoint. The standard regular-conditional-probability construction on standard Borel spaces can be taken jointly measurable in these parameters (for example via countable generating partitions and their conditional-probability martingale limits). Choose an arbitrary fixed path on the exceptional parameter/endpoint sections where a conditional version is not determined; these sections have zero mass for the relevant endpoint marginal.

First sample the two free endpoints from the explicit coupling in SCC3. Then, conditional on them, sample the two actual block paths independently from the respective conditional path kernels just described. Each actual marginal is exactly its original process path law. Moreover its joint marginal with its own free endpoint is exactly the coupling of SCC2. Thus the metric triangle inequality gives

\[
 \mathbb E c(Z_\tau,Z'_\tau)
 \leq\mathbb E c(Z_\tau,Z_\tau^0)
      +\mathbb E c(Z_\tau^0,Z_\tau^{\prime0})
      +\mathbb E c(Z_\tau^{\prime0},Z'_\tau).
\]

Equations SCC2.2 and SCC3.3 prove SCC1.2. This gluing also lifts the endpoint coupling to full actual path laws, as requested; it does not only couple abstract endpoints.

At a block boundary, the same Borel coupling kernel can be selected as a function of the two current states and absolute time. Conditional on the full past of completed blocks, each next marginal block has the prescribed actual process law from its own state. This is the restart property supplied by the construction.

**Filtration limitation.** The coupling generally conditions on endpoint information and need not be coadapted within a block. It does not imply that either marginal is a martingale relative to the joint within-block filtration. A subsequent localized proof may use conditional Dynkin identities at block starts and each marginal's own stopping functional, and may bound failure events using the correct marginal path laws. It may not silently apply optional stopping at an arbitrary stopping time of the joint within-block filtration. The main Holder candidate must handle that localization and iteration interface explicitly.

## Exact conclusion

This proves the reviewed one-block contraction for arbitrary radial kernels at sufficiently small contrast, uniformly in their microscopic cutoff. It is compatible with the earlier failure of a linear Sobolev graph-norm perturbation estimate: the mechanism uses an unbounded concave metric and coupling of probability laws rather than an operator-norm absorption. The construction supplies neither the shrinking-block argument, its accumulation-time limit, boundary localization, essential-source comparison, nor the final Holder estimate; those are separately proved and reviewed in `small_contrast_holder.md`.
