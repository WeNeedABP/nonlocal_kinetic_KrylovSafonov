# Self-reset information has a product-observation sign, and a kinetic-copy countercalibration

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **RSO26**, version 1.
Status: proved auxiliary source geometry. No native communication claim.

The first identity gives a favorable source for the ORDINARY population,
when its own velocity is reset and the observation noises in raw position
and raw velocity are independent. The second calculation shows why this
sign cannot simply be used with the genuine focal kinetic copy. It uses
one actual smooth natural row, a genuine full Student product birth, its
true constant-rate product-reset subchannel, and a fixed positive physical
age. It is not an arbitrary proposed posterior or a stationary kinetic
color law. Its immutable bit deliberately lacks native fine fidelity.

## 1. Exact sign for an independent product observation

Let \(\mu\) be a finite joint law of an immutable bounded nonnegative
label \(F\), a position \(X\), and a velocity \(V\). Its literal SELF-reset
law is
\[
 B(dF,dx,dv)=\mu_{F,X}(dF,dx)\eta(v)\,dv.                 \tag{RSO1}
\]
The qualifier self is essential: \(B\) uses the spatial marginal of this
same population, not that of a different old parent.

Observe
\[
 Y=X+Z_x,\qquad Z=V+Z_v,                                \tag{RSO2}
\]
where the two noises are independent of each other and of all latent
variables. Write \(m,n=mu\) for the total and label-weighted output
densities under \(\mu\), and let \(m_Y,u_X\) be the corresponding
position-only density and posterior. The product reset gives
\[
 m_B(y,z)=m_Y(y)b(z),\qquad u_B(y,z)=u_X(y),              \tag{RSO3}
\]
where \(b\) is the density of \(\eta*{\rm Law}(Z_v)\).
The two laws have the same \(Y\)-marginal and full label moment.

For \(1<\gamma\le2\), put
\[
 P_\gamma(\mu)=\int m u^\gamma,\quad
 G_\gamma(\mu)=E_\mu F^\gamma-P_\gamma(\mu),
\]
\[
 D_\gamma(a,b)=a^\gamma-b^\gamma
                  -\gamma b^{\gamma-1}(a-b).
\]
For a physical-time self-reset equation of rate \(a_*>0\), the exact
reverse-time source for \(G_\gamma\) is therefore
\[
 \begin{split}
 S_\gamma
 &=a_*\left[G_\gamma(\mu)-G_\gamma(B)
                         -\int m_BD_\gamma(u_X,u)\right]\\
 &=-a_*\left[\int mD_\gamma(u,u_X)
                         +\int m_BD_\gamma(u_X,u)\right]\le0 .
 \end{split}                                           \tag{RSO4}
\]
Indeed, conditional expectation under \(\mu\) gives
\(\int m(u-u_X)\,dz=0\) for each \(y\), so the first Bregman integral
is precisely \(P_\gamma(\mu)-\int m_Yu_X^\gamma\).
This proves the equality, including the current-predictor refit term.

For an immutable bit and \(\gamma=2\), it reads
\[
 S_2=-a_*\int(m+m_B)(u-u_X)^2\le0.                      \tag{RSO5}
\]
It measures the observed velocity information beyond the same noisy
position. This sign does not require a density of the latent spatial law.
It does require both the self-reset relation RSO1 and the independent
product observation RSO2.

## 2. The transport term that this observation leaves

The product observation does not cancel kinetic transport. For example,
take independent centered Gaussian noises of variances
\(\epsilon^2 I_d,\delta^2 I_d\). At fixed positive noise scales the
physical transport contribution to \(P_\gamma\) is
\[
 {\cal T}_\gamma=
 \gamma(\gamma-1)\int m u^{\gamma-2}\nabla_yu\cdot
                     {\rm Cov}(F,V\mid Y=y,Z=z)\,dy\,dz .
                                                               \tag{RSO6}
\]
The Gaussian score gives the exact identity
\[
 m\,{\rm Cov}(F,V\mid Y,Z)
   =\delta^2(\nabla_zn-u\nabla_zm)
   =\delta^2m\nabla_zu,
\]
and hence
\[
 {\cal T}_\gamma=
 \gamma(\gamma-1)\delta^2
              \int m u^{\gamma-2}\nabla_yu\cdot\nabla_zu.
                                                               \tag{RSO7}
\]
For the square this is \(2\delta^2\int m\nabla_yu\cdot\nabla_zu\).
Its sign is not supplied by RSO4. One can obtain RSO6 by differentiating
the two observed continuity equations with fluxes
\(E[VK]\) and \(E[FVK]\); their common mean flux cancels. The formula
is justified first with bounded velocity and positive output cutoffs,
then by first-moment localization. It is an algebraic diagnostic, not
an estimate claiming to pay the native transport current.

Thus replacing a kinetic copy by RSO2 trades the old source difficulty
for a genuine transport covariance. In particular the favorable source
alone is not a kinetic information contraction theorem.

## 3. One actual natural row and its genuine product-reset channel

Work in dimension one, with any fixed \(0<\sigma<2\). Let
\[
 \nu(dw)=c_\sigma|w|^{-1-\sigma}dw,\quad
 g(v)=c_g\langle v\rangle^{-1-\sigma},\quad
 \eta(v)=Z^{-1}g(v)^2.
\]
Use the SINGLE original row \(q(v,w)\equiv1\), and its canonical natural
generator
\[
 L^g f(v)=g(v)^{-1}L_0(gf)(v)
                         -f(v)g(v)^{-1}L_0g(v).         \tag{RSO8}
\]
Its full natural receiving row is \(Q(v,w)=g(v+w)/g(v)\); the original
row is increment-even and has unchanged fixed bounds \(\lambda=\Lambda=1\).
No large physical marks are removed.

The measure \(\eta(v)dv\) is invariant and reversible, since
\[
 \eta(v)Q(v,w)\nu(dw)\,dv
    =Z^{-1}g(v)g(v+w)\nu(dw)\,dv                       \tag{RSO9}
\]
is symmetric under interchange of the sender and receiver. The full
smooth-stage construction in NLA applies to this one smooth row. Start
the actual natural velocity process \(V\) in \(\eta\), and put
\(A_t=\int_0^tV_s\,ds\). The first moment of \(\eta\) is finite for
every \(\sigma>0\); hence this integral and the derivatives below are
integrable. Reflection of the entire stationary path preserves its law.

There is a fixed \(a_*>0\) such that the natural jump measure contains
the genuine product channel
\[
 a_*\eta(v+w)\,dw\le Q(v,w)\nu(dw)
                                      \quad(v,w\in\mathbb R,w\ne0).
                                                               \tag{RSO10}
\]
To verify it, the required upper bound is
\(\sup_{v,w}g(v)g(v+w)|w|^{1+\sigma}<\infty\), which follows from
\(|w|\le2\langle v\rangle\langle v+w\rangle\).
The positive finite subkernel can be marked as the ordinary
constant-rate Poisson reset to an independent \(\eta\) receiver.
The residual generator and the canonical compensation are retained;
the full law remains exactly RSO8. This is the usual NLA product-channel
decomposition, not a newly added reset dynamics.

Let \(X_0\) be uniform on \([0,2\pi)\), independent of the entire
stationary velocity path. Define an immutable Bernoulli tag by
\[
 P(I=1\mid X_0)=\tfrac12+c\cos X_0,\qquad 0<c<\tfrac12,
                                                               \tag{RSO11}
\]
using a random coin independent of the future physical randomness
conditional on \(X_0\). Set \(X_t=X_0+A_t\) on the REAL line.
The initial law is the genuine full product
\[
 {\rm Law}(I,X_0)\otimes\eta(v)\,dv.                    \tag{RSO12}
\]
Both colors have mass \(1/2\), and the same receiver \(\eta\).
The uncolored phase law modulo the spatial period is
uniform in \(X_t\) and independent of \(V_t\). The colored law is not
stationary. No quotient velocity process or tail truncation is used.

## 4. Strictly adverse self-reset source at a positive physical age

Fix any positive copy age \(\tau\), and observe only
\[
 O=(X_t+\tau V_t+W_\tau)\pmod {2\pi}.                   \tag{RSO13}
\]
Here \(W_\tau\) is the independent genuine ballistic tempered copy from
TBC, at any fixed positive structural intensity allowed by the natural
lower row. Only its symmetric positive characteristic value
\(\chi_\tau=E e^{iW_\tau}>0\) is used. This is the same spatial focal
observation used in the native ledgers, not a separate observation of
velocity. Write
\[
 \varphi(s)=\int e^{isv}\eta(v)\,dv,\quad
 A_\mu(t,\tau)=\chi_\tau E_\eta e^{i(A_t+\tau V_t)},
\]
\[
 A_B(t,\tau)=\chi_\tau E_\eta e^{iA_t}\,\varphi(\tau).
                                                               \tag{RSO14}
\]
All amplitudes are real by reflection symmetry. The ordinary output
and its literal SELF-reset output both have the uniform base density.
Their exact bit posteriors are
\[
 u_\mu(y)=\tfrac12+cA_\mu(t,\tau)\cos y,\qquad
 u_B(y)=\tfrac12+cA_B(t,\tau)\cos y.                    \tag{RSO15}
\]
For \(B\), the parent position and its old immutable bit are unchanged,
and the fresh \(\eta\) velocity is independent of them. Formula RSO15
follows by conditioning on the uniform original \(X_0\), or by its
single Fourier coefficient.

At \(t=0\), both amplitudes equal \(\chi_\tau\varphi(\tau)>0\).
Stationarity and the weak generator identity give
\[
 \begin{split}
 \partial_tA_\mu(0,\tau)
  &=\chi_\tau\int\eta(v)
          [iv e^{i\tau v}+L^g e^{i\tau v}]\,dv
    =\chi_\tau\varphi'(\tau),\\
 \partial_tA_B(0,\tau)
  &=i\chi_\tau\varphi(\tau)\int v\eta(v)\,dv=0.
 \end{split}                                           \tag{RSO16}
\]
The generator term integrates to zero by RSO9. A compact velocity
localization, followed by stationarity and the integrable first moment,
justifies the derivative of the additive functional. The oscillatory
test's natural generator is bounded: use paired second differences at
small marks, the \(O(|w|)\) ground correction times its first increment,
and the uniform complete large-mark activity.

The Student characteristic is positive and strictly decreasing on
\((0,\infty)\). Here \(\eta\) is proportional to
\((1+v^2)^{-p}\), \(p=1+\sigma\), and its elementary Gaussian-mixture
representation gives
\[
 \varphi(s)=\frac1{\Gamma(p-\frac12)}
   \int_0^\infty r^{p-\frac32}e^{-r-s^2/(4r)}\,dr,
\]
\[
 \varphi'(s)=-\frac{s}{2\Gamma(p-\frac12)}
   \int_0^\infty r^{p-\frac52}e^{-r-s^2/(4r)}\,dr<0
                                                        \quad(s>0).
                                                               \tag{RSO17}
\]
Consequently there is a FIXED \(t_*>0\), depending only on the fixed
parameters and \(\tau\), such that
\[
 A_B(t,\tau)>A_\mu(t,\tau)>0\qquad(0<t\le t_*).
                                                               \tag{RSO18}
\]
For example one may then fix \(t=t_*/2>0\). No zero-age limit is claimed
as the final sign example.

The observed ordinary Brier risk and the incoming risk evaluated at
the CURRENT ordinary predictor are exactly
\[
 r_\mu=\tfrac14-\tfrac{c^2}{2}A_\mu^2,\qquad
 E_B(I-u_\mu(O))^2
       =\tfrac14+\tfrac{c^2}{2}A_\mu^2-c^2A_\mu A_B.
                                                               \tag{RSO19}
\]
Hence the true constant-rate self-reset's reverse source is
\[
 \boxed{\quad
 S_{\rm self}
   =a_*[r_\mu-E_B(I-u_\mu(O))^2]
   =a_*c^2A_\mu(A_B-A_\mu)>0
       \quad(0<t\le t_*).\quad}                         \tag{RSO20}
\]
It includes the refit square already; replacing the incoming risk by its
own optimized risk is not part of the calculation. RSO20 concerns the
marked reset contribution to the complete actual generator. The residual
physical current remains present and has not been assigned a sign.

The same fixed row, full tails, actual parent, initial product receiver,
and actual positive-age law are used throughout. Thus an ordinary
self-source does NOT by itself repair the focal-copy source sign.
RSO4 remains valid precisely because its observation is different.

## 5. Native scope and exact remaining interface

This calibration is not a native near-bit family. Indeed the coin in
RSO11 is conditionally independent of every later path-only reward
\(Y\in[0,1]\) given \(X_0\). Therefore
\[
 E|Y-I|\ge\tfrac12-c>0.                                \tag{RSO21}
\]
It cannot satisfy the fine-fidelity premise even if one chooses a genuine
later spatial reward and its actual harmonic field. The example does
not refute a source bound that uses that missing chronology-sensitive
premise, and it does not refute the target Hölder estimate.

The useful positive identity is RSO4, whose unresolved kinetic cost is
RSO6. The useful obstruction is RSO20: retaining the actual kinetic copy
does not inherit the independent-product source sign, even after replacing
the recent population by the ordinary one. A target-facing continuation
must control the complete transport/source combination using the SAME
near-bit future field, rather than merely invoking a self-reset.

Exact dependencies and provenance:

- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: actual canonical
  natural law, product channel, and literal receiving source.
- TBC, `../../2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  blob `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`: genuine copy and
  complete source/predictor convention.
- ISC26 v2, `fourier_increment_weighted_common_information_sector_and_reverse_age_source.md`,
  blob `ab9184e622f2b62cfdedd174beec4cf1219866db`: exact power-source
  formula used in RSO4. The square formula was already present in TBC.
- OPJ26, `fourier_old_parent_flux_and_signed_recent_source_primitive.md`,
  blob `36e00215160bb55da97a55693c30b985670bebc5` as verified locally:
  the existing old-parent transport obstruction, which RSO6 does not pay.

The ordinary self-reset/product-observation test was proposed here after
reading ISC and OPJ. No discovery of the generic unsigned source or of
the inherited reset commutator is claimed.
