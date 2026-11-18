# Inverse-power native transport under a finite marked steering entropy

18 November 2026. MSE29 v1. This extends FOR29's frozen observed row to a genuine controlled row, whose marked correlation with the native increment is paid entirely by its rate entropy. The cost is uniform in the native weight floor.

Let \(u\in[0,1]\) be a true native submartingale as in FOR29. Fix \(a>0,p>0\), write \(d=1-u\), and set
\[
 V(u)=[a/(a+d)]^p,\qquad l(u)=V_u/V=p/(a+d).
\]
Use a fixed positive convolution \(G\) of a fixed linear projection of free phase and \(y=E[V(u)G(Y-Z)]\). Let \(\Pi_Y\) denote its actual latent sender posterior. Choose a measurable nonnegative marked multiplier \(r(s,Y,\mathrm{latent},w)\) and take a conservative synthetic \(x\) with displayed sender rate
\[
 A(s,Y,w)=E_{\Pi_Y}[q_s(w)r(s,Y,\mathrm{latent},w)] .
\]
Consider finite mark annuli first, retaining the original rate outside the controlled annuli. More generally one uses the same finite-logarithm first-variation hypotheses as FOR29 and the canonical compensated change-of-rate convention described below. Define \(\Phi(r)=r\log r-r+1\), including \(\Phi(0)=1\). Then
\[
  d\int x\log(y/x)\ \ge\
  -(p+1)\!\int x(s,Y) E_{\Pi_Y}\!\int q_s(w)\Phi(r)\,d\nu(w)\,dY\,ds.      \tag{1}
\]
There is no factor \(1/a\) in this bound. The entropy on its right is computed on the declared latent coupling, at its current displayed sender. Convexity generally gives a smaller aggregate-rate entropy, which is not interchangeable with that upper budget without further evidence.

In fact at a genuine mark put \(T=(a+d')/(a+d)>0\), \(S=[(y/x)(Y+l_s(w))]/[(y/x)(Y)]\). Then \(V'/V=T^{-p}\) and \(l(u)\Delta u=-p(T-1)\). After extracting the favorable \(V'(u)dK\) term, the complete directed logarithmic summand divided by \(x q\) is
\[
        r\log S+T^{-p}/S-1+p(T-1).                                   \tag{2}
\]
The real receiving \(d'\) here is the true physical one and the output moves by that same mark. For \(r>0\), minimizing the expression over \(S>0\) first gives
\[
 -\Phi(r)+p[T-1-r\log T].
\]
Minimizing \(T>0\) gives \(-\Phi(r)-p\Phi(r)\), attained algebraically at \(T=r\) before imposing the native range. At \(r=0\) the same lower bound follows directly by dropping the positive terms from (2). Integration proves (1). In particular the possibly large correlation of the change of rate with \(\Delta u\) cannot be discarded for an exponential native weight, whereas (2) does pay it here. Input and output are the same actual exponential-free, inverse-power experiment throughout.

If \(r\) is not even, define \(\bar q=E_{\Pi_Y}q\), which is even at each sender. For finite annular changes use the uncompensated directed perturbation \(\int (A-\bar q)(\phi(Y+l)-\phi(Y))d\nu\) on top of the convention for \(\bar q\). In compensated notation this has the additional small-mark drift \(\int_{|w|<1}l_s(w)(A-\bar q)d\nu\). This is the canonical Girsanov drift for such a change, not an independent steering subsidy. With bounded \(r\) and a locally bounded rate-entropy integral the integral of \(|l_s(w)||A-\bar q|\) on the small marks is finite by Cauchy–Schwarz, bounded ellipticity, \(l_s(w)=O(|w|)\) on bounded time strips and \((r-1)^2\le C\Phi(r)\) on bounded multiplier intervals. Beyond finite annuli (1) is used only with the required well-posed synthetic process and a justified localization/entropy passage; it does not assert uniform solvability for arbitrary controls.

There is a concrete budget at a compact original own anchor. With \(x_0=G*\mu_{\rm own,0}\) the full observed original source, Jensen first conditional on that observation and then on \(d_0\) yields
\[
 -\int x_0\log(y_0/x_0)
 \le p\,E\log(1+d_0/a) \le p\log[1+E d_0/a].
\]
At fixed cap \(R\alpha\), \(E d_0\le C_H/R+o_j(1)\). The negative log price of a truly zero native feature at the fine endpoint is \(p\log(1+1/a)\). For fixed \(R>C_H\) and \(a\downarrow0\), their *difference* tends to \(p\log(R/C_H)\) when the displayed anchor upper bound is used at its limiting value. Thus an arbitrarily small floor does not purchase unlimited extra steering beyond the actual anchor-to-fine ratio. Moreover the endpoint has its declared fixed observation and the original bad probability, not just its one scalar native value. An admissible common-phase communication steering with sufficiently small cumulative entropy would be additional work.

Sources: FOR29 v1 5fd74571aa2c7606d6ac028bfcae5f589a7cf183 for the frozen posterior transport; IPC29 v2 db8c9203f44687ac3ae0aa43d25e0c468d6f030d for the corresponding native inverse-power calculus; SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306 for the actual native submartingale. The finite-rate logarithmic steering comparison and the scalar minimization in both variables are derived here.
