# The low-variance bridge: an actual two-copy bound and a finite-moment obstruction

Written by `finite_time_audit`, 2026-10-23. This note investigates the remaining interface in MI2. It contains new, self-checked auxiliary calculations; independent review is pending. It does not prove projected spacetime uniform integrability or the target backward Hölder estimate.

The outcome is limited but concrete. Existing stopped jump diffusions have a quantitative two-copy spatial correlation bound, which excludes spatial atoms for almost every time. Conversely, every fixed finite polynomial moment hierarchy, including the exact positive variance production from a constant truncated stable operator, admits a local positive measure with a surviving monokinetic spatial atom. That example is not a solution of the kinetic equation. It identifies why a finite-moment argument cannot discard the rest of that equation.

## MB0 — Scope and provenance

The procedure and exact target are those in the following workspace files. These are Git blob hashes computed with `git hash-object --no-filters`; they identify the actual input bytes, not a confidence label.

| Input | Hash read for this note |
|---|---|
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` |
| `checkpoint.md` | `c688efafd1814c5dddb0b529bdcbe61b72f530fe` |
| `moment_interaction.md` | `eac872ed9584705971170a3f79db6be08550a871` |
| `moment_audit.md` | `4acc3cc8581236d2474ca95d9fbc960b3c6d091a` |
| `averaging_probe.md` | `4f11e8a0970433da58810c17ad0a5ed2713cc84f` |
| `velocity_slab.md` | `3f65b913c359299715b94c7002dc9d2f8d9a5619` |
| `projected_source_probe.md` | `77aa986bc3d0813ed1aed8c16b398826d2948ba2` |
| `relative_variance.md` | `eaa5e152066349c65b8db434003c1610d70553cd` |

The last file was read as context, not independently audited here. MB1 uses the already audited VS3 slab estimate and the written AP1 primitive calculation, reproduced at the needed interface below. MB2–MB4 are direct calculations and introduce no external theorem. Set \(\sigma=2s\in(0,2)\), and work in one spatial and one velocity dimension throughout.

## MB1 — Actual diffusion excludes spatial atoms without a regular moving center

### Assumptions

An actual process \((X,V)\) is given. The velocity is a càdlàg pure-jump semimartingale, has zero continuous local-martingale covariance, and has zero compensated velocity drift under the symmetric truncation convention. Its predictable jump compensator has a density \(k_t(w)\,dw\,dt\), with
\[
k_t(w)=k_t(-w),\qquad
\lambda |w|^{-1-\sigma}\le k_t(w)\le\Lambda |w|^{-1-\sigma}.
\tag{MB1.1}
\]
The kernel may depend measurably on the entire current state; predictable dependence is sufficient for the calculation. The position satisfies \(dX_t=V_tdt\). Stop or kill at a stopping time \(\tau\le T\), with \(|V_{t-}|\le R\) before stopping and bounded initial velocity. The compensator bounds are required only before stopping. The process and the usual bounded-test stopped Dynkin formula are hypotheses, not constructed here.

Let
\[
\rho_t(B)=\mathbb P(t<\tau,\ X_t\in B)
\]
be its killed spatial marginal. Take two independent copies, with the same initial law and same killing rule. Their stopping times are \(\tau_1,\tau_2\); put \(\tau_* =\tau_1\wedge\tau_2\), \(Y=X^1-X^2\), and \(W=V^1-V^2\).

On the product probability space the independent compensators have no common jump times, up to an evanescent set. The compensator of \(W\), before \(\tau_*\), is
\[
\widehat k_t(w)=k^1_t(w)+k^2_t(-w).
\tag{MB1.2}
\]
It is even and lies between \(2\lambda |w|^{-1-\sigma}\) and \(2\Lambda |w|^{-1-\sigma}\). Its compensated drift and continuous covariance are zero. Also \(dY=Wdt\) and \(|W_{t-}|\le2R\) before stopping. The difference need not be Markov. The barrier and primitive tests use only its displayed semimartingale characteristics.

The capped VS3 barrier therefore gives some \(\kappa>0\) and \(C_S<\infty\), depending only on the displayed parameters, such that
\[
\mathbb E\int_0^{\tau_*}\mathbf1_{\{|W_t|<r\}}dt
\le C_S r^\kappa,\qquad 0<r\le1.
\tag{MB1.3}
\]
The terminal value of that barrier is bounded, so no overshoot moment is needed. The use of \(W_t\) instead of \(W_{t-}\) is immaterial in a \(dt\)-integral.

### The primitive calculation for the difference

Take a smooth \(0\le b\le1\), supported on a set of finite length, write \(h=\int b\), and define
\[
H(y)=\int_{-\infty}^y b(z)dz,\qquad
g_r(w)=\frac{\chi(w/r)}w,
\]
where \(\chi\) is smooth, zero on \([-1,1]\), and one outside \((-2,2)\). Then
\[
0\le H\le h,\quad \|g_r\|_\infty\le Cr^{-1},\quad
\|\widehat L_tg_r\|_\infty\le C\Lambda r^{-1-\sigma},
\quad w g_r(w)=\chi(w/r).
\]
The collision estimate follows by splitting the centered second-difference integral at \(|w|=r\). Applying the stopped Dynkin formula to \(H(Y)g_r(W)\) gives
\[
\mathbb E\int_0^{\tau_*} b(Y_t)\chi(W_t/r)dt
\le Ch\big(r^{-1}+T\Lambda r^{-1-\sigma}\big).
\]
The omitted part is bounded by (MB1.3) at width \(2r\). Thus
\[
\mathbb E\int_0^{\tau_*}b(Y_t)dt
\le C\big(r^\kappa+h r^{-1-\sigma}\big).
\tag{MB1.4}
\]
Bounded values and derivatives justify the noncompact test by the same cutoff and dominated-convergence argument as AP1; bounded pre-stop \(W\) makes the transport cutoff especially harmless. Approximation and outer regularity extend the optimized estimate to all Borel spatial sets \(A\) of length at most one:
\[
\mathbb E\int_0^{\tau_*}\mathbf1_A(Y_t)dt
\le C|A|^\eta,
\qquad \eta=\frac\kappa{\kappa+1+\sigma}>0.
\tag{MB1.5}
\]

Independence, including independent killing, now yields the quantitative correlation estimate
\[
\int_0^T\iint\mathbf1_{\{|x-y|<\delta\}}
                 \rho_t(dx)\rho_t(dy)dt
\le C\delta^\eta,\qquad 0<\delta\le\tfrac12.
\tag{MB1.6}
\]
Letting \(\delta\downarrow0\) and using continuity from above of these finite measures gives
\[
\int_0^T\sum_{x\in\mathbb R}\rho_t(\{x\})^2dt=0.
\tag{MB1.7}
\]
The sum is over the countable collection of atoms of each finite measure. Consequently \(\rho_t\) has no spatial atoms for almost every \(t\). In particular, the spacetime projected measure vanishes on every Borel graph \(x=a(t)\), even with merely measurable \(a\), and on every countable union of such graphs. This conclusion does not assume any regularity or Burgers equation for a conditional velocity mean.

For a nonnegative smooth mollifier \(\varphi_\delta\) supported in \([-\delta,\delta]\), (MB1.6) also gives
\[
\int_0^T\|\rho_t*\varphi_\delta\|_{L^2_x}^2dt
\le C\delta^{\eta-1}.
\tag{MB1.8}
\]
Indeed \(\varphi_\delta*\check\varphi_\delta\le C\delta^{-1}
\mathbf1_{[-2\delta,2\delta]}\). The right side diverges as \(\delta\downarrow0\), so this is not an \(L^2\) bound on the projected marginal.

### Exact limitation

The AP2 free Cantor fan has \(\rho_t=(v\mapsto tv)_\#\zeta\), for \(1\le t\le2\), and
\[
\iint\mathbf1_{\{|x-y|<\delta\}}\rho_t(dx)\rho_t(dy)
\le C\delta^{\kappa_0},\qquad \kappa_0=\log2/\log3.
\]
This follows directly from the Cantor interval bound, conditioning on one copy. Its spacetime marginal is singular and nonatomic on every time slice. Thus a correlation bound of the form (MB1.6), taken by itself, still permits singular continuous concentration. The fan is not a diffusion example; it is a counterexample only to discarding the kinetic equation after obtaining this correlation estimate.

## MB2 — Positive variance production does not close the first three moments

This explicit local example is stationary in time. Let \(I=(-1,1)\), let \(H=\mathbf1_{(0,\infty)}\), and set
\[
s(x)=\frac{x+H(x)}4.
\]
For \(x\in I\), let \(\pi_x\) be the probability measure on velocities \(-2,-1,1,2\), with weights respectively
\[
\frac14-\frac{s(x)}{12},\quad
\frac14+\frac{s(x)}6,\quad
\frac14-\frac{s(x)}6,\quad
\frac14+\frac{s(x)}{12}.
\tag{MB2.1}
\]
All weights are at least \(1/6\). Direct computation gives
\[
\int v\,d\pi_x=0,\qquad
\int v^2d\pi_x=\frac52,\qquad
\int v^3d\pi_x=s(x).
\]
Define the positive local kinetic measure
\[
\mu_t(dx,dv)=\mathbf1_I(x)dx\,\pi_x(dv)
                     +\delta_0(dx)\delta_0(dv).
\tag{MB2.2}
\]
Inside \((0,T)\times I\), its moments are
\[
m=dx+\delta_0,
\quad j=0,
\quad q=\tfrac52dx,
\quad r_3=s(x)dx.
\]
They satisfy, as distributions in this open cylinder,
\[
\partial_tm+\partial_xj=0,\qquad
\partial_tj+\partial_xq=0,\qquad
\partial_tq+\partial_xr_3=\tfrac14m.
\tag{MB2.3}
\]
The last identity is precisely positive variance production proportional to mass, including the singular mass. It has the exact production constant of the even truncated stable generator
\[
L\phi(v)=\operatorname{PV}\int_{|w|\le1}
 [\phi(v+w)-\phi(v)]\frac{2-\sigma}{8}|w|^{-1-\sigma}dw,
\tag{MB2.4}
\]
since \(L1=Lv=0\) and \(L(v^2)=1/4\). This operator has a strictly positive stable lower bound on every allowed small jump. It is used only for the finite-moment diagnostic and is not asserted to satisfy the full target lower bound for large jumps.

The singular component of (MB2.2) is monokinetic, with zero conditional variance, whereas the absolutely continuous background has conditional variance \(5/2\). The positive atom in the variance-production measure is supplied by the jump of the *absolutely continuous third-moment flux* \(s(x)dx\). Therefore one cannot restrict the distributional moment equation to the singular component and conclude that its production vanishes. Differentiation does not commute with the Lebesgue decomposition in that fashion.

This is emphatically not an actual kinetic solution. Choose a nonzero nonnegative smooth velocity test supported, for example, in \((1/5,3/10)\), disjoint from all five velocity atoms. The transport pairing vanishes, whereas \(L\phi(0)>0\); all other collision contributions are nonnegative as well because \(\phi\) is zero at the occupied velocities. A nonnegative spatial cutoff near zero detects the failure of the full kinetic equation immediately.

## MB3 — The same obstruction persists for every fixed finite moment hierarchy

Fix \(N\ge2\), \(\sigma\in(0,2)\), and \(c>0\). Consider the constant truncated stable operator with jump density
\[
k(w)=c|w|^{-1-\sigma}\mathbf1_{\{|w|\le1\}}.
\]
For an even integer \(\ell\ge2\), write
\[
a_\ell=\int_{|w|\le1}w^\ell k(w)dw=\frac{2c}{\ell-\sigma}.
\]
Symmetric cancellation gives, for every polynomial degree \(k\le N\),
\[
L(v^k)=\sum_{\substack{2\le\ell\le k\\\ell\ {\rm even}}}
          {k\choose\ell}a_\ell v^{k-\ell}.
\tag{MB3.1}
\]
All these centered integrals are finite, including when \(\sigma\ge1\).

Choose \(N+2\) distinct nonzero velocities \(\xi_0,\ldots,\xi_{N+1}\) in a fixed bounded interval and strictly positive weights \(\omega_j\) summing to one. Put \(b_k=\sum_j\omega_j\xi_j^k\). The Vandermonde map from the weights to moments of degrees \(0,\ldots,N+1\) is invertible. Consequently every sufficiently small perturbation of \((b_0,\ldots,b_{N+1})\) is represented by strictly positive weights at these same nodes.

We construct moment densities on \((-h,h)\). Let \(F_0=1\), \(F_1=b_1\), \(F_2=b_2\). For \(2\le k\le N\), define recursively
\[
\begin{aligned}
F_{k+1}(x)={}&b_{k+1}
 +\int_0^x\sum_{\substack{2\le\ell\le k\\\ell\ {\rm even}}}
            {k\choose\ell}a_\ell F_{k-\ell}(y)dy\\
 &+A\,\mathbf1_{\{k\ {\rm even}\}}a_kH(x).
\end{aligned}
\tag{MB3.2}
\]
Here \(A>0\) will be the atom's mass. The recursion is triangular: it uses only already defined lower-degree functions. For this fixed finite \(N\), all \(F_k\) converge uniformly to \(b_k\) on \((-h,h)\) as \(A,h\downarrow0\). This follows by induction from (MB3.2); each jump is \(O(A)\), and each integral is bounded by \(h\) times a uniformly bounded lower-degree expression.

Choose \(A,h>0\) sufficiently small that the inverse Vandermonde weights \(w_j(x)\), determined by
\[
\sum_jw_j(x)\xi_j^k=F_k(x),\qquad 0\le k\le N+1,
\]
are all strictly positive. They are Borel, piecewise smooth, and sum to one. Define the stationary positive measure
\[
\mu_t(dx,dv)=dx\sum_jw_j(x)\delta_{\xi_j}(dv)
                         +A\delta_0(dx)\delta_0(dv)
\tag{MB3.3}
\]
on the open local cylinder. Its moment measures are
\[
M_0=dx+A\delta_0,\qquad M_k=F_k(x)dx\quad(k\ge1).
\]
Differentiating (MB3.2), and using that the atom contributes to the right side only when \(k-\ell=0\), proves exactly
\[
\partial_tM_k+\partial_xM_{k+1}
 =\sum_{\substack{2\le\ell\le k\\\ell\ {\rm even}}}
       {k\choose\ell}a_\ell M_{k-\ell},
\qquad 0\le k\le N.
\tag{MB3.4}
\]
For \(k=0,1\) the sum is empty. These are precisely the moment equations obtained from the specified jump generator for every polynomial test of degree at most \(N\). In particular, they include source-free mass and momentum balances and strictly positive second-moment production.

Nevertheless the projected marginal retains the atom of mass \(A\). As in MB2, the full kinetic equation fails: take a nonnegative smooth velocity test supported in a small interval within \((-1,1)\) that avoids zero and all the finitely many nodes. Its transport pairing is zero while its collision pairing with the atom is strictly positive. No claim is made that the parameters \(A,h\) or the positivity margin remain uniform as \(N\to\infty\).

Thus adding any fixed finite number of polynomial moments, even with their *exact* collision sources, does not by itself remove the central gap. A successful argument must use further kinetic information, a uniform infinite-hierarchy estimate, or a genuinely additional structural constraint. This construction does not refute such an argument.

## MB4 — Why mollifying the conditional center does not yet repair the bridge

For smooth positive moments satisfying the mass and momentum equations with sources, put
\[
u_\varepsilon=j_\varepsilon/m_\varepsilon,
\qquad p_\varepsilon=q_\varepsilon-j_\varepsilon^2/m_\varepsilon.
\]
Direct substitution gives
\[
m_\varepsilon(\partial_tu_\varepsilon
          +u_\varepsilon\partial_xu_\varepsilon)
 =g_{1,\varepsilon}-u_\varepsilon g_{0,\varepsilon}
          -\partial_xp_\varepsilon.
\tag{MB4.1}
\]
MI2 bounds \(\int m_\varepsilon p_\varepsilon\), but gives no bound on \(\partial_xp_\varepsilon\), on the division by \(m_\varepsilon\), or on the spatial derivative of \(u_\varepsilon\). Moreover \(p_\varepsilon\) contains both the true conditional variance and the variance of the mean velocities mixed by the spacetime convolution. The latter term need not vanish merely because the original singular fibers are monokinetic.

The PS3a moving-center estimate uses the Burgers identity and a controlled \(\|\partial_xu\|_\infty\). Replacing its center by \(u_\varepsilon\) introduces precisely the uncontrolled terms in (MB4.1). Neither the positive production identity nor the two-copy correlation estimate above supplies those bounds.

The pressure equation also requires care with the full stable tail: an untruncated stable jump operator with \(\sigma<2\) has infinite second jump moment. A global formula with finite \(q\) and finite positive production cannot simply be written for that operator. Bounded velocity tests or killing produce finite equations with additional terms; MB2–MB3 deliberately use the truncated operator for which all displayed polynomial balances are literal. A proposed full-kernel proof must account for its own truncation and boundary terms.

## Scoped result and remaining obligation

For existing processes satisfying the explicit characteristics in MB1, positive jump diffusion yields (MB1.6) and excludes all spatial atoms for almost every time, including atoms on arbitrary measurable moving spatial graphs. This uses no differentiable conditional mean.

The unresolved candidate concentration is singular continuous in the spatial slices. MI2 forces its conditional velocity to be a point mass, but neither the two-copy estimate nor any fixed finite set of moment balances excludes it. MB2–MB3 show concretely why positive second-moment production cannot be separated onto that singular component without a new argument. No quantitative bound on the total low-conditional-variance occupation, no projected spacetime uniform-integrability theorem, and no target Hölder conclusion are established here.
