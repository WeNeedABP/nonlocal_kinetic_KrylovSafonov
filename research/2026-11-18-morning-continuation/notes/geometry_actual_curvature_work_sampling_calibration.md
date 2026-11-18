# Actual native curvature work can miss repeated full-amplitude characteristic excursions

CWP29 v1, 18 November 2026. This is a calibration of the two sampling measures in CFM29 `300da3dc9fe8ce72a4d2d010201172e3b0152c86`. It uses a single genuine positive stable-comparable row, bounded smooth test fields, and the exact unblurred full-jump work. The tests are not asserted to satisfy the original classical equation, the field-dependent shifted selector, or opposite-color fidelity.

Fix \(d=1\), \(0<\sigma<2\) and the normalized physical strip \(0<t<1\). For a scalar field define
\[
 A_W(t,x,v)=\int|\delta_w^2W(t,x,v)|\,\nu(dw),\qquad
 B_W(t,x,v)=\int|W(t,x,v+w)-W(t,x,v)|^2q(v,w)\,\nu(dw),
 \quad \nu(dw)=|w|^{-1-\sigma}dw.
\]
There exist a fixed Borel deterministic velocity row \(q(v,w)=q(v,-w)\) with fixed \(0<\lambda\le q\le\Lambda<\infty\) and genuine conservative kinetic laws \(X'=V\) as in LVC29 `c95a619e834cacec42042ac15f4505fac8e18587`. For any fixed finite collection of its actual laws, any bounded intervals \(K_x,J_v\) with positive lengths, any fixed time band \(I\Subset(0,1)\) and any finite list of strict interior value bands \(H_\ell=(u_\ell^-,u_\ell^+)\Subset(0,1)\), there are \(C^\infty\) fields \(0\le W_j(t,x,v)\le1\) with the following properties.

1. For every chosen original law,
\[
 \mathbb E\int_0^1
    (A_{W_j}+B_{W_j}+|TW_j|+|W_j|)(t,X_t,V_t)\,dt\longrightarrow0 . \tag{1}
\]
In particular all restricted sign- and level-specific actual sender curvature costs vanish, as does the expected sum of squared differences at the original physical velocity jumps by compensation.
2. There are \(G_j\subset J_v\) with \(|J_v\setminus G_j|\to0\). For every \(v\in G_j,\ b\in K_x\), the material characteristic \(t\mapsto W_j(t,b+t v,v)\) reads both 0 and 1 in each member of an increasingly fine equal partition of \(I\). Hence every fixed positive subwindow of \(I\) eventually contains both values. For either sign, every listed \(H_\ell\) and every fixed \(r>0\),
\[
\begin{split}
 \inf_{b\in K_x,\ v\in G_j}\int_I1_{\{W_j\in H_\ell\}}(TW_j)_\pm
                       (t,b+tv,v)\,dt&\longrightarrow\infty,\\
 \inf_{b\in K_x,\ v\in G_j}\int_I1_{\{W_j\in H_\ell\}}
             \int_{0<|w|<r}(\delta_w^2 W_j)_\pm\,\nu(dw)
                       (t,b+tv,v)\,dt&\longrightarrow\infty .      \tag{2}
\end{split}
\]
Thus the divergence holds for both signs under ordinary phase volume on exactly the same label tube. Lower and upper active value bands for both hinges can be specified in advance. For any finite list of windows, CFM29's true first-tag lower bound also applies to the unaltered actual populations of this example. There is no claim that the rare test pulses are read with uniformly positive first-tag probability.

## Smooth templates and a compact high-mass velocity core

Choose the LVC29 contrast giving an ordinary-time velocity carrier with packing dimension \(<1\); this is possible for all \(\sigma<2\). Let \(B\subset\mathbb R\) be that fixed Lebesgue-null Borel set. For the sum of the finitely many original time-averaged velocity laws, of finite total mass, choose compacts \(L_j\subset B\) such that
\[
                \sum_i\int_0^1\mathbb P_i(V_t\notin L_j)\,dt
                                      \le j^{-4}.
\]
These compacts follow by inner regularity. Choose \(d_j>0\) so \(|J_v\cap\{\operatorname{dist}(v,L_j)\le4d_j\}|\le1/j\); a compact null set has this property by continuity of finite measure from above on bounded sets. Let \(\theta_j\) be a smooth cutoff zero at distance \(\le d_j\) from \(L_j\), one at distance \(\ge3d_j\), with velocity derivatives of order one and two bounded by \(C d_j^{-1},C d_j^{-2}\). It is obtained by convolving a cutoff of the distance with a smaller smooth mollifier. Put \(G_j=J_v\setminus\{\operatorname{dist}(v,L_j)\le4d_j\}\).

Choose a single smooth periodic profile \(u:\mathbb R/(2\pi\mathbb Z)\to[0,1]\) attaining both 0 and 1. For each finite listed \(H_\ell\) require that, for each sign \(\pm\), there are arcs \(D_{\ell,\pm}\) of positive length and increment intervals \(E_{\ell,\pm}\Subset(0,\infty)\) such that
\[
 \vartheta\in D_{\ell,\pm}\ \Longrightarrow\
 u(\vartheta)\in H_\ell,\qquad
            \pm\delta_s^2u(\vartheta)\ge c_\ell>0
              \quad\hbox{for }s\in E_{\ell,\pm}.                  \tag{3}
\]
To construct it, reserve one subarc for an ordinary smooth trip from zero to one and back. On the interior of one disjoint subarc for each band put \(u=c_\ell'+a_\ell\sin(M_\ell\vartheta)\), where \(c_\ell'\) is inside the band and \(a_\ell>0\) keeps the whole sine in it. Choose \(M_\ell\) large enough to fit several complete periods. At inner points with sine near its negative or positive extreme, increments close to \(\pi/M_\ell\) give the two strict second-difference signs while both displaced points remain in the sine portion. Smoothly connect the pieces outside their protected interiors, staying in \([0,1]\). This proves (3) and leaves the 0 and 1 intact.

## Short genuine-time sampling windows

Partition \(I\) into \(j\) open intervals of common length \(\Delta_j=|I|/j\), ignoring endpoints. Choose one center \(a_n\) at first independently and uniformly over the middle half of each interval. Let \(k\to\infty\) be large compared with \(d_j^{-1}\) at this fixed \(j\). Take \(p_0\in C_c^\infty((0,4))\), \(0\le p_0\le1\), identically one on \([1,3]\). Define
\[
 W_{j,k}(t,x,v)=\theta_j(v)\sum_{n=1}^j p_0(k^\sigma(t-a_n))
            u\big(kv+2\pi k^\sigma(t-a_n)\big).                    \tag{4}
\]
Take \(4k^{-\sigma}<\Delta_j/4\) so the supports are disjoint and remain in their own windows. The fields are independent of \(x\), and \(T W_{j,k}=\partial_tW_{j,k}\). On a pulse support their derivatives satisfy \(|\partial_v W|\le C k,\ |\partial_v^2 W|\le C k^2,\ |TW|\le C k^\sigma\), where \(C\) depends only on the fixed templates once \(k d_j\ge1\). The bounds \(|\delta_w^2 W|\le C\min(k^2w^2,1)\) and \(|W(v+w)-W(v)|^2\le C\min(k^2w^2,1)\) show \(A_W+B_W\le C k^\sigma\). At \(v\in L_j\), both fields and their temporal derivatives vanish and the two jump expressions are zero on \(|w|\le d_j\). Hence \(A_W+B_W\le C d_j^{-\sigma}\) there. Outside all pulse times every term in (1) vanishes at every pre- and postvelocity.

For any fixed \(t\), the probability over the random center in its partition interval that the pulse support contains \(t\) is at most \(8k^{-\sigma}/\Delta_j\). Independence from the actual original laws is used just for this deterministic averaging construction. Integrating the preceding bounds gives for the sum of all actual costs in (1), averaged over the centers,
\[
              C j\, d_j^{-\sigma} k^{-\sigma}
                     + C \Delta_j^{-1}j^{-4}.                       \tag{5}
\]
A harmless \(Cj k^{-\sigma}\) can be included if \(d_j>1\); take \(d_j\le1\). The first term uses only the deterministic total support length \(4j k^{-\sigma}\); the second averages the entire uncompensated sender occupation outside \(L_j\). Choose \(k=k_j\) large so the first term tends to zero, \(k_jd_j\to\infty\) and \(k_j\to\infty\). For each \(j\) choose a deterministic collection of pulse centers with total cost no larger than twice (5). This proves (1), simultaneously for the finite populations. The original row and population laws have never been changed. Stopping only decreases each nonnegative integral. The asserted actual squared-jump sum uses the full predictable compensator and equality of pre- and poststate values \(dt\)-almost everywhere; continuous transport adds no jump.

## Both unweighted signed tests on the same value bands

At \(v\in G_j\) the cutoff is one. The central plateau of each pulse gives at least a full rotation of \(u\), so every characteristic reads both exact extreme values. On a full rotation the clipped function \(\min(u_\ell^+-u_\ell^-,(u-u_\ell^-)_+)\) has both positive and negative variation at least \(u_\ell^+-u_\ell^-\). This proves the first line of (2) with a uniform positive contribution from each of the \(j\) pulses. For the second line, in each rotation restrict to phases in \(D_{\ell,\pm}\) and physical increments \(w=s/k_j,\ s\in E_{\ell,\pm}\). All three velocities have \(\theta_j=1\) because \(k_jd_j\to\infty\) and the listed increment intervals are bounded. Also \(|w|<r\) eventually for every fixed \(r>0\). By (3) the signed jump integral is at least \(c_\ell' k_j^\sigma\) on a temporal portion of length \(c_\ell'' k_j^{-\sigma}\), uniformly over the phase shift \(k_jv\). Each pulse therefore costs at least a fixed positive amount for either sign at precisely its requested level band. This proves (2). The sign- and level-specific statements remain valid for \(1-W_j\) after reflecting levels and interchanging second-difference signs.

The preceding construction compares the two measures on the exact nonlinear jump expressions under one full positive row. Its sender occupation almost always sees the low field. In the original sharp classical problem the selected row, the raw equation and the simultaneous reliable opposite colors are coupled to the same field. Those additional relationships are the outstanding mathematical input for converting CFM29's Lebesgue divergence into a contradiction with its native budget.
