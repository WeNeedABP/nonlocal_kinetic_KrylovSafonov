# Monotone residual transport after a full coalescing reset

Written by `finite_time_audit`, 2026-10-23, in coordination with root and `counterexample_probe`. These are exact one-dimensional instantaneous Lévy-coupling calculations. They do not construct a state-dependent coupled process, prove a kinetic Lyapunov inequality, or establish the target Hölder estimate. Independent review is pending.

The main conclusions are: a monotone residual coupling exists for every \(0<\sigma<2\); its difference compensation has finite variation and the correct mean; it minimizes suitable convex difference costs among all couplings of these residual marginals. Nevertheless the full extracted reset forces compensation jumps of size comparable to the reset. Neither deterministic compensation nor moving all its cost to arbitrarily distant tails is attainable for the baseline marginals.

## CTM0 — Inputs and conventions

The mathematical procedure and exact target were previously read in full. The local coupling inputs inspected here have Git blob hashes

| Input | Hash |
|---|---|
| `coupling_probe.md` | `979524cc04f23c0c8f989e2a86e20eae53a23672` |
| `coupling_algebra_audit.md` | `067971e08fea88e90ec91c44c3737405981aa858` |
| `nonlocal_bridge.md` | `98b0ccf67dd52113fa215e4a5e93707b4d44edf3` |

Root supplied the explicit positive tail formulas and the \(\sigma=1\) change of variables during the investigation; those formulas are independently reconstructed below. The construction uses only the instantaneous Lévy marginals at fixed base points. The difference is \(V=V^1-V^2\), so a paired jump \((w,w+a)\), \(a>0\), changes \(V\) by \(-a\).

Write \(\nu(w)=|w|^{-1-\sigma}\) and
\[
q_a(w)=\lambda\min\{\nu(w),\nu(w+a)\},\qquad
R_a=\int q_a(w)dw=\frac{\lambda2^{1+\sigma}}\sigma a^{-\sigma}.
\tag{CTM0.1}
\]
The full paired reset removes \(q_a\) from the first marginal and \(q_{-a}\) from the second. Begin with equal baseline marginals \(\lambda\nu\). Their residual densities are
\[
m_1(w)=\lambda\nu(w)-q_a(w),\qquad
m_2(w)=\lambda\nu(w)-q_{-a}(w)=m_1(-w).
\tag{CTM0.2}
\]
The supports, up to null sets, are
\[
\operatorname{supp}m_1\subset[-a/2,\infty),\qquad
\operatorname{supp}m_2\subset(-\infty,a/2].
\tag{CTM0.3}
\]
Both residuals have infinite mass near zero. Their outer tails are one power lighter than stable tails. On \(w>0\), put \(A_a(w)=m_1(w)-m_2(w)=q_{-a}(w)-q_a(w)\ge0\). It is \(O(w)\) near zero and \(O(w^{-2-\sigma})\) at infinity; in particular it has finite mass and finite first moment.

## CTM1 — An exact sign-preserving rank coupling

The positive tail functions are
\[
F_1(x)=\int_x^\infty m_1(w)dw
 =\frac\lambda\sigma\big[x^{-\sigma}-(x+a)^{-\sigma}\big],
\qquad x>0,
\tag{CTM1.1}
\]
and
\[
F_2(y)=\int_y^\infty m_2(w)dw
 =\frac\lambda\sigma
 \big[y^{-\sigma}+(a-y)^{-\sigma}-2^{1+\sigma}a^{-\sigma}\big],
\quad0<y<a/2.
\tag{CTM1.2}
\]
Extend \(F_2\) by zero on \([a/2,\infty)\). Both functions decrease continuously from infinity to zero on their open domains, and \(F_1(x)\ge F_2(x)\).

For \(u>0\), define
\[
x(u)=F_1^{-1}(u),\qquad y(u)=F_2^{-1}(u),\qquad
d(u)=x(u)-y(u)>0.
\]
Use the two families of paired jumps
\[
(x(u),y(u))\,du,
\qquad (-y(u),-x(u))\,du.
\tag{CTM1.3}
\]
The first family has first marginal \(m_1\mathbf1_{(0,\infty)}dw\) and second marginal \(m_2\mathbf1_{(0,\infty)}dw\). Reflection and interchange show that the second family supplies exactly the two negative residual marginals. Thus (CTM1.3) has residual marginals \(m_1,m_2\). Both families give the positive difference jump \(d(u)\).

This is a legitimate joint Lévy measure: its integral of \(1\wedge(w_1^2+w_2^2)\) is bounded by a constant times the sum of the two marginal Lévy integrals. The singular infinite mass at \(u=\infty\) is therefore not an admissibility problem.

### Finite variation and exact compensation mean

Layer cake, used with nonnegative quantities, gives
\[
\int_0^\infty d(u)du
 =\int_0^\infty\big(F_1(r)-F_2(r)\big)dr
 =\int_0^\infty wA_a(w)dw<\infty.
\tag{CTM1.4}
\]
For the first equality, \(x(u)\ge y(u)\) allows Tonelli on the set \(y(u)<r<x(u)\). For the second, \(F_1(r)-F_2(r)=\int_r^\infty A_a(w)dw\).

The exact value is
\[
2\int_0^\infty d(u)du=aR_a.
\tag{CTM1.5}
\]
One proof avoids subtracting divergent stable moments. Add the finite reset family \((w,w+a)q_a(w)dw\) to (CTM1.3). The resulting two marginals are identical. For the odd clipped identity \(c_N(w)=\max(-N,\min(w,N))\), first multiply by a smooth even cutoff which vanishes on \(|w|\le\varepsilon\) and is one on \(|w|\ge2\varepsilon\). The resulting function has a Lipschitz constant bounded independently of \(N,\varepsilon\), and its two marginal integrals are absolutely convergent and equal. Its paired difference is dominated by a fixed constant times \(a\) on the reset family and by a fixed constant times \(d(u)\) on (CTM1.3). Both bounds are integrable. Dominated convergence as \(\varepsilon\downarrow0\) therefore proves that the integral of \(c_N(w_1)-c_N(w_2)\) is zero. Letting \(N\to\infty\) in the same way gives \(-aR_a+2\int d=0\). This cutoff step is needed when the separate marginal first moments at zero diverge.

For a bounded \(C^2\) test with bounded derivatives, the full baseline difference generator is consequently
\[
\mathcal C_a\psi(V)
 =R_a[\psi(V-a)-\psi(V)]
   +2\int_0^\infty[\psi(V+d(u))-\psi(V)]du.
\tag{CTM1.6}
\]
Equivalently,
\[
\begin{aligned}
\mathcal C_a\psi(V)
={}&R_a[\psi(V-a)-\psi(V)+a\psi'(V)]\\
 &+2\int_0^\infty
 [\psi(V+d(u))-\psi(V)-d(u)\psi'(V)]du.
\end{aligned}
\tag{CTM1.7}
\]
Thus the proposed compensated-reset generator is a useful part of the exact formula, but the second line is a genuine remaining jump term.

For arbitrary even target marginals \(K_1,K_2\ge\lambda\nu\), apply this construction to the entire common baseline \(\lambda\nu\), synchronize \(\min(K_1,K_2)-\lambda\nu\), and retain the two nonnegative even mismatch measures. The extra difference generator is exactly
\[
\frac12\int_{\mathbb R}\delta_w\psi(V)\,|K_1-K_2|(w)dw.
\tag{CTM1.8}
\]
No marginal intensity or drift is discarded. Unlike the reflection implementation of KP8, the rank implementation uses the whole baseline in its residual transport, so one must not additionally spend that same baseline on selective reflection.

## CTM2 — Closed compensation density when \(\sigma=1\)

First take \(a=\lambda=1\). Direct inversion gives
\[
x(u)=\frac{\sqrt{1+4/u}-1}{2},\qquad
y(u)=\frac{1-\sqrt{u/(u+4)}}2,
\]
and hence
\[
d(u)=\frac12\left[\sqrt{1+4/u}+\sqrt{u/(u+4)}-2\right].
\]
Put \(t=\sqrt{1+4/u}>1\). Then
\[
u=\frac4{t^2-1},\qquad
z=d(u)=\frac{(t-1)^2}{2t},\qquad
2|du|=\frac{16t}{(t^2-1)^2}dt.
\]
Since \(dz/dt=(t^2-1)/(2t^2)\) and
\(z(z+2)=(t-t^{-1})^2/4\), the combined compensation density is
\[
N_{\rm rank}(dz)=\frac4{[z(z+2)]^{3/2}}\mathbf1_{z>0}dz.
\tag{CTM2.1}
\]
Restoring scale gives
\[
N_{a,\lambda}(dz)
 =\frac{4\lambda a}{[z(z+2a)]^{3/2}}\mathbf1_{z>0}dz,
\qquad \int z\,N_{a,\lambda}(dz)=4\lambda=aR_a.
\tag{CTM2.2}
\]
It has infinite activity, finite first moment, and infinite second moment. The exact generator becomes
\[
\frac{4\lambda}{a}[\psi(V-a)-\psi(V)]
 +\int_0^\infty[\psi(V+z)-\psi(V)]
       \frac{4\lambda a}{[z(z+2a)]^{3/2}}dz,
\]
plus (CTM1.8) when the target marginals differ.

A compact quadrature follows by putting \(r=\sqrt{z/(z+2a)}\in(0,1)\). Then \(z=2ar^2/(1-r^2)\) and
\[
zN_{a,\lambda}(dz)=4\lambda\,dr.
\tag{CTM2.2a}
\]
Thus the compensation integral is exactly
\(4\lambda\int_0^1[\psi(V+z(r))-\psi(V)]/z(r)\,dr\).
The integrand at \(r=0\) is interpreted as \(\psi'(V)\); subtracting that constant gives the compensated Taylor remainder. In particular the first-moment quadrature integrates the constant \(4\lambda\).

### General small and large compensation jumps

Let \(B_0=\int_0^\infty A_a(w)dw
 =R_a(1-2^{-\sigma})>0\). As \(u\to\infty\),
\[
x(u)\sim\left(\frac\lambda{\sigma u}\right)^{1/\sigma},
\qquad
d(u)\sim\frac{B_0}{\lambda}x(u)^{1+\sigma}.
\tag{CTM2.3}
\]
The second relation follows by applying the mean-value theorem to
\(F_2(y)-F_2(x)=F_1(x)-F_2(x)\to B_0\), using
\(-F_2'(x)\sim\lambda x^{-1-\sigma}\) and \(y/x\to1\).
Thus the small compensation jumps have index
\[
\alpha=\frac\sigma{1+\sigma}<1.
\]
More precisely their tail measure is asymptotic to a positive constant times \(z^{-\alpha}\) as \(z\downarrow0\). As \(u\downarrow0\),
\[
x(u)\sim(\lambda a/u)^{1/(1+\sigma)},\qquad y(u)\to a/2,
\]
so the large-jump tail measure satisfies
\[
N_{\rm rank}((z,\infty))\sim2\lambda a\,z^{-1-\sigma}.
\tag{CTM2.4}
\]
These statements also follow by inversion of the two monotone tail functions; \(d(u)\) need not be assumed monotone globally to obtain the asymptotics at its two ends.

This coupling is not uniformly cheaper for arbitrary nonsmooth or concave costs. In particular \(\int_{0<z<1}z^\beta N_{\rm rank}(dz)\) is finite exactly when \(\beta>\alpha\). A cusp \(\psi(v)=|v-V|^\beta\) at the base point therefore has infinite positive rank-compensation cost when \(0<\beta\le\alpha\), although the KP8 reflection compensation has finite activity. Smooth off-origin kinetic costs must be assessed using their actual local regularity.

## CTM3 — Rank transport minimizes convex residual difference cost

The claim here is exact, with a class of costs for which every integral is justified. Let \(C\in C^2(\mathbb R)\) be convex, satisfy \(C(0)=C'(0)=0\), and have bounded first and second derivatives. For example, one may take a smooth convex function quadratic near zero and linear outside a compact interval.

Let \(T:(-a/2,\infty)\to(-\infty,a/2)\) be the increasing residual transport map described by (CTM1.3), extended by \(T(0)=0\). On positive arguments, \(T(x)=F_2^{-1}(F_1(x))\); on the negative side it is the reflected inverse map. It is increasing and \(T(x)<x\) for \(x\ne0\). Write \(S=T^{-1}\). Define
\[
f(x)=\int_0^x C'(r-T(r))dr,
\qquad
g(y)=C(S(y)-y)-f(S(y)).
\tag{CTM3.1}
\]
Then \(g(0)=0\) and \(g'(y)=-C'(S(y)-y)\) away from zero, with the same identity by continuity at zero. For fixed \(x\),
\[
\frac d{dy}[C(x-y)-g(y)]
 =-C'(x-y)+C'(S(y)-y).
\]
This derivative is nonpositive when \(y<T(x)\) and nonnegative when \(y>T(x)\). Therefore
\[
C(x-y)\ge f(x)+g(y),
\quad\text{with equality when }y=T(x).
\tag{CTM3.2}
\]

The infinite marginal masses create no hidden subtraction here. By (CTM2.3), \(x-T(x)=O(|x|^{1+\sigma})\) near zero on both sides. Since \(C'(0)=0\) and \(C''\) is bounded,
\[
|f(x)|+|g(x)|=O(|x|^{2+\sigma})\quad(x\to0).
\]
At the unbounded ends they grow at most linearly. The residual marginal tails have finite first moment, so \(f\in L^1(m_1)\) and \(g\in L^1(m_2)\).

Let \(\Pi\) be any joint Lévy measure with these residual marginals, also allowing marks with one coordinate zero. Set \(f(0)=g(0)=0\) for such marks. Integration of (CTM3.2) gives
\[
\int C(w_1-w_2)\,d\Pi
 \ge\int f\,dm_1+\int g\,dm_2
 =2\int_0^\infty C(d(u))du.
\tag{CTM3.3}
\]
The cost on the left is integrable: it is quadratic near a zero difference and grows at most linearly; joint Lévy integrability handles the former, and the finite first moment of the residual outer tails handles the latter. Thus no external optimal-transport theorem or finite-mass approximation is needed for (CTM3.3).

The synchronized-common-plus-reflection residual coupling in KP8 is one permitted competitor. Consequently rank compensation is no more expensive than reflection for these convex costs. In particular it minimizes the residual convex Taylor remainder
\(C(z)=\psi(V+z)-\psi(V)-\psi'(V)z\) whenever \(\psi\) meets the corresponding convexity and derivative bounds. It does not follow that it improves a nonconvex angular cost everywhere.

Every finite-variation residual coupling has the same signed mean \(aR_a\), by the clipped-identity argument. Both rank and reflection attain the minimum possible first absolute moment \(aR_a\), since all their residual difference jumps are positive. The gain from rank transport is therefore in convex curvature cost, not in total first variation.

## CTM4 — Concrete obstructions to deterministic compensation and tail escape

### A forced macroscopic jump rate

Fix the full extracted reset \(q_a\), and the equal baseline marginals. In every residual coupling, the second coordinate is at most \(a/2\), with zero-coordinate marks causing no exception. Therefore a first-coordinate residual jump \(w_1\ge a\) forces
\(w_1-w_2\ge a/2\). The rate of these forced difference jumps is at least
\[
\int_a^\infty m_1(w)dw
 =\frac\lambda\sigma(1-2^{-\sigma})a^{-\sigma}>0.
\tag{CTM4.1}
\]
No monotone, cyclic, or other transport can remove this constraint.

For every convex cost in CTM3 it also implies the lower bound
\[
\int C(w_1-w_2)d\Pi
 \ge \frac\lambda\sigma(1-2^{-\sigma})a^{-\sigma}C(a/2).
\tag{CTM4.1a}
\]
Indeed \(C\ge0\) everywhere and is nondecreasing on the positive half-line. Thus even the optimal convex residual cost is strictly positive whenever \(C(a/2)>0\).

For a generator-level obstruction using bounded smooth tests, choose \(\chi\in C_b^\infty(\mathbb R)\), \(0\le\chi\le1\), with \(\chi(z)=0\) for \(z\le a/4\) and \(\chi(z)=1\) for \(z\ge a/2\), and set \(\psi(v)=\chi(v-V)\). At the base point, \(\psi(V)=\psi'(V)=\psi(V-a)=0\). The ideal compensated-reset generator is zero, but the actual joint generator is at least the strictly positive rate in (CTM4.1), for every residual coupling. All other contributions are nonnegative and all compensation terms vanish at this test point.

Hence, with this fixed full reset, admissible residual couplings cannot converge to deterministic \(+aR_a\) compensation with an error tending to zero on all bounded smooth tests. Since the equal-baseline case is admissible for every ellipticity-ratio class, extra intensity present in some unequal marginals cannot establish such an assertion uniformly over the class.

### The residual mean cannot be hidden arbitrarily far out

For \(L\ge2a\), every residual coupling satisfies
\[
\begin{aligned}
\int_{|w_1-w_2|>L}|w_1-w_2|\,d\Pi
 &\le2\sum_{i=1}^2\int_{|w|>L/2}|w|m_i(w)dw\\
 &\le C_\sigma\lambda aL^{-\sigma}.
\end{aligned}
\tag{CTM4.2}
\]
For the first line, \(|w_1-w_2|\le2\max(|w_1|,|w_2|)\); if the left side is selected, that maximum exceeds \(L/2\). For the second, the mean-value theorem gives
\(m_1(w)\le\lambda(1+\sigma)a w^{-2-\sigma}\) for \(w\ge a\), and the other nonzero outer tail is its reflection.

This bound holds for every \(\sigma>0\), including \(\sigma<1\). The original stable marginals have infinite first moment at infinity in that regime, but the **residual marginals after the full reset do not**. The extracted reset has already consumed their leading outer stable tails. Thus that original infinite moment cannot be invoked to move the residual compensation mean to infinity.

### A separate small-jump obstruction when \(\sigma<1\)

For completeness, let \(\Pi\) be any joint Lévy measure whose two marginal densities are bounded by \(\Lambda\nu\), with arbitrary dependence and zero-coordinate marks allowed. When \(0<\sigma<1\),
\[
\begin{aligned}
\int_{|w_1-w_2|\le\varepsilon}|w_1-w_2|\,d\Pi
 &\le\sum_i\int_{|w|\le\varepsilon}|w|m_i(w)dw
       +\varepsilon\sum_i m_i(|w|>\varepsilon)\\
 &\le C_\sigma\Lambda\varepsilon^{1-\sigma}.
\end{aligned}
\tag{CTM4.3}
\]
The split is according to whether both coordinates have size at most \(\varepsilon\). This uniform bound prevents a nonzero deterministic difference drift from being manufactured solely by ever smaller difference jumps within this finite-variation regime. More precisely, if a family of such difference jump measures tends to zero on every set bounded away from zero, its uncompensated generator tends to zero on bounded smooth tests: (CTM4.3) controls the small jumps, vague convergence controls a fixed intervening annulus, and the marginal stable tail bound controls arbitrarily large jumps. The zero continuous finite-variation drift assumption is essential to this statement.

For \(\sigma\ge1\), (CTM4.3) is not available because the separate small first moments diverge. No general impossibility of deterministic limits is inferred from that particular argument in this regime. The full-reset obstruction (CTM4.1) remains valid for all \(0<\sigma<2\).

## Exact scope of the improvement

The rank construction supplies a new admissible instantaneous control, and (CTM2.2) gives a simple positive quadrature density at \(\sigma=1\). It is rigorously optimal for the convex residual costs in CTM3, and it preserves all marginal characteristics. It retains a nonzero jump correction to the ideal compensated reset, with the unavoidable bounds in CTM4. Whether its generator, mixed with the other admissible policies, closes a useful kinetic angular inequality remains an independent problem. No process-existence, full coupling, oscillation, or target regularity conclusion is claimed.
