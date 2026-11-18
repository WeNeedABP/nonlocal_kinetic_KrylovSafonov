# Independent audit of BCP30 v1

**Audit identifier:** COM-BCP30-A1, 18 November 2026.

**Frozen subject:** “All-order potential control after a genuine broad first mark,” BCP30 v1, exact Git blob **`bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`**. The complete blob was fetched and read; this content identifier fixes the audited bytes independently of its eventual repository path.

**Conclusion:** **NO_GAP_FOUND** in the auxiliary theorem as stated. The proof supplies a positive spatial Riesz-potential exponent for actual normalized broad first-mark cohorts at every fixed order and contrast. For `d=1` this exponent exceeds `d-1`. It does not establish a same-time common component, spatial absolute continuity, or the unrestricted target Hölder estimate.

This was a direct reconstruction of the complete frozen argument. No numerical experiment, formal verification, or audit of a different version is claimed.

## 1. Exact scope retained

The audited law satisfies `X'=V` and has original predictable compensator

\[
 q_s(\omega,w)|w|^{-d-\sigma}\,dw\,ds,\qquad
 \lambda\le q_s\le\Lambda,\quad q_s(w)=q_s(-w),
\]

zero continuous velocity martingale part and zero drift under symmetric truncation. The row may depend on the full preceding history. No sender-receiver symmetry, Markov family, deterministic coefficient regularity, or independent stable additive future is used.

All constants in this audit may depend on the fixed tuple `(d,sigma,lambda,Lambda)`. In particular they may deteriorate at either endpoint of `0<sigma<2`. The two-scale estimate is for every deterministic buffered terminal time, after conditioning on a genuinely selected first mark.

## 2. Reconstruction of the universal barrier

Choose `d<beta<d+sigma` and put

\[
 P(z)=(1+|z|^2)^{-\beta/2}.
\]

For the physical paired generator,

\[
 L_kP(z)=\frac12\int
 [P(z+w)+P(z-w)-2P(z)]k(w)|w|^{-d-\sigma}\,dw,
\]

the negative value at the origin is uniform over admissible rows. Indeed every paired increment there is nonpositive, and an annulus bounded away from zero contributes a fixed strictly negative amount using the lower bound on `k`.

This negativity persists on one fixed ball uniformly over all rows. To justify the uniform continuity claim without differentiating `k`, split at a small mark radius. On the inner portion, the paired second-difference formula bounds the integral by a uniform Hessian modulus times the integrable weight `|w|^{2-d-sigma}`. On the outer portion, boundedness and uniform continuity of `P` supply dominated convergence. These estimates depend only on the two kernel bounds.

For `R=|z|>=2`, the inner region `|w|<R/2` contributes at most `C R^{-beta-sigma}`, by the Hessian bound on the annulus containing the segment between `z-w` and `z+w`. On `|w|>=R/2`, discard the negative sender term and bound the two arrivals by

\[
 C R^{-d-\sigma}\int_{\mathbb R^d}P(y)\,dy.
\]

The last integral is finite because `beta>d`. Since `beta<d+sigma`, division by `P(z)` leaves a bounded quantity. The compact region has the same conclusion by the bounded paired test estimate. Thus `L_kP<=C P` globally, uniformly in the row.

Let `r_0>0` be a radius of uniform negativity. On its complement,

\[
 -z\cdot\nabla P/P=\beta |z|^2/(1+|z|^2)\ge a_0>0.
\]

First require `kappa<=a_0/2` and choose `A` large enough that the negative radial-dilation term dominates `C P` outside the ball. Then decrease `kappa>0`, also below `d`, so that `A kappa P/sigma` is absorbed by the fixed negative generator bound inside the ball. The term `z dot grad P` there is nonpositive and causes no loss. Therefore

\[
 L_kP+\frac A\sigma(\kappa P+z\cdot\nabla P)\le0.
\]

The order of choosing `A` and `kappa` is valid. There is no hidden small-order or small-contrast requirement.

## 3. Exact forecast drift and random birth

Fix terminal time `t` and center `y`. The forecast

\[
 F_s=X_s+(t-s)V_s-y
\]

has exactly cancelled transport. Its marks are `(t-s)w`. Scaling physical marks and then the test argument preserves the two bounds and evenness of the rescaled multiplier; the scalar rate factor is `(t-s)^sigma R_s^{-sigma}`.

With

\[
 R_s^\sigma=\rho^\sigma+
 A\int_s^t(t-l)^\sigma\,dl,
\]

one has

\[
 R_s'/R_s=-\frac A\sigma(t-s)^\sigma R_s^{-\sigma}.
\]

Consequently the predictable drift of `R_s^{-kappa}P(F_s/R_s)` is exactly

\[
 (t-s)^\sigma R_s^{-\kappa-\sigma}
 \left[L_{\widetilde q_s}P+
       \frac A\sigma(\kappa P+z\cdot\nabla P)\right],
\]

and is nonpositive. The sign of the time derivative in the subject is correct.

The positive floor `rho` makes the test, its needed derivatives, and its relevant generator integrals bounded on the finite interval. Thus the local supermartingale gives the required genuine supermartingale inequality by localization and boundedness. At the terminal time, it is at least `P(1)rho^{-kappa}` on the target ball. This gives the displayed conditional estimate (5).

A random birth time does not randomize the terminal clock: `t` remains fixed, and the same deterministic time-dependent test is sampled at a bounded genuine stopping time `a<t`. Optional sampling therefore gives the conditional statement at `a`. A center measurable at that stopping history can be treated by simple measurable centers and continuity (or by conditioning first); the actual application uses deterministic centers. The proof does not reset a physical clock or assign a selected future a new compensator.

## 4. First-mark normalization is an actual-law identity

The small structural `h` is chosen using the original maximal estimate at a fixed velocity radius. Before the first selected tag, the gate contains only histories with source velocity in a fixed compact set. For `U` sufficiently large, the proposed postvelocity intensity

\[
 b\lambda U^{-d-\sigma}g(u/U)\,du\,dr
\]

is dominated by the original landing density. A selected channel may be asymmetric: marking an original jump does not require the selected channel itself to inherit evenness.

The full quiet event implies no selected tag occurred because every tagged postvelocity lies outside the quiet velocity range. Hence the predictable gate probability `p_i(r)` is bounded below by the full quiet probability. Independent acceptance with probability `p_*/p_i(r)` is legitimate and is measurable at the first tagged receipt.

First-point compensation then yields exactly

\[
 m_U=p_*b\lambda |J|U^{-\sigma}.
\]

For an arbitrary nonnegative prehistory test, the `u` dependence factors as `g(u/U)du`. Thus, after normalization, `W=u/U` is independent of the joint accepted birth time and prehistory; the latter is reweighted in the expected way. The accepted time has uniform law on `J`. None of these conclusions requires the prehistory distribution itself to be independent of time.

An accepted experiment ends at that first tag. Its later process follows the original conditional law. A rejected acceptance coin does not cause a hidden second search in this theorem.

## 5. Two-scale estimate and layer cake

At each accepted birth and each fixed buffered terminal time, the coefficient `(t-r)/h` multiplying `W` is bounded above and below. The exact birth forecast therefore has a conditional density bounded by `C(hU)^{-d}` in physical space, uniformly in the preceding position.

Apply the conditional forecast estimate before integrating the receiving velocity. Its integrable initial factor gives

\[
 E\,P\!\left(\frac{X_r+(t-r)u-y_{\rm ph}}{R_r}\right)
 \le C\min\{1,(R_r/(hU))^d\}.
\]

Dependence of `R_r` on the birth time is harmless because that time is buffered and is conditioned upon when this integration is performed.

Writing `epsilon_U=h^{1/sigma}/U` and using `rho=hUr` gives

\[
 \mu_{U,t}(B_r(y))
 \le C(r/q_r)^\kappa\min(1,q_r^d),
 \qquad q_r=(r^\sigma+\varepsilon_U^\sigma)^{1/\sigma}
\]

up to fixed comparison constants. Since `kappa<d` and `q_r` is comparable to `max(r,epsilon_U)`, this implies

\[
 \mu_{U,t}(B_r(y))\le
 \begin{cases}
 C\varepsilon_U^{d-\kappa}r^\kappa,&r\le\varepsilon_U,\\
 Cr^d,&\varepsilon_U\le r\le1.
 \end{cases}
\]

For `0<gamma<kappa` the small-scale layer-cake integral equals at most

\[
 \frac{C\gamma}{\kappa-\gamma}
 \varepsilon_U^{d-\gamma}.
\]

The intermediate-scale contribution is at most `C gamma/(d-gamma)`; the exterior contribution is at most one. Hence the claimed uniform potential bound follows at the **evolved actual terminal position**, without replacing it by its free forecast.

The original conditional maximal estimate also gives the actual/forecast proximity claim. After integrating the true future velocity difference over time and dividing by `hU`, its quiet event yields distance at most `delta`. This estimate is never applied to a future-conditioned intensity.

## 6. Rejection inheritance and the precise limitation

If `nu_t<=mu_{U,t}` is a positive terminal submeasure selected by any event, including a future gate or a subsequent accept/reject experiment, then both displayed ball bounds and the potential bound remain valid for `nu_t` **without normalization**. This follows from positivity and needs no compensator statement for the selected population.

If its mass is `delta>0`, normalizing gives

\[
 \sup_y\int |z-y|^{-\gamma}\frac{\nu_t(dz)}{\delta}
 \le C_\gamma/\delta,
\]

and, for its normalized self-energy, the stronger consequence

\[
 I_\gamma(\nu_t/\delta)\le C_\gamma/\delta
\]

follows by integrating the unnormalized pointwise potential bound against `nu_t`. One must not retain a mass-independent normalized constant after repeated rejection.

This inheritance is useful for the RSC30 ledger, but by itself does not give a lower overlap or any decay of actual unmatched mass. Upper concentration and energy estimates allow the two survivor measures to occupy disjoint regions or carry different fine measurable subsets. A new conditional communication estimate remains necessary.

## 7. Audited status

The auxiliary BCP30 theorem is supported at its frozen version. It is valid for arbitrary fixed order and contrast in every dimension. Its useful `gamma>d-1` consequence is established in dimension one; the displayed construction supplies no quantitative lower bound forcing `kappa>d-1` in higher dimension.

No claim of spatial density, exact same-clock agreement, or full target resolution is supported by this audit. The birth mass `m_U` and survivor mass `delta` must both remain visible when passing from an original unnormalized native budget to a normalized cohort statement.
