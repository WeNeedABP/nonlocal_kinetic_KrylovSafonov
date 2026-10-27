# A prior-uniform full passive budget for Holder colors

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete positive auxiliary candidate, author checked;
independent review requested. This uses a modulus of the color and is
compatible with the arbitrary-color CFS obstruction. It does not yet
resolve the exact Holder target.

The starting question was whether undisclosed baseline noise repairs a
conditional multiplicity estimate under adaptive coefficients. No such
actual-law theorem is asserted here. The useful positive estimate found
in that investigation is a Gaussian posterior-risk inequality retaining
the dependence of the passive jump on the hidden state. Together with
the copied-clock geometry, it yields a full frozen-current bound for
arbitrary compact phase priors, with no atom-count constant.

Inputs read and reconstructed: the passive first-variation identity in
MPF/FHP, the centered translated-Gaussian estimate FHP1, and the stable
copied-covariance scaling and negative moments in APB. Every new estimate
needed below is proved here. No actual kinetic occupation law is
replaced by a frozen prior in a claimed target proof.

## HCB1. Statement

Fix \(0<a<1\), write \(\sigma=2a\) and \(p=1+\sigma\), and fix
\(0<b_0<b_1<\infty\). Let S be a positive a-stable subordinator, with
fixed normalization, and put

\[
 C_h=\int_0^h
    \begin{pmatrix}u^2&-u\\-u&1\end{pmatrix}\,dS_u,\qquad
 \Sigma_{h,b}=2b(C_h\otimes I_d),\qquad
 \nu(dq)=c_a q^{-1-a}\,dq.                                  \tag{HCB1.1}
\]

Let P be ANY probability prior on phase space, supported in one
translated kinetic ball

\[
 |x-x_*|\le R^p,\qquad |v-v_*|\le R,\qquad 0<R<\infty.       \tag{HCB1.2}
\]

It may be atomic, nonatomic or singular. Let its single-valued color
\(F:\operatorname{supp}P\to[0,1]\) satisfy, for \(0<\eta\le a/2\),

\[
 |F(x,v)-F(x',v')|
 \le H\big(|x-x'|^{\eta/p}+|v-v'|^\eta\big).                 \tag{HCB1.3}
\]

At current size q and hidden state z, let the passive displacement be
vertical. A sufficient class is

\[
 J_z(q)=T_{q,z,\vartheta}(B_q),\qquad B_q\sim N(0,qI_m),     \tag{HCB1.4}
\]

where m is fixed, each map from \(\mathbb R^m\) to \(\mathbb R^d\) is
odd and L-Lipschitz, and the auxiliary mark \(\vartheta\) has any
conditional law for which these bounds hold uniformly. Conditional on
z, the copied covariance and \(\vartheta\), \(B_q\) still has its stated
centered Gaussian law. Conditional on z and the copied covariance, the
physical marks are independent of the external observation Gaussian.
All maps and kernels are measurable.
No independence of J from z is assumed.

Let \(O=Z+G\), \(Z\sim P\), \(G\sim N(0,\Sigma_{h,b})\), and let
\(m_{h,b}(O)=\mathbb E[F(Z)\mid O]\). The first variation uses this
PRE-posterior at both observations:

\[
 T(q,h,b)=\mathbb E\left[
 2F(Z)\{m(O+E_vJ)-m(O)\}
       -\{m(O+E_vJ)^2-m(O)^2\}\right],                      \tag{HCB1.5}
\]

where \(E_v\) embeds velocity into phase space. Then

\[
 \boxed{\;
 \int_0^\infty dh\int_0^\infty\nu(dq)
   \int_{b_0}^{b_1}{db\over b}\,
       \mathbb E_{\rm copy}|T(q,h,b)|
 \le {C\over\eta}\,[1+\log_+(H R^\eta)] .
 \;}                                                       \tag{HCB1.6}
\]

C depends only on d,m,a,L, the clock normalization and the amplitude
interval. It is independent of P, its atom count or smallest masses,
R,H, the maps and \(0<\eta\le a/2\). If H=0 the current is zero and
is handled separately. The loss \(1/\eta\) is not claimed optimal.

The result includes scalar canonical tail maps in d=1 and the scalar
directional representation of arbitrary increment-even stable-comparable
kernels in every d. Section HCB7 verifies that inclusion; no globally
Lipschitz angular transport map is required.

## HCB2. A joint likelihood estimate for posterior risk

Fix a positive covariance \(\Sigma=2b(C\otimes I_d)\), and let
\(A=(e_v^TC^{-1}e_v)^{-1}\). Then
\(E_v^T\Sigma^{-1}E_v=(2bA)^{-1}I_d\).

Consider two JOINT laws of \((Z,J,O)\). Under the reference law,
\(O=Z+G\), and J has its specified conditional law given Z,
independently of G. Under the shifted law, \(O=Z+G+E_vJ\), with the
SAME \((Z,J)\) law. The exact likelihood ratio is

\[
 \mathcal L=
 \exp\left[J^TE_v^T\Sigma^{-1}(O-Z)
          -\tfrac12J^TE_v^T\Sigma^{-1}E_vJ\right].           \tag{HCB2.1}
\]

For s>1, integrating the reference Gaussian first gives

\[
 \mathbb E_{\rm ref}\mathcal L^s
   =\mathbb E_{Z,J}
       \exp\left[{s(s-1)|J|^2\over4bA}\right].              \tag{HCB2.2}
\]

Oddness and Lipschitz continuity imply \(|J|\le L|B_q|\).
Consequently the Gaussian square moment bounds this expectation
uniformly over z and the auxiliary mark whenever
\(s(s-1)L^2q/(2bA)<1\). Choose

\[
 s=1+{1\over4(1+L^2q/(2bA))},\qquad
 r={s\over s-1}=5+{2L^2q\over bA}.                         \tag{HCB2.3}
\]

It follows that

\[
 \|\mathcal L\|_{L^s({\rm ref})}\le C_m,\qquad
 r\le C_{b_0,L}(1+q/A).                                    \tag{HCB2.4}
\]

The Gaussian square-moment coefficient stays a fixed distance below
its singular threshold. This is a change of measure on the JOINT
variables, with J conditional on Z. Replacing it by an independent
convolution of the whole observation law would be incorrect.

## HCB3. High moments of the original posterior error

The color has a bounded extension to all phase space with the same
modulus. Use the infimum extension for the metric
\(|x-x'|^{\eta/p}+|v-v'|^\eta\), then clip to \([0,1]\).
This extension is only a comparison estimator, still denoted F.

For every r>=1, conditional Jensen gives

\[
 \|F(Z)-m(O)\|_{L^{2r}({\rm ref})}
       \le 2\|F(Z)-F(O)\|_{L^{2r}({\rm ref})}.              \tag{HCB3.1}
\]

Write \(M_j=\int_0^h u^j\,dS_u\). The Gaussian marginal variances
are \(2bM_2I_d\) and \(2bM_0I_d\). The elementary normal moment estimate
\(\|G_d\|_{L^k}\le C_d\sqrt{1+k}\) yields, uniformly in allowed eta,

\[
 \|F(Z)-m(O)\|_{L^{2r}({\rm ref})}^2
 \le C H^2\big[(rM_2)^{\eta/p}+(rM_0)^\eta\big].           \tag{HCB3.2}
\]

No moment or density of P appears: the comparison difference is the
external Gaussian. Integrating J out of this reference expectation
leaves the original \((Z,O)\) law, even though J depends on Z.

Holder's inequality with (HCB2.3)--(HCB2.4) now gives

\[
 \mathbb E|F(Z)-m(Z+G+E_vJ)|^2
 \le C H^2\left[
   \{M_2(1+q/A)\}^{\eta/p}
       +\{M_0(1+q/A)\}^{\eta}\right].                       \tag{HCB3.3}
\]

The unshifted error has the same bound, and both errors are at most
one. The first variation is exactly the unshifted squared error
minus the shifted squared error. Therefore

\[
 |T|\le C\min\left(1,\,
     H^2[M_2^{\eta/p}+M_0^\eta](1+q/A)^\eta\right).          \tag{HCB3.4}
\]

This is a risk estimate under the ACTUAL state-dependent shifted law.
The posterior remains the pre-observation posterior.

## HCB4. All current sizes and the copied covariance

Independently, the centered translated-Gaussian Taylor estimate gives

\[
                         |T|\le C\min(1,q/A).               \tag{HCB4.1}
\]

Indeed test the shifted-minus-unshifted Gaussian density against
\(2F(z)m-m^2\), whose supremum is bounded. The first Taylor term
vanishes since J is centered. The L1 norm of the Gaussian second
derivative is controlled by the inverse covariance, and
\(\mathbb E|J|^2\le mL^2q\). Independence of J and the observation
Gaussian conditional on the ORIGINAL hidden state is used here.

For every E>=0 and \(0<\eta\le a/2\), elementary integration gives

\[
 \int_0^\infty k^{-1-a}\min\{k,1,E(1+k)^\eta\}\,dk
                           \le C_a\min(1,E^{1-a}).          \tag{HCB4.2}
\]

For E<1 split at k=E and k=1. The first two pieces are bounded by
\(CE^{1-a}\); the third by \(CE/(a-\eta)\). For E>=1 integrate
\(\min(k,1)\). Uniformity as eta tends to zero uses \(a-\eta\ge a/2\).

Changing variables \(q=A_hk\) in (HCB3.4)--(HCB4.1) gives

\[
 \int\nu(dq)|T|
 \le C A_h^{-a}\min\left(1,\,
       \{H^2[M_{2,h}^{\eta/p}+M_{0,h}^{\eta}]\}^{1-a}\right).
                                                               \tag{HCB4.3}
\]

Joint stable scaling gives

\[
 A_h\overset{\rm law}=h^{1/a}A_1,\quad
 M_{0,h}\overset{\rm law}=h^{1/a}M_{0,1},\quad
 M_{2,h}\overset{\rm law}=h^{2+1/a}M_{2,1}.                 \tag{HCB4.4}
\]

Since \((2+1/a)/p=1/a\), the two color terms have the SAME factor
\(h^{\eta/a}\).

All negative moments of \(A_1\) are finite. Bound \(C_1\) below by a
constant times the minimum clock mass on \([0,1/4]\) and \([3/4,1]\):
the two direction intervals span uniformly. Each stable mass has all
negative moments by its Laplace formula, and the Schur complement
\(A_1\) is at least \(\lambda_{\min}(C_1)\). Also \(M_{0,1}\) and
\(M_{2,1}\) have every positive moment of order below a; one can use
\(M_{2,1}\le M_{0,1}\).

The mixed moments in (HCB4.3) are uniformly bounded in allowed eta.
Cauchy--Schwarz requires only the positive exponent
\(2\eta(1-a)\le a(1-a)<a\) and a fixed negative moment of \(A_1\).
Writing

\[
 \mathcal B(h)=\int\nu(dq)\int_{b_0}^{b_1}{db\over b}\,
                                  \mathbb E_{\rm copy}|T|,
\]

the two separate bounds for the minimum in (HCB4.3) imply

\[
 \mathcal B(h)\le {C\over h}
        \min\left(1,H^{2(1-a)}h^{\eta(1-a)/a}\right).        \tag{HCB4.5}
\]

The positive eta power comes from the color modulus, with no atom
count or lower bound on prior probabilities.

## HCB5. The coarse copied-horizon tail

First take R=1 and translate the support center to zero. Its Euclidean
phase diameter is structural. At any positive covariance,

\[
 \nabla_vm=\operatorname{Cov}
              (F,E_v^T\Sigma^{-1}Z\mid O).
\]

The second derivative is the corresponding covariance with a product
of centered coordinates. Bounded support and \(0\le F\le1\) give

\[
 \|D_v^2(2F(z)m-m^2)\|_\infty
                         \le C\|\Sigma^{-1}E_v\|^2.        \tag{HCB5.1}
\]

This differentiates only Gaussian likelihoods, not F or the prior.
Centered Taylor expansion and the trivial bounded-current estimate give

\[
                    |T|\le C\min(1,q\|\Sigma^{-1}E_v\|^2). \tag{HCB5.2}
\]

For h>=1, the copied scaling
\(C_h\overset{\rm law}=h^{1/a}D_hC_1D_h\), \(D_h=\operatorname{diag}(h,1)\),
implies

\[
 \|\Sigma_{h,b}^{-1}E_v\|
        \le C h^{-1/a}\lambda_{\min}(C_1)^{-1}.
\]

Integrating (HCB5.2) against nu and using the fixed negative moment
therefore proves

\[
                      \mathcal B(h)\le C h^{-2},
                                             \qquad h\ge1. \tag{HCB5.3}
\]

This supplies the other end of the full quadrant.

## HCB6. Full budget and kinetic scaling

If H<=1, integrate (HCB4.5) on \((0,1]\) and (HCB5.3) on \([1,\infty)\).
The result is at most C/eta. If H>1, put

\[
                            h_*=H^{-2a/\eta}.
\]

On \((0,h_*)\), the power bound integrates to C/eta, since its H factor
cancels at \(h_*\). On \([h_*,1]\), C/h integrates to
\((2aC/\eta)\log H\). The coarse tail remains bounded. This proves
(HCB1.6) for R=1.

For general R apply the phase dilation
\((x,v)=(x_*,v_*)+(R^p x',Rv')\), together with
\(h=R^\sigma h'\) and \(q=R^2q'\). The copied covariance scales by the
same phase dilation, the normalized maps remain odd and L-Lipschitz,
and \(dh\,\nu(dq)\) is unchanged. The color constant becomes
\(HR^\eta\), giving (HCB1.6).

## HCB7. Directional kernels and the remaining target boundary

Polar decomposition represents any increment-even kernel
\(k(z,w)|w|^{-d-\sigma}\), with fixed positive bounds on k, by a uniform
direction theta and a scalar radial Levy density
\(k(z,r\theta)|r|^{-1-\sigma}\), with fixed normalization constants.
Choose its increasing positive-tail map relative to a fixed scalar stable
density, then extend oddly. Tail comparison gives
\(c_-|b|\le|T_{z,\theta}(b)|\le c_+|b|\).
Almost-everywhere differentiation of the tail identity gives

\[
 T_{z,\theta}'(b)
  ={c_0\over k(z,T_{z,\theta}(b)\theta)}
       \left({T_{z,\theta}(b)\over b}\right)^{1+\sigma}.     \tag{HCB7.1}
\]

The derivative is bounded above and below by fixed positive constants.
Joint measurability follows from monotone inversion of measurable,
continuous, strictly decreasing tails. Scalar Gaussian subordination
followed by \(T_{z,\theta}\) and the direction theta gives (HCB1.4)
with m=1. Its normalizations only change constants. No angular
continuity is required.

CFS is consistent with this theorem: its bounded colors have no fixed
positive Holder modulus uniformly through the hierarchy. HCB assumes
such a modulus; its budget diverges like \(1/\eta\) as the exponent
tends to zero. Thus a sharp positive-exponent failure profile can be
inserted at each exponent, but no vanishing error or contradiction
follows automatically.

The proof does not erase the actual kinetic transport current,
physical-time evolution, exit record, or posterior-mixture terms in the
complete research balance. It supplies a prior-uniform finite frozen
passive bound with explicit regularity dependence. Exploiting that
dependence in a source or overlap argument remains a separate obligation.
