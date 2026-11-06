# A kinetic curve with projection concentration still defeats the coarse telescope

Date: 2026-11-05. Author: /root/kjn_audit.
Abbreviation: KCT.
Status: complete observation-level obstruction candidate; independent audit
requested. It strengthens the KPG norm calibration to the actual coarse
covariance-potential loss.

**Scope:** the measures below obey exact kinetic free transport and the
stated ordinary terminal projection/Fourier estimates. The kernels are
genuine increment-even stable-comparable rows with genuine truncated
covariances. The measures are **not** forward laws for those kernels.
The actual jump forward equation, including its conditional-after-history
lower-activity content, remains the missing hypothesis. This is not a
target counterexample or an obstruction for actual native JSE/OEG laws.

## 1. Statement and construction

Fix \(d=1\), \(0<\sigma<2\), \(R_0>0\),
\(0<\theta_0<\theta_1\), and \(1\le p\le\bar p<2\).
Use the KCR covariance and coarse shear,
\[
 \Sigma_h=\int_0^h r^{2/\sigma-1}
                  \binom{-r}{1}(-r,1)\,dr,\qquad
 {\sf C}_h=\operatorname{Law}(-hZ,Z),\quad Z\sim N(0,R_0^2).
\]
As in KCR, \(g_\Sigma\) has covariance \(2\Sigma\).

Let \(A\) have a fixed smooth probability density \(\psi\), compactly
supported in \((1,2)\) and positive on a smaller interval. Set
\[
             (X_t,V_t)=(A+tA^2,A^2),\qquad
             \mu_t=\operatorname{Law}(X_t,V_t),\quad0\le t\le1.
 \tag{KCT1}
\]
Choose a smooth even \(F\), with \(0\le F\le1\), not identically zero,
supported in
\[
                        a<|w|<b<1,\qquad 0<a<b.
\]
Fix \(\varepsilon=1/4\). For a sufficiently large fixed lacunarity
\(L\), then a sufficiently small fixed \(\rho_1>0\), put
\[
 \rho_j=\rho_1L^{-(j-1)},\qquad
 h_j=\rho_j^\sigma,\qquad n_j=(h_j\rho_j)^{-1}.
\]
For each finite \(N\) define the actual row function
\[
 k_N(x,v,w)=1+\varepsilon\sum_{j=1}^N
              F(w/\rho_j)\cos(n_j(x+h_jv)).
 \tag{KCT2}
\]
The annuli are disjoint, so
\[
                  \frac34\le k_N\le\frac54,\qquad
                  k_N(x,v,-w)=k_N(x,v,w).
\]
The kernel has the full stable tail. Define its genuine normalized
truncated covariance
\[
 B_R^N(x,v)=\frac12R^{\sigma-2}
        \int_{|w|\le R}w^2k_N(x,v,w)|w|^{-1-\sigma}\,dw .
\]
For \(R=h^{1/\sigma}\), set
\[
 P_t^{h,\theta}=\mu_t*{\sf C}_h*g_{\theta\Sigma_h},\qquad
 Q_{N,t}^{h,\theta}=(B_R^N\mu_t)*{\sf C}_h*g_{\theta\Sigma_h},
\]
\[
 {\cal V}_{N,t}(h,\theta)
       =\int (Q_{N,t}^{h,\theta})^2(P_t^{h,\theta})^{p-2}.
 \tag{KCT3}
\]
There are constants \(c,C,H>0\), independent of \(N,t,p\) in the
displayed ranges, such that
\[
 \int_0^H[{\cal V}_{N,t}(h,\theta_0)
                   -{\cal V}_{N,t}(h,\theta_1)]\,\frac{dh}{h}
                         \ge cN,
 \tag{KCT4}
\]
while
\[
 \sup_{N,\,0\le t\le1,\,0<h\le H,\,\theta\in[\theta_0,\theta_1]}
       {\cal V}_{N,t}(h,\theta)
       +\sup_{0\le t\le1,\,0<h\le H,\,\theta\in[\theta_0,\theta_1]}
                              \int(P_t^{h,\theta})^p\le C .
 \tag{KCT5}
\]
The observed positive Shannon entropy is also uniformly bounded.
At \(p=1\), the absolute power in KCT5 is exactly one, whereas the
critical covariance loss KCT4 still grows linearly in \(N\).

The row bounds, the measure, and all projection/Fourier constants are
fixed for the whole sequence. Only the number of annular labels changes.

## 2. Why coarse observation does not erase the curve's labels

Use the determinant-one coordinates
\[
                         U=x+hv,\qquad W=v.
\]
The coarse noise becomes \((0,Z)\). On the latent curve define
\[
 u_h(A)=A+(t+h)A^2,\qquad v(A)=A^2.
\]
Since \(u_h'(A)=1+2(t+h)A\ge1\), its inverse is smooth on the
velocity-prior support. Let
\[
 \eta_{t,h}(U)
       =\frac{\psi(u_h^{-1}(U))}{u_h'(u_h^{-1}(U))},\qquad
 v_{t,h}(U)=(u_h^{-1}(U))^2.
\]
The exact density after coarse observation, in these coordinates, is
\[
 {\cal P}_{t,h}(U,W)
       =\eta_{t,h}(U)\,g_{R_0}(W-v_{t,h}(U)),
 \tag{KCT6}
\]
where \(g_{R_0}\) is the ordinary Gaussian density with variance
\(R_0^2\).

For \(0\le t\le1\) and \(0\le h\le H\), this is a uniformly bounded
probability density. It has uniformly bounded \(L^1\) norms of each
fixed finite collection of derivatives. To interpret the formula
globally, extend \(v_{t,h}\) smoothly beyond the compact support of
\(\eta_{t,h}\); the density and its derivatives vanish smoothly at
that support boundary because \(\psi\) is a compact smooth bump.
The extension bounds can be chosen uniformly on the compact
\((t,h)\) parameter set.

The fine noise in the \((U,W)\) coordinates has covariance
\(2\theta\widetilde\Sigma_h\). Its first variance parameter is
\[
 (\widetilde\Sigma_h)_{UU}
  =\int_0^h r^{2/\sigma-1}(h-r)^2dr
  =c_\sigma h^{2+2/\sigma},
 \quad
 c_\sigma=\int_0^1s^{2/\sigma-1}(1-s)^2ds>0.
 \tag{KCT7}
\]
Its typical \(U\) size is \(h^{1+1/\sigma}\), and its typical
\(W\) size is \(h^{1/\sigma}\). Probability convolution therefore
preserves the uniform density bound, proving the power and positive
entropy bounds in KCT5.

On the \(j\)-th band \(h=uh_j\), \(1\le u\le2\), the \(j\)-th
latent label, after coarse observation, is exactly
\[
 {\cal P}_{t,h}(U,W)
                  \cos(n_j\Psi_{j,t,h}(U)),
 \qquad
 \Psi_{j,t,h}(U)=u_{h_j}(u_h^{-1}(U)).
 \tag{KCT8}
\]
In particular,
\[
 \Psi_{j,t,h}(U)=U+(h_j-h)v_{t,h}(U),\qquad
                  \Psi_{j,t,h}'=1+O(h_j).
\]
This remains an oscillation of frequency comparable to \(n_j\)
in \(U\). The hidden coarse Gaussian does not randomize \(U\).

## 3. A uniform fine-noise asymptotic, including \(p=1\)

Let
\[
 S_{j,t}^{h,\theta}
   =(\cos(n_j(x+h_jv))\mu_t)*{\sf C}_h*g_{\theta\Sigma_h}.
\]
In the coordinates above, uniformly on \(1\le u\le2\),
\[
 \|P_t^{h,\theta}-{\cal P}_{t,h}\|_1
                                      \le C\rho_j,
\]
\[
 \left\|S_{j,t}^{h,\theta}
       -d_\theta(u)\,{\cal P}_{t,h}
                   \cos(n_j\Psi_{j,t,h})\right\|_1
                                \le C(\rho_j+h_j),
 \qquad
 d_\theta(u)=e^{-\theta c_\sigma u^{2+2/\sigma}} .
 \tag{KCT9}
\]

Here is a direct error estimate. Translate the smooth amplitude
\({\cal P}_{t,h}\) through the fine Gaussian. Its \(L^1\) translation
error is at most its uniform derivative bound times the Gaussian
first moment, hence \(C\rho_j\). With that amplitude frozen,
linearize \(\Psi(U-y_U)\) at \(U\). A global smooth extension can
be chosen in the form \(U+(h_j-h)v_{t,h}(U)\); its second derivative
is \(O(h_j)\) on this band. The quadratic phase remainder is bounded
in integrated absolute value by
\[
 Cn_j h_j E|y_U|^2
        \le Cn_jh_j(h_j\rho_j)^2
        =Ch_j^2\rho_j.
\]
The remaining linear Gaussian integral is exactly
\(\exp[-\theta n_j^2(\widetilde\Sigma_h)_{UU}(\Psi')^2]\).
By KCT7 its exponent differs from
\(\theta c_\sigma u^{2+2/\sigma}\) by \(O(h_j)\).
This proves KCT9. Correlation between the fine \(U\) and \(W\)
noises does not change this one-coordinate characteristic integral.

The perspective
\[
                          \Phi_p(P,Q)=Q^2P^{p-2}
\]
is uniformly Lipschitz on each cone
\[
                  0\le P\le C,\qquad |Q|\le M P,
\]
with constants uniform for \(1\le p\le\bar p<2\).
For \(P>0\), its derivatives are
\(2QP^{p-2}\) and \((p-2)Q^2P^{p-3}\), bounded on this cone.
The extension at \((P,Q)=(0,0)\) is continuous and the same bound
follows along segments in the cone. Thus all the \(L^1\) errors in
KCT9 produce \(O(\rho_j+h_j)\) errors in the potential, without
requiring a lower density bound or dividing by a vanishing density.

Finally, nonstationary-phase integration gives
\[
 \int{\cal P}_{t,h}^{\,p}\cos(n_j\Psi_{j,t,h})=O(n_j^{-1}),
\]
\[
 \int{\cal P}_{t,h}^{\,p}\cos^2(n_j\Psi_{j,t,h})
       =\frac12\int{\cal P}_{t,h}^{\,p}+O(n_j^{-1}).
 \tag{KCT10}
\]
Indeed integration in \(W\) leaves a fixed Gaussian \(L^p\) factor
times \(\eta_{t,h}^p\); its first derivative has a uniform \(L^1\)
bound for \(p\in[1,\bar p]\), while \(\Psi'\ge1/2\) for small
\(h_j\). The integral of \({\cal P}_{t,h}^p\) has a fixed positive
lower bound, by mass one and its uniformly bounded \(U\)-support
length, together with the fixed Gaussian factor in \(W\).

## 4. The genuine covariance and the lower bound on every band

Put
\[
 m_F(s)=\frac12\int_{|w|\le s}
                    w^2F(w)|w|^{-1-\sigma}\,dw,\qquad
 m_F=m_F(1)>0,\qquad b_0=\frac1{2-\sigma}.
\]
The covariance is exactly
\[
 B_R^N=b_0+\varepsilon R^{\sigma-2}
           \sum_{j=1}^N\rho_j^{2-\sigma}
                m_F(R/\rho_j)\cos(n_j(x+h_jv)).
 \tag{KCT11}
\]
Choose \(L\) so large that \(a\rho_{j-1}>2^{1/\sigma}\rho_j\).
On \(h=uh_j\), \(1\le u\le2\), all coarser shells are absent,
the \(j\)-th shell is fully present, and all finer shells are fully
present. Therefore
\[
 B_{h^{1/\sigma}}^N
   =b_0+\alpha(u)\cos(n_j(x+h_jv))+E_{j,N},
 \qquad
 \alpha(u)=\varepsilon m_F u^{-(2-\sigma)/\sigma},
\]
\[
 \|E_{j,N}\|_\infty
      \le C\varepsilon
             \frac{L^{-(2-\sigma)}}{1-L^{-(2-\sigma)}}.
 \tag{KCT12}
\]
This estimate is uniform in \(N,j,t,h\). It uses actual annular
covariances; no freely chosen scale-dependent matrix has been inserted.

First omit \(E_{j,N}\). By KCT9 and the cone Lipschitz bound, the
potential differs by \(O(\rho_j+h_j)\) from
\[
 \int {\cal P}_{t,h}^{\,p}
       [b_0+\alpha(u)d_\theta(u)
                             \cos(n_j\Psi_{j,t,h})]^2.
\]
The common baseline cancels between \(\theta_0\) and \(\theta_1\);
the linear oscillatory mean is \(O(n_j^{-1})\). The quadratic term
in KCT10 leaves
\[
 \frac{\alpha(u)^2}{2}
       [d_{\theta_0}(u)^2-d_{\theta_1}(u)^2]
                          \int{\cal P}_{t,h}^{\,p}
                  +O(\rho_j+h_j+n_j^{-1}).
 \tag{KCT13}
\]
Its main term has a strictly positive uniform lower bound because
\(1\le u\le2\), \(\theta_1>\theta_0\), and
\(\alpha(u)\) stays bounded below.

Adding \(E_{j,N}\) changes each potential by at most
\(C\|E_{j,N}\|_\infty\): its observed numerator is bounded by
\(\|E_{j,N}\|_\infty P\), and the same cone bound applies.
Choose \(L\) first to make this tail error smaller than a quarter
of the positive bound in KCT13. Then choose \(\rho_1\) small
enough to make its remaining errors smaller than another quarter
for every \(j\). This fixed order of choices gives
\[
        {\cal V}_{N,t}(h,\theta_0)
                -{\cal V}_{N,t}(h,\theta_1)\ge c_0>0
       \quad(h_j\le h\le2h_j,\ j\le N).
 \tag{KCT14}
\]

For all other \(h\), the difference is nonnegative: \(\Phi_p\)
is convex for \(1\le p<2\), and increasing \(\theta\) is a common
additional Gaussian convolution of numerator and denominator.
The bands are disjoint once \(L^\sigma>2\). Integrating KCT14
over them gives KCT4 with \(c=c_0\log2\).
The uniform row bound gives \(|Q|\le C P\), completing KCT5.

## 5. Exact relation to concentration, Fourier bounds, and actual laws

The complete prior calibration
[KPG](krylov_jump_phase_gain_calibration.md),
blob eb4a810bfd327fee7e4256d2179dd8f7139b74f9, proves for KCT1:

- Exact pathwise \(X'=V\).
- A uniform \(Cr^{1/2}\) small-ball bound for every normalized scalar
  linear phase projection, uniformly in physical \(t\).
- Smooth bounded velocity density and arbitrarily fast spatial Fourier
  decay for the unweighted characteristic.
- Compatibility with the stated temporal resolvent Fourier amplitude
  conclusion, by its actual free-transport calculation with zero
  collision and the independently satisfied velocity trace premise.

These are statements about \(\mu_t\); they are unchanged by \(N\).
KCT now shows that those quantitative conclusions cannot, by themselves,
bound the coarse covariance telescope, even with its genuine bounded
radial derivative and bounded potential/entropy edges.

The failure of the actual forward equation is explicit. The velocity
law of KCT1 stays in \([1,4]\). Choose a nonzero nonnegative smooth
test function supported in a velocity interval disjoint from
\([1,4]\). Its expected value along KCT1 is identically zero.
For every stable-comparable row in KCT2, its jump generator is
strictly positive at each \(v\) in the support of that velocity
law, because the full positive tail can jump into the test interval.
Thus the corresponding weak forward identity cannot hold.

The actual lower-activity equation is therefore a concrete remaining
gate, not an omitted technical approximation. This construction
does not challenge a telescope argument that uses that equation,
the conditional-after-history PTC mechanism, or the native
profile/receiving ledger in a way absent from these marginals.

