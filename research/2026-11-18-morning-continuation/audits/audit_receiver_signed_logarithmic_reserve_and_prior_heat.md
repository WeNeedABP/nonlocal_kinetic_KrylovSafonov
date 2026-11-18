# Independent audit of SLC29 v1

18 November 2026. Frozen proof **a7e35cf7c449da15da7df2239a48882fa4444ec7**, intended path `notes/receiver_signed_logarithmic_reserve_and_prior_heat.md`. Verdict: **NO_GAP_FOUND** for the signed bounded-prior inequality, the integrated logarithmic reserve, and the stated endpoint bounds. Below I give the actual-emission Gaussian source formula. It permits an absolute fixed-prior charge, while logarithmic normalization leaves the true likelihood weight at receipt.

## Frozen current and the signed prior inequality

Let \(x\) be the full conservative color of mass one, \(y\) the original stopped rare subdensity, and \(\xi(ds,dz)\) its genuine positive-time removal observed at its actual phase with the prescribed characteristic kernel. On a compact positive-width interval let \(Y=y+\varepsilon x\), \(r=Y/x\), \(t=y/Y\), \(w=e^a\),
\(u=wr/(1+wr)\), and \(v=w\varepsilon/(1+w\varepsilon)\). The positive observer gives \(x>0\); null sets can alternatively be handled by the usual density conventions. The OSR29 frozen row of \(Y\) is the true mixture of the two observed mark rows, so \(t\) attenuates its contrast with that of \(x\). The corresponding PBS29 frozen rough term is \(c xu^2(1-u)t^2/h\), including the number of moving physical axes. Only \(y\) is killed, giving the Euler slope \(w(1-u)^2\) on \(\xi\).

For \(j=x(u-v)\) I get
\[
 -\varepsilon\,\partial_\varepsilon j
 =x\varepsilon w[(1+\varepsilon w)^{-2}-(1+rw)^{-2}]
 = x[V_0-V]=b\ge0
\]
where \(V_0=v(1-v)\) and \(V=(1-t)u(1-u)\). Since \(u\ge v\) and \(0\le v\le1\),
\[
 v^2(1-v)-(1-t^2)u^2(1-u)
   =vV_0-u(1+t)V\le v(V_0-V)\le V_0-V.
\]
Rearranging gives the claimed pointwise comparison of \(xu^2(1-u)t^2\) with \(x[u^2(1-u)-v^2(1-v)]+b\); the difference inside brackets need not alone be positive. The logistic identities give
\((\partial_a-\partial_{aa})j=2x[u^2(1-u)-v^2(1-v)]\). The frozen term \(v\int x\) is constant in the moving physical time. Along \(h=T-s\), \(\varepsilon=\varepsilon_0(h/H)^M\) adds \(+Mb/h\). Thus \(M\ge c\) yields (1), with \((c/2h)(\partial_{aa}-\partial_a)\) and the actual Euler weight of \(\xi\).

## The Gaussian test and the true emission time

Let \(s_0<s_f<T\), \(h_s=T-s\), and \(\mathcal V(s,s_f)=\tfrac c2\log(h_s/h_{s_f})\). For \(S_V f(a)=E f(a-V+\sqrt{2V}G)\), the mild lower bound from (1) is
\[
 J_{s_f}(a)\ \ge\ S_{\mathcal V(s_0,s_f)}J_{s_0}(a)
 -\int_{(s_0,s_f]}\!\!\int
  S_{\mathcal V(s,s_f)}\left[\frac{e^{\,\cdot}}
                 {(1+r_s(z)e^{\,\cdot})^2}\right](a)\,\xi(ds,dz).
\]
This takes the posterior \(r_s(z)=Y_s(z)/x_s(z)\) at its **actual time and receiving phase** and propagates only the immutable prior variable to the output time. The tested price is nonnegative; ordinary Tonelli applies also to singular-continuous time marginals. A rigorous weak derivation uses the Gaussian adjoint as a test with spatial-in-prior cutoff, then removes the cutoff. On the fixed floors \(0\le J_s(a)\le1\), its first and second prior derivatives are bounded by logistic derivative bounds, and the positive marked pairing below is integrable. Approximate the terminal delta in the prior and use prior continuity. When \(c=0\), \(S_0\) is the identity. Use the actual characteristic traces and the true finite removal secant if a separate atomic removal is introduced; the native OTR29 positive-time receipt has no such atom.

The payment can be made explicitly at the emission time. Pointwise the positive source function is at most \(e^b\) at prior \(b\), and \(S_V(e^{\,\cdot})(a)=e^a\) for every \(V\) because the drift is minus half the Gaussian variance. Therefore its integrated fixed-prior price is at most \(e^a|\xi|((s_0,s_f])\), independent of a minimum observation width or a lower bound on \(r_s\). For the native qth-order-statistic receipt this is at most \(e^a\binom{k}{q}a_{\rm fail}^{\,q}\) when using the uniform individual failure bound \(a_{\rm fail}\). This is an **absolute** price; beating the Gaussian-damped coarse signal is a further inequality.

One can also retain the actual local odds. With \(F(b)=e^b/(1+e^b)\) the integrand is \(r^{-1}S_VF'(a+\log r)\). In particular
\[
 S_V\!\left[\frac{e^{\,\cdot}}{(1+re^{\,\cdot})^2}\right](a)
 \le \min\!\left(e^a,\frac1{4r},
  C\frac{e^{a/2}}{\sqrt r}\frac{e^{-V/4}}{\sqrt{1+V}}\right).
\]
The first two bounds are their pointwise majorants after positive heat propagation. For the third complete the Gaussian square to obtain \(e^{a/2}r^{-1/2}e^{-V/4}(G_V*(e^{-b/2}F'(b)))(a+\log r)\). The function convolved is bounded and has integral \(\int_0^\infty t^{-1/2}(1+t)^{-2}dt=\pi/2\). Its convolution is thus bounded by \(C(1+V)^{-1/2}\), including \(V=0\). Here \(V=\mathcal V(s,s_f)\) varies with the emission. Replacing it everywhere by the initial-to-final clock would generally be incorrect.

## Integrating the prior and checking the endpoint costs

For the authentic nonnegative integrands, substitute \(du=u(1-u)\,da\) or \(w=e^a\). Directly:
\[
 \int (u-v)\,da=\log(r/\varepsilon),\quad
 \int xu^2(1-u)t^2\,da=xt^2/2,\quad
 \int b\,da=xt,\quad
 \int \frac{e^a\,da}{(1+re^a)^2}=\frac1r.
\]
For the third identity use the unit integrals of the two logistic derivatives and \(1-t=\varepsilon/r\); \(t\) is independent of the immutable prior. Integrate the **frozen** rough inequality with its full explicit floor derivative; integrating (1) after discarding \(b\) would lose the reserve. Tonelli for the positive rough, cutoff and source terms yields
\[
 d_s H\ge h^{-1}\int x(Mt-ct^2/2)\,ds-\int (x/Y)d\xi.
\]
At fixed positive \(\varepsilon\), \(H\le\log(1+|y|/\varepsilon)\) by Jensen and the true weighted sink is bounded by \(\varepsilon^{-1}|\xi|\). If \(\varepsilon\) moves, use its positive infimum on this compact characteristic. At \(M=c/2\) the remaining production is \(c\int xt(1-t)/(2h)\). A separately introduced true removal dominated in observed measures by \(K y\,ds/h\) spends at most \(K\int xt\,ds/h\), which is paid by raising \(M\) to \(c/2+K\). An ordinary-time or total-probability estimate on an unrelated receiving measure does not imply this density domination. At logarithmic level the true cost is precisely the actual \(\int(x/Y)\,d\xi\); the fixed-prior absolute price \(e^a|\xi|\) cannot be integrated over all priors to replace it.

For a fixed classifier, the rare decision region has \(x\)-mass \(e_0\), and its complement has \(y\)-mass \(e_1\). Conditional Jensen on each gives (3), using \(|y|\le1\) on the rare decision. For \(C>0\), \(m\log(1+C/m)\) is increasing in \(m>0\) since \(\log(1+v)-v/(1+v)\ge0\), and has a zero continuous extension at \(m=0\). This proves both stated substitutions using \(E_0,E_1\). At the mixed coarse face, LTH29's joint log-likelihood mean \(\mathbb E\int x\log(y/x)\ge-Ck\) and convexity of \(u\mapsto\log(1+e^u/\varepsilon_0)\) give the asserted lower bound. The \(C\) here retains LTH29's fixed coarse age, width-exponent gap, original moment and uniform compact good mass hypotheses. Comparing these endpoints with the actual marked quantity, after any desired heat normalization, remains an additional physical estimate.

Inputs checked: OSR29 v1 **825c5b088b9cbf7f1a816b08df24c8c3407499ee**, its independent audit **ccd3e67dce977f51641908c3849b1ca6479c24c2**, PBS29 v1 **208b71a3c871059dfeadddb36c26dec525af736c**, LTH29 v1 **6679b3c62d035ba8a828de4850313dcc88c04ddd**, and its audit **7900ef4f9b36e509e1f1415c4c955c8bde816f6c**.
