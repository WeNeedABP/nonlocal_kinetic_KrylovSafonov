# Initial-time characteristic receipts and spatial absolute continuity

**ICT29 v1, 18 November 2026.** Let \(d=1\), \(0<\sigma<2\), and take any existing true kinetic law on a time strip of length at most one, with \(dX=Vdt\), no continuous martingale part, zero symmetric velocity drift, and predictable increment-even row between \(\lambda,\Lambda\) times \(|w|^{-1-\sigma}\). There is no Markov, initial density or moment hypothesis. A single everywhere-available genuine first velocity mark has conditionally absolutely continuous physical time given \((X_t-(t-t_0)v',v')\) if and only if the underlying ordinary-time spatial law has a joint spacetime density. Unconditionally on the row, these conditional times have positive averaged Riesz energy exponents down to the initial time. There is a logarithmic cost at the entrance, sharp for this first mark for every admissible row started at the origin.

## Flat landing measures at arbitrary ages

Set \(a=1+1/\sigma\). Let \(0<\nu<1\) be the exponent \(\beta_{\rm SVP}/(1+\sigma)\) from SVP29 (2) for the difference of two independent scalar kinetic copies. Thus \(0<\nu<1/a\). Let \(0\le\mu_t\le C_0\,\mathrm{Law}(X_t)\) be measurable finite sender measures and let \(\chi\in C_c^\infty(\mathbb R)\) be nonnegative. For fixed bounded \(t_0\) define
\[
 {\cal R}(dt,db,dv')=dt\,\chi(v')\,dv'\,
        (x\mapsto x-(t-t_0)v')_\#\mu_t(db).
 \tag{1}
\]
On the whole strip, including its entrance, the projection of (1) to \(p=(b,v')\) has density \(F\) with a uniform \(B^{\nu/2}_{2,\infty}(\mathbb R^2)\) bound. It belongs to \(H^\gamma\) for \(\gamma<\nu/2\) and weak \(L^{4/(2-\nu)}\). Domination by (1) passes the \(L^2\), weak \(L^p\) and positive energy bounds below to any selected genuine submeasure. Sobolev/Besov regularity is asserted for the displayed flat measure. Constants may depend on the stated row tuple, the profile, \(C_0\), the strip and \(t_0\).

Here is the shifted estimate behind the initial-time conclusion. On a time cell \(L=[b_0,b_0+H]\) with \(0<H\le1\), for \(0\le h<H\),
\[
 \int_{b_0}^{b_0+H-h}
    \iint {\bf1}_{|x-y|\le r}\,\mu_{s+h}(dx)\mu_s(dy)\,ds
       \le C H\min\{1,(r/H^a)^\nu\}.                              \tag{2}
\]
Use two independent copies of the original physical law, the first begun for this comparison at \(b_0+h\) and the other at \(b_0\). In their joint elapsed-time filtration the difference has position derivative the relative velocity and actual predictable jump row the sum of the two scalar even rows, the second reflected in its increment. There are no simultaneous jumps: on each pair of finite annuli condition on the countable jump times of one independent copy and use the absolutely continuous time compensator of the other. The two shifted original martingales remain martingales in the independent product filtration. After rescaling time by \(H\), velocity by \(H^{1/\sigma}\), and position by \(H^a\), the row bounds stay between \(2\lambda,2\Lambda\). SVP29 (2) on the set \([-r/H^a,r/H^a]\), with possibly unbounded random initial phase and the deterministic terminal cutoff, proves (2). Domination deals with all sender restrictions after taking the independent product. A strip shorter than one can also be treated with the corresponding length factors in (2).

At \(h=0\), multiplying the product measure by the Gaussian \(e^{-R^2(x-y)^2/4}\) and integrating first in ordinary time gives a bound \(C R^{-\nu}\) on the unit-scale strip for \(R\ge1\), by summing spatial annuli in (2). Since
\[
 \int_{\mathbb R} e^{-\xi^2/R^2}|\widehat\mu_t(\xi)|^2d\xi
   =\sqrt{\pi}R\iint e^{-R^2(x-y)^2/4}\,d\mu_t(x)d\mu_t(y),
\]
the time-integrated \(\xi\)-shell square norm is \(O(R^{1-\nu})\). At fixed \(\xi\ne0\), time Plancherel after the change \(u=\xi v'\) bounds the \(L^2_{v'}\) square norm of the partial transform of the projection by \(2\pi\|\chi\|_\infty^2|\xi|^{-1}\int|\widehat\mu_t(\xi)|^2dt\). Its \(\xi\)-shell costs \(O(R^{-\nu})\). The complementary cone \(|\eta|>2(1+\sup|t-t_0|)|\xi|\) in the joint transform is rapidly decreasing because its integrand contains \(\widehat\chi(\eta-(t-t_0)\xi)\). Bounded frequencies cost finite mass and compact velocity support. This proves the stated joint Besov bound, and shell summation with the low/high frequency split of CRS29 yields the Sobolev and weak \(L^p\) assertions. On a buffered strip the fixed-time WRC29 exponent from CRS29 can be used as well, giving the maximum of the two valid exponents there.

## Exact paired conditional times and the logarithmic cell bound

Disintegrate \({\cal R}(dt,dp)=K_p(dt)\,dp\), so that \(K_p(I)=F(p)\). The following equality of finite measures holds off \(t=s\):
\[
 \int_{\mathbb R^2} K_p(dt)K_p(ds)\,dp
  ={dt\,ds\over |t-s|}
       \iint \chi\!\left({x-y\over t-s}\right)^2
                  \mu_t(dx)\mu_s(dy).                               \tag{3}
\]
Both sides use unnormalized genuine slices of (1). To verify this, mollify only the intercept \(b\) at radius \(\epsilon\), using a compact smooth nonnegative approximate identity. For any bounded continuous time weight \(f\), the resulting weighted phase density is the \(b\)-convolution of \(\int f\,dK_p\), and converges strongly in \(L^2(dp)\) by domination by \(\|f\|_\infty F\). Thus the averaged products of the mollified kernels converge weakly as finite measures on the compact time square. Product time tests determine the limit by uniform approximation. In the mollified product the velocity integral is
\[
  \int \chi(v')^2\psi_\epsilon((x-y)-(t-s)v')\,dv',
\]
where \(\psi_\epsilon\) is the unit-mass autocorrelation of the intercept mollifier. At \(t\ne s\) it converges to the right-hand kernel in (3); uniform domination on \(|t-s|\ge h_0>0\) gives the off-diagonal identity. At lag \(h>0\) the mollified integrand is bounded by
\[
 C\,\max(h,\epsilon)^{-1}
       {\bf1}_{|x-y|\le C\max(h,\epsilon)} .
\]
On a unit-scale strip (2) integrated along each lag bounds the averaged contribution of \(|t-s|<l\) by \(C\int_0^l h^{\nu-1}dh\), uniformly in \(\epsilon\). The same conclusion with a fixed strip constant holds on a shorter strip. Weak convergence against continuous cutoffs near the diagonal proves zero diagonal mass. In particular the conditional first-mark time measures have no atoms for almost every positive-density phase. No independence of two actual marked times given their common phase is postulated by (3). The left side is the product of the conditional measures with respect to the same observed phase.

For \(L\) of length \(H\le1\), (2), (3) and compact velocity support give
\[
 \begin{split}
 \int K_p(L)^2\,dp&\le C H\,[1+\log(1/H)],\\
 \int dp\iint_{L^2}|t-s|^{-\gamma}\,dK_p(t)dK_p(s)
        &\le C_\gamma H^{1-a\gamma},\qquad 0<\gamma<\nu .           \tag{4}
 \end{split}
\]
Indeed, integrate \(CH h^{-1-\gamma}\min(1,(h/H^a)^\nu)\) over \(0<h<H\), splitting at \(H^a\). Setting \(\gamma=0\) gives the first line, including its logarithm. On the full strip, summing \(\int K_p(L_i)^2dp\) over any disjoint grid of cell lengths at most \(H\) also gives \(C H^\nu\), by restricting (3) to \(|t-s|\le H\) and applying the unit-scale version of (2) once. All estimates are for unnormalized mass. Normalized conditional laws with positive finite mass have finite individual energy for every \(\gamma<\nu\), hence every positive-mass Borel subset of their support has Hausdorff dimension at least \(\nu\).

## One genuine first tag detects spatial absolute continuity

Choose \(\chi\) nonzero, and \(j(v)=c(1+|v|)^{-1-\sigma}>0\). Take \(c\) small enough that \(j(v)\chi(v')\le\frac12\lambda|v'-v|^{-1-\sigma}\) for \(v'\ne v\), using the fixed compact support of \(\chi\). Label the original countable velocity jumps independently conditional on the entire original experiment, with success probability
\[
 P_s={j(V_{s-})\,\chi(V_s)\over q_s(\Delta V_s)|\Delta V_s|^{-1-\sigma}}
       \le\tfrac12 .
\]
This is ordinary independent marking of a physical point process, definable on finite mark annuli and their countable union, with no feedback on the original row. Retain only the first success \(\tau\). Its full candidate intensity is bounded by \(\|j\|_\infty\int\chi\). Compensation under the original experiment gives \(E\sum_{s\le1}P_s\le \|j\|_\infty\int\chi\). Thus \(\sum P_s<\infty\) almost surely and the conditional probability of no earlier tag \(\prod_{u<s}(1-P_u)\) is strictly positive at every time of this original trajectory. The first-tag compensator now gives exactly (1) with
\[
 \mu_t(dx)=E\big[{\bf1}_{\tau\ge t}\,j(V_{t-})\,{\bf1}_{X_t\in dx}\big].
\]
This finite genuine channel is available even at unbounded original velocities. Strict positivity of both the conditional survival product and \(j\) implies equivalence of the measures \(dt\,\mu_t(dx)\) and \(dt\,\mathrm{Law}(X_t)(dx)\). It gives no uniform reverse density bound.

The change \((t,x,v')\mapsto(t,x-(t-t_0)v',v')\) preserves product Lebesgue measure. Consequently the original spatial law \(dt\,\mathrm{Law}(X_t)(dx)\) is absolutely continuous in \((t,x)\) if and only if \(K_p\ll dt\) for almost every \(p\) carrying this single first-tag channel. Indeed absolute continuity of its joint time-phase law is equivalent, by the shear and \(\int\chi>0\), to absolute continuity of \(dt\,\mu_t(dx)\). It is also equivalent by Fubini and disintegration to the asserted slice condition. When \(dt\,\mu_t(dx)=\rho(t,x)\,dt\,dx\), the unnormalized kernel density is exactly \(\chi(v')\rho(t,b+(t-t_0)v')\). Its \(L^p(dt\,db\,dv')\) norm equals \(\|\chi\|_p\|\rho\|_p\) for \(1\le p\le\infty\). This is an equivalence of qualitative absolute continuity for the underlying unweighted spatial law.

## Sharp entrance cost for every true row

Start at \(X_0=V_0=0\) and take the preceding genuine first tag with \(\chi\) bounded below by a positive constant on a neighborhood of zero. There are \(m,B,H_0>0\) depending only on the displayed data such that, for \(0<t\le H\le H_0\),
\[
               \mu_t([-B H^a,B H^a])\ge m .                         \tag{5}
\]
The upper stable maximal estimate gives probability at least \(3/4\) that \(\sup_{r\le H}|V_r|\le B H^{1/\sigma}\), with \(B\) fixed large. Then \(|X_t|\le B H^a\) and \(j(V_{t-})\) is bounded below for small \(H\). The probability of any earlier tag is at most \(CH\) by the bounded intensity; subtract it on this event. No lower spatial density or heat kernel has been assumed.

Take \(L=[H/2,H]\). When \(t,s\in L\) and \(A H^a\le |t-s|\le H/4\), the product of the two sets in (5) has mass at least \(m^2\) and all slopes \((x-y)/(t-s)\) there lie where \(\chi\) is bounded below, by choosing \(A\) sufficiently large. Formula (3) bounds the lag density on this time range from below by \(c/|t-s|\). Integrating in the cell yields
\[
 \int K_p(L)^2\,dp\ge c H\log(1/H)
\]
for all small \(H\). The same bound applies to the first cell \([0,H]\). For any fixed \(\gamma>0\), using only \(A H^a\le |t-s|\le2A H^a\) gives the same-cell energy lower bound \(c_\gamma H^{1-a\gamma}\). Thus both lines of (4) have sharp entrance decay throughout their proven range. Summing over disjoint dyadic \(L\) shows that the averaged conditional \(\gamma\)-energy on every initial strip is infinite for \(\gamma\ge 1/a=\sigma/(1+\sigma)\), including the endpoint. This conclusion already holds for a constant row. It concerns the integral over observed phase of the unnormalized conditional energy; it does not imply that a typical conditional law has infinite energy or is singular in time.

Dependencies: SVP29 `b35d12be5656e76e42f7d41be8fc8c506e73f5a1`, independent audit `b8992c5eafc9f018ff33183d7cbe5c349c8a7b70`; CRS29 `a56c88127a535d4d32b707e2debaf25eb0fe9466` for the buffered estimate and the recorded shell-to-weak-\(L^p\) argument; WRC29 `955a7ed343a99226d30e4b59a594b14b0d19e28b`; PH2 maximal bound `74d190becf40462d9a469b9a74a21972569cb871`. Whether every admissible row has an absolutely continuous ordinary-time spatial law remains unresolved.
