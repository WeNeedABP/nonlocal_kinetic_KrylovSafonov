# A kinetic tube-volume criterion for rough velocity-exchange defects

**KTV29 v1, 18 November 2026.** This proves the classical estimate of the exact target under a quantitative geometric restriction on the exchange defect. The unrestricted question remains open. Write \(\sigma=2s\), \(D=d(2+\sigma)\), \(B_K(z,R)=\{|x-z_x|<R^{1+\sigma},\,|v-z_v|<R\}\), and \(F_a=\{z:d_K(z,F)\le a\}\). Use the global charts and the local equation domains of XSW29. At almost every physical \((t,w)\), \(0<r=|w|\le1\), allow an exceptional phase region \((F_{t,w})_{c_* r}\), with \(c_*<\infty\) fixed and \(F_{t,w}\) a measurable family of closed sets. Empty targets are allowed. Suppose for these sets, all centers \(z\), and \(0<b\le R\le1\),
\[
 |(F_{t,w})_b\cap B_K(z,R)|\le C_0 R^D\,\Psi(b/R),\qquad
 \int_0^1 u^{-1-\sigma}\Psi(u)\,du<\infty .                          \tag{1}
\]
Here \(\Psi:[0,1]\to[0,\infty)\) is bounded and nondecreasing. At eligible interior bases with both velocities in the original equation region require
\[
 |q(t,x,v,w)-q(t,x,v+w,-w)|\le D_1r^\eta,\qquad \eta>\sigma/2,      \tag{2}
\]
off that exceptional region, almost everywhere in phase. One may also adjoin the two prior exceptional sets in XSW29 (1), with their own constants.

Then the requested interior Euclidean Hölder estimate holds with constants depending only on the original structural tuple and the data in (1)–(2), \(c_*\), and any XSW29 exception bounds used. The exchanged difference may be unrestricted through the full ellipticity range on the stated regions, and the rest of the coefficient may have arbitrary measurable variation consistent with (2). Kinetic rescaling by \(\ell\le1\) multiplies all radii by \(\ell\), volume by \(\ell^D\), and transforms each fixed-time Galilean center by a translation, so the same hypotheses survive the two normalizations of XSW29. Marks outside the unit range have finite rate.

For example \(\Psi(u)=u^\delta\) works for every \(\delta>\sigma\). The critical profile \(u^\sigma(1+|\log u|)^{-1-\varepsilon}\) works for every \(\varepsilon>0\). A Lipschitz spatial hypersurface extended in all velocities has intrinsic tubular exponent \(1+\sigma\). In local rotated graph coordinates its spatial neighborhood of thickness \(b^{1+\sigma}\) has volume in each radius-\(R^{1+\sigma}\) ball at most a constant times \(b^{1+\sigma} R^{(d-1)(1+\sigma)}\), and the velocity ball supplies \(R^d\). This example applies to uniformly Lipschitz entire graphs, or to surfaces with a uniform finite chart multiplicity at the relevant scales. Vertical velocity subspaces of codimension \(m\) have tubular exponent \(m\). No global bound on the phase volume of the exceptional tube is required.

## Warm estimates in the chart of the reference endpoint

The same closed sets are uniformly porous in \(d_K\), with constants depending only on (1). Indeed \(\Psi(u)\to0\) as \(u\downarrow0\); choose \(\eta_0<1/4\) with \(C_0\Psi(2\eta_0)\) smaller than the volume of the unit kinetic ball. Use (1) in \(B_K(z,R/2)\) to find a point outside \(F_{\eta_0 R}\). A ball of radius \(\eta_0R/2\) there is in \(B_K(z,R)\setminus F\). This works at every \(R\le1\).

In XSW29's short comparison use units of total duration one. True warm-up durations lie in \([\epsilon/2,\epsilon]\) for a fixed structural \(\epsilon>0\). Denote the switch point by \((X_*,V_*)\). For a reference age \(0<\tau\le1\) put \(a=\tau^{1/\sigma}\) and \(Z_*^\tau=(X_*-\tau V_*,V_*)\) in the backward-flight sign. Uniformly for \(a\le R\le1\) and all the sets in (1),
\[
                \Pr\{\operatorname{dist}_K(Z_*^\tau,F)\le R\}
                           \le C_\epsilon R^\theta,\qquad \theta>0. \tag{3}
\]
This is a positive-floor version of PKE29. Use its chart with horizon at the end of the reference age, but advance only during the true warm-up. At its start the nominal remaining age is \(\tau+\text{warm duration}\). Choose the initial radius \(\rho_0>0\) in the PKE contraction with \(\rho_0^\sigma\le\epsilon/2\). For \(R\ge\rho_0/L\) enlarge the constant and use the trivial probability bound. Otherwise take the geometrically smallest \(\rho_n\ge R\) (that is, the unique \(\rho_n\) with \(R\le\rho_n<LR\), up to equality convention). Then \(\rho_n^\sigma\ge R^\sigma\ge\tau\), so by the time of scale \(\rho_n\) every completed contraction has taken place on the true warm-up. The final partial true leg ending at the switch has duration at most \(\rho_n^\sigma\); its \(d_K\) displacement has the same conditional tail as PKE29 (2) at that radius. The last-leg comparison for \(f_{\rho_n}\) now proves (3). If \(\tau\) is already above \(\rho_0^\sigma\) only the trivial-radius case can occur. This proof needs no invariance of uniformly porous sets under an arbitrary fixed phase shear.

## Each scaled heat-kernel cube has a summable upper envelope

Use XSW29's exchange-symmetric finite-cutoff reference, retaining its global extension, generator normalization, and identification with the symmetric variational kernel. By Auscher–Niebel, (1.4)–(1.5) and Theorem 1.1, as applied and verified there, its conditional endpoint has a density majorized in variables
\[
 \xi=(x'-(x-\tau v))/a^{1+\sigma},\qquad \zeta=(v'-v)/a
\]
by \(C a^{-D}W(\xi,\zeta)\), with
\[
 W(\xi,\zeta)=P(\zeta)\int_0^1P(\xi+c_l\zeta)\,dl,\qquad
                  P(z)=(1+|z|)^{-d-\sigma},\quad |c_l|\le1.          \tag{4}
\]
Signs or a bounded linear shear in the integral have no effect here. Formula (4) follows directly by substituting \(x',v'\) for the earlier point in XSW29. The bound holds for almost every initial warm phase, which suffices since the true positive-cutoff warm law has a density. All constants are independent of the cutoff.

Cover normalized \((\xi,\zeta)\)-space by unit lattice cubes \(Q_j\), \(j\in\mathbb Z^{2d}\), and set \(\omega_j=\sup_{Q_j}W\). The two arguments of \(P\) change by a bounded amount across a cube, uniformly in \(l\), and \(P(z+b)\le C P(z)\) for bounded \(b\). Consequently
\[
                   \sum_j(1+|j|)^\beta\omega_j\le C_\beta
                          \quad(0<\beta<\sigma).                     \tag{5}
\]
Indeed compare the supremum on each cube with a constant times its integral, then substitute \(Z=\xi+c_l\zeta\). Both factors \(P(Z),P(\zeta)\) have finite \(\beta\) moments. This uses the complete joint upper profile, including its single-jump directions.

In the physical cube with center translated from \(Z_*^\tau\), the portion in \(F_b\) for \(b\le a\le1\) has volume at most \(C a^D\Psi(b/a)\). A fixed number of radius-\(a\) kinetic balls cover a cube, with no enlargement of the radii in (1). For \(b>a\) use the full volume. The physical cube can intersect \(F_b\) only if \(\operatorname{dist}_K(Z_*^\tau,F)\le C_d a(1+|j|)+b\). Combining (3) with the trivial bound at radii above one, choose \(0<\beta<\min(\theta,\sigma)\) and sum (5). For the switched endpoint \(Z\) at reference age \(\tau\), uniformly over the entire family of targets,
\[
 \Pr_R(Z\in F_b)\le C_\epsilon
 \begin{cases}
       a^\beta\Psi(b/a),&0<b\le a\le1,\\
       b^\beta,&0<a<b\le1 .
 \end{cases}                                                        \tag{6}
\]
The spatial center used for the warm gate is always the actual ballistic forecast \(Z_*^\tau\). Independence of \(Z\) and the warm phase is unnecessary.

## Finite square action and full classical conclusion

It suffices to use \(c_*=1\) in the following radial integration; an arbitrary strictly positive \(c_*\) follows by substituting \(u=c_*r\), multiplying the homogeneous radial measure by \(c_*^\sigma\), and paying finite intensity where \(u>1\). If \(c_*=0\), (1) gives phase volume zero and the same conclusion follows. The case \(r>a\) contributes at most
\[
 C\int_0^1 r^{-1-\sigma}r^\beta
                 \int_0^{r^\sigma}d\tau\,dr=C/\beta.
\]
For \(r\le a\), integrate first in the actual radius at the fixed age and use (6) to bound the action by
\[
 C\int_0^1 \tau^{(\beta-\sigma)/\sigma}d\tau
                   \int_0^1 u^{-1-\sigma}\Psi(u)\,du<\infty .        \tag{7}
\]
Uniformity in each individual mark and time permits Tonelli for measurable mark-dependent choices. The sphere of directions has fixed area. Thus the full expected squared difference between the switched symmetric reference and the true continued row is bounded on this leg, uniformly in the normalized cylinder, the late starts and the common inner cutoff. The outside-tube square in (2), the smooth cutoff error \(O(r)\), the separate XSW29 exceptions if present, and large marks have their respective integrable bounds from XSW29. Truncation does not add any exchange defect.

XSW29's exact finite-jump likelihood now bounds \(D(R_i\Vert P_i)\) by that constant. The symmetric interior Hölder theorem gives a fixed common mass for the two switched raw endpoints after the genuine warm-up. Binary entropy contraction gives a fixed common mass for the unmodified true endpoints. The same choices of normalized duration and starting cylinder subtract actual exits; true overshoots, the fixed classical small-mark cutoff limit, and the full-tail oscillation iteration give the claimed Euclidean estimate. This last implication is precisely the audited classical interface of XSW29. In (1) the extra geometric assumption is on the exceptional structure at every mark, and has not been deduced from the original ellipticity and increment evenness.

Inputs: PKE29 v1 f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525, XSW29 v1 0f14716cc402dad46e4d4d72c8f9bec46c445b25 and independent review 5c4f731e1c294643217c9ccfdacd1906a06df3a8. Symmetric joint-kernel source [Auscher–Niebel, Theorem 1.1 and (1.4)–(1.5)](https://arxiv.org/pdf/2610.06214).
