# A fixed coarse velocity observation bounds the entire KJN family

Date: 2026-11-05. Author: /root/kjn_audit.
Claim ID: KJC.
Status: complete auxiliary candidate with author's reconstruction;
independent audit requested.

This note tests the exact coarse-observation scope left open by
[KJN](krylov_jump_actual_forward_null_telescope_obstruction.md), frozen
Git blob 0bc93e4f9a16932038df04ae60c83b05b8ee289b. Its fine-observation
result has the [independent audit](../audits/kjn_independent_audit.md),
blob ea53636ea4e49d89c3772739d035d1e7b4b12017.

The result is a uniform upper bound for this family after adding a fixed
freely transported Gaussian velocity observation. The resonant phase
survives at the center of each shell's time band, but its integrated
contribution is summable. This proves no coarse-observation estimate for
arbitrary actual laws and does not resolve the target Hölder problem.

## KJC1. Exact statement and observation

Keep KJN's definitions of \(\mu_t,k_N,B_{N,R},A,B,\rho_j,\Sigma_h\).
In particular,
\[
 0<\sigma<2,\quad 1<p<2,\quad 0<\theta_0<\theta_1,\quad
 \rho_{j+1}\le\delta\rho_j,\quad \delta<1/4.
\]
All constants and the sequence of radii are fixed before \(N\).
Take the first radius small enough that
\(h_*=(1+\gamma)\rho_1^\sigma\le1\), as permitted in KJN.

Fix \(R_0>0\), independently of \(N\) and the observation age \(h\).
Let \({\sf C}_h\) denote convolution with the law
\[
              b_hZ=(-hZ,Z),\qquad Z\sim N(0,R_0^2).
 \tag{KJC1}
\]
Thus the coarse observation is \((X-hZ,V+Z)\). Define
\[
 \begin{split}
 \widehat P_{t,h}^{\theta}
   &=({\sf C}_h\mu_t)*g_{\theta\Sigma_h},\\
 \widehat Q_{N,t,h}^{\theta}
   &={\sf C}_h(B_{N,h^{1/\sigma}}\mu_t)*g_{\theta\Sigma_h},\\
 \widehat H_t(h,\theta)
   &=\int(\widehat P_{t,h}^{\theta})^p,\\
 \widehat{\cal V}_{N,t}(h,\theta)
   &=\int|\widehat Q_{N,t,h}^{\theta}|^2
                   (\widehat P_{t,h}^{\theta})^{p-2}.
 \end{split}
 \tag{KJC2}
\]
There is \(C<\infty\), independent of \(N,t\), and any lower age cutoff,
such that
\[
 \begin{split}
 0\le&
 \int_0^{h_*}
 \frac{\widehat{\cal V}_{N,t}(h,\theta_0)
       -\widehat{\cal V}_{N,t}(h,\theta_1)}{h}\,dh\\
 &\le C\left(h_*^{1/\sigma}+\sum_{j=1}^N\rho_j\right)
 \le C'\rho_1,\qquad 0\le t\le1.
 \end{split}
 \tag{KJC3}
\]
The constants may depend on the fixed
\(\sigma,p,\theta_0,\theta_1,R_0\), initial density, cutoffs, and annuli.
They do not depend on \(N\) or individual later radii. The last inequality
uses \(\sum_j\rho_j\le\rho_1/(1-\delta)\) and fixed \(\gamma\).
The same estimate holds after integration in physical time over \([0,1]\).

This is not uniform as \(R_0\downarrow0\). It is consistent with the
fine-observation loss growing like \(N\) in KJN.

## KJC2. Partial shells retain exact smooth amplitudes

For \(a\ge0\), set
\[
 M_F(a)=\int_{|u|\le a}u^2F(u)\,\nu(du),\qquad F=A,B,
\]
\[
 D_{\rho,a}(v)=\frac{\rho^\sigma}{2}
      [M_A(a)L_{B,\rho}-M_B(a)L_{A,\rho}]g_\rho(v).
 \tag{KJC4}
\]
For \(a\ge1\) this equals KJN's \(D_\rho\), and it vanishes for
\(a\le1/2\). Direct integration of the actual row gives, at every \(R>0\),
\[
 B_{N,R}\mu_t=b_0\mu_t+\frac{\varepsilon}{C_*}
   \sum_{j=1}^N(\rho_j/R)^{2-\sigma}
     \chi_x(x)\cos(n_jx)D_{\rho_j,R/\rho_j}(v),
 \quad b_0=\frac1{2-\sigma}.
 \tag{KJC5}
\]
Every term with \(R\le\rho_j/2\) is zero.

Use an exact decomposition rather than KJN13's asymptotic. Define
\[
 a_{F,\rho,\eta}(v)
 =\int[\chi_v(v+\rho u)e^{i\eta u}-\chi_v(v)]F(u)\,\nu(du),
 \qquad \eta=\pm1.
 \tag{KJC6}
\]
Then
\[
 \rho^\sigma L_{F,\rho}g_\rho(v)
    =\frac12\sum_{\eta=\pm1}
               e^{i\eta v/\rho}a_{F,\rho,\eta}(v).
 \tag{KJC7}
\]
For each fixed \(M\), all derivatives through order \(M\) of these
amplitudes are bounded uniformly for \(0<\rho\le1\). Their supports lie
in \([-3,3]\). Differentiate only the translated cutoff inside the
finite annular integral to see this.

The moments \(M_F(a)\) are uniformly bounded. Consequently
\[
 \chi_x(x)\cos(\rho^{-(1+\sigma)}x)D_{\rho,a}(v)
  =\sum_{\zeta,\eta=\pm1}
      A_{\rho,a,\zeta,\eta}(x,v)
      e^{i(\zeta\rho^{-(1+\sigma)}x+\eta v/\rho)},
 \tag{KJC8}
\]
with one common compact support and uniformly bounded amplitude
derivatives of every fixed order, independently of \(\rho,a\).
Explicitly,
\[
 A_{\rho,a,\zeta,\eta}(x,v)
 =\frac{\chi_x(x)}8
    [M_A(a)a_{B,\rho,\eta}(v)-M_B(a)a_{A,\rho,\eta}(v)].
 \tag{KJC9}
\]
No derivative in \(a\) is needed, so partial annuli introduce no
endpoint differentiability assumption.

## KJC3. Weighted coarse-observation estimate

Put \(\kappa=m(2-p)>0\) and \(w_\kappa(z)=(1+|z|^2)^\kappa\).
If \(A\) has the common compact support above and bounded derivatives
through order \(M\), then
\[
 \|{\sf C}_h(Ae^{i\xi\cdot z})\|_{L^2(w_\kappa)}
     \le C_M(1+|b_h\cdot\xi|)^{-M},
 \quad 0<h\le h_*\le1.
 \tag{KJC10}
\]
Indeed, after removing a unit-modulus factor, the convolution is
\[
 \int A(z-b_hr)e^{-i(b_h\cdot\xi)r}\varphi_{R_0}(r)\,dr,
\]
where \(\varphi_{R_0}\) is the scalar Gaussian density.
When \(|b_h\cdot\xi|\ge1\), integrate by parts \(M\) times in \(r\).
The differentiated integrand is a finite sum of
\((b_h\cdot\nabla)^jA(z-b_hr)\) times a Gaussian derivative.
Compact support and \(|b_h|\le\sqrt2\) give
\[
 \|(\partial^jA)(\,\cdot-b_hr)\|_{L^2(w_\kappa)}
        \le C(1+r^2)^{\kappa/2}.
\]
Every Gaussian derivative is integrable against this polynomial.
Minkowski's inequality proves the inverse-frequency bound.
Without integration by parts it gives the uniform bound for
\(|b_h\cdot\xi|\le1\), completing KJC10.

Fine convolution by \(g_{\theta\Sigma_h}\) is uniformly bounded on
\(L^2(w_\kappa)\) for the fixed \(h,\theta\) ranges. Translation by \(y\)
increases this norm by at most \(C(1+|y|^2)^{\kappa/2}\); the Gaussians
have uniformly bounded moments of every fixed order. KJC10 therefore
continues to hold after applying the fine Gaussian.

For the frequencies in KJC8 and \(u=h/\rho^\sigma\),
\[
                    b_h\cdot\xi=\frac{\eta-\zeta u}{\rho}.
 \tag{KJC11}
\]
The signs with \(\eta=\zeta\) are resonant at \(u=1\). The other signs
have magnitude \((1+u)/\rho\). This exact resonance is retained.

## KJC4. Every shell has summable logarithmic-age cost

Let \(S_{\rho,h}^{\theta}\) be one summand in KJC5 after both observations,
including \((\rho/h^{1/\sigma})^{2-\sigma}\) but excluding
\(\varepsilon/C_*\). It vanishes when
\(u=h/\rho^\sigma\le2^{-\sigma}\). For larger \(u\), KJC8–KJC11 give
\[
 \|S_{\rho,h}^{\theta}\|_{L^2(w_\kappa)}
 \le C_M u^{-(2-\sigma)/\sigma}
 \left[
  \left(1+\frac{|1-u|}{\rho}\right)^{-M}
   +\left(1+\frac{1+u}{\rho}\right)^{-M}
 \right].
 \tag{KJC12}
\]
Taking \(M=2\) and using \(dh/h=du/u\) proves
\[
 \int_0^{h_*}\|S_{\rho,h}^{\theta}\|_{L^2(w_\kappa)}
                         \frac{dh}{h}\le C\rho.
 \tag{KJC13}
\]
For an explicit verification, on \(2^{-\sigma}\le u\le2\) the extra
power of \(u\) in the integrand is bounded. The resonant kernel integrates
to at most
\(\int_{\mathbb R}(1+|u-1|/\rho)^{-2}du=C\rho\); the nonresonant term
is \(O(\rho^2)\). For \(u\ge2\), both kernels are bounded by
\(C\rho^2u^{-2}\), giving an integrable tail. Extending the upper
\(u\)-limit to infinity is harmless.

This covers all partial and complete annuli, not merely KJN's selected
bands. If
\[
 \widehat q_{N,t,h}^{\theta}
     =\widehat Q_{N,t,h}^{\theta}-b_0\widehat P_{t,h}^{\theta},
\]
then the triangle inequality gives
\[
 \int_0^{h_*}\|\widehat q_{N,t,h}^{\theta}\|_{L^2(w_\kappa)}
                           \frac{dh}{h}
      \le C\sum_{j=1}^N\rho_j.
 \tag{KJC14}
\]
The perturbative numerator in KJC5 is independent of physical time,
so this estimate is uniform in \(t\).

## KJC5. From weighted numerators to the coefficient potential

The common density lower bound survives both observations:
\[
 \widehat P_{t,h}^{\theta}(z)\ge c(1+|z|^2)^{-m}.
 \tag{KJC15}
\]
The combined Gaussian noise \(b_hZ+G_{\theta\Sigma_h}\) has a uniformly
bounded second moment. A fixed large ball contains it with probability
at least \(1/2\). Restricting the convolution to that ball and applying
KJN9 proves KJC15. Therefore
\[
           (\widehat P_{t,h}^{\theta})^{p-2}\le Cw_\kappa .
 \tag{KJC16}
\]
Probability convolution gives
\(\widehat H_t(h,\theta)\le\|\mu_0\|_p^p\).
The actual row bound also implies, at every \(R\),
\[
 |B_{N,R}-b_0|\le\frac{\varepsilon}{2-\sigma},\qquad
 |\widehat q_{N,t,h}^{\theta}|
       \le\frac{\varepsilon}{2-\sigma}\widehat P_{t,h}^{\theta}.
 \tag{KJC17}
\]

For brevity put \(P=\widehat P_{t,h}^{\theta}\),
\(q=\widehat q_{N,t,h}^{\theta}\), and
\(J=\|q\|_{L^2(P^{p-2})}\). Expanding the square and applying
Cauchy–Schwarz gives
\[
 |\widehat{\cal V}_{N,t}(h,\theta)-b_0^2\widehat H_t(h,\theta)|
       \le2b_0\widehat H_t(h,\theta)^{1/2}J+J^2
       \le C\|q\|_{L^2(w_\kappa)}.
 \tag{KJC18}
\]
For the last inequality, KJC17 and the entropy bound first give \(J\le C\),
and KJC16 gives \(J\le C\|q\|_{L^2(w_\kappa)}\).
KJC14 now pays both perturbative amplitude endpoints by
\(C\sum_{j\le N}\rho_j\).

## KJC6. The baseline term is integrable

The explicit mixture KJN7, its determinant-one shear, and Minkowski give
\[
 \sup_{0\le t\le1}
     (\|\mu_t\|_p+\|\nabla_{x,v}\mu_t\|_p)<\infty .
 \tag{KJC19}
\]
The initial polynomial density and its first derivatives belong to
\(L^p\). Probability convolution preserves these bounds. At each fixed
\(t,h\), put \(P_0=\widehat P_{t,h}^{\theta_0}\). Then
\[
 \widehat P_{t,h}^{\theta_1}
             =P_0*g_{(\theta_1-\theta_0)\Sigma_h}.
 \tag{KJC20}
\]
For \(h\le1\), this Gaussian has expected norm at most \(Ch^{1/\sigma}\),
because \(\operatorname{tr}\Sigma_h=O(h^{2/\sigma})\).
The \(L^p\) translation estimate yields
\[
 \|P_0-\widehat P_{t,h}^{\theta_1}\|_p
       \le Ch^{1/\sigma}\|\nabla P_0\|_p
       \le C'h^{1/\sigma}.
 \tag{KJC21}
\]
The difference-of-powers inequality and the uniform \(L^p\) bound imply
\[
 0\le\widehat H_t(h,\theta_0)-\widehat H_t(h,\theta_1)
                       \le Ch^{1/\sigma}.
 \tag{KJC22}
\]
Its logarithmic-age integral is at most \(C\sigma h_*^{1/\sigma}\).
The moving coarse shear introduces no derivative term: the comparison
in KJC20–KJC22 is between two amplitudes at the same \(h\).

The full potential difference is nonnegative by convexity of
\((r,z)\mapsto z^2r^{p-2}\) and common extra Gaussian convolution.
Bound it above by
\[
 b_0^2[\widehat H_t(h,\theta_0)-\widehat H_t(h,\theta_1)]
 +\sum_{i=0}^1
   |\widehat{\cal V}_{N,t}(h,\theta_i)-b_0^2\widehat H_t(h,\theta_i)|.
\]
KJC18 and KJC22 prove KJC3.

## KJC7. Consequence and remaining scope

The finite bound does not arise from total erasure of the oscillations.
The coarse shear has an exact characteristic resonance, but its
effective logarithmic-age width is \(O(\rho_j)\) on shell \(j\).
The exact smooth-amplitude representation controls partial shells as
well, and those widths sum.

Thus this KJN family cannot extend its fine-observation obstruction to
the fixed coarse observation above. This does not invalidate KJN or
supply the estimate needed by a general coarse-observation strategy.
Constants here use the smooth common density and fixed coarse radius.
An unrestricted native contradiction must still justify its own actual
law, observation cost, profile fidelity, and limiting order.

A further structural question is whether the bounded logarithmic radial
derivative of a genuine \(B_R\), together with actual evolution, controls
similarly tuned modes for general rows and nonsmooth densities. No such
theorem is proved here.

