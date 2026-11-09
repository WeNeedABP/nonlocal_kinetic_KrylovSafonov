# A fixed segment tensor with a native coarse-posterior refit

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: FST.
Status: **exact same-law representation and auxiliary bounds; independent audit requested**.

The cutoff below is a FIXED physical mark radius. The latent segment
tensor does not change with any subsequent observation age. This
removes one specific changing-radius label from a proposed coefficient
potential; it does not remove physical-time variation of the actual row.

The segment identity and its Student domination are inherited algebra
already present in LAR. The new use here is the explicit OPRT payment
of the coarse tensor posterior, its fixed-label decomposition after an
extra copy, and the complete coarse transport flux.

## 1. Common-law input, signs, and the fixed physical tensor

Let \(\mu_t^i\), \(i=0,1\), be the actual colored phase measures of one
common Hunt family, with
\[
X'=V,\qquad l\le q(t,z,w)\le L,\qquad q(t,z,w)=q(t,z,-w),
\quad \nu(dw)=|w|^{-d-\sigma}dw,\quad 0<\sigma<2.
\]
Write \(\mu_t=\mu_t^0+\mu_t^1\), of mass one, and let
\(b(t,z)=P(I=1\mid Z_t=z)\). Use OPRT's SAME canonical receiving trace
\(b^{\rm tr}\) on a strict physical strip \([0,T]\).
For brevity set
\[
\rho(t)=E(I-b(t,Z_t))^2,\qquad
\mathcal E_T=
\int_0^T\!\int\mu_t(dz)\!\int q(t,z,u)
 |b^{\rm tr}(t,z+(0,u))-b(t,z)|^2\nu(du)dt.
\tag{FST1}
\]
OPRT gives \(\mathcal E_T\le\rho(T)-\rho(0)\).
The estimates below use
\(\Delta_T=\int_0^T\rho(t)dt+\mathcal E_T\);
under the native hypotheses this is \(O_T(D)\).

Fix \(R>0\), independently of all copy ages. Fix also \(0\le a<l\)
and put \(\kappa=q-a\), so \(l-a\le\kappa\le L-a\).
The choice \(a=0\) gives the full actual small-jump tensor.
For each color define the positive semidefinite matrix measure
\[
\begin{aligned}
M^i_{jk}(t,dy)=\frac12
 \int\mu_t^i(dz)\int_{|w|\le R}\kappa(t,z,w)w_jw_k\nu(dw)
 \int_{-1}^{1}(1-|\theta|)
       \delta_{z+(0,\theta w)}(dy)d\theta .
\end{aligned}
\tag{FST2}
\]
This uses the row at its ACTUAL source \(z\), not a row evaluated at
the intermediate receiver. Put \(M=M^0+M^1\).

For every smooth compact phase test,
\[
L_\kappa^*\mu_t^i
=\sum_{j,k}\partial_{v_jv_k}M^i_{jk}
       +J_{\rm out}^i,
\tag{FST3}
\]
where the exact outer signed measure is
\[
J_{\rm out}^i
=\int\mu_t^i(dz)\int_{|w|>R}\kappa(t,z,w)
 [\delta_{z+(0,w)}-\delta_z]\nu(dw).
\tag{FST4}
\]
Its total variation is at most
\(2(L-a)|S^{d-1}|R^{-\sigma}/\sigma\) times the color mass.
All outer receivers remain. Formula FST3 follows directly from
\[
\delta_w^2\varphi(z)
=\int_{-1}^{1}(1-|\theta|)\,
    w_jw_k\partial_{v_jv_k}\varphi(z+(0,\theta w))d\theta.
\]
The factor \(1/2\) in FST2 is the generator's factor.

## 2. A fixed pure-velocity Student observation

Choose
\[
r_H(u)=c_{m,d}H^{-d}(1+|u|^2/H^2)^{-m},
\qquad m>(d+4)/2,\quad H>0
\tag{FST5}
\]
with fixed \(H,m\). This density and its one-step fatter Student
density are dominated by a finite constant times \(\nu(u)\).
It is therefore a genuine independent velocity source after choosing
a fixed sufficiently small positive rate under the actual lower row.

Set
\[
P_i=\mu_t^i*_v r_H,\qquad P=P_0+P_1,\qquad
N_i=M^i*_v r_H,\qquad N=N_0+N_1.
\tag{FST6}
\]
These can still be singular in \(x\). All ratios below are
Radon--Nikodym ratios relative to their common spatial marginal
and Lebesgue velocity; no phase density is assumed.

Let
\[
C_{R,H}=[2(1+R^2/H^2)]^m,\qquad
J_{R,\sigma}=\frac{|S^{d-1}|}{d(2-\sigma)}R^{2-\sigma}.
\]
For every \(|h|\le R\),
\(C_{R,H}^{-1}r_H(u)\le r_H(u-h)\le C_{R,H}r_H(u)\).
Integrating the stable-ball tensor in FST2 proves
\[
c_*P\,{\rm Id}\le N\le C_*P\,{\rm Id},\qquad
c_*=\frac{(l-a)J_{R,\sigma}}{2C_{R,H}},\quad
C_*=\frac{(L-a)C_{R,H}J_{R,\sigma}}2.
\tag{FST7}
\]
The same bound holds color by color. The constants may depend on the
FIXED ratio \(R/H\); no smallness of that ratio is required here.
All pure velocity derivatives fall on \(r_H\), so
\[
|D_v^jP_i|\le C_jH^{-j}P_i,\qquad
|D_v^jN_i|\le C_jH^{-j}\operatorname{tr}N_i,
\quad j=1,2.
\tag{FST8}
\]

There is also a direct physical receiver domination. The trace of the
combined segment-plus-Student kernel from source \(z\) is
\[
K(t,z,u)=\frac12\int_{|w|\le R}\kappa(t,z,w)|w|^2\nu(dw)
 \int_{-1}^{1}(1-|\theta|)r_H(u-\theta w)d\theta.
\]
It satisfies
\[
0\le K(t,z,u)\le C_{\rm seg}r_H(u)
                  \le C_{\nu}\nu(u),\qquad
C_{\rm seg}=\frac{(L-a)C_{R,H}|S^{d-1}|}{2(2-\sigma)}
                     R^{2-\sigma}.
\tag{FST9}
\]
Thus its receiving trace is exactly the OPRT trace in FST1.
The combined receiver has not been replaced by an independent artificial
law, and the underlying row remains \(q\).

## 3. The coarse tensor posterior is natively aligned

Write
\[
u_H=P_1/P,\qquad n=\operatorname{tr}N,\qquad
\beta_N=(\operatorname{tr}N_1)/n.
\]
Use the positive latent measure behind \(n\), retaining the original
source tag \(I\). Its terminal coarse phase is the source phase plus
\(\theta w+W\), \(W\sim r_H\).
FST9 and FST1 give
\[
\int_0^T E_{n,t}|I-b^{\rm tr}(t,O)|^2dt\le C\Delta_T.
\tag{FST10}
\]
Indeed split \(I-b^{\rm tr}(O)\) through the ACTUAL source posterior
\(b(t,Z_t)\). The first squared error is bounded by the finite mass
\(C_{\rm seg}\rho(t)\); the second is bounded by
\(C_\nu/l\) times the actual receiving energy. The same argument for
the ordinary Student source gives
\[
\int_0^T\!\int P|u_H-b^{\rm tr}|^2\le C\Delta_T.
\tag{FST11}
\]
Conditional projection only improves each bound.

Since \(n\le C_{\rm seg}P\), FST10--11 imply
\[
\int_0^T E_{n,t}|I-u_H(O)|^2dt\le C\Delta_T,\qquad
\int_0^T\!\int n|\beta_N-u_H|^2\le C\Delta_T.
\tag{FST12}
\]
This is a SAME-LAW coarse-prior refit, with an integrated native
bound. It does not presume that a true birth posterior equals the
ordinary posterior trace.

Define fixed coarse matrix labels
\[
\mathsf A=N/P,\qquad
\mathsf C=N_1/P-u_H\mathsf A.
\tag{FST13}
\]
Then \(c_*{\rm Id}\le\mathsf A\le C_*{\rm Id}\), and
\[
\int_0^T\!\int P\|\mathsf C\|_F^2\le C\Delta_T.
\tag{FST14}
\]
To check this without treating off-diagonal matrix entries as positive
densities, use the trace latent measure. Its normalized matrix mark
\(w\otimes w/|w|^2\) has Frobenius norm one. Conditional Cauchy--Schwarz
gives
\[
\frac{\|N_1-u_HN\|_F^2}{n}
\le n\,E_{n,t}[(I-u_H(O))^2\mid O].
\]
Multiply by \(n/P\le C_{\rm seg}\) and integrate to obtain FST14.

## 4. Exact fixed-label decomposition after an extra observation

Let \(G_\tau\) be ANY common independent phase convolution, including
a genuine kinetic stable or Gaussian copy. Define
\[
P_\tau=P*G_\tau,\quad Q_\tau=P_1*G_\tau,\quad
u_\tau=Q_\tau/P_\tau,\quad N_\tau=N*G_\tau,\quad
N_{1,\tau}=N_1*G_\tau.
\]
Under the prior \(P\), use \(O_\tau\) for the further observation.
The exact identity is
\[
\frac{N_{1,\tau}-u_\tau N_\tau}{P_\tau}
=\operatorname{Cov}_{P}(\mathsf A,u_H\mid O_\tau)
       +E_P[\mathsf C\mid O_\tau].
\tag{FST15}
\]
The first label \(\mathsf A(t,\cdot)\) is independent of \(\tau\).
It can still vary arbitrarily with physical time; no derivative in
time of that label is asserted.

The second term contracts in \(L^2\), hence
\[
\int_0^T\!\int P_\tau
   \|E_P[\mathsf C\mid O_\tau]\|_F^2\le C\Delta_T.
\tag{FST16}
\]
This also holds when the observation age changes deterministically
with physical time.

Because the PURE vertical Student factor remains in the convolution,
\[
|D_v^2u_\tau|\le C H^{-2}u_\tau(1-u_\tau)
\tag{FST17}
\]
uniformly in \(\tau\). This is a pointwise derivative bound, not a
global relative bound for arbitrary large mark translations.
Thus the error term in the local tensor current
\[
2\int(N_{1,\tau}-u_\tau N_\tau):D_v^2u_\tau
       -2\int N_\tau:\nabla_vu_\tau\otimes\nabla_vu_\tau
\tag{FST18}
\]
contributed by the second term of FST15 is uniformly integrable.
On a bounded strip, with risk denominator \(r^B+\eta\) and
\(r^I=r^B+\rho\), it is bounded in absolute value by
\[
C_{H,T}\sqrt{\Delta_T/\eta}\,
                  \sqrt{1+\|\rho\|_\infty/\eta}
\tag{FST19}
\]
after the corresponding bounded copy-age integration.
For the exact derivation, at each time use
\(\int P_\tau U^2\le\int P_\tau U=r^I\),
\(U=u_\tau(1-u_\tau)\), Cauchy--Schwarz in phase and then in time.
Copy-age ranges only add their fixed finite measure.

The remaining covariance in FST15 is NOT paid by FST16. It is the
genuinely fixed bounded tensor-label term a new potential must handle.
No product of weak limits has been taken.

Fixed outer physical marks cause no critical copy clock. For a binary
tag the positive current from \(|w|>R\) is bounded by
\[
C R^{-\sigma}r^I.
\tag{FST20}
\]
This follows from
\(|\operatorname{Cov}(I,\kappa\mid O)|
 \le (L-a)u_\tau(1-u_\tau)\), \(|\Delta u_\tau|\le1\),
and the finite outer stable mass. Its risk-normalized integral is
finite, with the explicitly retained \(\rho/\eta\) correction.

## 5. The complete fixed-velocity transport flux

For \(a=0\), the unsmoothed actual equation is
\(\partial_t\mu+\operatorname{div}_x(v\mu)
=\operatorname{div}_v^2M+J_{\rm out}\).
After the fixed Student observation,
\[
\partial_tP+v\cdot\nabla_xP
=\operatorname{div}_v^2N+J_{\rm out}*_v r_H
                         +\operatorname{div}_x\mathsf J_H,
\quad
\mathsf J_H=\mu*_v(wr_H(w)).
\tag{FST21}
\]
The colored equation has the corresponding \(\mathsf J_H^i\).
This is a distributional identity; local tests or the stated finite
noise moments justify its flux. No moment of the actual physical
velocity is introduced by the noise factor alone.

There is a useful exact Stein form. Let \(r_{m-1,H}\) be the normalized
Student density with exponent \(m-1\), and set
\[
S_H=\frac{H^2}{2m-d-2}\,\mu*_v r_{m-1,H}.
\]
Then
\[
\mathsf J_H=-\nabla_v S_H,\qquad
\operatorname{div}_x\mathsf J_H
=-\sum_j\partial_{x_jv_j}S_H.
\tag{FST22}
\]
This follows by differentiating
\((H^2+|w|^2)r_H/[2(m-1)]\), whose gradient is \(-wr_H\),
and using the exact normalizing-constant ratio.
The fatter Student is another genuine fixed velocity source.
FST22 is a mixed spatial/velocity second derivative, not an ordinary
velocity diffusion or a scalar source of bounded variation.

After adding a reflected copy \(G_\tau\) with
\((\partial_\tau-v\cdot\nabla_x)G_\tau=aL_\nu G_\tau\),
the exact observed directed equation is
\[
(\partial_t-\partial_\tau+v\cdot\nabla_x)P_\tau
=\operatorname{div}_v^2N_\tau
 +(J_{\rm out}*_v r_H)*G_\tau
 +\operatorname{div}_x(\mathsf J_H*G_\tau),
\tag{FST23}
\]
where FST2--4 now use the excess \(\kappa=q-a\).
This records the flux that a pure vertical observation leaves behind.
A freely transported oblique observation removes that flux but does not
retain FST7 with constants independent of the later copy age.

CPB pays \(TU\) against bounded tests on its ACTUAL occupation.
FST21--23 do not identify their mixed flux with such a test.
In particular a derivative of a coarse posterior or a coarse field is
not silently an actual \(TU\) factor.

## 6. Gaussian variant: exact constant flux, and genuine moment bounds

If instead \(r_H\) is the centered Gaussian of covariance \(H^2{\rm Id}\),
then
\[
\mathsf J_H=-H^2\nabla_vP
\tag{FST24}
\]
exactly. Its mixed derivative is the constant term
\(-H^2\sum_j\partial_{x_jv_j}P\).
The resulting full phase second-order matrix is indefinite; FST24 alone
does not justify applying a positive-diffusion theorem.

The upper pointwise domination FST7 fails for Gaussian translates.
Nevertheless it has a useful precise replacement.
For a shift \(h=\theta w\),
\[
\ell_h(W)=r_H(W-h)/r_H(W)
=\exp[h\cdot W/H^2-|h|^2/(2H^2)].
\]
The symmetric theta average is at least
\(e^{-R^2/(2H^2)}\). Consequently
\[
\mathsf A=N/P\ge
\frac{(l-a)J_{R,\sigma}}2 e^{-R^2/(2H^2)}{\rm Id}.
\tag{FST25}
\]
Moreover, for every fixed \(p\ge1\),
\[
\int P(\operatorname{tr}\mathsf A)^p
\le
\left[\frac{(L-a)|S^{d-1}|}{2(2-\sigma)}
                         R^{2-\sigma}\right]^p
 \exp\!\left[\frac{p(p-1)R^2}{2H^2}\right].
\tag{FST26}
\]
To prove this, express \(\mathsf A\) under the original source plus
INDEPENDENT Gaussian-noise prior, apply conditional Jensen and then
Jensen over the normalized finite segment measure. Finally use
\(E\ell_h(W)^p=\exp[p(p-1)|h|^2/(2H^2)]\).
Thus every finite moment is controlled uniformly over the actual phase
prior; no phase-density hypothesis is needed.

The combined bounded segment shifts of a Gaussian are still bounded
by \(C_{R,H}\nu(u)\) as receiver kernels. Therefore FST10 holds.
The ordinary Gaussian source also gives FST11. Hölder using FST26 in
place of pointwise \(n/P\) domination yields, for every \(p>1\),
\[
\int_0^T E_{n,t}|I-u_H(O)|^2dt
\le C_{p,R,H,T}\bigl(\Delta_T+\Delta_T^{1-1/p}\bigr).
\tag{FST27}
\]
This is an actual higher-moment change-of-prior estimate. It is not an
\(L^\infty\) bound for the Gaussian tensor label, and it does not remove
the indefinite mixed flux in FST24.

## 7. What a further genuine source square does not give automatically

Even \(N\le CP\) does not imply that a later tensor-prior refit is paid
by the pure-velocity source square of the additionally copied score.
The following frozen test identifies the obstruction.

For this counterexample fix one \(0<R<1\). In \(d=1,\sigma=1\), take the three spatial atoms from FSC at
\(x=0,\pm a\tau^2\), all with \(v=0\). On the fixed mark ball
\(|w|\le R\), the common FPR row from FSC5--7 is exactly \(q_i^*\) on
the corresponding tag fiber; choose \(\phi=v^2\) on that ball.
Let \(\zeta_0^\tau=\delta_0\) and
\(\zeta_1^\tau=(\delta_{a\tau^2}+\delta_{-a\tau^2})/2\).
After pure vertical Student smoothing,
\[
P_i=\tfrac12\zeta_i^\tau(dx)r_H(v)dv,\qquad
N_i=\tfrac12q_i^*\zeta_i^\tau(dx)n_H(v)dv,
\]
with the SAME positive segment-smoothed function \(n_H\) for all atoms.
Before an extra copy the ordinary and tensor posteriors agree on each
fiber. Thus there is no coarse refit error in this example.

Now add the genuine reflected stable copy \(g_\tau\), keeping the
Student PURE vertical. In the coordinates \(\xi=x/\tau^2,v\),
the copied densities converge to
\[
P_i\longrightarrow\tfrac12s_i(\xi)r_H(v),\qquad
N_i\longrightarrow\tfrac12q_i^*s_i(\xi)n_H(v),
\tag{FST28}
\]
with the same Cauchy profiles as FSC. The ordinary posterior tends to
\(u=s_1/(s_0+s_1)\), whereas the tensor posterior tends to
\[
u_N=\frac{q_1^*u}{q_0^*(1-u)+q_1^*u}.
\tag{FST29}
\]
Their squared difference has a strictly positive integral against the
limiting tensor measure, because \(q_0^*\ne q_1^*\) and \(0<u<1\).
Yet the observed fixed pure-velocity source square tends to zero:
the limiting \(u(\xi)\) is independent of \(v\).
Bounded convergence, the tight rescaled densities, and the fact that
\(r_H\) is a probability justify this last assertion, including its tail.

This is a frozen projection example, not a contradiction to the
native time-integrated bound. It shows precisely why SAP's independent
common-source hypothesis cannot be replaced just by bounded domination
of a coefficient-weighted prior. A temporal fixed-label potential may
still pay the covariance in FST15. The tensor refit cannot simply be
deleted pointwise.

## 8. Exact next obligation and provenance

The fixed physical tensor and its paid coarse baseline are available.
The remaining local current has the fixed bounded label \(\mathsf A\)
from FST13, the complete mixed transport flux from FST21--23, and a
finite outer remainder. A successful local de Bruijn or signed
coefficient potential must handle those terms on the same prior and
without differentiating the measurable physical row. None is supplied
by FST15 alone.

Exact sources:
- LAR, \`research/2026-11-08-endpoint-communication/notes/positive_laplace_angular_receiving_refit.md\`,
  blob \`172a5475a8568ade81dfd2e820f3d086007c6761\`, LAR2--4:
  exact segment tensor and fixed-Student moderation. The underlying
  identity is independently written in FST2--3.
- OPRT v2, blob \`a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547\`,
  actual canonical receiving energy and common-law scope.
- SAP, blob \`2a1240c7a9b77a5a73c8a37586c2bc178ee65ba1\`,
  same independent source and changed-prior distinction.
- CPB v2, blob \`9c264371414cff9e6206dfe9c9abb6c36147c00d\`,
  actual classical transport payment and true-exit scope.
- FSC, blob \`1d7fca5502087a1408d5a8aff9be88f4c0a78e99\`,
  the explicit frozen common folded row and Cauchy scaling used in §7.

Version record: v1 is preserved at
\`../versions/fixed_segment_tensor_native_coarse_refit_v1.md\`,
blob \`d7975dbd69dc2dda8b70b19d01bb3b0a09f35fdd\`.
This revision explicitly fixes \(R<1\) in the §7 counterexample so that
FPR's mark denominator is \(w^2\) on its complete chosen ball.

