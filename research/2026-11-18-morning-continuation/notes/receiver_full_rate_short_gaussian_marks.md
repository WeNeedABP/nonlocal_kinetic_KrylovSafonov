# Full-rate short uncounted marks and a continuous Gaussian profile

18 November 2026. SCM29 v1. At a fixed terminal Gaussian covariance, the uncounted moving reference can have the full structural lower-row amplitude near zero. On the short scales below, its true adverse same-index derivative is compensated by the original soft physical flux at the same sender. Large Gaussian scores are paid by a ball of genuine physical arrivals. The radius, the transition to a nonzero amplitude on arbitrarily large marks, and sufficient constants are given explicitly.

## Original experiment and constants

Use the SBR28/SNC29 stopped normalized hinge \(u\in[0,1]\) and its full conditional original law, with \(du=dM+dK\), \(K\) continuous increasing and no continuous martingale component. The actual even physical row is \(\lambda\le q(w)\le\Lambda\) multiplying \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\). Conditional on the same immutable bit the \(k\) original blocks are independent. In a moving block the soft cardinality weight is \(F_j=C_0+D_0v\), \(v=\exp[-B(1-u)]\), \(C_0,D_0\ge0\), as in SNC29. Thus \(B>0\) and the real marked logarithmic increments \(b_\pm=B\Delta_\pm u\) lie in \([-B,B]\). The mass may also use any fixed choice of \(j\) with its standard constant-gate conventions.

Let \(\Gamma>0\) be a fixed terminal Gaussian covariance in free phase, \(D_s^b w=(-sw,w)\) in the moving block \(b\), and put \(\kappa_b=\|\Gamma^{-1/2}D_s^b\|_{\rm op}\). Coefficients below may vary measurably in physical time. All the radii are at the actual sender time \(s\) and use \(\rho=\kappa_b|w|\). The independent uncounted future reference is a deterministic even additive channel. Its physical derivative at its moving lower horizon has sign **minus** the compensated same-index translation generator. Denote the full observed soft subdensity, including the terminal Gaussian, by \(Y_j\). The following constants are one explicit sufficient choice. They are uniform in \(B,k,\Gamma,s\).
\[
 n=1+B,\qquad \beta=\max\!\left\{\frac12,\frac{\sigma}{2(2-\sigma)}\right\},
 \qquad a=\frac{23}{128}.
\]
Let \(S_d=|\mathbb S^{d-1}|\), \(v_d=|B_1^d|\), and set
\[
 K=\frac{S_d}{2-\sigma},\quad P_\nu=S_d\left(\frac1{2-\sigma}+\frac1\sigma\right),
 \quad b_d=v_d\,8^\sigma5^{-(d+\sigma)},\qquad
 \chi=\frac{4K}{b_d}.
\]
Define \(\log^+t=\max(0,\log t)\) and take
\[
 D=\max\!\left(2,\frac{24}{a},\sqrt{\frac4a\log^+\chi}\right).
\]
To specify the long-mark plateau, put
\[
 I_\sigma=e^2\!\left(2^{1+\sigma}+
        \frac{216 e^{-3}2^{\sigma-3}}{2-\sigma}\right),\qquad
 c_\sigma=\min\!\left(\frac18,\frac{3^{-1-\sigma}}{4I_\sigma}\right),
 \quad c_0=\log(2/c_\sigma),\qquad A=\max(2D,1+c_0).
\]
Either of the following upper bounds on the uncounted multiplier \(m_s(w)\) is sufficient:
\[
 \begin{split}
 &m_s(w)\le \lambda\,{\bf1}_{\{\rho\le n^{-\beta}\}},\tag{1}\\
 &m_s(w)\le \lambda\max\!\left\{e^{-A n^\beta\rho},(c_\sigma/2)e^{-B}\right\}.
                                                               \tag{2}
 \end{split}
\]
The second profile is continuous and equals \(\lambda\) at \(\rho=0\). In (1) and (2) the net current from each moving block, integrated over its actual marks, is bounded below by minus
\[
 \mathcal C\,\kappa_b^\sigma n^{1-\sigma/2}Y_j,\qquad
 \mathcal C=\Lambda P_\nu(2^{1-\sigma/2}+5/2)
 +\lambda D^2\!\left[K e^D+ S_d\Gamma_{\!E}(2-\sigma)(2/A)^{2-\sigma}\right],
                                                               \tag{3}
\]
with the displayed sufficient constant. Here \(\Gamma_{\!E}\) is Euler's gamma function. In particular \(d_sY_j(s,z)\ge-\mathcal C n^{1-\sigma/2}\sum_b\kappa_b^\sigma Y_j(s,z)\,ds\) with the canonical traces. The usual paired \(1/2\) can only improve the displayed sufficient constant. Both multipliers can have infinite total activity near zero.

## Low and high scores

Condition on the original sender and each latent future displacement in its current Gaussian mixture. For this Gaussian component its two true translation ratios are
\[
 g_\pm=e^{-Q/2\pm U},\qquad U=p\cdot w,\qquad
 Q=|\Gamma^{-1/2}D_s^bw|^2\le\kappa_b^2|w|^2.
\]
Write \(P=|p|/\kappa_b\). The exact paired physical expression multiplying \(D_0v\) after division by the sending Gaussian is \(q_*(w)H_0(w)\) on any chosen fixed fraction \(q_*\) of the original row, with
\[
 H_0=\sum_\pm(g_\pm e^{b_\pm}-1-b_\pm).
\]
The actual uncounted auxiliary contribution multiplying the same sender weight is \(-m_s(w)(g_++g_--2)\). The constant gate coefficient \(C_0\) has exactly these expressions with \(b_\pm=0\). Both terms can therefore be estimated by the same calculation. Use \(q_*=q\) for (1), or \(q/2\) for the central part of (2). In both cases \(\lambda/2\le q_*\le\Lambda\).

The scalar bound \(g e^b-1-b\ge\log g\), together with \(b_\pm\le B\), gives \(H_0\ge-\min(Q,2n)\). Its stable integral costs at most \(\Lambda P_\nu\kappa_b^\sigma(2n)^{1-\sigma/2}\). For the adverse observer use
\[
 [g_++g_--2]_+\le2(\cosh U-1)\le U^2e^{|U|}.
\]
On the hard central support \(\rho\le n^{-\beta}\), this gives an integrated price at most
\[
 \lambda K\kappa_b^\sigma P^2 n^{-\beta(2-\sigma)}e^{P n^{-\beta}}.
\]
If \(P\le D\sqrt n\), the price is at most \(\lambda K D^2 e^D\kappa_b^\sigma n^{1-\sigma/2}\) by the two defining inequalities on \(\beta\). For (2) split at \(\rho_*=(B+c_0)/(A n^\beta)\le\sqrt n\). The central multiplier obeys \(m_s\le\lambda e^{-A n^\beta\rho}\). In the same low-score range, \(A n^\beta-P\ge A n^\beta/2\). Integrating \(\rho^{1-\sigma}e^{-(A n^\beta-P)\rho}\) over the positive line bounds this central price by \(\lambda S_d\Gamma_{\!E}(2-\sigma)(2/A)^{2-\sigma}D^2\kappa_b^\sigma n^{1-\sigma/2}\).

For \(P>D\sqrt n\), choose the actual ball of physical marks
\[
 \mathcal B=B\!\left(\frac{P}{2\kappa_b}\frac p{|p|},\,\frac{P}{8\kappa_b}\right).
\]
There \(U\ge3P^2/8\) and \(Q\le25P^2/64\), so \(g_+e^{b_+}\ge e^{aP^2-B}\). The remaining true arrival is nonnegative and the two sender constants cost at most \(2n\). By the displayed choice of \(D\), \(e^{aP^2-B}\ge4n\). The physical integral therefore contains, besides its preceding global negative majorant, positive gain at least
\[
 (\lambda/4)b_d\,\kappa_b^\sigma P^{-\sigma}e^{aP^2-B}.
\]
Indeed \(\nu(\mathcal B)\ge b_d\kappa_b^\sigma P^{-\sigma}\). This integrates the actual marks of one orientation as part of the symmetric pair. It uses \(b_+\ge-B\) at the real overshooting receiver.

The central support for both versions is contained in \(\rho\le\sqrt n\). Upper-bound its multiplier by \(\lambda\). Its total adverse contribution in the high-score range is at most \(\lambda K\kappa_b^\sigma P^{4-\sigma}e^{P\sqrt n}\), using \(\sqrt n\le P\). The physical gain just displayed dominates: \(B+P\sqrt n\le(1/D^2+1/D)P^2\le aP^2/2\), and \(\log^+\chi+4\log P\le aP^2/2\) by the choice of \(D\) and \(\log P\le P\). This proves the central estimate for (1) or (2) with the same clock (3). It bounds the integrated true marked flux at a fixed sender, rather than claiming domination at every individual mark.

## Long plateau and passage to the physical comparison

For (2), assign the remaining \(q/2\) of the **same** physical generator to the multiplier on \(\rho>\rho_*\). There \(m_s\le(c_\sigma/2)\lambda e^{-B}\), so SUG29's score-annulus estimate applies with structural lower bound \(\lambda/2\). For completeness the constant \(c_\sigma\) above works in its proof. One may use \(1/2\) for the favorable pointwise coefficient on \(B+2\le |U|\le B+3\) and \(5/2\) for the negative \(\min(Q,n)\) coefficient. This follows from \(1+2\log(7/8)>1/2\) and \(H\ge-2n\) for the combined scalar residual when \(m_s e^B/q_*\le1/8\). On projecting to the one-dimensional score, the positive annulus has radial integral at least \(3^{-1-\sigma}n^{-1-\sigma}\). For \(t=B+2\),
\[
 e^{-B}n^{1+\sigma}\int_0^{t}(\cosh u-1)u^{-1-\sigma}\,du\le I_\sigma.
\]
On \(0<u<t/2\), use \(\cosh u-1\le u^2e^{t/2}/2\) and \(t^3e^{-t/2}\le216e^{-3}\). On the remaining interval use \(u^{-1-\sigma}\le(t/2)^{-1-\sigma}\) and \(\cosh u-1\le e^u\). The common dimensional projection factors cancel. The definition of \(c_\sigma\) consequently pays the entire low-score adverse term in SUG29. What remains costs at most \((5/2)\Lambda P_\nu\kappa_b^\sigma n^{1-\sigma/2}\), already included in (3).

The bounds hold componentwise in the latent Gaussian shift before summing the original sender weights \(C_0+D_0v\). The increasing hinge term from \(dK\) is favorable. On a compact positive-width time interval, annular limits may first be taken at each sender and orientation by the compensated original product rule. The negative part before using the high-score gain is integrable after multiplying by the latent Gaussian: the central estimate without the gain is at most a fixed multiple of \(1+P^{4-\sigma}e^{P\sqrt n}\) for fixed \(n,\Gamma,s\), and \(P\le|\Gamma^{-1/2}(z-\text{latent center})|\). This function times the Gaussian is bounded and integrable over output phase. The long plateau has SUG29's Gaussian-polynomial negative majorant. The physical bracket and compensation are those of SNC29. Finite-horizon localization and then the independent observer derivative thus give (3) against the actual subdensity. There is no unweighted integral of the infinite small-mark rate.

A further finite-mean counted multiplier with \(m_{c,\max}<\lambda\) can reserve a fixed fraction \(\theta q\), \(m_{c,\max}/\lambda<\theta<1\), for SNC29's counted-neighbor estimate. Apply (1) or (2) with \((1-\theta)\lambda,(1-\theta)\Lambda\) to the rest, and retain the finite counted price. All proposed operators use their literal matched horizon and the fixed terminal Gaussian. Evaluating the coarse and fine faces remains a question about the chosen original anchors, their separation and the two covariance scales.

The sources are SNC29 v1 **2e5129acf719076be7fdfc176b08223a96e9a9eb** for the native soft first variation and SUG29 v2 **4a7b4325f40fac7f8a501a20ab92b21362332776** for the long-plateau score annulus. SCM29 is a new proof by the receiver reviewer and is submitted for a distinct independent review.
