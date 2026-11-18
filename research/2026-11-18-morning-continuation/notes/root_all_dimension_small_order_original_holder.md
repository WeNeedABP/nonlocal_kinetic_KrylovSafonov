# The original kinetic Hölder estimate in every dimension at sufficiently small orders

**ASH29 v1, 18 November 2026.** There exist \(c_d,c'_d>0\) depending only on the dimension such that the exact problem in the root launch has an affirmative answer whenever
\[
        0<\sigma=2s\le c_d(\lambda/\Lambda)^2 .
\]
One admissible Euclidean exponent is \(c'_d(\lambda/\Lambda)^2\sigma/(1+\sigma)\), with a finite constant depending on the original fixed tuple. All measurable source-dependent, increment-even, two-sided comparable kernels in the problem are included, with the true full velocity exterior and essential bounded source. In dimension one [LSH29](native_one_dimensional_small_order_holder.md) and [RSO29](root_quantitative_low_order_and_partial_spatial_regularity.md) give the stronger range and exponent linear in the ellipticity ratio. This proof for \(d\ge2\) uses two successive true marks and a full spatial intercept, without any spatial symmetry.

Normalize the original equation to upper multiplier one and lower multiplier \(\theta=\lambda/\Lambda\) by \(t'=\Lambda t,\ x'=\Lambda x,\ v'=v\) before taking a blowup. On the transformed inner target the classical kinetic localization of RSO29 gives uniform fixed buffers, preserves the row bounds on each rescaled cylinder, and retains all receiver velocities. All constants below designated \(C_d,c_d\) may change between displays but are independent of \(\theta,\sigma\) on the stated small-order range. We may decrease that range finitely many times.

## 1. Sharp failure costs, with the order visible

If the same-time kinetic estimate at a fixed \(0<\alpha<\sigma/16\) fails, STF3–5 (substantive blob 13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43) gives an ancient continuous sharp profile \(U\) with exact unit gap at time zero, between anchors \(z_0=(0,0)\) and \(z_1=(x_1,v_1)\), \(|x_1|,|v_1|\le1\). Use the forward-flight convention \(X'=V\). The true laws from each anchor make \(U(t,X_t,V_t)\) real martingales, with original predictable even stable-comparable velocity characteristics, zero symmetric drift, and no continuous velocity martingale (MRP, blob 24bf43568433987c8b6f000bae1ca60d227d8b25). The common sharp same-time phase modulus is \((|\Delta v|^8+|\Delta x|^{8/(1+\sigma)})^{\alpha/8}\).

From the exact-anchor construction [MAP29](native_marginal_anchor_barriers_asynchronous_path_ranges.md) with the uniform small-order bounds of [LSH29, §§1–2](native_one_dimensional_small_order_holder.md), there are two globally nonnegative marginal slacks \(R_i\) with
\[
      E_i R_i(\tau,Z_\tau)\le C_d \alpha H/\sigma^2                 \tag{2}
\]
for every individually genuine stop \(\tau\le H\le1\). The cutoff support in MAP29 is \(B=\exp(\alpha\ell(\rho))\ge\rho^\alpha\), equal to one on a small ball and at the unit contact. Its paired Hessian bound on marks \(|w|\le1\) is \(C_d\alpha |w|^2\); its large-mark bound is \(C_d\alpha(1+\log|w|)|w|^\alpha\), uniformly in \(0<\sigma\le1/2\). Its characteristic transport correction is \(O_d(\alpha)\). The angular area in these estimates is the only new dimension constant relative to LSH29. They give (2) by opposite-anchor comparison and own optional sampling, separately in each original marked filtration. At a pair of honest receipts with the same large velocity \(c\), \(|c|\ge4\), and the exact spatial difference \(X_{t_1}^1-X_{t_0}^0=c(t_1-t_0)\), both supports exceed one. Therefore
\[
 R_0(t_0,Z^0_{t_0})+R_1(t_1,Z^1_{t_1})
       \ge [\,1-(C_d|t_1-t_0|/\sigma)^{\alpha/\sigma}\,]_+.         \tag{3}
\]
Indeed the field values are on one full-dimensional free characteristic. The temporal bound on this line uses the true conditional maximal estimate
\[
 \Pr(\sup_{l\le h}|V_{t+l}-V_t|>y\mid\mathcal F_t)
       \le\min(1,C_d h y^{-\sigma}/\sigma).
\]
Splitting outer marks from the even compensated inner second moment proves it, including at stopping times. Integration of the \(\alpha\)-moment against the sharp same-time modulus gives a coefficient \([C_d/\sigma]^{\alpha/\sigma}\) on \(h^{\alpha/\sigma}\), as in LSH29 (4)–(5). The own-receipt rational-time argument in its review proves the inequality simultaneously in all subsequent available real durations at marginal-almost every receipt. Equivalently use the deterministic intermediate-start proof. The join below is made after the marginal stops. All zero-source sharp limits are taken at fixed \(\sigma,\alpha\).

## 2. A Riesz potential contracts on genuine future forecasts

Put \(\gamma=d-1/2\) and assume \(\sigma\le1/4\). For \(g(y)=|y|^{-\gamma}\) and \(y\ne0\), every measurable even row in \([\theta,1]\) has
\[
        L_q g(y)\le (C_d-c_d\theta/\sigma)|y|^{-\gamma-\sigma}.
                                                                    \tag{4}
\]
At a unit \(y\), marks of size at most \(1/2\) have paired positive contribution bounded by the smooth Hessian there. The remaining marks up to radius 4 have a bounded positive integral since \(\gamma<d\), including either shifted singularity. Beyond radius 4 the paired response is a fixed negative constant or smaller, and the stable mass is \(c_d4^{-\sigma}/\sigma\). Rescaling and rotating proves (4) for every row. Its absolute paired integral is \(\le C_{d,\sigma}|y|^{-\gamma-\sigma}\); the exponent is strictly less than \(d\). At a fixed sender and for any original mark row, Fubini against a smooth compact positive mollifier thus gives \(L_q(g*\varphi_\epsilon)\le0\) everywhere when \(\sigma\le c_d\theta\). This does not commute a spatially dependent coefficient with convolution; the sender row is frozen in this one inequality, and (4) holds for all frozen rows at all translates.

Fix a deterministic later time \(T\). In the actual forecast \(F_l=X_l+(T-l)V_l\), a mark changes position by \((T-l)w\), with transformed even multiplier between the same bounds times \((T-l)^\sigma\). The continuous transport cancels. The smooth bounded mollified potential about any deterministic \(y\) has nonpositive drift, so conditional Dynkin and then Fatou give
\[
     E[|X_T-y|^{-\gamma}\mid\mathcal F_\tau]
           \le |X_\tau+(T-\tau)V_\tau-y|^{-\gamma},\quad \tau\le T. \tag{5}
\]
At a singular launch point the right side may be infinite; the mollified formulation below also handles it. This application permits a genuine earlier jump stopping time and its full history. No uniform density of \(X_T\) is assumed.

## 3. A common preparation distribution from the first real jump

Choose \(H=\sigma/A_d\) with fixed \(A_d\) large so that the probability of \(\sup_{t\le H}|V_t-v_i|>1\) is at most \(1/4\) under either initial law. Take early and late normalized time intervals \(I_0=[1/8,1/4]\) and \(I=[1/2,3/4]\). In normalized time \(s=t/H\) use uniform probability on each interval when discussing their distributions. Let \(K_0\) be a large dimensional constant chosen below. Use every dyadic \(U\) with
\[
              e^{K_0/\sigma}\le U,\qquad 2U\le e^{(K_0+1)/\sigma}.
\]
For small \(\sigma\) there are at least \(c/\sigma\) such shells. Let \(\psi\) be a fixed bounded smooth probability density supported on \(1<|u|<3/2\). While the original path has remained within one of its starting velocity, and only on \(HI_0\), reserve genuine marks that land at \(c_1=Uu\) with per-unit-time subintensity
\[
                  \ell_U\psi(u)du,\qquad \ell_U=c_d\theta U^{-\sigma}.
\]
This is dominated by the full physical postvelocity density, because \(|V_{t-}|\le2\) and the physical Jacobian is \(U^d\). The shells are disjoint. Their total selected rate is finite. Record only the first selected jump across this entire list. At deterministic early time \(t\), its compensator factor for an alive eligible prehistory has mass \(p_i(t)\in[3/4,1]\): the full no-velocity-excursion event guarantees the gate and no previous such tag. This event is used to bound the already computed predictable expectation.

Retain a sublaw by weighting each first record with \((3/4)/p_i(t)\), which is measurable at the first stop and at most one; undefined null-time representatives can be filled arbitrarily. For each \(U\) and each color this gives the same total first mass
\[
              m_U=(3/4)|I_0| H\ell_U.
\]
In the normalized corresponding path cohort, \(s_1=t_1/H\) is uniform on \(I_0\), and, conditional on the prehistory at that time, \(u=V_{t_1}/U\) has precisely the density \(\psi\), independent of the preposition. This disintegration follows from the product postvelocity intensity; the postjump history may depend arbitrarily on \(u\). All futures after the tag remain the original ones in this cohort. At the launching first record \(|X_{t_1}|\le1+2H\).

Fix \(s\in I\) and write \(Y(s)=X_{Hs}/(HU)\). The smooth first postvelocity and (5) give a uniform potential estimate for its conditional-cohort marginal,
\[
      \sup_y E|Y(s)-y|^{-\gamma}\le C_d .                            \tag{6}
\]
In fact the forecast on the right of (5), after dividing by \(HU\), is \(X_{t_1}/(HU)+(s-s_1)u\), a mixture of densities bounded by \(C_d\) since \(s-s_1\ge1/4\). Such a probability has potential bounded by \(C_d\) using the local integrability of the Riesz kernel in the unit ball and its bound one outside. It is enough to integrate the mollified forecast first and then take Fatou. This check does not condition on any future favorable event.

Let \(0<\varepsilon<1/8\) and now retain, only as a **positive lower submeasure**, the paths in the cohort satisfying
\[
    G=\{\sup_{t_1\le l\le H}|V_l-Uu|\le\varepsilon U\}.
\]
The discarded probability is at most \(p_0=C_d\varepsilon^{-\sigma}e^{-K_0}\) by the conditional maximal bound. On \(G\), all \(Y(s)\) on \(I\) are bounded by a dimensional constant and
\[
       |Y(s)-(s-s_1)u|\le \varepsilon+(1+2H)/(HU)=:\varepsilon_1 .
\]
Write \(\mu_s^i\) for the subprobability law \(E_i[1_G\delta_{Y(s)}]\) in this normalized first cohort and \(\nu_s\) for the probability law of \((s-s_1)u\) with its common product first parameters. The latter is identical for both colors. Both families have uniformly bounded \(\gamma\)-energy, the former by domination in (6), the latter by its bounded probability density. At every \(\xi\),
\[
   |\widehat\mu_s^i(\xi)-\widehat\nu_s(\xi)|
       \le p_0+C|\xi|\varepsilon_1 .                                  \tag{7}
\]
All constants in (6)–(7), except the displayed \(p_0,\varepsilon_1\), are independent of \(U,\theta,\sigma\).

## 4. Full spatial intercepts of real second-mark records overlap

For \(w\in\mathbb R^d\) define the intercept measures
\[
 A_w^i=\int_I (y\mapsto y-sw)_\#\mu_s^i\,\frac{ds}{|I|},\qquad
 B_w=\int_I(y\mapsto y-sw)_\#\nu_s\,\frac{ds}{|I|}.
\]
For every \(K\ge1\), average \(w\) with normalized Lebesgue probability on \(K<|w|<2K\). We claim, simultaneously for all \(K\) and both colors, that
\[
                  {\rm avg}_{w}\,\|A_w^i-B_w\|_{\rm TV}\le1/8       \tag{8}
\]
after a dimensional choice of \(\varepsilon,K_0,\sigma\)'s upper ceiling. Here total variation norm is the mass of the absolute difference.

For \(\xi\ne0\), the scalar frequency \(w\cdot\xi\) has probability density bounded by \(C_d/(K|\xi|)\) under this shell average: each hyperplane section of the annulus has \((d-1)\)-volume at most \(C_dK^{d-1}\). The Fourier transform of the difference at \(\xi\) equals the time Fourier transform of \(1_I(\widehat\mu_s^i(\xi)-\widehat\nu_s(\xi))/|I|\) evaluated at this frequency (up to sign and a Fourier convention constant). Plancherel in \(s\) yields
\[
 {\rm avg}_w\int|\widehat A_w^i-\widehat B_w|^2d\xi
 \le \frac{C_d}{K}\int_I\!\int
          |\widehat\mu_s^i(\xi)-\widehat\nu_s(\xi)|^2|\xi|^{-1}d\xi ds .
\]
This also proves existence of \(L^2\) densities for each measure separately at almost every \(w\), by the same estimates without subtracting. At \(|\xi|\le N\), (7) bounds the last double integral by \(C_d N^{d-1}(p_0+CN\varepsilon_1)^2\); \(|\xi|^{-1}\) is locally integrable since \(d\ge2\). At \(|\xi|>N\), the Riesz energy Fourier identity bounds it by \(C_d N^{-(\gamma-d+1)}\), using (6) and the corresponding uniform \(\gamma\)-energy of the reference. The identity follows for finite positive measures by integrating the Fourier transform of Gaussian kernels against the positive power weight that represents \(|x|^{-\gamma}\), then applying Tonelli. All \(A_w^i,B_w\) are supported in a bounded-radius tube about the segment \(-I w\), of volume \(\le C_d K\). Cauchy–Schwarz in this tube and then in \(w\) cancels the factor \(1/K\). To obtain (8) take \(N\) large depending only on \(d\), then take \(\varepsilon\) small and \(K_0\) large. Uniformly for \(U\ge e^{K_0/\sigma}\), both \(p_0\) and \((1+2H)/(HU)\) are small enough. Thus the normalized shell average of the mass of \(A_w^0\wedge A_w^1\) is at least \(1/2\), by comparison to \(B_w\), whose mass is one. The common measure can also be defined jointly by disintegration relative to \(dw(A_w^0+A_w^1)\), so no choice of exceptional receiver densities is needed.

To realize these outputs by actual jumps, after a first tag in shell \(U\), use all dyadic \(K\) with \(e^{B/\sigma}\le K,\ 2K\le e^{(B+1)/\sigma}\), for a fixed dimensional \(B\ge2\) to be chosen. During \(HI\) and while the velocity since the first tag has remained within \(\varepsilon U\) of its first postvelocity, reserve second original jumps to full velocities \(c=Uw\), \(K<|w|<2K\), at density \(c_d\theta |c|^{-d-\sigma}dc\,dt\). The true multiplier dominates it uniformly since the prevelocity has magnitude at most \(2U\), and \(K\) is large. Use only the first such second tag, across all these possibilities, and otherwise stop at \(H\). On a missing first tag also stop at \(H\). This is one genuine stopping experiment per path. The weight retained at its first tag only removes positive mass.

For its second-tag compensator, the predictable eligible/alive indicator dominates \(1_G\) at ordinary sender times within the first cohort, since on \(G\) an earlier selected second landing beyond \(KU\) is impossible. After integrating the positive compensator one may therefore restrict to \(G\), as in LSH29 (7). This does not run the jump clock under a future-conditioned law. The lower measure on the actual first-second record, rescaled to its label \(b=X_t/(HU)-(t/H)w\) and its \(w\), dominates
\[
       c_d\,m_U\theta H\,U^{-\sigma}|w|^{-d-\sigma}\,dw\, A_w^i(db)
\]
(up to the fixed factor \(|I|\)). The normalized \((t,y)\) records in this lower construction retain \(|y|\le C_d\). Restrict both lower measures to the same \(A_w^0\wedge A_w^1\) at each \(w\), and disintegrate their own times and true postphases over the common full label. By (8), each \(U,K\) yields a joined mass \(\ge c_d m_U\theta H(UK)^{-\sigma}\). Different first shells, and the second shells conditional on each first shell, are disjoint as original marked records. Their joined sublaws can therefore be added without reusing any stopped marginal mass. All sums here are finite for each fixed positive order.

Each shell list has size at least \(c/\sigma\) for sufficiently small \(\sigma\). On these lists \(U^{-2\sigma}K^{-\sigma}\ge e^{-2(K_0+1)-(B+1)}\), a positive dimensional constant. The resulting subcoupling of the two true stopped marginals has total mass
\[
         \ge c_d\theta^2 H^2\sum_{U,K}U^{-2\sigma}K^{-\sigma}
         \ \ge c'_d\theta^2.                                         \tag{9}
\]
Every paired record has identical full velocity \(c=Uw\) and full intercept \(X_t-tc=HU b\). Its individual observed positions have size \(\le C_d HU\). Consequently
\[
            |t_1-t_0|\le C_d H/|w|\le C_d H e^{-B/\sigma}.            \tag{10}
\]
The simultaneous equality of every spatial coordinate in the intercept is where the projected Riesz estimate and the broad preparatory first jump are needed.

## 5. Contradiction and the classical conclusion

For fixed sufficiently large \(B=B(d)\) and \(H=\sigma/A_d\), (10) implies \(C_d|t_1-t_0|/\sigma\le e^{-1/\sigma}\). From (2)–(3) and (9),
\[
        c_d\theta^2 \min(1,\alpha/\sigma^2)\le C_d\alpha/\sigma .     \tag{11}
\]
The lower factor uses \(1-e^{-\alpha/\sigma^2}\ge(1-e^{-1})\min(1,\alpha/\sigma^2)\). Fix \(\alpha=c'_d\theta^2\sigma\) with \(c'_d\) sufficiently small for the sharp-profile ceiling and for (11) to fail in its \(\alpha\ge\sigma^2\) case. In the case \(\alpha<\sigma^2\), (11) forces \(\sigma\ge c''_d\theta^2\), excluded by the chosen smaller order threshold. This also ensures the sign condition in (4). Hence an unbounded fixed-exponent same-time classical seminorm cannot exist. STF's interior temporal bridge yields the exact target estimate at Euclidean exponent \(\alpha/(1+\sigma)\). Its essential source convention, true velocity tails and original-domain comparison are those in the authoritative statement. The constants of compactness may depend on the fixed tuple; no convergence of the laws as \(\sigma\downarrow0\) was used. Intermediate orders at unrestricted contrast still require a different argument.

The general-dimensional smooth preparation and the superharmonic Riesz observation were developed with the native entropy branch; the full vector Fourier argument was independently obtained in the receiver checks. This note gives the entire two-mark proof in one place. The one-dimensional small-order proof and its separate reviews remain available above.
