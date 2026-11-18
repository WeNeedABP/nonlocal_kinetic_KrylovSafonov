# TLS30 — The final short age section is paid by a crude signed-log bound

**18 November 2026, version 1.** Proposed boundary-strip lemma; independent audit requested. It removes the final physical-time strip on which a horizon coercivity theorem requiring \(r_0\le R/2\) cannot be invoked. It uses the same actual prior and the same genuine seeded Markov observation, with the accumulated-seed term retained separately.

Sources: HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`; NGE30 `747000e8c1389ef9d089da3424450be41b9b50ab`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8`; RPG30 v2 `7930c902a718342621f1e93d6f68b8336f39acd0`; GMA30 v2 `8c7ffadac9ff6e1a08f14c2407714b2b68f6969f`. Root proposed the signed-log/short-strip payment; the exact kernel, mass and age-channel estimates are verified here.

## 1. The actual short section

At a fixed physical time \(t\), use one genuine original weighted prior
\[
 \nu_i=e^{-\widehat H(t,\cdot)/(c\alpha)}\mu_i,\qquad
 M_t=\nu_0(1)+\nu_1(1)\le M_*.
\]
The source-free height, original even row, and all original receiving increments are those used in HVP. No gray stop is inserted. Genuine classical box removal is handled by NGE with its prescribed classical limit first.

Suppose the available age section is
\[
 I_t=[r_f,R_t],\qquad r_f<R_t<2r_f.
\]
Let \(0\le\gamma<1\) and use weight \(a(r)=r^{-\gamma}\). For a fixed horizon band this exceptional section occurs only in a final physical-time strip of length at most \(2r_f\); after that, the age section is empty.

Use the actual two-slot geometric risk
\[
 F_r(y)=Q_{0,r}(y)^{1-p}Q_{1,r}(y)^p,\qquad0<p\le1/2,
\]
and its active normalized losses
\[
 b_{0,r}=(Q_{1,r}/Q_{0,r})^p,\qquad
 b_{1,r}=(Q_{0,r}/Q_{1,r})^{1-p}.
\]
The NGE all-output ratio gives one number \(L_A\ge1\) such that
\[
 e^{-L_A}\le b_{i,r}(y)\le e^{L_A}
 \quad\hbox{for ALL }y,\ i,\ r\in I_t .
 \tag{1}
\]
For \(r_f=e^{-\sigma K A}\), \(\zeta=e^{-BA}\), fixed kernel parameters and fixed strip,
\[
 L_A\le C_{T_*,c,\theta}+C[B+M(\sigma+1)K]A .
 \tag{2}
\]
The posterior ratio constant is used through its logarithm, not as an exponential prefactor.

## 2. The exact horizon-compressed profile has bounded logarithmic oscillation

Define HVP's actual profile
\[
 C_i(z)=\int_{I_t}r^{-\gamma}
     \int K_r(y-M_rz)b_{i,r}(y)\,dy\,dr .
 \tag{3}
\]
Let \(m_I=\int_{I_t}r^{-\gamma}dr>0\). Since the kernel has total mass one, (1) gives
\[
 m_Ie^{-L_A}\le C_i(z)\le m_Ie^{L_A}
                         \quad\hbox{for EVERY native phase }z.
\]
Therefore
\[
 \operatorname{osc}_z\log C_i\le2L_A.
 \tag{4}
\]
This bound stays uniform as \(R_t\downarrow r_f\): the small factor \(m_I\) cancels from logarithmic differences.

The actual kernel is a positive mixture of Gaussian translates with covariance
\(2\theta\Gamma_r\). In a physical velocity direction \(w\), its Gaussian mean changes by \(D_rw=(rw,w)\). Gaussian log-semiconvexity, positive mixture, and then positive age integration imply
\[
 \delta_w^2\log C_i(z)
 \ge-C_\sigma\theta^{-1}r_f^{-2/\sigma}|w|^2 .
 \tag{5}
\]
This uses the exact matrix identity
\(D_r^\top(2\theta\Gamma_r)^{-1}D_r
 =C_\sigma\theta^{-1}r^{-2/\sigma}I\).
The seed is only a translated Gaussian mean in this argument, so it does not worsen the semiconvexity constant. The active decisions are held as the nonnegative output weights in (3); they are not differentiated as if constant functions of output.

Combining (4)--(5),
\[
 [\delta_w^2\log C_i(z)]_-
 \le\min\{C\theta^{-1}r_f^{-2/\sigma}|w|^2,\ 4L_A\}.
\]
The complete radial stable integral yields, for every actual even row bounded above,
\[
 \boxed{\quad
 L_q\log C_i(z)\ge
 -C_{d,\sigma,\Lambda}\theta^{-\sigma/2}
       r_f^{-1}L_A^{\,1-\sigma/2}.
 \quad}                                                   \tag{6}
\]
There is no artificial physical mark cutoff. The two powers follow by splitting at the radius where the quadratic and constant bounds agree. In particular the negative part of the full signed-log current is integrable.

## 3. The actual native weight cancels the inverse short age

HVP's exact elimination of the true receiving height gives, before genuine box removal and after retaining or dropping its favorable height clock,
\[
 {\cal N}_{\rm avg}(t)
 \ge\sum_i\omega_i\int \nu_i(dz)C_i(z)L_q\log C_i(z),
 \qquad \omega_0=1-p,\ \omega_1=p.
 \tag{7}
\]
The weight is exactly the one in the original native current. Its sum is
\[
 \sum_i\omega_i\int C_i\,d\nu_i
 =\int_{I_t}r^{-\gamma}E_r\,dr
 \le C M_t r_f^{\,1-\gamma}.
 \tag{8}
\]
Here \(E_r=\int F_r\le M_t\). Combining (6)--(8),
\[
 {\cal N}_{\rm avg}(t)\ge
 -C M_t\theta^{-\sigma/2}
             r_f^{-\gamma}L_A^{\,1-\sigma/2}.
\]
Integrating over the final physical-time strip gives
\[
 \boxed{\quad
 \int_{\rm final\ strip}{\cal N}_{\rm avg}(t)\,dt
 \ge-C M_*\theta^{-\sigma/2}
             r_f^{\,1-\gamma}L_A^{\,1-\sigma/2}.
 \quad}                                                   \tag{9}
\]
A possible positive infinite native term only improves this lower bound; the negative term is controlled on the same finite-annulus calculation and passed with the stated integrability. No subtraction of unrelated infinite currents is used.

## 4. The evolving seed is part of a genuine Markov age channel

At each fixed physical time, the prior \(\nu_i\) in Section 1 is independent of age. The actual RPG observation solves the common inhomogeneous Markov equation
\[
 dY_r=NY_r\,dr+\sqrt{2\theta{\mathsf Q}_r}\,dB_r+dJ_r,
\]
with fresh auxiliary marks of intensity \(\zeta\,dr/r\), while
\({\mathsf Q}_r=\Gamma_r'-N\Gamma_r-\Gamma_rN^\top\succ0\).
The geometric risk is concave, nonnegative and homogeneous, so its integrated risk increases through this common channel. Its derivative is the sum of the Gaussian-\({\mathsf Q}\) production and the fresh-Poisson production, both nonnegative.

The exact covariance comparison
\(\Gamma'_r\preceq C_\sigma{\mathsf Q}_r\) therefore gives
\[
 0\le {\cal D}_{\rm good}(r)
  :={\cal D}_{\Gamma'}(r)+{\cal P}_{\rm fresh}(r)
       \le C_\sigma E_r'.
\]
This follows directly from the positive Hessian correction of the geometric entropy, or by finite convex decision trims and their monotone limit. Since \(0\le E_r\le M_t\),
\[
 \int_{I_t}{\cal D}_{\rm good}(r)\,dr\le C_\sigma M_t .
 \tag{10}
\]
Thus
\[
 \int_{\rm final\ strip}\int_{I_t}
          r^{-\gamma}{\cal D}_{\rm good}(r)\,dr\,dt
             \le C_\sigma M_*r_f^{\,1-\gamma}.
 \tag{11}
\]

The physical-time PURE KERNEL dilation has one additional term: transport of the already accumulated seed. It is not part of the nonnegative fresh-mark production. RSD gives for the actual geometric first variations
\[
 |{\cal T}_{\rm seed}(r)|\le C M_t\zeta^p/r .
 \tag{12}
\]
For the two-slot monomial, its rare-flag proof follows from
\[
 R\,s_i/Q_i
 \le s_i^{\omega_i}Q_{1-i}^{\omega_{1-i}},
 \qquad s_i\le Q_i,
\]
and Hölder; \(\min(\omega_i)=p\). Thus (12) uses the same genuine noise flag and no inverse-\(p\) moment.

Since \(R_t/r_f<2\), the seed term contributes at most
\[
 C M_*\zeta^p r_f^{\,1-\gamma}
 \tag{13}
\]
after both integrations. This retains the only additional seed term in the physical copy identity. Treating all kernel dilation as the positive Markov production would omit (12).

## 5. Boundary-strip conclusion and schedule

Combining (9), (11), and (13), and then removing the already paid true-box receipts, gives
\[
 \boxed{\quad
 \int_{\rm final\ strip}
       [\,{\cal N}_{\rm avg}-{\cal D}_{\rm kernel,avg}\,]\,dt
 \ge-C M_*r_f^{\,1-\gamma}
       [\,\theta^{-\sigma/2}L_A^{\,1-\sigma/2}
                                  +1+\zeta^p\,].
 \quad}                                                   \tag{14}
\]
The box error vanishes at the earlier fixed-alpha classical limit.

For fixed \(\theta,c,T_*,B,K\), equations (2) and
\(r_f=e^{-\sigma K A}\) make the right side \(o(1)\) whenever
\(0\le\gamma<1\). In particular it is paid in the zero-clock case \(\gamma=0\) without any additional condition on \(c\).

This lemma does not extend a two-atom horizon theorem to a general prior. It only removes the short final age section from the domain on which such a theorem must be proved. The remaining nontrivial sections still need their actual native horizon comparison.
