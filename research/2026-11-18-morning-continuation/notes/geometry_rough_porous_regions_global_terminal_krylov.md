# A global scale-covariant terminal Krylov bound for rough porous coefficient regions

**VPK29 v1, 18 November 2026.** Use the deterministic interface, arbitrary countable componentwise affine rows and standard physical small-mark cutoffs of VPI29 `49e80d953351974ed23bbadcc56e80e798ab2592`. Assume this structure on full phase space. Write
\[
       \nu=d(1+\sigma)/\sigma,\qquad D=d(2+\sigma).
\]
Let \(\theta>0\) be the positive-age PKE29 porous-set exponent of that theorem and \(\kappa>0\) the corresponding WRC29 scalar velocity concentration exponent, decreasing either to at most 1. Put
\[
 b_*=\frac{1+D(\sigma^{-1}+\theta^{-1})}{\kappa},\qquad
 \chi=\frac{1}{1+\nu(1+\sigma b_*)}.
                                                                    \tag{1}
\]
For every elapsed \(0<T\le1\) and every deterministic initial phase, with \(E\subset\mathbb R^d\) Borel, the **whole unrestricted-in-space original cutoff path** satisfies
\[
        \Pr(X_T\in E)\le C\min\{1,(T^{-\nu}|E|)^\chi\}.             \tag{2}
\]
The uniform conditional version holds from stopping times for which the elapsed horizon and observation set are given in the starting information. Time-reversed physical comparison is included. All constants are uniform in the cutoff, covectors, number of components, original state and actual profile. They depend on the original stable tuple and the normalized geometric bounds of VPI29. In particular the true spatial endpoint density is in weak \(L^{1/(1-\chi)}\), and in strong \(L^l\) at every \(1\le l<1/(1-\chi)\), at every positive age.

For a single affine profile on all phase space, an improved exponent independent of interfaces is
\[
      \chi_{\rm affine}=\frac{1}{1+\nu(1+\sigma/\kappa)}.            \tag{3}
\]
More generally if there are only \(N\) distinct grazing hyperplanes in velocity, (2) holds with \(\chi=1/[1+\nu(1+\sigma/\min(\kappa,\theta))]\), with an additional dependence on \(N\). Each covector with \(b\ne0\) contributes the plane \(a+b\cdot v=0\); all profiles with \(b=0\) have no such plane. One may use the same improvement with \(\kappa\) replaced by the uniform positive PKE29 exponent for the closure of the union of all these planes whenever that closure is uniformly porous in ordinary velocity space. No stochastic terminal smoothing or observation noise is added.

## The last flight on its natural kinetic scale

Take any starting velocity \(v_*\) on the last physical interval of length \(h\), on one affine profile \(A(at+b\cdot x,v,w)\). For \(b\ne0\) suppose its **velocity distance** to the grazing plane is \(|a+b\cdot v_*|/|b|\ge 2m\), with \(m>0\). For \(b=0\) omit this condition. Choose a velocity radius \(0<r\le\min(1,m)/8\), and kill on leaving \(B_r(v_*)\). The standard physical cutoffs interlace the same additive \(\lambda\)-stable baseline with the actual finite extra proposals. The affine surrogate may be used exactly as in VPI29 up to any earlier coincident component stop.

Galilean-center at the starting state and kinetically rescale by \(r\). If \(l\) is normalized elapsed time and \(y,z\) are the normalized position, velocity, the affine argument, after a nonzero scalar rescaling and translation, is
\[
           \zeta=l+\omega\cdot y,\qquad
           \omega=\frac{r b}{a+b\cdot v_*},\qquad |\omega|\le 1/16 .
\]
For \(b=0\) use \(\omega=0\). Before velocity exit from \(B_1(0)\), this clock has speed \(A_0(z)=1+\omega\cdot z\in[15/16,17/16]\) and the normalized position has clock speed \(F(z)=z/(1+\omega\cdot z)\). The actual autonomous clock velocity is Markov, with row bounded between \(16\lambda/17\) and \(16\Lambda/15\). The \(C^2\) bounds and the lower singular-value bound for \(F\) are structural: \(DF=I/A_0-z\omega^T/A_0^2\) differs from \(I/A_0\) by at most \((1/16)(16/15)^2\). VCF1–2 `d2c2767aaffa207150a5a540854c49a80cc118ef` therefore gives the Fourier bound with **fixed** constants on this unit ball, uniformly in \(v_*,r,m,\delta,a,b\). Integrating the low and high frequencies yields the killed \(y\) density upper bound \(C(1+q^{-\nu})\) at each positive elapsed clock age \(q\).

The transformation \((l,y)\mapsto(\zeta,y)\) has determinant one, and \(dl=d\zeta/A_0\). At physical normalized age in \([h/(2r^\sigma),h/r^\sigma]\) the clock age is at least \(15h/(32r^\sigma)\). The time-averaging and Fatou argument of VPI29 then gives a physical terminal bound at the specified time. Since \(h\le r^\sigma\), scaling the normalized spatial volume back yields
\[
 \Pr(h<\tau_{B_r(v_*)},\ X_h\in E)
    \le C (h/r^\sigma)^{-\nu} r^{-d(1+\sigma)} |E|
    = C h^{-\nu}|E| .                                               \tag{4}
\]
The powers cancel exactly. This constant is independent of the location and size of the good patch. In (4) the \(X\) center may undergo its original unbounded affine drift; Lebesgue measure and the bound are translation invariant.

## Quantitative true warm-up, including the unbounded phase tails

By Galilean normalization and rescaling by \(T^{1/\sigma}\), it suffices to prove (2) at \(T=1\) from spatial origin and zero velocity. The rescaled interface has porosity up to at least \(R_*\) and has the same free-transport variation constant; all covectors renormalize. The rescaled increment cutoff is again standard. At \(s=1-h\), \(h\le1/2\), the original scalar velocity bound is uniform over the center and normal of any deterministic slab. PKE29 at this same time gives (5) of VPI29. The original maximal even-row inequality and \(X_t=\int_0^t V_l dl\) show that the chance of \(d_K((X_s,V_s),(0,0))>M\) is at most \(CM^{-\sigma}\) for every \(M\ge1\). In particular no stopping is required at large phase size.

Inside that ball, cover by \(C(M/u)^D\) cells of \(d_K\)-diameter \(\le u/8\). The eligibility and connected tube argument of VPI29 has constants independent of \(M\): translating a tube along its center velocity cancels this velocity from the interface-distance calculation. At a cell with \(b_c\ne0\) discard states whose **velocity distance** to its own deterministic plane is \(\le2m\). Each costs at most \(C m^\kappa\) using the normalized normal \(b_c/|b_c|\); no lower bound on \(|b_c|\) is needed. At the remaining states choose \(r=\min(u,m)/8\). Failure of the last velocity flight costs \(C h r^{-\sigma}\); successful paths stay in their original tube and obey (4) by the identical-driver comparison. Thus for \(h\le c u^\sigma,\ Lh^{1/\sigma}\le u\),
\[
 \Pr(X_1\in E)\le C\left[
 M^{-\sigma}+u^\theta+(M/u)^D m^\kappa
       +h r^{-\sigma}+h^{-\nu}|E|\right].                           \tag{5}
\]
For small \(\epsilon>0\), set \(M=\epsilon^{-1/\sigma}\), \(u=\epsilon^{1/\theta}\), \(m=\epsilon^{b_*}\). Since \(D>\kappa\), \(m\le u\). Choose \(h=c\epsilon m^\sigma\) with a sufficiently small fixed constant \(c\). The first four terms in (5) are \(O(\epsilon)\), and the tube-size restrictions hold. Taking \(\epsilon=|E|^\chi\) gives (2) for small volumes; other volumes use mass \(\le1\).

For \(N\) planes, the union of their \(2m\)-neighborhoods costs \(CNm^\kappa\) globally, independently of the cell assignment. A uniformly porous closed union instead costs \(Cm^{\kappa'}\) by nonkinetic PKE29. Take \(m=u=\epsilon^{1/\min(\theta,\kappa)}\) in the finite case, and use \(\kappa'\) in the porous union case. There is no phase-size truncation in this proof: a countable fixed grid covers the whole phase space, and all remaining states have the same last-flight bound. For a single affine profile the interface and phase-cell selection are absent, and \(m=\epsilon^{1/\kappa}\) suffices. This proves (3).

Absolute continuity follows by putting \(|E|=0\) in (2). For the density \(p_T\), applying (2) to \(\{p_T>\lambda_0\}\) gives the weak bound, and interpolation with unit mass gives
\[
       \|p_T\|_{L^l(dx)}\le C_l T^{-\nu(1-1/l)},\qquad
                      1\le l<1/(1-\chi).                            \tag{6}
\]
At equality the same scale bound holds in weak \(L^l\). The result applies conditionally using the actual Markov restarts; in particular the section estimate holds at each separately prescribed time, not only after integration in time.