# Sharp dimensional exponents for a genuine characteristic first-mark density at the entrance

**DFM29 v1, 18 November 2026.** Put \(a=1+1/\sigma\), \(0<\sigma<2\). Start a true kinetic law at \(X_0=V_0=0\), in spatial dimension \(d\), with the usual predictable increment-even stable bounds and zero symmetric velocity drift. Observe a bounded physical first tag as in ICT29, and erase only its time, retaining the full characteristic intercept \(b=X_t-t v'\) and actual postvelocity \(v'\). Define
\[
 p_d=\begin{cases}
             2+\sigma,&d=1,\\[1mm]
             1+\dfrac{1}{a(d-1)},& d\ge2 .
       \end{cases}
\]
For every such true row the resulting measure on every strip \((0,H)\) fails to have a strong \(L^{p_d}(db\,dv')\) density for the positive profile specified below. Every deterministic measurable time/mark row \(m(t,w)\) with the full comparability bounds does have a weak \(L^{p_d}\) density and a strong \(L^p\) density for \(1\le p<p_d\). This identifies the exact endpoint for the additive class without angular homogeneity. In particular a full \(L^2\) density of these complete initial-strip mark records is impossible in dimensions \(d\ge2\), even for the constant row. A separately constructed high-contrast positive-row example fails strong \(L^p\) on a positive-age strip for every prescribed \(p>p_d\). These examples concern an observed genuine mark law and make no classical counterexample.

## Actual marks and obligatory initial concentration

Take \(\chi\in C_c^\infty(\mathbb R^d)\), nonnegative and bounded below on a neighborhood of zero. Choose \(j(v)=c(1+|v|)^{-d-\sigma}\) so small that \(j(v)\chi(v')\le\lambda|v'-v|^{-d-\sigma}/2\) off the diagonal. Label actual velocity jumps with this intensity in postvelocity by independent mark thinning, and stop at the first selected jump \(\tau\). It has total candidate rate at most \(C_\chi\) and no feedback into the original process. Its true record measure is
\[
 {\cal R}(dt,db,dv')=dt\,\chi(v')\,dv'\,
         (x\mapsto x-tv')_\#\mu_t(db),\quad
 \mu_t(dx)=E[{\bf1}_{\tau\ge t} j(V_{t-}){\bf1}_{X_t\in dx}].
 \tag{1}
\]
The original upper stable maximal bound gives a fixed \(B\) for which \(\sup_{s\le h}|V_s|\le B h^{1/\sigma}\) with probability at least \(3/4\). Subtracting the probability \(C_\chi h\) of any prior tag, and using the positive minimum of \(j\) near zero, gives
\[
 \mu_t(B_{B h^a})\ge c_0,\qquad 0<t\le h\ll1 .                      \tag{2}
\]
This uses the actual row, including all exterior marks.

For \(d=1\), integrate (1) at \(h/2<t<h\), \(h^{1/\sigma}\le v'\le2h^{1/\sigma}\), and the sender ball of (2). This produces mass at least \(c h^{1+1/\sigma}\) in the region \(|b|\le C h^a,\ h^{1/\sigma}\le v'\le2h^{1/\sigma}\), of volume \(O(h^{1+2/\sigma})\). For sufficiently separated geometric \(h\downarrow0\) these regions are disjoint by velocity. A hypothetical \(L^p\) density \(F\) would have integral of \(|F|^p\) there at least \(c h^{(\sigma+2-p)/\sigma}\) by Hölder. At \(p=2+\sigma\) this has a fixed positive lower bound per shell, which cannot be summed.

For \(d\ge2\), fix a bounded ball \(J_1\) away from zero where \(\chi\) is bounded below. At \(t\in[h/2,h]\), (2) with \(v'\in J_1\) gives mass at least \(ch\) in
\[
 v'\in J_1,\qquad c_1h\le |b|\le C_1h,\qquad
                    \operatorname{dist}(b,\mathbb Rv')\le B h^a .
\]
For each \(v'\) this region has volume \(O(h^{1+a(d-1)})\) in \(b\). The \(|b|\) annuli are disjoint along a sufficiently separated geometric sequence. Thus the \(p\)-power integral per shell is at least \(c h^{1-a(d-1)(p-1)}\), giving the asserted strong endpoint obstruction. The argument works equally if the projected measure has a singular component. Subsequent strong exponents are excluded already on a common compact set.

## Weak endpoint for every deterministic time/mark row

For the additive row the position at time \(t\) has Lévy measure \(|w|^{-d-\sigma}\int_0^t m(s,w/(t-s))(t-s)^\sigma ds\,dw\). This follows by the actual deterministic-integrand jump characteristic function of \(X_t=\int_0^t(t-s)dV_s\). Thus \(X_t/t^a\) has a symmetric Lévy density uniformly between \(c,C\) times \(|w|^{-d-\sigma}\). It has a density bounded by \(C(1+|x|)^{-d-\sigma}\) uniformly in the deterministic row and \(t>0\). Here are elementary details. Separate jumps above unit radius, whose finite Lévy density is bounded by \(Ck(x)\), \(k=(1+|x|)^{-d-\sigma}\). Since \(k*k\le Ck\) by splitting into the two larger-distance regions, the nonempty part of the compound Poisson law is bounded by \(C'k\) after summing the exponential series. The small-jump characteristic exponent \(\psi\) satisfies \(\psi(\xi)\ge c|\xi|^\sigma-C\) by the lower row bound. Its first derivatives grow at most linearly (use \(|\sin(\xi\cdot w)|\le|\xi||w|\)), and derivatives of order two or more are uniformly bounded by the corresponding small-mark moments. Every fixed derivative of \(e^{-\psi}\) is therefore uniformly integrable. Fourier inversion and integration by parts give arbitrary polynomial decay of the small-jump density. Convolving the two parts proves the bound. In the constant isotropic case this agrees with Chen–Kim–Song, *Heat kernel estimates for the Dirichlet fractional Laplacian*, JEMS 12 (2010), Eq. (1.1), [primary text](https://ems.press/content/serial-article-files/31744?nt=1).

The selected sender in (1) is dominated by \(C\,\mathrm{Law}(X_t)\). On \(0<t\le1\) the time-erased density exists and satisfies
\[
 F(b,v')\le C\chi(v')\int_0^1 t^{-ad}
          (1+|b+t v'|/t^a)^{-d-\sigma}\,dt .                        \tag{3}
\]
For \(d\ge2\) split into dyadic time intervals \([h/2,h]\). At each fixed \(v'\ne0\) the corresponding part \(F_h\) has \(L^1(db)\) norm at most \(C h\) and \(L^\infty(db)\) norm at most \(C|v'|^{-1} h^{-a(d-1)}\), uniformly on the output support. The latter follows by comparing \(t^a\) with \(h^a\) and integrating the radial majorant over the entire line in direction \(v'\). For a large level \(u\), sum the \(L^\infty\) estimates for scales \(h\) larger than a sufficiently large multiple of \((u|v'|)^{-1/[a(d-1)]}\). Their geometric sum is at most \(u/2\). The remaining \(L^1\) sum and Chebyshev give
\[
 |\{b:F(b,v')>u\}|\le C u^{-p_d}|v'|^{-(p_d-1)} .
\]
If that splitting time exceeds one the same inequality follows from total \(L^1(db)\). Since \(p_d-1<d\), integration in \(v'\) on its bounded support gives weak \(L^{p_d}\).

For \(d=1\) set \(R=\max(|v'|,|b|^{1/(1+\sigma)})\), away from the origin. Substitute \(t=R^\sigma s\) in (3) and extend the time integral to infinity. The resulting bound is \(C R^{-1}\) times
\[
 \int_0^\infty s^{-a}\left(1+\frac{|u+s z|}{s^a}\right)^{-1-\sigma}ds,
 \quad |u|,|z|\le1,\quad\max(|u|,|z|)=1 .
\]
It is uniformly bounded. At \(s\ge1\) use \(s^{-a}\). If \(|u|=1\), on \(s\le1/2\) the numerator stays at least \(1/2\) and the other finite scales are harmless. If \(|z|=1\), let \(l=|u|\) and split at \(l/2,2l\) below one. The part \(s<l/2\) is bounded by \(C l^{-1-\sigma}\int_0^{l/2}s^{a\sigma}ds=O(l)\). At \(s>2l\), use \(|u+s z|\ge s/2\) and \(-a+(a-1)(1+\sigma)=0\). On \(s\asymp l\), replace \(s^a\) by its comparable \(l^a\) and integrate the translated normalized stable tail in the affine variable \(u+s z\); its \(s\)-integral is bounded. When \(l=0\) only the large-relative-\(s\) bound is needed. Thus \(F(b,v')\le C/R\). The volume where \(R<r\) is \(O(r^{2+\sigma})\), giving weak \(L^{2+\sigma}\). Finite total mass and the endpoint distribution bound give all claimed lower strong exponents in every dimension.

The d=1 conditional time-energy threshold of ICT29 is also exactly attained by the additive class. Its off-diagonal formula (3) has kernel bounded, at \(0<s<t\) and \(h=t-s\), by \(C\min(h^{-1},t^{-a})\): use finite mass or the \(L^\infty\) density of \(X_t\) and the bounded receiving interval. Its diagonal has zero mass. For \(0<\gamma<1/a\) the lag integral of this bound times \(h^{-\gamma}\) is at most \(C_\gamma t^{-a\gamma}\), integrable in \(t\). ICT29 proves divergence at \(\gamma\ge1/a\) for the same channel.

## A positive-age countertest for exponents above the entrance endpoint

Fix \(p>p_d\), a positive time \(T\), and a short following observation strip. Use HFP29 with small fixed \(\eta>0\) and its actual deterministic positive row on \([0,T]\), so under its law
\[
 P\{|X_T|\le r^{1+\sigma},\ |V_T|\le r\}\ge c_\eta r^\eta
\]
for all small \(r\). Its ellipticity ratio may depend on \(p,d,\sigma\). Extend this row and law after \(T\) by constant independent stable increments. At any \(T<t<T+h\), \(h=r^\sigma\), the conditional upper stable maximal bound keeps \(|V|\le C r,\ |X|\le C h^a\) on a fraction of the focused paths uniformly bounded away from zero.

To ensure this focus is paid by the correct no-prior-tag sender law, add a finite symmetric increment intensity \(J(w)dw=c'(1+|w|)^{-d-\sigma}dw\), \(\rho_J=\int J\). Here is a direct realization under the focused law with actual physical density \(q_{\rm phys}\). Write \(R_s(w)=J(w)/q_{{\rm phys},s}(w)\), bounded and nonnegative. The jump likelihood \(Z_t=e^{-\rho_Jt}\prod_{s\le t}(1+R_s(\Delta V_s))\) is well defined since \(E\sum R_s=\rho_J t\); it is a true martingale by \(\int R_s^2 q_{{\rm phys},s}dw\le C\rho_J\) and the stopped second-moment estimate. The new genuine deterministic row has physical intensity \(q_{\rm phys}+J\) and zero symmetric drift. Mark its candidate \(J\)-jumps by probability \(R/(1+R)\). Conditional on the complete underlying path, the no-candidate product through \(t\) cancels the likelihood exactly, leaving \(e^{-\rho_Jt}\) times the original focused law. Choose the \(c\) in (1) small enough that \(j(v)\chi(v')\le J(v'-v)\) everywhere (compact \(v'\)). Independently sublabel these candidates to recover exactly the true first-tag channel of (1). Its pre-tag sender dominates the contribution with no \(J\)-candidate so far. On the focused compact \(j\) has a fixed positive lower bound. Consequently
\[
 \mu_t(B_{C h^a})\ge c h^{\eta/\sigma},\qquad T<t\le T+h .
\]
Use intercept \(b=X_t-(t-T)v'\), a fixed determinant-one shear of the original mark output. Repeat the entrance-shell bounds on the strip to the right of \(T\). In dimension one the exponent of the per-shell \(L^p\) lower bound becomes \((2+\sigma-p+p\eta)/\sigma\); in higher dimensions it becomes \(1-a(d-1)(p-1)+p\eta/\sigma\). Choose \(\eta>0\) sufficiently small to make this negative. Thus the marked projection fails strong \(L^p\) on every such following strip. It does have a density there: after \(T\) the enlarged row is deterministic in time/marks, giving absolutely continuous conditional spatial laws at each positive age, and (1) is dominated by those laws. The estimate leaves the exact positive-age endpoint open. It does not conflict with the buffered complete scalar \(L^2\) estimate in CRS29.

Native inputs: ICT29 `aa194987b801d36d115c564702ab2b9d3c0e6a2e`; HFP29 `2dc370a92b11b428d032105262af5e03e1411552`; PH2 `74d190becf40462d9a469b9a74a21972569cb871`; CRS29 `a56c88127a535d4d32b707e2debaf25eb0fe9466`. The deterministic-row envelope in (3) is the only heat-density input, and its rough deterministic version is proved here.
