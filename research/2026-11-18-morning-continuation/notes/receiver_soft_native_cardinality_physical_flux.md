# Soft native cardinality and the whole physical receiving flux

18 November 2026. SNC29 v1. A multiaffine observable of the original paths removes the separate first-passage measures in the physical logarithmic calculation. Its full incoming distribution also pays the counted observer in CFR29. The resulting finite-channel propagation still needs a compatible coarse supply.

## Native weights and exact flux

Work on the original fixed SBR28 path law at a single cap \(r=R\alpha<1/4\). Normalize its actual stopped correct hinge \(u_i=a_i/r\in[0,1]\), with \(du_i=dM_i+dK_i\), \(K_i\) continuous increasing. Original paths continue after the real box exit with \(u_i=0\). Conditional on the one unchanged bit use \(k\) independent copies. For \(B>0\) put \(v_j=\exp[-B(1-u_i^j)]\) for color \(i\). Let \(F_j=F_j(v_1,\ldots,v_k)\) be the probability of fewer than \(j\) failures of conditionally independent Bernoulli variables with the specified current success probabilities. Set \(F_j=0\) for \(j\le0\), \(F_j=1\) for \(j>k\). This polynomial weights the entire original population at the current time. It is not a permanent first-passage label. Its time evolution is given by the ordinary multiaffine product rule, since different blocks have no simultaneous jumps or continuous covariation.

At a mark in block \(b\) write \(F_j=C+Dv_b\). Here \(C\ge0\) is the probability that at most \(j-2\) other blocks fail, and \(D\ge0\) is the probability of exactly \(j-1\) such failures. In particular \(Dv_b\le F_j\) and \(F_j'=C+Dv_b'\ge C\ge F_{j-1}\), with the latter \(F_{j-1}\) evaluated at the sender.

Fix a positive regular observation kernel \(G\) of the full free phase, a point of observation, and a sender. Write \(g=G_\mathrm{rec}/G_\mathrm{send}\), where \(G_\mathrm{rec}\) uses the real marked receiving phase and the same observed point. The complete physical derivative of \(GF_j\), divided by \(G_\mathrm{send}\), consists of the favorable measure \(B Dv_b\,dK_i^b\) and the directed integrand
\[
 q\{C(g-1)+Dv_b[g e^{B\Delta u_i^b}-1-B\Delta u_i^b]\}.              \tag{1}
\]
The usual first-order velocity compensation cancels on symmetric pairing. This follows by expanding the compensated exponential and the true kernel/feature product, as in XDE29; all other block variables have their existing instantaneous values. No terminal-test projection, changing threshold, receipt redraw or level density occurs. The identity first holds on finite annuli and then under the bounded stopped bracket and positive-floor localization used in XDE29.

For every \(0\le e<1\), the quantity in (1) is at least
\[
 e q g F_j'+q F_j\max\{\log[(1-e)g],-1-B\}.                          \tag{2}
\]
Indeed \(a-1\ge\log a\) and \(a e^b-1-b\ge\log a\) for \(a>0\). For the second lower bound drop the positive exponentials and use \(|\Delta u_i^b|\le1\). The explicit term is a fraction of the **actual** marked incoming soft population. Both bounds apply before any Euler weighting and to every mark orientation.

## A complete counted-channel comparison

As in CFR29, use an independent deterministic matched auxiliary intensity \(m_s(w)\nu(dw)\) in each block, \(0\le m_s\le m_{\max}<q_{\rm lo}\). A specified even finite-mean subchannel counts all its marks. Let \(G_n\) denote the unnormalized full future displacement density when the total counted number is \(n\). An independent positive smooth terminal convolution fixed in free coordinates may be included in each \(G_n\). With \(y_j\) the physical law weighted by \(F_j\), set \(Y_j=\sum_{n\ge0}G_n*y_{j-n}\). The auxiliary derivative on its counted channel is exactly \(-m\tau_wY_{j-1}+mY_j\) per mark. Apply (2) at each \(n\) with \(e=m/q_{\rm lo}\) there and \(e=0\) off the channel. Since the original \(q\ge q_{\rm lo}\) and \(F_{j-n}'\ge F_{j-n-1}\), the explicit incoming term pays the entire adverse translated \(m\tau_wY_{j-1}\) pointwise after summing. This payment needs neither positivity of a post-subtraction conditional coefficient at the same cap nor a comparison of two optimized output densities. On an additional uncounted auxiliary channel its true same-index derivative remains.

There is a direct finite-channel Gaussian consequence that does not require any conditional-count derivative estimate. Take a common fixed terminal Gaussian in free phase with covariance \(\Gamma>0\), a product across the blocks. Each \(G_n\) is a mixture of translates of this Gaussian. Thus for a displacement \(l=D_s^b w\),
\[
 \log G_n(y+l)+\log G_n(y-l)-2\log G_n(y)
                 \ge -l^T\Gamma^{-1}l .
\]
For a nonzero Gaussian mixture this follows by writing its product with \(\exp(y^T\Gamma^{-1}y/2)\) as a Laplace transform of a positive measure; its logarithm is convex. Zero slices are omitted. Put \(\kappa_s=\max_b\|\Gamma^{-1/2}D_s^b\|_{\rm op}\). After pairing (2) the residual in each block is bounded below by
\[
 -Cq_{\rm hi} G_n F_{j-n}
       \{\min(\kappa_s^2|w|^2,1+B)+{\bf1}_{\rm counted}m_s(w)\},
\]
where \(C\) also depends on \(q_{\rm lo},m_{\max}\). Use \(-\log(1-m/q_{\rm lo})\le C m\) and the better of the two *paired* lower bounds. By polar integration and (2), when every auxiliary moving mark is in this finite-mean counted channel,
\[
 \partial_sY_j(s,y)\ge
 -C k\left[\kappa_s^\sigma(1+B)^{1-\sigma/2}
          + \int m_s(w)\nu(dw)\right]Y_j(s,y).                       \tag{3}
\]
For unequal block channels replace \(k\int m_s\,d\nu\) by the sum of the respective intensities. This is a measure inequality in time, with the canonical positive-floor traces. Finite mark localization and monotone control of the displayed negative part justify the lower integral. The finite-channel assumption is substantive. The result applies directly to the density and hence to the true nonnegative first variations of an increasing homogeneous risk. A soft gate can therefore propagate without any uncontrolled original small-mark or continuous deletion in (3). The initial supply of its particular counted experiment is still decisive.

## Actual coarse and fine faces

At the own anchor \(E_i(1-u_i)\le C_H/R+o_j(1)\) at fixed parameters. Jensen gives \(E_i v_i\ge\exp[-B(C_H/R+o_j(1))]\). On a compact with probability at least a fixed positive constant, the same statement for its conditional mean uses the corresponding fixed constant factor. Hence the true all-success native component costs at most \(O(kB/R)\) in its negative log mass. To infer a coarse common output density still requires the actual observation, its count restriction and the geometry of the two compact source sets.

At any fixed fine time use the physical support neighborhoods of NST29/OTR29 for the fixed cap. Suppose the ordinary full product observation channels have independent one-block output noise whose probability of leaving each correct neighborhood is at most \(p\) from a true source with \(u_i>0\). At a true source with \(u_i=0\) its soft success has probability \(e^{-B}\). For \(1\le q\le k-\lfloor k/2\rfloor\), a surviving soft tuple has at least \(t_*=k-q+1\) successes. A wrong majority requires \(\ell=t_*-\lfloor k/2\rfloor\) of the successfully declared blocks to give an incorrect one-block decision. Conditional on true paths the independent observations and independent Bernoulli samples give an unnormalized mistake bound
\[
 {k\choose\ell}(p+e^{-B})^\ell .                                     \tag{4}
\]
The count-augmented \(Y_q\le (\sum_nG_n)*y_q\), so the same unconditional bound holds there. No conditional independence after selecting a number of virtual marks is assumed.

If the only initial smoothing large enough to bridge separate anchors comes from counted future marks, a large lower coarse overlap does not follow from native mass alone. For example, in a product of concentrated distinct anchors, each coordinate that needs shifting spends a virtual mark for at least one color unless the terminal blur supplies that shift. The total count allowance across the two colors is at most \(2q-2<k\). An initially useful uncounted core or another genuine comparison must pay for the remaining coordinates. If an uncounted moving core is used, its same-index negative generator is absent from neither (1) nor the final budget; it was excluded only in the explicitly finite-channel specialization (3). Thus (3)–(4) do not establish the target by themselves.

Sources are SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306, XDE29 v2 4234bb2df5996d237dbf5afa39ab79056f989475 (matching review 71df9e8fed2a6d18daea7f15ddf7ca266c6b4d94), OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e (review d5190ba9f2d942112d2587b01f9521da192aff58), and CFR29 v1 371c7be7359aa8f99ec63236c334336db43aa5de for the counted future derivative. The soft source calculus, positive incoming reservation and its finite-channel inequality are derived here.
