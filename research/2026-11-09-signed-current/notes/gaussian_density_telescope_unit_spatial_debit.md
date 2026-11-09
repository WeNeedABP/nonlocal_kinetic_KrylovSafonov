# The Gaussian density telescope reaches a unit spatial debit

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: GDT.
Status: **exact density-entropy iteration test; no spatial Krylov estimate**.
Independent audit requested.

This tests the density route itself, before binary polarization. The
Hao--Zhang fixed-label telescope can be reconstructed for the nonlocal
fixed tensor after a Gaussian observation. A modified covariance
repairs its Loewner monotonicity. The full negative spatial diffusion
then produces a telescope with coefficient at least one, leaving no
strict absorption margin.

## 1. A covariance path that really is monotone

Use the Galilean notation of GFT:
\(L_s=(-s{\rm Id},{\rm Id})^\top\), \(E=({\rm Id},0)^\top\),
\(D_s=L_s^\top\nabla\), and
\(\Sigma_{s,t}=\int_s^tL_rL_r^\top dr\).
Fix beta>0, theta>0, c>beta^2/theta. For h>0 put

\[
K_{\theta,c}(s,h)
=\beta L_{s+h}L_{s+h}^\top
       +ch\,EE^\top+\theta\Sigma_{s,s+h}.
\tag{GDT1}
\]

This replaces BPF's ballistic spatial variance by a linear spatial
variance. At fixed physical s,

\[
\begin{aligned}
\partial_h K_{\theta,c}
&=\theta L_{s+h}L_{s+h}^\top
 -\beta(EL_{s+h}^\top+L_{s+h}E^\top)+cEE^\top\\
&=\left(\sqrt\theta L_{s+h}-\frac\beta{\sqrt\theta}E\right)
  \left(\sqrt\theta L_{s+h}-\frac\beta{\sqrt\theta}E\right)^\top
  +(c-\beta^2/\theta)EE^\top\succeq0.
\end{aligned}
\tag{GDT2}
\]

Thus this path is genuinely increasing in the Loewner order. Also,

\[
K_{\theta,c}(s,h)\succeq\beta L_sL_s^\top,\qquad
L_s^\top K_{\theta,c}^{-1}L_s\preceq\beta^{-1}{\rm Id}.
\tag{GDT3}
\]

The first statement follows by integrating GDT2 from h=0. The second
is the equivalent leverage bound. For h>0 the covariance is positive
definite.

Use the SAME fixed physical-cutoff tensor \(M_s\) of FST, with the full
actual row q, and define

\[
p_{s,t}^{\theta,c}
 =\mu_s*g_{K_{\theta,c}(s,t-s)},\qquad
n_{s,t}^{\theta,c}
 =M_s*g_{K_{\theta,c}(s,t-s)},\qquad A=n/p.
\tag{GDT4}
\]

Here \(g_K\) has covariance 2K. The tensor is fixed when varying any
observation parameter. Its source row is not moved to a receiver.

The physical segments have Gaussian norm bounded by R/sqrt(beta),
by GDT3. The proof of GFT's Gaussian square domination therefore gives

\[
A\succeq\lambda_*{\rm Id},\qquad
\mathcal V_s^{\,r}(K):=\int\frac{\|M_s*g_K\|_F^2}
                               {(\mu_s*g_K)^{2-r}}
 \le C_*\mathcal E_s^{\,r}(K),
\quad
\mathcal E_s^{\,r}(K)=\int(\mu_s*g_K)^r,
\quad1<r<2,
\tag{GDT5}
\]

uniformly in h and in theta,c on fixed admissible parameter ranges.
One admissible lower constant is

\[
\lambda_*=
 \frac{l|S^{d-1}|}{2d(2-\sigma)}
       R^{2-\sigma}e^{-R^2/(4\beta)}.
\]

For the upper estimate, a shift a=L_s vartheta w satisfies
\(a^\top K^{-1}a\le R^2/\beta\), and

\[
\frac{g_K(z-a)^2}{g_K(z)}
 \le (1+\delta)^d
       e^{(1/2+1/\delta)R^2/\beta}\,g_{(1+\delta)K}(z).
\]

Jensen followed by L^r contraction of the extra Gaussian proves GDT5.
Thus the new covariance path removes the loss of the fixed-tensor
moment constant as h tends to zero.

## 2. The full physical equation and finite outer collision

At fixed terminal t, differentiating s gives

\[
\partial_s K_{\theta,c}(s,t-s)
=-\theta L_sL_s^\top-cEE^\top.
\]

The beta term is now at the FIXED terminal shear L_t. Consequently,

\[
\partial_s p
=D_s^2:(n-\theta p{\rm Id})-c\Delta_y p+j,
\qquad
j=J_{{\rm out},s}*g_K.
\tag{GDT6}
\]

This is an exact forward distributional identity. The spatial diffusion
has the negative sign. At the fine face h tending to zero, the
observation tends to the fixed pure-vertical Gaussian in physical
coordinates, with velocity covariance 2beta.

The finite outer part is harmless for the density entropy as well.
At the observed phase define the conditional outer row

\[
\bar q(o,w)=
 \frac{\int q(s,z,w)g_K(o-z)\mu_s(dz)}{p(o)}.
\]

It lies in [l,L], remains even in w, and the convolved outer action is
its exact finite receiving operator with shifts L_s w. By
\(r a b^{r-1}\le a^r+(r-1)b^r\),

\[
r\int p^{r-1}j
 \le(r-1)(L-l)\nu\{|w|>R\}\int p^r.
\tag{GDT7}
\]

Indeed the incoming expression is
\(\int\bar q(o,w)r p(o)p(o+L_sw)^{r-1}\);
after Young, the remaining difference is bounded by L-l after
translation. This retains the original full outer receivers. No
pointwise density of the unsmoothed actual law is used.

## 3. Exact entropy inequality in the two amplitudes

Take theta in a fixed interval
\(0<\theta_0\le\theta\le\theta_1<\lambda_*\), and choose
\(c_0>\beta^2/\theta_0\). Write

\[
E(s,t;\theta,c)=\int(p_{s,t}^{\theta,c})^r,\qquad
V(s,t;\theta,c)=\mathcal V_s^{\,r}(K_{\theta,c}(s,t-s)).
\]

The usual elliptic square completion in D_s yields, with a fixed
constant C independent of r near one,

\[
\partial_s E
\le\frac{C(r-1)}{t-s}[-\partial_\theta V]
       -\frac{c}{t-s}\partial_c E
       +(r-1)C_R E.
\tag{GDT8}
\]

The first term follows from the GFT de Bruijn identity and
\(L_sL_s^\top\preceq4\Sigma_{s,t}/(t-s)\).
The last term is GDT7. Most importantly, the middle term is EXACT:

\[
\partial_c E
=-r(r-1)(t-s)\int p^r|\nabla_y\log p|^2.
\]

The negative spatial diffusion in GDT6 contributes
\(cr(r-1)\int p^r|\nabla_y\log p|^2
=-(c/(t-s))\partial_c E\).
Its small factor r-1 is already inside the amplitude derivative.

The identities can be established at strict positive age with compact
cutoffs, then extended using the Gaussian score/likelihood bounds.
The purpose here is the exact iteration of GDT8, not a new assertion
that dropping its favorable squares is optimal.

The initial density at s=0 has
\(\|p_{0,t}^{\theta,c}\|_\infty\le C_T t^{-d/2}\) for 0<t<=T,
because in the frame s=0,

\[
K_{\theta,c}=
\begin{pmatrix}
ct+\beta t^2+\theta t^3/3&-\beta t-\theta t^2/2\\
-\beta t-\theta t^2/2&\beta+\theta t
\end{pmatrix}\otimes{\rm Id}
\]

has determinant \((\beta ct+O(t^2))^d\) at zero. Hence

\[
E(0,t;\theta,c)\le C_T t^{-d(r-1)/2}.
\tag{GDT9}
\]

This initial face is time integrable for r sufficiently close to one.
It is not the obstruction.

## 4. Exact amplitude/age comparison for the spatial term

Fix theta and write \(a_*=\beta^2/\theta\).
For c1>c0>a_* let

\[
\rho=c_1/c_0>1,\qquad
C_c=\frac{c_1-a_*}{c_0-a_*}> \rho.
\tag{GDT10}
\]

By GDT2,

\[
\begin{aligned}
K_{\theta,c_0}(s,C_ch)-K_{\theta,c_0}(s,h)
&\succeq (C_c-1)h(c_0-a_*)EE^\top\\
&=(c_1-c_0)hEE^\top.
\end{aligned}
\]

Thus, for every h>0,

\[
K_{\theta,c_0}(s,h)
 \preceq K_{\theta,c_1}(s,h)
 \preceq K_{\theta,c_0}(s,C_ch).
\tag{GDT11}
\]

This dilation is sharp in the small-age limit. To see necessity for a
constant C>1, set s=0. The leading determinant of
\(K_{\theta,c_0}(0,Ch)-K_{\theta,c_1}(0,h)\), divided by h^2, is

\[
\theta(C-1)(c_0C-c_1)-\beta^2(C-1)^2
=\theta(C-1)[(c_0-a_*)C-(c_1-a_*)].
\]

A smaller C makes this determinant negative at sufficiently small h.

Let \(F_s(h)=E(s,s+h;\theta,c_0)\).
Gaussian L^r contraction and GDT11 give

\[
0\le E(s,s+h;\theta,c_0)-E(s,s+h;\theta,c_1)
 \le F_s(h)-F_s(C_ch).
\tag{GDT12}
\]

Since F_s is decreasing, the exact age telescope yields, for b>epsilon,

\[
\begin{aligned}
\int_\varepsilon^b
 \frac{E(s,s+h;\theta,c_0)-E(s,s+h;\theta,c_1)}h\,dh
&\le
 \int_\varepsilon^{C_c\varepsilon}\frac{F_s(h)}h\,dh
 -\int_b^{C_cb}\frac{F_s(h)}h\,dh\\
&\le(\log C_c)F_s(\varepsilon).
\end{aligned}
\tag{GDT13}
\]

All four rectangle/triangle faces are present before the last favorable
coarse-age term is dropped.

## 5. Why this repaired telescope has no absorption margin

Average GDT8 in c using dc/c. Its spatial term becomes exactly

\[
\frac{E(s,t;\theta,c_0)-E(s,t;\theta,c_1)}{t-s}.
\tag{GDT14}
\]

Integrate in s from zero to t-epsilon and then in terminal t.
Fubini and GDT13 bound the total spatial contribution by

\[
(\log C_c)\int_0^{T-\varepsilon}
      E(s,s+\varepsilon;\theta,c_0)\,ds.
\tag{GDT15}
\]

The fine entropy face on the left is

\[
\int_0^{T-\varepsilon}\int_{c_0}^{c_1}
   E(s,s+\varepsilon;\theta,c)\,\frac{dc}{c}\,ds.
\tag{GDT16}
\]

Its amplitude width is log rho. As r tends to one, the density
comparison between the fixed c amplitudes tends to one; it does not
supply an extra small factor r-1.

A precise comparison follows from Gaussian log-semiconvexity:
for K2>=K1,

\[
\mathcal E_s^{\,r}(K_1)
 \le \left(\frac{\det K_2}{\det K_1}\right)^{(r-1)/2}
       \mathcal E_s^{\,r}(K_2).
\tag{GDT17}
\]

Indeed along a positive covariance direction S,

\[
-\partial_\eta\log\mathcal E_s^{\,r}(K+\eta S)
 \le\frac{r-1}{2}\operatorname{tr}[(K+\eta S)^{-1}S],
\]

by \(D^2\log(\mu*g_K)\succeq-(2K)^{-1}\) and integration by parts.
Integrating proves GDT17.

Changing c is a rank-d positive perturbation, so its determinant ratio
is at most rho^d. Therefore GDT15 is bounded by GDT16 times

\[
\mathfrak C_r
=\rho^{d(r-1)/2}\frac{\log C_c}{\log\rho}.
\tag{GDT18}
\]

But

\[
\lim_{r\downarrow1}\mathfrak C_r
=\frac{\log[(c_1-a_*)/(c_0-a_*)]}{\log(c_1/c_0)}>1.
\tag{GDT19}
\]

Taking c0/a_* arbitrarily large makes this limit approach one from
above, never below it. Thus this positive-amplitude comparison cannot
absorb the spatial contribution into the fine face. The theta-potential
telescope has a small coefficient O(r-1), as in the local mechanism;
adding it does not repair a spatial coefficient already at least one.

The theta comparison can itself be made concrete. Choose
theta1=2theta0 and c0>=4 beta^2/theta0. Young's inequality in GDT2
gives
\(\partial_hK_{\theta_0,c}\succeq
(\theta_0/2)L_{s+h}L_{s+h}^\top+(c/2)EE^\top\).
The elementary Gramian comparison
\(\Sigma_{s,s+12h}\succeq3\Sigma_{s,s+h}\) then implies
\(K_{\theta_0,c}(s,12h)\succeq K_{\theta_1,c}(s,h)\).
Its potential telescope costs log 12. GDT5 and the uniform Gaussian
comparison on the compact theta interval bound that fine potential
by the same averaged fine entropy with a fixed constant. The
prefactor in GDT8 remains O(r-1). Thus there is no hidden failure of
the theta telescope being used to explain the spatial obstruction.

This calculation identifies a failure of the displayed absorption
argument. It does not say that the actual physical entropy must
attain the upper bound, or that the favorable velocity Fisher term
discarded in obtaining GDT8 is unusable.

For a sharp algebraic calibration of the limiting coefficient, take
a fixed point-mass source, outside the elliptic physical-law class.
As h tends to zero its Gaussian entropy is proportional to
\(c^{-k}h^{-k}\), \(k=d(r-1)/2\), and the anti-spatial term accounts
for its entire leading fine-age growth. In that model

\[
\frac{E(c_0)}{\int_{c_0}^{c_1}E(c)\,dc/c}
=\frac{k}{1-\rho^{-k}},
\]

so the corresponding factor
\(\log C_c\,k/(1-\rho^{-k})\) again tends to
\(\log C_c/\log\rho\), not to zero. This is a calibration of the
entropy/telescope estimate, not a stable-kernel counterexample.

## 6. What a successful continuation must retain

The monotone covariance GDT1 removes one previously unpaid geometric
premise: the tensor labels are fixed, their Gaussian moments are
uniform, and the required amplitude/age ordering is valid. The
remaining problem is now precise.

A successful density argument must gain a STRICT margin beyond the
unit spatial telescope, for example by using a signed interaction
with the actual velocity Fisher term or another exact transport
quantity. Merely making r-1 small, applying the local amplitude
telescope to V, or invoking a formal duality at the endpoint does
not create that margin.

If a uniform bound for GDT16 were proved, its actual fine limit would
be the occupation of \(\mu_t*_v r_{\sqrt{2\beta}}\), in physical
coordinates. That would imply absolute continuity of the corresponding
spatial occupation after integrating out velocity. No such bound is
proved in this note. The duality step is conditional on it.

## 7. Provenance

- GFT, blob b23ab2b0d716549e79b4621a2edfae7258285b9a:
  matrix entropy and Gaussian leverage identities.
- BPF, blob 36bbd00ea2d52419a69c013eb4575ab9efbee323:
  ballistic covariance and its signed spatial diffusion.
- FST v2, blob 59d39643e1bcfea79a06556ecbedca48b80b5d34:
  same-law fixed tensor and full finite outer source.
- Hao--Zhang, [arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1),
  Theorem 2.7, especially equations (2.20)--(2.23): the local proof
  integrates a coefficient-potential amplitude difference, compares
  covariances at two ages, and absorbs the resulting fine entropy
  with a coefficient proportional to r-1. The new calculations above
  independently test that precise mechanism with the full spatial
  correction retained.

