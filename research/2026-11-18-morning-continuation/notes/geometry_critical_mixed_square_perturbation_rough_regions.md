# A critical mixed-norm square perturbation of rough kinetic coefficient regions

**XLP29 v1, 18 November 2026.** Let \(q_0\) be any global reference multiplier of VPK29 `39c7db3148d59a5ed34d993fd2bb32e7fcd4acf1`, with its spatial terminal power \(\chi>0\), or any reference with the same scale-covariant uniform bound (VPK29 (2)) for its standard physical cutoffs at every time and state. Set \(\nu=d(1+\sigma)/\sigma\). In the reference class the available \(\chi\) satisfies \(\nu\chi<1\); one can always decrease it first. Let \(q\) be an arbitrary measurable original increment-even multiplier in the same ellipticity interval. Assume
\[
   \int_{\mathbb R^d}|\sqrt{q(t,x,v,w)}-\sqrt{q_0(t,x,v,w)}|^2
                  |w|^{-d-\sigma}\,dw \ \le\ g(t,x)                 \tag{1}
\]
for a.e. \((t,x,v)\), with \(g\ge0\). Write \(p\in[1/\chi,\infty]\), \(a=(1-\nu/p)^{-1}\), and
\[
 z(t)=
 \begin{cases}
   \|g(t,\cdot)\|_{L^{p,1}_x},&p=1/\chi,\\
   \|g(t,\cdot)\|_{L^p_x},&1/\chi<p\le\infty .
 \end{cases}
 \qquad \|z\|_{L^{a,1}(0,1)}\le B .                                \tag{2}
\]
For \(p=\infty\) this uses ordinary \(L^1\) in time. Any ordinary strong \(L^b_t\) norm with \(b>a\) implies the indicated time norm. For the classical local assertion the multipliers need only be given on the equation bases, with \(q\) extended by \(q_0\) on other bases. The global raw probabilistic statement concerns the corresponding global representatives.

Then for each \(\chi'<\chi\) the conclusion of VPK29 (2) holds for all standard physical cutoffs of **the perturbed original row \(q\)**, with exponent \(\chi'\), uniformly in cutoff, elapsed time \(T\le1\), admission time and initial state. The constant adds dependence only on \(p,B,\chi'\) and the reference constants. In particular, the exact original classical Euclidean Hölder estimate holds for (1)–(2), with no componentwise affine invariance, pointwise smallness of deviations, or spatial continuity imposed on \(q\). Its exponent and constant may depend on these stated extra parameters. All velocity marks and landings remain those of the original row.

## Uniform exponential cost under the actual reference

For each \(\delta>0\), use \(q_{0,\delta}=q_0\) and \(q_\delta=q\) above \(\delta\), the same additive \(\lambda\) row below. The reference is the actual Borel strong Markov finite-interlacing law. From any time \(t_0\) and state, VPK29 (6) and the weak endpoint give at every \(0<h\le1\)
\[
        E_{0,t_0} g(t_0+h,X_h)\le C_p h^{-\nu/p} z(t_0+h).          \tag{3}
\]
For \(p>1/\chi\) this is strong Hölder pairing; at \(p=1/\chi\) it is the Lorentz \(L^{p,1},L^{p',\infty}\) pairing. For \(p=\infty\) use unit total mass. Jointly a.e. choices in (1) suffice since every fixed physical cutoff has full spacetime-phase occupation absolute continuity, by the last-proposal independent additive kinetic stable density. The a.e. section choices of \(g,z\) also suffice in all later time integrals.

On every deterministic interval \(I\), (3) bounds the expected integral from any starting time in \(I\) up to its right end by \(C_p\|z1_I\|_{a,1}\). Indeed \(h^{-\nu/p}\) is uniformly weak \(L^{a'}\) on unit intervals when \(\nu/p>0\); for \(\nu/p=0\) it is identically one. For each prescribed \(K>0\) partition \([0,1]\) into at most \(1+(B/b_0)^a\) subintervals with \(\|z1_I\|_{a,1}\le b_0=(2K C_p)^{-1}\), allowing a harmless extra piece for rounding. The local Lorentz norm is absolutely continuous with the endpoints. For disjoint \(I_j\),
\[
          \left(\sum_j\|z1_{I_j}\|_{a,1}^a\right)^{1/a}
                      \le \|z\|_{a,1}.
\]
To see this, write each norm as \(a\int_0^\infty |\{z>\ell\}\cap I_j|^{1/a}d\ell\) in a fixed common normalization and use Minkowski's inequality in \(\ell^a\). Greedy successive complete pieces of norm \(b_0\) thus give the count. A shorter observation interval can use their intersections.

On each piece the uniform expected integral of \(K g\) from every restart is at most \(1/2\). The chronological expansion of its exponential into ordered time integrals, conditioning at the first time of each term using the reference Markov law, bounds its expectation by \(\sum_{n\ge0}2^{-n}=2\). This can first be done with bounded \(g\), then by monotone convergence. Conditional restart at the deterministic boundaries consequently gives
\[
          \sup_{\delta,t_0,T,z_0}
             E_{0,t_0,z_0}\exp\left(K\int_0^Tg(t_0+s,X_s)ds\right)
                                      \le C(K,p,B).                  \tag{4}
\]
The uniforms are over observation windows in the strip, all true initial phase points \(z_0\), and all standard physical cutoffs. No expectation under an unknown rough evolution is used.

## The bounded-contrast marked likelihood

On the finite-activity marks \(|w|\ge\delta\) put \(R=q_\delta/q_{0,\delta}\) at the predictable true sending state. The likelihood from the actual reference law to the perturbed law is
\[
  Z_T=\exp\!\left\{\sum_{\substack{t\le T\\|\Delta V_t|\ge\delta}}\log R_t(\Delta V_t)
            -\int_0^T\!\!\int_{|w|\ge\delta}(R_t(w)-1)
                          q_{0,\delta}\,|w|^{-d-\sigma}dw\,dt\right\}. \tag{5}
\]
For fixed \(\delta\) the bounded mark ratios and bounded finite total intensity make (5) a mean-one martingale. Under its change of measure the large-mark compensator is \(q_\delta\), disjoint small marks retain the same deterministic symmetric baseline, and symmetric truncation gives no new velocity drift. The resulting path law is the canonical perturbed finite-interlacing law. For uniqueness one may add independent rejection proposals to the large accepted marks to complete a fixed bounded deterministic rate dominating them and independently uniformize their acceptance marks; the completed disjoint drivers have deterministic Poisson compensators. Their common marked process is Poisson, with independent small/large pieces, by its exponential generating functional. The recursive Borel thinning thus has the same law as the tilted evolution. Equivalently apply the inverse of (5) to the canonical perturbed law and compare both constructions to the deterministic constant-rate proposal law. Physical transport and all preexisting postvelocities are unchanged by (5).

For \(l>1\), let \(Z^{[2l]}\) denote the analog of (5) with likelihood ratio \(R^{2l}\). It too has expectation one at every fixed cutoff. Directly,
\[
 Z_T^l=(Z_T^{[2l]})^{1/2}
   \exp\!\left\{\frac12\int_0^T\!\!\int_{|w|\ge\delta}
 [R^{2l}-1-2l(R-1)]q_{0,\delta}\,|w|^{-d-\sigma}dw\,dt\right\}.
\]
The bracket vanishes to second order at one. On the fixed ellipticity interval for \(R\), its product with \(q_{0,\delta}\) is at most \(C_l|\sqrt q-\sqrt{q_0}|^2\). Cauchy–Schwarz and (4) yield \(\sup E_0 Z_T^l\le C(l,p,B)\), independent of \(\delta,T\) and the phase. Hölder on the actual reference terminal event gives
\[
       \Pr_q(X_T\in E)\le C_l\Pr_0(X_T\in E)^{1-1/l}
           \le C_l'\min(1,T^{-\nu}|E|)^{\chi(1-1/l)}.              \tag{6}
\]
Choosing \(l\) for the desired \(\chi'\) proves the claim. In particular there is a positive-power spatial bound at **every** separately fixed admissible physical time, not just a comparison at an unweighted occupation average.

## Scaling and the classical estimate

Under a kinetic chart of radius \(r\), the left side in (1), in normalized marks, gains \(r^\sigma\); one can use \(g_r(t,y)=r^\sigma g(t_c+r^\sigma t,x_c+r^\sigma t v_c+r^{1+\sigma}y)\). Translations in \(y\) preserve both spatial norms for every time. The mixed norm in (2) scales by \(r^{\sigma-\sigma/a-d(1+\sigma)/p}=1\). Restrictions to subdomains or subintervals only decrease it. The allowed interface class and its reference exponent are invariant by VPI29. Backward time/velocity reflection gives the same estimates on the actual comparison laws. Equation-base null changes are harmless at each standard cutoff by occupation absolute continuity. Consequently (6) gives structural projected occupation on all normalized cylinders, and the original XH4/CB comparison and NB2 tail iteration yield the stated classical conclusion. The Hellinger integral (1) must still be paid for a pair of multipliers; raw ellipticity alone allows it to diverge.