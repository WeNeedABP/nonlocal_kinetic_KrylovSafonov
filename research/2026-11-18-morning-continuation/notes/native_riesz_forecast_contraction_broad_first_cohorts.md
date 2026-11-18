# Riesz contraction and genuine broad preliminary marks in every dimension

**RPF29 v1, 18 November 2026.** For \(d\ge2\) and sufficiently small stable order at any fixed ellipticity ratio, every terminal kinetic position forecast contracts the potentials \(|x-y|^{-\gamma}\) for a fixed \(d-1<\gamma<d\). A preliminary genuine mark over many absolute velocity shells supplies a uniformly finite starting potential at the scale of each shell. The same normalized two original cohorts are weakly close to one common ballistic cohort and have uniform \(\gamma\)-energy on every time slice where their second real marks will be measured. All constants below are independent of the preliminary scale and of sufficiently small \(\sigma\). The projection of these cohorts for the Hölder consequence is a separate step.

## A positive supertest for every nondegenerate forecast

Fix \(d\ge2,\ \gamma=d-1/2,\ 0<\sigma\le1/4\), and original pure-jump even multipliers in \([\lambda,\Lambda]\) with zero symmetric velocity drift. For \(\epsilon>0\) put \(f_\epsilon(x)=(\epsilon^2+|x|^2)^{-\gamma/2}\). For a fixed \(x\) write \(R=(\epsilon^2+|x|^2)^{1/2}\). Then for every even physical multiplier \(k\in[\lambda,\Lambda]\),
\[
 L_k f_\epsilon(x)\le
       [C_d\Lambda-c_d\lambda/\sigma]\, f_\epsilon(x)R^{-\sigma}.    \tag{1}
\]
Translations of the test obey the same inequality. Here \(L_k\) has the physical \(1/2\)-paired normalization and stable mark weight \(|w|^{-d-\sigma}dw\).

On \(|w|<R/2\) the paired difference is bounded by \(C_d f_\epsilon(x)|w|^2/R^2\), since \((\epsilon^2+|x+\theta w|^2)^{1/2}\ge R/2\). Its positive integral is at most \(C_d\Lambda f_\epsilon R^{-\sigma}/(2-\sigma)\). On \(R/2\le |w|\le4R\), integrate each positive translated branch with the bounded outer weight \(C_d R^{-d-\sigma}\). The spatial integral is at most \(\int_{|y|\le5R}|y|^{-\gamma}dy\le C_d R^{d-\gamma}/(d-\gamma)\). On \(|w|>4R\) both translated branches are at most \(3^{-\gamma} f_\epsilon(x)\); the full tail has measure \(|\mathbb S^{d-1}|(4R)^{-\sigma}/\sigma\). These estimates give (1) uniformly at the center as well. For
\[
                   0<\sigma\le c'_d\lambda/\Lambda                    \tag{2}
\]
with \(c'_d\le1/4\) chosen sufficiently small, every such generator is nonpositive on the bounded smooth test.

Fix physical terminal time \(t\); along \(X'=V\) put \(F_s=X_s+(t-s)V_s\) for \(s\le t\). This vector forecast has no deterministic transport and has physical marks \((t-s)w\), whose transformed row retains evenness and both bounds times \((t-s)^\sigma\). At \(s=t\) the jump generator vanishes. The same argument applies to \(F_s/L\) with any fixed \(L>0\). By the true compensated jump formula, \(f_\epsilon(F_s/L-y)\) is a bounded nonnegative supermartingale on the whole interval. Thus, for every stopping time \(r\le t\),
\[
 {\mathbb E}\big[|X_t/L-y|^{-\gamma}\mid{\cal F}_r\big]
                 \le |[X_r+(t-r)V_r]/L-y|^{-\gamma}.                  \tag{3}
\]
Use monotone convergence as \(\epsilon\downarrow0\), allowing an infinite right side at its center. The same proof holds conditionally from a genuine marked starting history. It does not require an ordinary density for the current position, a phase Markov assumption, or a postulated independent additive noise after that history.

## The actual preliminary record and a common smooth law

It is convenient to rescale the original time and position together so that \(\Lambda=\sigma,\ \lambda=\theta\sigma\), \(0<\theta\le1\); (1)--(3) depend only on the ratio for their sign. In the original PDE such a positive rescaling multiplies both coefficient bounds and the source by the same conversion factor and preserves the transport form. The full target's fixed interior buffer is handled by a fixed subsequent kinetic localization. The following construction is stated directly for this normalized original martingale class.

Take two deterministic initial phases with \(|x_i|,|v_i|\le1\), and their existing genuine original laws \(P_i\), which can have different predictable coefficients. For \(0<h\le h_d\), the even-row maximal estimate
\[
 P_i\{\sup_{s\le h}|V_s-v_i|>a\}
       \le \min(1,C_d(\Lambda/\sigma)h\,a^{-\sigma})
       =\min(1,C_d h a^{-\sigma})                                    \tag{4}
\]
holds conditionally from any actual stopping time as well. Split at \(a/2\); the compensator of larger marks costs \(C_d\Lambda h a^{-\sigma}/\sigma\), and the smaller martingale has second moment \(C_d\Lambda h a^{2-\sigma}/(2-\sigma)\). Fix \(h=h_d\le1/16\) with \(C_dh\le1/8\). Let \(J=[h/8,h/4]\). Choose once a bounded smooth nonnegative probability density \(g\) supported on \(1<|w|<2\) and let \(U_j=U_*2^j,\ j=0,1,\ldots,\ U_*=\exp(K/\sigma)\). Below \(K\) can be chosen as a finite constant depending on the desired accuracy and \(d\), independently of \(\sigma\). Ensure \(U_*\ge4\).

Before the first tag, at times in \(J\) and only on prehistories that have kept \(|V-v_i|\le1\), thin the actual positive jumps to the following postvelocity density:
\[
 b_d\lambda\sum_{j\ge0}U_j^{-d-\sigma}g(u/U_j)\,du\,dt.             \tag{5}
\]
Here 'positive' refers to a nonnegative subintensity, with all directions available. The dyadic supports are disjoint up to null boundaries. Choose \(b_d>0\) sufficiently small for (5) to lie below \(\lambda |u-V_{t-}|^{-d-\sigma}du\,dt\) on this gate for every \(\sigma\le1/4\). This finite true subchannel can be added by ordinary independent uniform marks. Its first tag is an own stopping time. Let \(G_i(r)\) be the indicator of the predictable quiet prehistory and absence of a prior first tag at \(r\in J\). Uniformly \(p_i(r)={\mathbb E}_iG_i(r)\ge3/4\), after choosing predictable gates up to ordinary-time null sets. The full quiet event in (4) implies the required prehistory and absence of a prior tag, since its large postvelocity would have violated quietness.

Retain a true first record, after observing its time \(r\), with the independent probability \(p_*/p_i(r)\), where \(p_*=1/2\). A rejection ends this experiment and sends no second record. This is a thinning of the already first record, not a search for a later replacement. First-point compensation for any predictable prehistory test gives the following facts on the retained \(j\)-th subcohort:
\[
 m_j=p_* b_d\lambda |J|\,U_j^{-\sigma},\qquad
    r\ \hbox{is uniform on }J,\qquad W=u/U_j\sim g.                   \tag{6}
\]
Under normalization by \(m_j\), \(W\) is independent jointly of \(r\) and of the pre-tag history (including \(X_r=X_{r-}\)). Indeed (5) is independent of that history after the predictable gate is accounted for; the deterministic thinning factor depends only on \(r\). No restriction on the future was used to obtain this common product. In particular \(|X_r|\le1+2h\) on every retained source, and the conditional continuation after the actual receipt is its genuine original continuation. A proof avoiding choices of pointwise conditional kernels applies (3) directly at the marked stopping time \(r\) against bounded tests of the full retained past. A random translation of the test center measurable at that past can be handled by simple-function approximation, though fixed centers suffice below.

The sum of (6) over all \(j\ge0\) equals \(p_*b_d\theta\sigma |J|\,e^{-K}/(1-2^{-\sigma})\); it is bounded above and below by fixed positive multiples of \(\theta h e^{-K}\). In particular using all shells retains a \(\sigma\)-independent fraction of the genuine population. Using only one dyadic first shell would lose a factor of order \(\sigma\).

For \(t=hs,\ 1/2\le s\le3/4\), define \(Y_s=X_{hs}/(hU_j)\). The scaled birth forecast for this terminal time is
\[
              \frac{X_r+(t-r)u}{hU_j}
                    =\frac{X_r}{hU_j}+(s-r/h)W .                    \tag{7}
\]
Conditionally on the retained time and prehistory, \(s-r/h\ge1/4\) and \(W\) has the fixed bounded density \(g\). Thus (7) has a uniformly bounded density, uniformly in the shell, and has total mass one under normalization. Its \(\gamma\)-potential about every \(y\in\mathbb R^d\) is at most \(1+C_d\|g\|_\infty/(d-\gamma)\), by splitting the integral at distance one. Apply (3) at the first tag and integrate the retained marked histories. For the normalized actual post-tag law this gives
\[
   \sup_{s\in[1/2,3/4],\,y\in\mathbb R^d}
                 {\mathbb E}_{i,j}|Y_s-y|^{-\gamma}\le C_d.         \tag{8}
\]
Consequently every later submeasure \(\mu_{i,j,s}\) dominated by the normalized actual law of \(Y_s\), even one defined by a future gate, has
\[
 I_\gamma(\mu_{i,j,s})
   =\iint |y-y'|^{-\gamma}\,d\mu_{i,j,s}(y)d\mu_{i,j,s}(y')
           \le C_d.                                                  \tag{9}
\]
There is no renormalization after this domination. The forecast argument places (8) at the actual terminal position rather than substituting its initial affine forecast for the evolved law.

## An accurate and bounded common comparison on the same subpopulation

Fix any requested \(0<\varepsilon,\eta<1/4\). Choose finite \(K\) so large that for all \(0<\sigma\le1/4\)
\[
       C_d h\,\varepsilon^{-\sigma}e^{-K}\le\eta,\qquad
                   (1+2h)/(h e^{K/\sigma})\le\varepsilon.           \tag{10}
\]
One may check the worst case at \(\sigma=1/4\) after increasing \(K\). On each normalized true first history, (4) gives conditional probability at least \(1-\eta\) to
\[
           E_{i,j}=\{\sup_{r\le t\le h}|V_t-u|\le\varepsilon U_j\}.
\]
At every \(s\in[1/2,3/4]\) on this single whole-continuation event, the actual path satisfies
\[
 |Y_s-(s-r/h)W|\le2\varepsilon,\qquad
      |Y_s|\le3,\qquad |V_{hs}|/U_j\le3.                            \tag{11}
\]
The first inequality follows by integrating \(V_t-u\). Let \(\mu_{i,j,s}={\mathbb E}_{i,j}[\mathbf1_{E_{i,j}}\delta_{Y_s}]\). It has mass between \(1-\eta\) and one, satisfies (8)--(9) as a submeasure, and, on the same joint realization, is within \(2\varepsilon\) of the ideal path \(Y_s^*=(s-r/h)W\) except for the removed mass at most \(\eta\). The law of the *unrestricted ideal* path is exactly the same for the two colors and for all shells. Quietness may depend on the tag and the entire future, so the conditional ideal law given quietness need not be common; the error \(\eta\) must be retained.

Finally on a post-tag prehistory within \(\varepsilon U_j\) of \(u\), at physical times in \([h/2,3h/4]\) one can thin to a finite genuine second subchannel of density \(b_d'\lambda |c|^{-d-\sigma}dc\,dt\) on \(|c|\ge L U_j,\ L\ge8\), and record its first point. This channel is dominated by the original true row because \(|V_{t-}|\le3U_j\). On \(E_{i,j}\) the prehistory gate is satisfied and no earlier second mark could have occurred. Compensating the true second record first, and only then lowering its nonnegative integrand to the event \(E_{i,j}\), shows that the actual joint record law in \((s,y,c)\) dominates
\[
              m_j\, h\,b_d'\lambda {\bf1}_{|c|\ge L U_j}
                  |c|^{-d-\sigma}\,dc\,ds\,\mu_{i,j,s}(dy).         \tag{12}
\]
The physical receiving position is \(hU_jy\), and the true postvelocity is \(c\). The lower measure (12) need not itself be a stopping-time law. It is *dominated* by the genuine first-second receipt, which suffices to test separate nonnegative native slacks. Across all \(j\) the cohorts in (6) are disjoint and every full path has at most one second record; choose the fallback stopping time \(h\) if there is no retained second record. Thus the sum of nonnegative costs over all submeasures from (12) is paid by a single pair of actual stopping-time upper bounds in MAP29. This point prevents multiplying a path budget by the number of first shells.

Inputs: the exact pure-jump physical marginal conventions of MRP and MAP29; LSH29 v1 5b3a20ebd10a09d3156d6537ac6a3980051d7b89 for the one-dimensional small-order limit and its full first-record disintegration. The argument (1)--(12) is a separate all-dimensional preparation for the unrestricted small-order sector.