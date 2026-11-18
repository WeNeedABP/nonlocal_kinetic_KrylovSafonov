# Independent audit of IPC29 v1

18 November 2026. Frozen proof **b88d07bd1405a7f4e62b7bdbfcb213c8ab23066a**, intended path `notes/receiver_inverse_power_small_drop_absorption.md`. Verdict: **the marked inequalities (1)–(3), the cap-radius interface, and the stated \(p=B\) large-parameter example pass.** For an exterior tail criterion uniform in independently varying \(p,B\), the logarithm of \(p+1\) and the multiplier prefactor must be included.

Write \(s(u)=1+B(1-u)/p\). For \(V=s^{-p}\), differentiating gives \(V'=B s^{-p-1}\), \(V''=B^2(1+1/p)s^{-p-2}\), \(V'/V=B/s\), and \(VV''/(V')^2=1+1/p\). The range is \([(1+B/p)^{-p},1]\). Also \(\log V(u)\ge-B(1-u)\), so Jensen gives \(EV\ge e^{-B E(1-u)}\) on the actual own-color anchor. The choice \(p=B\) gives \(V_{\min}=2^{-B}\).

At a genuine sender let \(a=m/q\), \(u'\) its actual marked receiving value and \(v\) range along the segment joining them. Assumption (1) and monotonicity give \(V(v)\ge(p+1)aV(u)\). Thus \(V(v)-aV(u)>0\) on that segment, including \(a=0\). Direct calculation yields
\[
 (V(v)-aV(u))V''(v)-V'(v)^2
   =\frac{V'(v)^2}{p}\!\left[1-\frac{(p+1)aV(u)}{V(v)}\right]\ge0.
\]
The tangent inequality for the convex function \(\log[V(v)-aV(u)]\) yields exactly (2), with the signed \(\Delta u=u'-u\) and denominator \(1-a\). It applies equally to positive and negative true jumps rather than selecting only favorable directions.

Let \(r=V(u')/V(u)\), \(g=G_{\rm rec}/G_{\rm send}\) and \(L=V'/V\) at the source. The combined physical and matched-reference directed integrand divided by \(qG_{\rm send}V(u)\) is
\[
 g(r-a)-(1-a)-L\Delta u.
\]
Here the physical term is \(gr-1-L\Delta u\) from the original submartingale product, and the actual uncounted auxiliary subtraction is \(-a(g-1)\) at the same mark. Positivity of \(r-a\) and \(x-1\ge\log x\) lower-bound the displayed integrand by
\((1-a)\log g+(1-a)\log[(r-a)/(1-a)]-L\Delta u\). The final two terms have nonnegative sum by (2). This proves (3), including its coefficient \(q-m\). The continuous stopped compensator has weight \(G V'(u)\ge0\), the true marked overshoot enters through \(u'\), and the usual small-velocity linear term cancels by sender evenness when directions are paired. For \(F=C+DV\) with \(C,D\ge0\), the \(C\) term contributes \(C(q-m)(g-1)\ge C(q-m)\log g\), and linearity gives the bound for the actual full sender weight. Price any other marked or observation components under their own equations.

If \(|B\Delta u|\le b\), the \(B\)-Lipschitz logarithm of \(V\) implies \(r\ge e^{-b}\); hence \(m/q\le e^{-b}/(p+1)\) suffices. With no drop restriction, \(r\ge v_{\min}\) gives the sufficient \(m/q\le v_{\min}/(p+1)\). Independently checking these conditions at each original sender is essential if a cap cutoff or box exit may change the feature. A uniform actual modulus \(|\Delta u|\le C_r|w|^\alpha+\varepsilon_j\), \(B\varepsilon_j\le b/2\), permits \(r_B=(b/(2BC_r))^{1/\alpha}\). This is a claim at fixed \(\alpha,r\) and finite \(B\) before the approximation limit, and \(\log(1/r_B)=O_{\alpha,r,b}(\log(2+B))\) when the other stated constants are fixed.

More precisely, if \(m(w)\le m_0\exp[-D\log^2(2+|w|h^{-1/\sigma})]\), the conservative sufficient exterior requirement for all \(|w|>r_B\) is
\[
 D\log^2(2+r_B h^{-1/\sigma})
 \ \ge\ \log\!\left[\frac{m_0(p+1)}{q_{\rm lo}v_{\min}}\right].
\]
A nonpositive right side is already covered. For \(p=B\to\infty\) and fixed structural \(m_0/q_{\rm lo}\) the right side is \(B\log2+\log(B+1)+O(1)\), giving precisely the additional order \(\sqrt B\) in logarithmic age asserted for that example. A shorthand comparison with \(|\log v_{\min}|\) alone cannot be uniform over independently varying \(p,B\). For example if \(B\) is fixed and \(p\to\infty\), then \(|\log v_{\min}|\to B\) but \(\log(p+1)\to\infty\). The exact scalar current does not depend on this asymptotic shorthand.

Matching inputs checked: SBR28 **9cebeda3f0951d201b2f6ed53ee7a56c8be97306**, XDE29 v2 **4234bb2df5996d237dbf5afa39ab79056f989475**, and SNC29 v1 **2e5129acf719076be7fdfc176b08223a96e9a9eb** with review **6024ac0020063ddd195a7fc608b66f30b15c3809**. The local inverse-power comparison does not itself prove a structural coarse-to-fine gap.
