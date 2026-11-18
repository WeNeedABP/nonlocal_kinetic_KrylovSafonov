# GHT30 — Actual Gaussian posterior score tails from the lower-height bound

**18 November 2026, version 2.** A moment-free extension of RHC30's first-variation height estimate to Gaussian noise scores and actual two-color posterior pairs. It supplies an honest moderate-height reduction for the Gaussian copy. It does not prove coercivity of the remaining moderate-height native current. Sections 1--5 give the common-height prototype. Section 6 extends it to independent color heights and the actual Gaussian-plus-seed observation; Section 7 gives the uniform-in-p scaled-height refinement.

Sources: RHC30 `5542ec3c38c7dcca88b003870e9fe1609bdf55b1`, independently audited in `9dc48b31d974c288fd1dfd0e94f2a8aa3a7260ab\); HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`; HGO30 v2 `97b90063d23d8542f66b8c94b110c6682c1208c2`. The actual lower-height bound may come from LAB or its precise time-scaled replacement. All its physical-horizon dependence is retained in \(g_*\).

## 1. Setting and an elementary Gaussian comparison

Let \(\mu_0,\mu_1\) be finite positive measures on a phase space, with masses \(M_i\). Let one common actual height define
\[
 g(z)=g_*e^{-U(z)},\qquad 0<g_*\!<\infty,\qquad U(z)\ge0,
 \qquad \nu_i=g\mu_i,\qquad V_i=\nu_i(\mathsf Z).
 \tag{1}
\]
Only the bound and identity in (1) are used. In the native application,
\(U=(\widehat H+B_\alpha)/\delta\) and \(g_*=e^{B_\alpha/\delta}\).
Positive color masses are assumed below; zero masses follow by the trivial zero-risk limit.

Fix an \(n\)-dimensional Gaussian observation
\[
 K(y,z)=G_\Gamma(y-Lz),\qquad \Gamma>0,
 \qquad \widetilde K(y,z)=G_{2\Gamma}(y-Lz).
\]
Here \(L\) is any fixed measurable observation map for which the notation makes sense; in particular it may be the kinetic linear forecast map. Both kernels preserve each input mass. Put
\[
 \xi(y,z)=\Gamma^{-1/2}(y-Lz),
\quad Q_i=K*\nu_i,\quad P_i=K*\mu_i,\quad
 \widetilde Q_i=\widetilde K*\nu_i.
\]
For every \(k>0\) and \(\varepsilon>0\),
\[
 |\xi|^k K
 \le c_{n,k,\varepsilon}K^{1-\varepsilon}\widetilde K^\varepsilon,
\qquad
 c_{n,k,\varepsilon}
 =2^{n\varepsilon/2}
       \left({2k\over e\varepsilon}\right)^{k/2}.
 \tag{2}
\]
Indeed
\(\widetilde K/K=2^{-n/2}e^{|\xi|^2/4}\), and the maximum of
\(t^ke^{-\varepsilon t^2/4}\) is \((2k/(e\varepsilon))^{k/2}\).
For \(k=0\), the same statement holds with constant
\(2^{n\varepsilon/2}\), including the limiting choice \(\varepsilon=0\).

The enlargement of the Gaussian is an algebraic comparison kernel. It does not change the actual observation used in the functional, nor any actual trajectory law.

## 2. One posterior: exponential height times any noise moment

Let
\[
 \pi_i(dz\mid y)={K(y,z)\nu_i(dz)\over Q_i(y)}
\]
be the actual posterior. For \(\eta,\varepsilon\ge0\) with
\(\eta+\varepsilon\le1\), and with \(\varepsilon>0\) when \(k>0\),
conditional Hölder and (2) give
\[
\begin{split}
 Q_i(y)\,\mathbb E_{\pi_i}\!\left[e^{\eta U}|\xi|^k\right]
 &=g_*^\eta\int K(y,z)g(z)^{1-\eta}|\xi|^k\,\mu_i(dz)\\
 &\le c_{n,k,\varepsilon}g_*^\eta
       Q_i(y)^{1-\eta-\varepsilon}
       P_i(y)^\eta\widetilde Q_i(y)^\varepsilon.
\end{split}
 \tag{3}
\]
The three Hölder factors inside the last integral are
\((Kg)^{1-\eta-\varepsilon}\), \(K^\eta\), and
\((\widetilde Kg)^\varepsilon\), all integrated against the same
\(\mu_i\). Their powers sum to one. No latent phase moment is assumed.

Fix \(0<p\le1/2\), \(\omega_0=1-p,\omega_1=p\), and
\[
 F(y)=Q_0(y)^{\omega_0}Q_1(y)^{\omega_1}.
\]
If \(\eta+\varepsilon\le\omega_i\), multiplying (3) by \(F/Q_i\)
and applying output Hölder yields
\[
 \boxed{\quad
 \int F\,\mathbb E_{\pi_i}[e^{\eta U}|\xi|^k]\,dy
 \le c_{n,k,\varepsilon}g_*^\eta
       V_i^{\omega_i-\eta}V_{1-i}^{\omega_{1-i}}M_i^\eta.
 \quad}
 \tag{4}
\]
The output exponents are
\(\omega_i-\eta-\varepsilon,\omega_{1-i},\eta,\varepsilon\);
they are nonnegative and sum to one. Thus (4) is an actual
first-variation-weighted score estimate, not a claim that a height-tail
event survives observation with the same probability.

## 3. Joint posterior moments and a high-height pair tail

At each output take the algebraic product posterior
\(\pi_0(\cdot\mid y)\otimes\pi_1(\cdot\mid y)\). This introduces no new
physical sampling or replacement of either population. The same proof,
using (3) for each color, gives the general identity-compatible bound
\[
\boxed{\begin{split}
 &\int F(y)\,
   \mathbb E_{\pi_0\otimes\pi_1}
       \!\left[\prod_{i=0}^1 e^{\eta_iU_i}|\xi_i|^{k_i}\right]dy\\
 &\qquad\le
 \left(\prod_i c_{n,k_i,\varepsilon_i}\right)
 g_*^{\eta_0+\eta_1}
 \prod_i V_i^{\omega_i-\eta_i}M_i^{\eta_i},
\end{split}}
 \tag{5}
\]
whenever \(\eta_i+\varepsilon_i\le\omega_i\), with positive
\(\varepsilon_i\) for every positive \(k_i\).

Choose once and for all \(\eta=p/4\), and put
\[
 {\cal B}_i=g_*^\eta
       V_i^{\omega_i-\eta}V_{1-i}^{\omega_{1-i}}M_i^\eta.
 \tag{6}
\]
The particular fraction \(1/4\) is inessential, but leaves room for
the score powers for both colors. With
\(\mathcal T_L=\{\max(U_0,U_1)>L\}\), equations (4)--(5), the
exponential Markov inequality, and
\(|\xi_0-\xi_1|^2\le2|\xi_0|^2+2|\xi_1|^2\) give
\[
 \boxed{\quad
 \int F\,\mathbb E_{\pi_0\otimes\pi_1}
       [\mathbf1_{\mathcal T_L}|\xi_0-\xi_1|^2]\,dy
 \le C_{n,p}e^{-\eta L}({\cal B}_0+{\cal B}_1).
 \quad}
 \tag{7}
\]
For the cross term with \(U_i\) and the other color's noise moment,
use \(\eta_i=\eta,k_i=0,k_{1-i}=2\) in (5). This step is necessary:
a product of a posterior height-tail probability and a posterior
score moment is not bounded by their unweighted averages separately.

Since \(V_i\le g_*M_i\),
\[
 {\cal B}_i\le g_*M_0^{1-p}M_1^p.
 \tag{8}
\]
In particular the right side of (7) is an absolute original-mass bound
\(C_{n,p}g_*M_0^{1-p}M_1^pe^{-\eta L}\). It is not a relative bound
in the possibly very small overlap \(\int F\).

More generally, for any deterministic matrix \(B\),
\[
 \int F\,\mathbb E[
   \mathbf1_{\mathcal T_L}|B^{\mathsf T}(\xi_0-\xi_1)|^2]\,dy
 \le C_{n,p}\|B\|_{\rm op}^2
       e^{-\eta L}({\cal B}_0+{\cal B}_1).
 \tag{9}
\]

## 4. Exact moderate-height reduction of the Gaussian copy

Gaussian differentiation is valid for every finite \(\nu_i\): the
first kernel derivatives are bounded and integrable, and (4) supplies
the weighted score integrability needed below. It gives
\[
 \nabla_y\log Q_i
   =-\Gamma^{-1/2}\mathbb E_{\pi_i}\xi_i.
\]
Let \(D\) be a physical observation direction and
\(B=\Gamma^{-1/2}D\). The actual score contrast is therefore
\[
 D^{\mathsf T}(\nabla\log Q_0-\nabla\log Q_1)
 =-B^{\mathsf T}\mathbb E_{\pi_0\otimes\pi_1}(\xi_0-\xi_1).
 \tag{10}
\]
For \(0<\zeta<1\), splitting this expectation according to
\(\mathcal T_L\) gives the precise inequality
\[
\begin{split}
 &\int F
 |D^{\mathsf T}(\nabla\log Q_0-\nabla\log Q_1)|^2dy\\
 &\le(1+\zeta)\int F
 \left|B^{\mathsf T}\mathbb E[
       \mathbf1_{\mathcal T_L^c}(\xi_0-\xi_1)]\right|^2dy\\
 &\quad+C_{n,p}(1+\zeta^{-1})\|B\|_{\rm op}^2
             e^{-\eta L}({\cal B}_0+{\cal B}_1).
\end{split}
 \tag{11}
\]
For the high-height term, Cauchy--Schwarz uses its conditional
probability, which is at most one, and then (9). The low-height
expectation is deliberately NOT renormalized. Consequently (11)
does not replace the functional by the functional of independently
truncated priors.

For the compatible kinetic Gaussian covariance \(\Gamma=\Omega_r\),
\[
 \Omega_r'=2\theta r^{2/\sigma-1}D_rD_r^{\mathsf T},
 \qquad
 \|\Omega_r^{-1/2}D_r\|_{\rm op}^2
       \le {C_\sigma\over\theta r^{2/\sigma}}.
\]
The actual geometric-risk Gaussian copy is
\[
 {\cal D}_r
 =\theta p(1-p)r^{2/\sigma-1}
   \int F_r
       |D_r^{\mathsf T}\nabla\log(Q_{0,r}/Q_{1,r})|^2dy.
\]
Hence its high-height error in (11) is at most
\[
 \boxed{\quad
 {C_{d,\sigma,p}(1+\zeta^{-1})\over r}
 e^{-\eta L}({\cal B}_0+{\cal B}_1).
 \quad}
 \tag{12}
\]
The constant is independent of \(\theta\), the input latent moments,
and the age. For a nonnegative age weight \(a(r)\), the corresponding
integrated error is exactly bounded by the right side of (12)
without \(1/r\), times \(\int_I a(r)\,dr/r\).
All physical-time dependence in \(g_*,M_i,V_i\) remains explicit.

## 5. Meaning and remaining gate

RHC's bounded receiving height provides a useful actual restriction
on finite mark increments. GHT now allows large sending \(U\) to be
removed from the Gaussian copy at an exponential cost under the
ACTUAL posterior-pair score weight, even for singular latent priors.
This is stronger than unadorned first-variation tail control.

The retained moderate-height term in (11) still contains the actual
posterior weights and the same horizon-independent populations.
Neither the RHC range reserves nor the common-receiver constraints
have yet been proved to dominate that term for arbitrary actual
populations. The signed contrast current and the physical-time law
remain part of the unresolved target mechanism. No arbitrary-prior
native coercivity or final target estimate is asserted here.


## 6. Separate actual color heights and the same real auxiliary seed

The common-height hypothesis in (1) is unnecessary for the proof.
For each color allow instead
\[
 g_i(z)=g_{*,i}e^{-U_i(z)},\qquad U_i(z)\ge0,\qquad
 \nu_i=g_i\mu_i,\qquad V_i=\nu_i(1),\qquad 0<g_{*,i}<\infty.
 \tag{13}
\]
No relation between \(g_0\) and \(g_1\), their decay scales, or their
physical generators is required for these observation inequalities.
In particular they apply to OHE's two actual own-height weights.

Equations (3)--(5) hold with \(g_*^\eta\) replaced by the corresponding
\(g_{*,i}^\eta\), and the general joint estimate becomes
\[
\boxed{\begin{split}
 &\int F\,
   \mathbb E_{\pi_0\otimes\pi_1}
       \!\left[\prod_i e^{\eta_iU_i}|\xi_i|^{k_i}\right]dy\\
 &\qquad\le
 \left(\prod_i c_{n,k_i,\varepsilon_i}\right)
 \prod_i g_{*,i}^{\eta_i}
             V_i^{\omega_i-\eta_i}M_i^{\eta_i},
 \qquad \eta_i+\varepsilon_i\le\omega_i .
\end{split}}
 \tag{14}
\]
The proof is unchanged: apply conditional Hölder separately to the
two measures, then output Hölder with nonnegative exponents summing
to one. Its absolute mass factor satisfies
\[
 \prod_i g_{*,i}^{\eta_i}
             V_i^{\omega_i-\eta_i}M_i^{\eta_i}
 \le {\cal M}:=\prod_i(g_{*,i}M_i)^{\omega_i}.
 \tag{15}
\]

At any fixed observation age, an arbitrary common independent seed
can be included in the latent variable. Write the ACTUAL kernel as
\[
 K_r(y,z)=\int G_{\Gamma_r}(y-L_rz-s)\,\rho_r(ds).
 \tag{16}
\]
Use the augmented input measures \(\mu_i(dz)\rho_r(ds)\), retain
\(g_i,U_i\) as functions of the native input, and define
\(\xi_i=\Gamma_r^{-1/2}(y-L_rz_i-s_i)\).
Then (14) holds for the actual augmented posteriors. The comparison
kernel in (2) replaces only \(\Gamma_r\) by \(2\Gamma_r\), keeping
the SAME seed distribution and translation. The masses \(M_i,V_i\)
are unchanged.

This argument needs no seed moment of any order. It applies at each
age even when \(\rho_r\) changes with age, as in RPG: the bounds depend
only on its unit mass. It does not identify a new physical law or
erase the accumulated-seed transport current. The copy controlled
below is exactly the Gaussian covariance part of the actual seeded
observation.

## 7. A scaled-height tail bound uniform in the entropy exponent

Let \(0<p\le1/2\), \(\omega_0=1-p,\omega_1=p\), and use the separate
heights (13). Define the bad conditional pair event
\[
 \mathcal T_L^{\rm sc}
   =\{\max(\omega_0U_0,\omega_1U_1)>L\},\qquad L\ge0.
 \tag{17}
\]
For a bad event of color \(i\), choose
\(\eta_i=\omega_i/4\). Its exponential Markov factor is then
\(e^{-L/4}\). A second Gaussian-noise moment in color \(j\) is
estimated with \(\varepsilon_j=\omega_j/4\). If \(j=i\), the sum
\(\eta_i+\varepsilon_i=\omega_i/2\) is admissible. All other zero
moments may be assigned \(\varepsilon=0\).

For \(k=2\), formula (2) has
\[
 c_{n,2,\omega_j/4}\le C_n/\omega_j
\]
uniformly for \(0<\omega_j\le1\). Applying (14) and (15), and summing
the four combinations of the bad color and the noise color, gives
\[
\boxed{\quad
 \omega_0\omega_1
 \int F\,\mathbb E[
       \mathbf1_{\mathcal T_L^{\rm sc}}
                    |\xi_0-\xi_1|^2]dy
 \le C_n e^{-L/4}{\cal M}.
 \quad}
 \tag{18}
\]
Indeed \(|\xi_0-\xi_1|^2\le2|\xi_0|^2+2|\xi_1|^2\), and
\[
 \omega_0\omega_1(1/\omega_0+1/\omega_1)
 =\omega_0+\omega_1=1.
\]
There is no hidden inverse-p factor in (18).

For any deterministic matrix \(B\), the same right side multiplied
by \(\|B\|_{\rm op}^2\) bounds the left side with
\(|B^{\mathsf T}(\xi_0-\xi_1)|^2\). Splitting the exact Gaussian
score mean according to (17), as in (11), therefore gives
\[
\begin{split}
 &\omega_0\omega_1\int F
  |B^{\mathsf T}\mathbb E(\xi_0-\xi_1)|^2dy\\
 &\le(1+\zeta)\omega_0\omega_1\int F
    \left|B^{\mathsf T}\mathbb E[
       \mathbf1_{(\mathcal T_L^{\rm sc})^c}(\xi_0-\xi_1)]
    \right|^2dy\\
 &\quad+C_n(1+\zeta^{-1})\|B\|_{\rm op}^2
                    e^{-L/4}{\cal M}.
\end{split}
 \tag{19}
\]
The retained good-pair expectation is still unnormalized. Its
meaning does not change when \(p\) varies.

For the compatible kinetic Gaussian covariance and physical copy,
the matrix factor cancels the factor \(\theta r^{2/\sigma-1}\).
Thus the actual seeded Gaussian copy obeys
\[
\boxed{\quad
 {\cal D}_{G,r}\le(1+\zeta){\cal D}_{G,r}^{\rm good,sc}
       +{C_{d,\sigma}(1+\zeta^{-1})\over r}
                  e^{-L/4}{\cal M}.
 \quad}
 \tag{20}
\]
Here \({\cal D}^{\rm good,sc}\) is precisely the first term in (19)
times \(\theta r^{2/\sigma-1}\). The error constant is independent
of \(p\), \(\theta\), all latent and seed moments, and the age.
The actual deterministic bounds \(g_{*,i}\), and hence their horizon
or asymmetric-scale dependence, remain in \({\cal M}\).

The scaled cutoff is part of the theorem: as \(p\) decreases, it
allows the minority own height \(U_1\) up to \(L/p\). Formula (20)
must not be restated as a uniform-p estimate with the unscaled
cutoff \(\max U_i\le L\).

## 8. Version lineage and remaining scope

Version 1 is preserved as exact blob
`52e211c9a9a11b2fb334c7de3a8f819c73b06d5e`.
Version 2 adds the root-proposed separate-height, actual-seed, and
uniform-p refinements in Sections 6--7, with their proofs. The
prototype estimates in Sections 1--5 are unchanged.

The moderate-height actual native current, sender-row contrast,
common receiving-field constraints, and full physical-time law
remain to be related to \({\cal D}_{G,r}^{\rm good,sc}\).
No general-population coercivity or resolution of the original
Hölder target is asserted.
