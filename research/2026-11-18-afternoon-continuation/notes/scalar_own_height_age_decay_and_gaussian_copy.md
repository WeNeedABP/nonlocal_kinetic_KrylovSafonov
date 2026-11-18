# OAC30 — Own-height age decay, actual Gaussian-copy decay, and arbitrary fixed terminal age weights

**18 November 2026, version 1.** The sharp same-time modulus and the actual own-tag exponential weights give a power bound in the observation age. A positive-observation-subchannel Gaussian estimate upgrades that bound to the ACTUAL Gaussian copy. Combined with TLS's signed-log native bound, it pays the final short age section for any fixed age exponent after choosing a short enough fixed exponential scale.

This is an auxiliary theorem. It does not prove a native coercivity inequality on the substantial age sections, and does not pay a native age clock whose coefficient grows without bound as alpha decreases.

Sources: OHE30 `22396f724ac817ea087d852d3bdc975b38d33e93`, audit `f6e04c98fae651f0fff1f6edb284ba92e0a2a417`; GHT30 v2 `a2fe314a692fe2958f16d5e988589b23226fb020`; TLS30 `88e922e890756f21553d2cdbfba50f5104cdb297`; NGE30 `747000e8c1389ef9d089da3424450be41b9b50ab`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8`.
The root agent anticipated the own-height power face estimate and the resulting terminal-strip improvement. The Gaussian score-subchannel estimate below is reconstructed directly, so no posterior independence is assumed.

## 1. Actual experiment and constants

Use OHE's declared actual extended-state law, with immutable initial tag
\(i\in\{0,1\}\), raw own height
\[
 Y_i=i+(1-2i)W_j,
\]
and modified height
\[
 \widehat Y_i=Y_i+B_\alpha-E_j,\qquad B_\alpha\ge0.
\]
There is no gray stop. The sole death is the original true classical box
exit. Every estimate below concerns the remaining actual population
\(\mu_i(t,dz)\), with \(\mu_i(1)\le1\), and
\[
 \nu_i(t,dz)=\Phi_i(t,z)\mu_i(t,dz),\qquad
 \Phi_i=e^{-\widehat Y_i/(c\alpha)}.
 \tag{1}
\]
Fix \(0<p\le1/2\) and \(c>0\) before alpha. Write
\(\omega_0=1-p,\omega_1=p\).
OHE gives, uniformly on the fixed physical strip and at sufficiently
large classical stages,
\[
 V_i(t):=\nu_i(t,1)\le M_*,
 \qquad
 e^{E_j(t)/(c\alpha)}\le M_*,
 \qquad
 M_*\le C_c(2+T_*)^{C/c}.
 \tag{2}
\]
As usual, constants may be increased by a fixed factor. The classical
stage is chosen at fixed alpha so that \(h_jT_*\le\alpha\), and is then
sent to infinity before alpha decreases.

Use the actual common Gaussian-plus-seed observation
\[
 y=M_rz+\Lambda_r(\sqrt{\theta}\,A_\sigma G+S_\zeta),
 \qquad
 \Lambda_r=\operatorname{diag}(r^{1+1/\sigma}I_d,r^{1/\sigma}I_d).
 \tag{3}
\]
Here \(G\) is standard Gaussian in dimension \(2d\);
\(A_\sigma\) is fixed and invertible;
\(0<\theta\le1\); and \(S_\zeta\) is the actual normalized independent
RSD/RPG seed. Its structural first moment satisfies
\[
 \mathbb E|S_\zeta|\le C\zeta.
 \tag{4}
\]
All fixed normalization factors can be absorbed into \(A_\sigma\).
The seed law may vary with age through its actual construction; the
displayed normalized bounds are uniform.

Let \(K_r\) denote (3)'s actual kernel,
\(Q_{i,r}=K_r*\nu_i\), \(F_r=Q_{0,r}^{1-p}Q_{1,r}^p\), and
\(E_r=\int F_r\).
The actual Gaussian covariance copy is
\[
 {\cal D}_{G,r}
 =\theta p(1-p)r^{2/\sigma-1}
       \int F_r|D_r^{\mathsf T}\nabla_y\log(Q_{0,r}/Q_{1,r})|^2dy,
 \tag{5}
\]
with the compatible normalization of OHE/TLS. Its matrix identity gives
\[
 \|\Gamma_r^{-1/2}D_r\|_{\rm op}^2
       \le C_\sigma/(\theta r^{2/\sigma}).
 \tag{6}
\]

## 2. A Gaussian score bound for any positive observation subchannel

This lemma is independent of the sharp field. At a fixed age include
the SAME seed as an augmented latent variable. Let \(e_i(y,z,s)\)
be any measurable flag with \(0\le e_i\le1\), and put
\[
 Q_i^E(y)=\int G_{\Gamma}(y-Mz-s)e_i(y,z,s)\,
                                  \nu_i(dz)\rho(ds),\qquad
 B_i=\int Q_i^E(y)dy .
 \tag{7}
\]
There is no conditional independence requirement. The flag may depend
on the native record, the noise, and the output. Let \(\pi_i\) be the
actual augmented posterior and
\(\xi_i=\Gamma^{-1/2}(y-Mz_i-s_i)\) its Gaussian noise coordinate.

For \(0<\eta,\varepsilon\), \(\eta+\varepsilon\le1\), GHT's elementary
comparison \(|\xi|^2G_\Gamma\le C_n\varepsilon^{-1}
G_\Gamma^{1-\varepsilon}G_{2\Gamma}^{\varepsilon}\) and Hölder give
\[
 Q_i\mathbb E_{\pi_i}[e_i|\xi_i|^2]
 \le {C_n\over\varepsilon}
       Q_i^{1-\eta-\varepsilon}
       (Q_i^E)^\eta(\widetilde Q_i)^\varepsilon.
 \tag{8}
\]
The pointwise factor \(e_i^\eta\ge e_i\) justifies the inequality for
non-indicator flags as well. The enlarged-Gaussian profile
\(\widetilde Q_i\) keeps the same seed and has mass \(V_i\).

For a cross-color score one instead uses
\[
 \mathbb E_{\pi_i}e_i
 \le (Q_i^E/Q_i)^\eta,\qquad
 \mathbb E_{\pi_{1-i}}|\xi_{1-i}|^2
 \le {C_n\over\varepsilon}
       (\widetilde Q_{1-i}/Q_{1-i})^\varepsilon.
\]
Output Hölder, with \(\eta_i=\omega_i/4\) and a second-moment allocation
\(\varepsilon_j=\omega_j/4\), proves
\[
\boxed{\begin{split}
 &p(1-p)\int F\,
  \mathbb E_{\pi_0\otimes\pi_1}
       [e_i|\xi_0-\xi_1|^2]dy\\
 &\qquad\le
 C_n V_i^{\omega_i-\eta_i}B_i^{\eta_i}
                          V_{1-i}^{\omega_{1-i}} .
\end{split}}
 \tag{9}
\]
The constant is independent of \(p\), since
\(p(1-p)(1/p+1/(1-p))=1\).
The same estimate with a deterministic linear score map gains only
its squared operator norm.

If EVERY actual posterior pair belongs to one of the two bad flags,
then the Gaussian score identity, conditional Jensen, and (6) imply
\[
 \boxed{\quad
 {\cal D}_{G,r}\le {C_{d,\sigma}\over r}
      \sum_iV_i^{\omega_i-\eta_i}B_i^{\eta_i}
                          V_{1-i}^{\omega_{1-i}} .
 \quad}
 \tag{10}
\]
One may first use bounded regularizations. Formula (9) supplies the
finite weighted second moments required for the limit. No latent or
seed second moment appears. The actual Gaussian factor in the
observation is not changed.

## 3. Sharp exclusion for a continuum of ages

Set
\[
 a={1\over16\sigma},\qquad L=\log(1/r),
 \qquad R_L=\sqrt{K_{\rm n}L},
 \tag{11}
\]
where \(K_{\rm n}\ge1\) is fixed. At a given physical time and age call
a record GOOD if
\[
 Y_i(t,z)\le\alpha aL,\qquad |G|\le R_L,\qquad
 |S_\zeta|\le R_L.
 \tag{12}
\]
This is an estimate only. Bad records are not killed or removed from
the actual functional or law.

If two good opposite-color records give the same output, (3) implies
\[
 |v_1-v_0|\le C_\sigma r^{1/\sigma}R_L,\qquad
 |x_1-x_0|\le C_\sigma r^{1+1/\sigma}R_L.
\]
Their sharp same-time kinetic distance therefore satisfies
\[
 d_0(z_0,z_1)\le C_\sigma r^{1/\sigma}R_L.
\]
Choose \(L_0=L_0(d,\sigma,K_{\rm n})\) so large that
\(\log(C_\sigma R_L)\le L/(2\sigma)\) for \(L\ge L_0\).
Then \(d_0^\alpha\le e^{-\alpha L/(2\sigma)}\).

Assume also
\[
 0<r\le r_0:=e^{-L_0},\qquad \alpha L\le\sigma.
 \tag{13}
\]
The elementary inequality \(1-e^{-x}\ge x/2\), \(0\le x\le1/2\),
gives
\[
 1-d_0^\alpha\ge{\alpha L\over4\sigma}.
\]
But the good raw own heights in (12) give
\[
 W_j(z_1)-W_j(z_0)\ge1-2\alpha aL
                    =1-{\alpha L\over8\sigma}.
\]
This contradicts the sharp modulus up to the classical error once
\(2\delta_j\le\alpha L_0/(16\sigma)\).
Thus every such output has only one good original color.

The contradiction is uniform in \(t\) and
\(r\in[r_f,r_0]\) whenever
\(\alpha\log(1/r_f)\le\sigma\).
All live inputs lie inside the original classical box, so the inherited
uniform approximation on its doubled box suffices. The fixed-alpha
classical limit supplies the displayed error margin before alpha is
varied.

## 4. Actual bad mass and the age-power estimates

Let \(e_i\) be the indicator that (12) fails. Its integrated weighted
mass in (7) is bounded without posterior conditioning. For the height
part, positivity of \(B_\alpha\) gives
\[
 \int_{\{Y_i>\alpha aL\}}\Phi_i\,d\mu_i
 \le e^{E_j/(c\alpha)}r^{a/c}\mu_i(1)
 \le M_*r^{a/c}.
\]
The independent Gaussian and seed bounds give
\[
 P(|G|>R_L)\le C_ne^{-R_L^2/4}
                =C_nr^{K_{\rm n}/4},\qquad
 P(|S_\zeta|>R_L)\le C\zeta/R_L\le C\zeta.
\]
Consequently
\[
 B_i\le C M_*
      [r^{a/c}+r^{K_{\rm n}/4}+\zeta].
 \tag{14}
\]

The good observed profiles have disjoint color supports by Section 3.
The elementary positive-population estimate therefore gives
\[
 E_r\le B_0^{1-p}V_1^p+V_0^{1-p}B_1^p
 \le C M_*[r^{pa/c}+r^{K_{\rm n}p/4}+\zeta^p].
 \tag{15}
\]
For the copy, every pair has \(e_0+e_1\ge1\). Applying (10) and (14)
gives
\[
 {\cal D}_{G,r}\le {C M_*\over r}
       [r^{pa/(4c)}+r^{K_{\rm n}p/16}+\zeta^{p/4}].
 \tag{16}
\]
These statements are valid for the actual seeded observation, not a
seed-free replacement.

Choose
\[
 K_{\rm n}\ge\max(1,1/(4\sigma c)),\qquad
 \kappa={p\over64\sigma c}.
\]
Then, for every age in (13),
\[
 \boxed{\quad
 E_r\le C M_*[r^{4\kappa}+\zeta^p],\qquad
 {\cal D}_{G,r}\le {C M_*\over r}
                              [r^\kappa+\zeta^{p/4}].
 \quad}
 \tag{17}
\]
The constants retain the fixed \(c,p\), structural kernel parameters,
and displayed polynomial physical-horizon dependence. They do not
depend on alpha, sufficiently large \(j\), the age in the declared
range, or the Gaussian amplitude \(0<\theta\le1\).
The structural covariance matrix in (6) is essential to the last
uniformity statement.

## 5. Consequence for every fixed terminal age exponent

Fix any finite \(\gamma\ge0\). On the final short section
\(I_t=[r_f,R_t]\), \(R_t<2r_f\), use the weight \(r^{-\gamma}\).
The exceptional physical-time strip has length at most \(2r_f\).

TLS's full even-row signed-log estimate remains valid separately for
OHE's two rows. If \(L_A\) is the actual logarithmic likelihood-ratio
bound on this section, its native negative part is at most
\[
 C\theta^{-\sigma/2}r_f^{-1}L_A^{\,1-\sigma/2}
          \int_{I_t}r^{-\gamma}E_r\,dr.
\]
By (17), its integral over the final physical-time strip is therefore
at most
\[
 C M_*\theta^{-\sigma/2}L_A^{\,1-\sigma/2}
          r_f^{1-\gamma}[r_f^{4\kappa}+\zeta^p].
 \tag{18}
\]
This is an upper bound on the magnitude of the native negative part;
the full genuine current is still retained.

The actual Gaussian-copy contribution is bounded by
\[
 C M_*r_f^{1-\gamma}[r_f^\kappa+\zeta^{p/4}]
 \tag{19}
\]
using (17), and RSD pays the fresh and accumulated seed currents by
\[
 C M_*\zeta^p r_f^{1-\gamma}.
 \tag{20}
\]
The already verified true box receipt limit is taken first.

Choose \(c\) so that \(\kappa>\gamma+1\), for example, and then use
\[
 r_f=e^{-\sigma K_{\rm f}A},\qquad
 \zeta=e^{-BA},\qquad A\to\infty,\quad \alpha A\to0,
\]
with \(K_{\rm f}>0\) fixed and
\[
 Bp>4\sigma K_{\rm f}(\gamma+1).
 \tag{21}
\]
The classical limit is first at each fixed alpha and these parameters.
The logarithmic kernel bound is \(L_A\le C_{T_*,c,\theta}+CA\);
thus (18)--(20) all tend to zero. This removes the former
\(\gamma<1\) restriction for this terminal-strip payment.
The weighted fine face also vanishes:
\[
 r_f^{-\gamma}E_{r_f}
 \le C M_*[r_f^{4\kappa-\gamma}+\zeta^p r_f^{-\gamma}]
 \longrightarrow0 .
 \tag{22}
\]
The complete auxiliary seed current on the full horizon strip is paid
by the same stronger choice (21).

For completeness, (17) also gives, when \(\kappa>\gamma\),
\[
 \int_{r_f}^{\bar r}r^{-\gamma}{\cal D}_{G,r}\,dr
 \le C M_*\left[
      {\bar r^{\kappa-\gamma}\over\kappa-\gamma}
       +\zeta^{p/4}\int_{r_f}^{\bar r}r^{-\gamma-1}dr\right],
 \quad \bar r\le r_0 .
 \tag{23}
\]
At \(\gamma=0\) the last integral is logarithmic; otherwise it is at
most \(r_f^{-\gamma}/\gamma\). Under (21), the seed term vanishes.
This is a legitimate uniform small-age Gaussian-copy estimate.

## 6. What this does and does not close

The risk age-power estimate is the continuum-age version of the
own-height sharp fine face. The score-subchannel calculation is what
makes it a bound for the actual Gaussian copy, including its rare
seed and arbitrary singular native priors.

For each fixed adverse age exponent, a short enough fixed exponential
scale and a sufficiently rare actual seed now pay the fine face and
the final short age section. Constants depending on that fixed scale
remain explicit and polynomial in the chosen physical horizon.

A native coefficient growing with \(\log(1/\zeta)\), \(\log(1/r_f)\),
or another diverging parameter is not covered by this choice of one
fixed \(c\). More importantly, no native-minus-copy lower estimate on
the substantial age sections has been proved here. The OHE general
native premise and the exact unrestricted Hölder target remain open.
