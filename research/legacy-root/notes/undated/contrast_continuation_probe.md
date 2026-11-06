# Why the present small-contrast coupling does not yet continue to arbitrary contrast

**Status: CHECKED algebraic/method obstruction by the author.** The current small-contrast argument is treated here only through its displayed one-block inequality, regardless of the eventual audit verdict on that partial theorem. This file does not assert that continuation is impossible. It identifies the additional estimate needed and shows why neither the existing Holder conclusion nor cutoff path comparison supplies it.

Write `sigma=2s`. The cost is `c=d_*^gamma`, where
\[
d_*((x,v),(x',v'))=|v-v'|+|x-x'|^{1/(1+\sigma)},
\qquad0<\gamma<\min(1,\sigma).
\]

## CC1 — Exact contrast threshold furnished by the additive-reference estimate

SH2 in `small_contrast_holder.md` compares each actual process to an additive stable process and gives, over `tau=A r^sigma`,
\[
\mathbb E c(Z'_1,Z'_2)
\le\left[C_0 A^{-(1-\gamma)/\sigma}
+C_1\varepsilon^{\gamma/[\sigma(1+\sigma)]}
 A^{\gamma/\sigma}\right]r^\gamma.
\tag{CC1.1}
\]
Here the full coefficient interval is `[1-epsilon,1+epsilon]`, with `epsilon<=1/2`, and `C_0,C_1` depend on the fixed `d,sigma,gamma`, not on the microscopic cutoff. Take the constants at least one and enlarge `C_0`, if necessary, so that the following value of `A` also exceeds any fixed lower threshold `A_0` needed in the free-reference translation estimate. A sufficient explicit choice for contraction by one half is
\[
A=(4C_0)^{\sigma/(1-\gamma)},\qquad
\varepsilon\le\varepsilon_\gamma
:=(4C_1)^{-\sigma(1+\sigma)/\gamma}
\cdot(4C_0)^{-\sigma(1+\sigma)/(1-\gamma)}.
\tag{CC1.2}
\]
In particular this method does not enlarge its contrast range by sending the cost exponent to zero: even if the constants remained bounded, its first factor would decrease exponentially in `1/gamma`. Since `C_1>=1`, `epsilon_gamma<=4^(-sigma(1+sigma)/gamma)` independently of any further constant growth. The final Euclidean exponent in the candidate theorem is `gamma/(1+sigma)`.

For an interval `[lambda,Lambda]`, the smallest relative width around **any scalar additive reference** `a_0>0` is exactly
\[
\inf_{a_0>0}\max\left\{\left|\frac\lambda{a_0}-1\right|,
\left|\frac\Lambda{a_0}-1\right|\right\}
=\frac{\Lambda-\lambda}{\Lambda+\lambda},
\tag{CC1.3}
\]
attained at `a_0=(lambda+Lambda)/2`. On `a_0 in [lambda,Lambda]`, one deviation decreases and the other increases, so their equality gives the minimum; outside that interval moving toward it improves both relevant deviations. Repeatedly re-centering at another scalar therefore cannot cover a larger total contrast than the threshold already allowed by (CC1.2).

## CC2 — A variable controlled reference loses the path comparison used in SH2

Let `k_0(z,w)` be a previously controlled variable kernel and perturb it by a small coefficient `eta b(z,w)`. If two processes are driven by the same proposals, their reference acceptances are evaluated at their **different current states**. The unmatched reference intensity includes
\[
|k_0(Z_t,w)-k_0(\widetilde Z_t,w)|\,\nu(dw),
\qquad \nu(dw)=|w|^{-d-\sigma}dw,
\tag{CC2.1}
\]
not merely `eta nu`. There is no base-variable modulus in the target to bound (CC2.1). For example, the admissible even field
\[
k_0(x,v,w)=a_0+\kappa\,\mathbf1_{\{v_1>0\}}
\]
has an order-`kappa` acceptance difference at arbitrarily close states on opposite sides of `v_1=0`, for every increment. This is an instantaneous obstruction to the claimed residual-only path estimate, not a failure of the actual semigroup's regularity. The additive reference in SH2 avoids (CC2.1) because it has no state dependence.

Nor does a cutoff likelihood comparison fix this uniformly. Already for two additive coefficients `a` and `a+eta`, their Poisson jump records on `delta<|w|<1` have Hellinger affinity
\[
\operatorname{Aff}_\delta
=\exp\left[-\frac T2
 (\sqrt{a+\eta}-\sqrt a)^2
 \frac{|S^{d-1}|}{\sigma}(\delta^{-\sigma}-1)\right].
\tag{CC2.2}
\]
This follows by multiplying the elementary Poisson affinities over disjoint mark cells and taking refining partitions, or directly from the exponential Poisson generating formula. For fixed `eta>0`, the affinity tends to zero as `delta` decreases to zero. Since overlap of two probability densities is at most their affinity, their jump-record total variation tends to its maximal value one. Thus this path-law comparison cannot give a cutoff-uniform small perturbation estimate. It does not refute endpoint Wasserstein stability; additive kernels themselves are an example where that stability survives despite (CC2.2).

## CC3 — An existing Holder estimate is below the perturbation operator's order

Suppose the available conclusion controls a velocity `C^gamma` norm with `gamma<sigma`, as in SH. A perturbation `R_b` with coefficient size at most `eta` obeys the formal bound
\[
|R_b\phi|\le\frac\eta2\int|\delta_w^2\phi|\nu(dw).
\]
The Holder estimate gives an integrand bounded only by `C[phi]_(C^gamma)|w|^gamma`, and the radial integral near zero is
\[
\int_0^1r^{\gamma-\sigma-1}dr=\infty.
\tag{CC3.1}
\]
This failure is exact, not only a divergent upper bound. The bounded smooth functions
\[
\phi_n(v)=n^{-\gamma}\cos(nv_1)
\]
have uniformly bounded velocity `C^gamma` norms, whereas for the constant coefficient perturbation `R=eta L_0`,
\[
|R\phi_n(0)|=\eta c_{d,\sigma}n^{\sigma-\gamma}\longrightarrow\infty,
\qquad
c_{d,\sigma}=\int(1-\cos w_1)|w|^{-d-\sigma}dw>0.
\tag{CC3.2}
\]
Consequently writing the new equation as the old equation with source `h+R_b f` cannot be closed using the already obtained Holder norm alone. A reference graph norm does not automatically repair the more general radial perturbation: `small_contrast_probe.md`, SC1–SC4, separately supplies the exact failure of the proposed finite-`p` graph-norm absorption estimate even at an additive reference. None of these observations rules out a different nonlinear perturbation method.

## CC4 — The quantitative continuation premise that would suffice

For precision, suppose an old class has a **cross-kernel** one-block contraction with parameters `(gamma_R,A_R,theta_R)`, `theta_R<1`, and suppose a new, separately proved coefficient-stability estimate supplies
\[
W_{d_*^{\gamma_R}}(P_{k+\eta b}^{\tau}(z),P_k^\tau(z))
\le S_R\eta^{\beta_R}\tau^{\gamma_R/\sigma}
\tag{CC4.1}
\]
for every old kernel, every permitted perturbation, all starts/times and all microscopic cutoffs, with `beta_R>0`. Then gluing gives a new contraction coefficient at most
\[
\theta_R+2S_R\eta^{\beta_R}A_R^{\gamma_R/\sigma}.
\]
In particular a valid next step would be
\[
\eta\le\left[\frac{1-\theta_R}
 {4S_RA_R^{\gamma_R/\sigma}}\right]^{1/\beta_R},
\tag{CC4.2}
\]
which preserves a strict contraction and the same cost exponent for that step. Finite coverage of every prescribed finite contrast interval would follow from uniform positive lower bounds on these allowable steps and on the retained exponent over that interval. An openness assertion with uncontrolled degeneration of `S_R,A_R,beta_R,theta_R,gamma_R` would not supply this coverage.

Even granting (CC4.1) with fixed `S,A,gamma` and `0<beta<=1`, simply repeating the same triangle-inequality certificate spends a finite contraction budget:
\[
\theta_N\le\theta_0+2SA^{\gamma/\sigma}
 \sum_{j=1}^N\eta_j^\beta.
\tag{CC4.3}
\]
For this upper bound to certify `theta_N<1`, its permitted total perturbation length obeys
\[
\sum_j\eta_j\le
\left[\frac{1-\theta_0}{2SA^{\gamma/\sigma}}\right]^{1/\beta},
\]
because `(sum eta_j)^beta<=sum eta_j^beta`. Equal subdivision of a fixed total change `Delta` costs `Delta^beta N^(1-beta)` in (CC4.3), so it does not enlarge the certified contrast range. This concerns this literal certificate, not the actual optimal contraction. A successful continuation must also replenish the contraction margin by a new quantitative estimate or change the cost/duration with controlled constants.

Neither (CC4.1) for a variable measurable reference nor the required quantitative parameter control follows from the current small-contrast theorem. In addition, a regularity theorem for one fixed kernel's backward solutions is not by itself the cross-kernel endpoint contraction assumed in CC4: it compares starts under one evolution, not two different evolution laws. The current proof's usable reference remains additive. Therefore the proposed continuation to arbitrary finite `Lambda/lambda` is **not closed**; the precise new obligation is (CC4.1), with enough quantitative uniformity to keep (CC4.2) and the exponent positive along the desired finite interval.

## CC5 — Fixed one-block parameters cannot cover all contrasts, even for additive kernels

There is also an exact lower bound on the stronger cross-kernel coupling property itself. Let `S` be the unit-time isotropic stable random vector with Levy measure `nu`, and put `m_gamma=E|S|^gamma`, finite and positive since `0<gamma<sigma`. Consider two additive kinetic kernels `a nu` and `b nu`, `0<a<b`, with the same initial velocity zero and different initial positions. Their velocity endpoint moments differ by
\[
m_\gamma\tau^{\gamma/\sigma}
 (b^{\gamma/\sigma}-a^{\gamma/\sigma}).
\]
The test `phi(x,v)=|v|^gamma` is 1-Lipschitz for the cost `c=d_*^gamma`, because
\[
\big||v|^\gamma-|v'|^\gamma\big|
\le|v-v'|^\gamma\le d_*((x,v),(x',v'))^\gamma.
\]
Integrating this inequality against any coupling, without requiring an optimal coupling theorem, yields
\[
W_c(P_a^\tau(z_1),P_b^\tau(z_2))
\ge m_\gamma\tau^{\gamma/\sigma}
 (b^{\gamma/\sigma}-a^{\gamma/\sigma}).
\tag{CC5.1}
\]
If the initial distance is `r=d_*(z_1,z_2)` and `tau=A r^sigma`, a contraction coefficient `theta<1` therefore requires
\[
m_\gamma A^{\gamma/\sigma}
 (b^{\gamma/\sigma}-a^{\gamma/\sigma})\le\theta.
\tag{CC5.2}
\]
For normalized `a=1`, this excludes all
\[
b>\left(1+\frac\theta{m_\gamma A^{\gamma/\sigma}}\right)^{\sigma/\gamma}
\]
at fixed `(gamma,A,theta)`. Thus the current universal cross-kernel block cannot retain those same parameters through arbitrarily large contrast. Allowing the exponent, duration and contraction strength to change is not ruled out: for fixed finite `b/a`, the difference of powers in (CC5.2) tends to zero as `gamma` tends to zero. This is a restricted obstruction to unchanged coupling parameters, not to all possible exponents and not to Holder regularity itself.
