# Log-power native positivity with a bounded additive source

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: LPB. Status: proved barrier/source lemma and strengthened
conditional finite-locus interface; independent audit requested.
The unrestricted target remains unresolved.

Inputs: the exact AHB range gauge, ATP's time/phase range split
(37a3b5ea95e200f7536ecf76bb6f27d94f758088), NCI's native classical
diagonal and original exterior envelope, and FLR
(9b1d427185a693d19b7930ff652bf8a839cddb37).
This uses an alpha-dependent INTEGRABLE barrier. It is different
from MCB's borderline capped barrier and does not use its cap.

## LPB1. The barrier and its uniform positivity price

For \(0<\gamma<\min(1,\sigma/2)\) and \(r\ge1\), define
\[
 {\cal L}_\gamma(r)=\frac{r^\gamma-1}{\gamma}.
\]
Put \(\gamma=2\alpha\), with
\(0<\alpha<\min(1/4,\sigma/8)\), and set
\[
 y=\frac{x-tv}{1+t},\quad
 \widehat R=(1+|y|^2+|v|^2)^{1/2},\quad
 r_t=(2+t)^{1/\sigma},
\]
\[
 \Phi_\alpha(t,x,v)
 =1+{\cal L}_{2\alpha}(r_t)
                  +{\cal L}_{2\alpha}(\widehat R).        \tag{LPB1}
\]
It converges smoothly on each fixed compact to
\[
 \Phi_0=1+\sigma^{-1}\log(2+t)+\log\widehat R.              \tag{LPB2}
\]
The convergence is one of the explicit barriers, not a regularity
claim about the native profiles.

For every \(r\ge1\),
\[
 {\cal L}_{2\alpha}(r)
 =r^\alpha\frac{\sinh(\alpha\log r)}{\alpha}
 \ge r^\alpha\log r.                                    \tag{LPB3}
\]
Also \(r^\alpha\le1+\alpha{\cal L}_{2\alpha}(r)\).
Consequently ATP's precise pointwise native range gauge satisfies
\[
 Q_\alpha(t,x,v)\le C\Phi_\alpha(t,x,v),                   \tag{LPB4}
\]
with \(C\) independent of the time horizon and small \(\alpha\).
Indeed ATP2 bounds its geometric scale by
\(C[r_t+\langle y\rangle+\langle v\rangle]\); the logarithmic
alpha-power gauge splits over these two groups, and
\(\widehat R\) is comparable to
\(\langle y\rangle+\langle v\rangle\).

Choose one fixed sufficiently large structural \(K\). For either
native deficit \(W_{j,0}=W_j\) or \(W_{j,1}=1-W_j\), define
\[
 h_{j,i}=W_{j,i}/\alpha_j+K\Phi_{\alpha_j}.                 \tag{LPB5}
\]
The NCI diagonal can be chosen so that
\[
 h_{j,i}\ge\Phi_{\alpha_j}\ge\Phi_0\ge1                    \tag{LPB6}
\]
on the entire receiving phase strip of each fixed horizon.

Here is the exterior order explicitly. On the growing compact where
\(W_j\) is alpha-close to the native limiting profile, use LPB4.
Outside it use NCI's ORIGINAL envelope
\(|W_j|\le C_H(1+|z|)^{\alpha_j}\). On a fixed strip,
\(\widehat R\ge c_H(1+|z|)\) up to a structural equivalent norm, and
\(\alpha_j\Phi_{\alpha_j}\) grows like
\(\widehat R^{2\alpha_j}/2\). At each fixed \(\alpha_j>0\), increasing
the compact/classical index makes
\[
 (K-1)\alpha_j\Phi_{\alpha_j}(z)
       \ge C_H(1+|z|)^{\alpha_j}
\]
throughout its complement. The constant \(K\) is not increased with
the index. As in NPL, the radius required here may be exponential
in \(1/\alpha_j\), and the original classical index is chosen AFTER
that radius. No exterior value is replaced or smoothed.

For a diagonal over successively larger finite horizons, make this
choice on each horizon in turn. The algebraic constant in LPB4
remains structural; horizon-dependent native approximation/exterior
radii are allowed. This does not posit one globally classical
realization on the infinite future strip.

## LPB2. A uniform absolute stable bound for the log-power

We first prove the elementary estimate
\[
 \int_{\mathbb R^d}
  |\delta_q^2{\cal L}_\gamma((m^2+|z|^2)^{1/2})|
                |q|^{-d-\sigma}\,dq
 \le C (m^2+|z|^2)^{(\gamma-\sigma)/2}                    \tag{LPB7}
\]
uniformly for \(m\ge1\) and \(0<\gamma\le\gamma_0<\sigma\).
One may fix \(\gamma_0<\min(1,\sigma)\); constants may depend on that
fixed upper bound but not on \(\gamma\downarrow0\).

Let \(R=(m^2+|z|^2)^{1/2}\). The Hessian of
\({\cal L}_\gamma((m^2+|z|^2)^{1/2})\) is
\[
 R^{\gamma-2}I+(\gamma-2)R^{\gamma-4}z\otimes z,
\]
so the marks \(|q|\le R/2\) cost at most
\(CR^{\gamma-2}\int_0^{R/2}r^{1-\sigma}dr
 =CR^{\gamma-\sigma}\).

For the remaining marks scale \(q=R\eta\),
\(a=z/R\), \(b=m/R\), where \(|a|^2+b^2=1\).
A first difference divided by \(R^\gamma\) is
\[
 \frac{(b^2+|a+\eta|^2)^{\gamma/2}-1}{\gamma}.
\]
On \(|\eta|\ge3\), its absolute value is at most
\(C\log(2+|\eta|)(2+|\eta|)^{\gamma_0}\), integrable against
the stable tail. On \(1/2<|\eta|<3\), its positive part is uniformly
bounded. If \(r=(b^2+|a+\eta|^2)^{1/2}<1\), its negative part obeys
\[
 (1-r^\gamma)/\gamma\le-\log r
                         \le(-\log|a+\eta|)_+.
\]
The last expression has a uniformly bounded integral over this
fixed annulus, including the limit \(b\downarrow0\), because the
logarithmic singularity is locally integrable in every \(d\ge1\).
Applying this to both first differences proves LPB7.

Complete the square in the actual velocity:
\[
 \widehat R^2
 =(1+\theta_t^2)
   \left|v-\frac{\theta_t\,x/(1+t)}{1+\theta_t^2}\right|^2
       +1+\frac{|x/(1+t)|^2}{1+\theta_t^2},
 \qquad \theta_t=\frac{t}{1+t}.
\]
The velocity dilation factor lies between 1 and \(\sqrt2\).
Transforming stable increments therefore changes their measure only
by a uniformly bounded structural factor. LPB7 gives
\[
 \int|\delta_q^2\Phi_\alpha(t,x,v)|\,\nu(dq)
                 \le C\widehat R^{2\alpha-\sigma}.       \tag{LPB8}
\]
This is an absolute integral on ALL marks. Its constant is uniform
in time, space, velocity and the displayed alpha range. In
particular the original measurable row can be retained literally:
\[
 |L_k\Phi_\alpha|\le C\Lambda\widehat R^{2\alpha-\sigma}.
\]

## LPB3. Exact transport and a bounded additive source

The phase normalization has
\[
 T y=-y/(1+t),\qquad
 T{\cal L}_{2\alpha}(\widehat R)
   =-\frac{|y|^2}{1+t}\widehat R^{2\alpha-2}\le0.
\]
The time component has derivative
\[
 \partial_t{\cal L}_{2\alpha}(r_t)
             =\sigma^{-1}(2+t)^{2\alpha/\sigma-1}.
\]
Thus for every original row,
\[
 (T+L_k)\Phi_\alpha
 \le C\left[(2+t)^{2\alpha/\sigma-1}
                   +\widehat R^{2\alpha-\sigma}\right]
 \le C.                                                \tag{LPB9}
\]
The favorable negative phase transport has been discarded only in
this upper bound. An absolute bound on that transport is not needed.

Choose the native source diagonal so that
\(\|g_j\|/\alpha_j\to0\) on each fixed source compact. Then the SAME
original rows satisfy
\[
 Th_{j,i}+L_{k_j}h_{j,i}
 \le C\left[(2+t)^{2\alpha_j/\sigma-1}
                +\widehat R^{2\alpha_j-\sigma}\right]+o_j(1).
                                                               \tag{LPB10}
\]
The right side is additive and bounded, rather than proportional
to \(h_{j,i}\). This is paid before any epigraph limit.

For comparison, the unnormalized transport-invariant gauge
\(R=(1+|x-tv|^2+|v|^2)^{1/2}\) gives \(T{\cal L}_{2\alpha}(R)=0\)
and absolute collision bound \(C(1+t^2)^{\sigma/2}R^{2\alpha-\sigma}\).
The normalized gauge in LPB1 avoids that growing time factor.

## LPB4. Consequence for the exact FLR reduction

Use LPB5 in place of FLR's fixed-power positive fields. The bounded
source still supports the NET short-time synchronization proof;
indeed its adverse normalized source is now bounded by a constant.
Uniform finite-level compactness follows from LPB6 and the coercive
logarithmic limit \(\Phi_0\).

The same common epigraph extraction and source passage give
extended lower-semicontinuous \(h_0,h_1\ge\Phi_0\), finite at their
respective native anchors, with
\[
 T h_i+M^-h_i
 \le C\left[(2+t)^{-1}+\widehat R^{-\sigma}\right]          \tag{LPB11}
\]
at every genuine finite lower contact. The constant is structural
for the normalized construction. The small test ball, finite outer
receiving radius, native limit, and then outer-radius limit are
taken in exactly the order audited for FLR.

The same-time sharp modulus still gives
\[
 \rho_0(z_0,z_1)\ge\exp[-(m_0+m_1)]
\]
whenever \(h_0(t,z_0)\le m_0<\infty\) and
\(h_1(t,z_1)\le m_1<\infty\). The barriers are positive, so they do
not weaken the elementary complementary-deficit inequality.
At each finite lower contact, the actual receiving velocity fiber
is finite almost everywhere, as in FLR6.

LPB therefore sharpens the remaining qualitative gate to a
logarithmically confined extended positive native class with the
bounded, decaying additive source in LPB11. It still proves no
finite-height spatial propagation or contact-projection overlap.
A finite point may have no lower jet, and approximate steering can
still lose finite height. No unrestricted target conclusion is
claimed.
