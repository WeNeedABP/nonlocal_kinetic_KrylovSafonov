# Sign-favorable Gaussian smoothing cannot widen the invariant spatial direction

Date: 2026-11-09 UTC. Author: `/root/scalar_endpoint`.
Abbreviation: GTO.
Status: **exact covariance-order obstruction; independent audit requested.**
This excludes one class of direct temporal entropy cancellations. It
does not lower-bound an actual tagged current or rule out a signed
native-field estimate.

## 1. Scope and recovered geometry

SSB, `transport_compatible_shear_and_velocity_score_barrier.md`,
frozen blob `fd2f0be8d07c8838e725963d479cd1e592a0636c`,
proves exact directed-transport commutation for the added mark
\((-\tau W,W)\) and identifies the unchanged spatial invariant
\(Y=x+\tau v\). Its derivative obstruction is retained.

The older FCM source,
`../../2026-10-30-second-window/root_full_covariance_matrix_current.md`,
blob `b528db68bfa9fc4b2d5c25252184e31d733259ee`,
already derives the signed mixed Gaussian covariance direction and
the degenerating Schur variance at an ordered pure-velocity face.
GTO does not claim either identity as new. It proves a general
positive-semidefinite order restriction for every Gaussian covariance
path whose EXTRA quadratic-information contribution has a favorable
sign, and obtains a quantitative score barrier from the actual
reflected stable-copy marginal.

No new physical process is constructed. The Gaussian noise below is
an auxiliary observation of the same actual law. Its collision row
stays attached to the original incoming history.

## 2. Exact covariance equation and information sign

Let \(\rho_i(t,\tau,x,v)\), \(i=0,1\), be a copied tagged population
satisfying its genuine distributional equation

\[
 (D+v\cdot\nabla_x)\rho_i=\mathcal C_i,\qquad
                         D=\partial_t-\partial_\tau,       \tag{GTO1}
\]

where \(\mathcal C_i\) includes the full actual collision and the
reference-copy subtraction. Keep every source in \(\mathcal C_i\)
if one is present.

Let \(\Sigma(\tau)\) be an absolutely continuous positive-semidefinite
\(2d\)-by-\(2d\) covariance matrix on \([0,H_c]\), and let
\(\gamma_{\Sigma(\tau)}\) be its centered Gaussian probability measure.
A singular covariance is allowed by distributional interpretation.
Put

\[
 P_i=\rho_i*\gamma_\Sigma,\qquad
 A=\begin{pmatrix}0&I_d\\0&0\end{pmatrix},\qquad
 K(\tau)=\Sigma'(\tau)+A\Sigma(\tau)+\Sigma(\tau)A^T.       \tag{GTO2}
\]

Then the exact equation is

\[
 (D+v\cdot\nabla_x)P_i
     =\mathcal C_i*\gamma_\Sigma-\tfrac12 K:D^2_{x,v}P_i.  \tag{GTO3}
\]

To check the orientation, the \(-\partial_\tau\) derivative of the
Gaussian contributes \(-\frac12\Sigma':D^2P_i\).
For the transport commutator, Gaussian integration by parts gives

\[
 M_{v,i}=\int w_v\,\rho_i(\,\cdot-w\,)\gamma_\Sigma(dw)
       =-\Sigma_{vx}\nabla_xP_i-\Sigma_{vv}\nabla_vP_i.
\]

Thus \(\operatorname{div}_xM_{v,i}\) is
\(-\frac12(A\Sigma+\Sigma A^T):D^2P_i\), proving GTO3.
For example \(\Sigma=H^2(-\tau I,I)^T(-\tau I,I)\) has \(K=0\),
in agreement with SSB. For fixed pure vertical covariance \(H^2I\),
the matrix K has off-diagonal blocks \(H^2I\), reproducing the
indefinite spatial/velocity information term.

For \(b=P_1/P\) and \(E(P)=\int P_1^2/P\), the EXTRA contribution
of the last term of GTO3 is exactly

\[
                        \int P\,(\nabla b)^T K\,\nabla b. \tag{GTO4}
\]

Indeed a forward diffusion \(\frac12K:D^2P\) decreases the quadratic
perspective by \(\int P(\nabla b)^TK\nabla b\); GTO3 has its negative.
The equation and this pairing are first used at positive copy floor
and compact output cutoff, followed by the actual integrability
passage. They are independent of a pointwise smooth original row.

A sufficient pointwise covariance condition making GTO4 nonpositive
for every posterior is

\[
                              K(\tau)\preceq0
                       \quad\hbox{for a.e. }\tau.          \tag{GTO5}
\]

The rest of the note studies THIS condition. It does not claim that
an arbitrary useful signed temporal cancellation must satisfy it.

## 3. Favorable information sign imposes a transported covariance order

Define the covariance in the invariant coordinates by

\[
                 \widetilde\Sigma(\tau)
                         =e^{\tau A}\Sigma(\tau)e^{\tau A^T}.
\]

As \(A^2=0\), \(e^{\tau A}(x,v)=(x+\tau v,v)\). Differentiation
gives the exact identity

\[
 \widetilde\Sigma'(\tau)=e^{\tau A}K(\tau)e^{\tau A^T}
                                      \preceq0.           \tag{GTO6}
\]

Consequently

\[
                 0\preceq\widetilde\Sigma(\tau)
                                      \preceq\Sigma(0).  \tag{GTO7}
\]

If the fine spatial covariance obeys

\[
                       \Sigma_{xx}(0)\preceq\varepsilon^2 I_d,
\]

then the added noise in \(Y=x+\tau v\) has covariance

\[
 C_Y(\tau)=(I,\tau I)\Sigma(\tau)(I,\tau I)^T
                                        \preceq\varepsilon^2 I_d.
                                                               \tag{GTO8}
\]

No size of \(\Sigma_{vv}(0)\), and no choice of cross covariance at
positive \(\tau\), can invalidate GTO8 while retaining GTO5.

For \(\varepsilon=0\), positive semidefiniteness makes every
spatial row and column of \(\widetilde\Sigma(\tau)\) zero.
Therefore the Gaussian noise is supported on
\(w_x+\tau w_v=0\). The remaining velocity covariance may change
with \(\tau\), but the spatial invariant is exactly unchanged.
This recovers the SSB shear geometry from an information-sign
requirement rather than assuming exact commutation.

## 4. A quantitative actual-velocity score barrier

Take the incoming phase prior to be \(\delta_{(0,0)}\), and add the
SAME reflected stable copy as SSB:

\[
 G_\tau=\left(-\int_0^\tau L_s\,ds,L_\tau\right),
 \qquad
 E e^{i\xi\cdot L_t}=e^{-a t|\xi|^\sigma},\quad a>0.
\]

Then add the independent Gaussian with covariance \(\Sigma(\tau)\).
Its final density is positive and smooth at every \(\tau>0\).
The \(Y=x+\tau v\) marginal has characteristic function

\[
 \widehat m_\tau(\xi)=
   \exp\left[-\ell_\tau^\sigma|\xi|^\sigma
                   -\tfrac12\xi^TC_Y(\tau)\xi\right],
 \quad
 \ell_\tau=(a/(1+\sigma))^{1/\sigma}
                                  \tau^{1+1/\sigma}.     \tag{GTO9}
\]

Fix a unit vector e. If \(\ell_\tau\geq\varepsilon\), then
\(\widehat m_\tau(e/\ell_\tau)\geq e^{-3/2}\) by GTO8.
The Fourier transform bound by the \(L^1\) norm gives

\[
 \|\partial_e m_\tau\|_1\geq e^{-3/2}\ell_\tau^{-1},
 \qquad
 \|\partial_e^2m_\tau\|_1\geq e^{-3/2}\ell_\tau^{-2}.       \tag{GTO10}
\]

The derivatives are integrable: the stable marginal has integrable
derivatives and convolution with a Gaussian preserves those bounds.

Let \(P_\tau(x,v)\) denote the full observed density. SSB's fiber
identities, with the derivative taken at FIXED x, remain exact:

\[
 \int[\partial_{v,e}P_\tau](y-\tau v,v)\,dv
                   =\tau\partial_e m_\tau(y),
 \qquad
 \int[\partial_{v,e}^2P_\tau](y-\tau v,v)\,dv
                   =\tau^2\partial_e^2m_\tau(y).           \tag{GTO11}
\]

In coordinates \((y,v)\), this derivative is
\(\partial_{v,e}|_y+\tau\partial_{y,e}\). The \(v\)-derivative
terms integrate to zero, which is why the powers of tau remain.
Integrability follows from the positive-copy stable derivatives;
the extra Gaussian may be singular without changing that argument.

If constants \(B_1(\tau),B_2(\tau)\) satisfy global relative bounds

\[
 |\partial_{v,e}P_\tau|\leq B_1P_\tau,\qquad
 |\partial_{v,e}^2P_\tau|\leq B_2P_\tau,
\]

GTO10--11 and the fact that the total mass is one imply

\[
 B_1(\tau)\geq c\tau^{-1/\sigma},\qquad
 B_2(\tau)\geq c\tau^{-2/\sigma},
          \quad \ell_\tau\geq\varepsilon.                \tag{GTO12}
\]

This proof uses an \(L^1\) derivative lower bound rather than an
unproved uniform pointwise derivative location as the Gaussian
covariance varies.

## 5. What a relative-score clock must still pay

The usual absolute stable-generator bound based on a relative
second-derivative constant integrates
\(\min(1,B_2|w|^2)\nu(dw)\), whose scale is \(B_2^{\sigma/2}\).
GTO12 shows that this PARTICULAR score-based certificate retains
a clock at least \(c/\tau\) over

\[
                 C\varepsilon^{\sigma/(1+\sigma)}
                                    \leq\tau\leq H_c .
\]

When the interval is nonempty its integral is at least

\[
                         c\log(1/\varepsilon)-C.         \tag{GTO13}
\]

For an exactly unblurred fine spatial face, the clock persists at
every sufficiently small positive \(\tau\).

GTO13 is a limitation of the relative-score certificate. It is NOT
a lower bound on every tagged current. With identical tag laws the
posterior is constant and the true information current vanishes,
even though the score obstruction still holds. Nor is a fine
spatial scale prescribed here by the target: if a native argument
paid a larger spatial blur, that additional input would have to be
used explicitly.

Thus a direct Gaussian choice making every extra covariance term
nonpositive cannot simultaneously erase the original kinetic
copy scale in the physical velocity derivatives while preserving
an unblurred spatial fine face. A successful temporal argument
must exploit a signed field-dependent cancellation, pay a genuine
positive covariance contribution, or supply a separate faithful
spatial-observation estimate. This note does not settle any of
those alternatives or the unrestricted Hölder target.

