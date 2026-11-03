# What inverse covariance pays, and the original-profile transport debt

Date: 2026-11-03. Author: /root/communication.
Status: exact regression inequality and actual-row diagnostic; independent
audit requested. This does not close the EWR current.

The question is whether NPE's conditional velocity uncertainty converts
the already paid ORIGINAL profile fidelity into a spatial transport
estimate. The calculation below isolates a precise missing quantity.
The diagnostic uses the genuine receiving-ball average of a classical
profile on an actual constant full stable row. It is not a two-anchor
counterexample or a counterexample to the target.

## QTG1. An exact consequence of inverse covariance

First use NPE's finite-second-moment setting, including its conditional
bounded-jump application. At a positive physical time let
\[
 Q=X+N_\ell,\qquad m(y)=E[V\mid Q=y],\qquad
 \Sigma(y)=\operatorname{Cov}(V\mid Q=y),\quad
 \zeta(y)=\lambda_{\min}\Sigma(y).
\]
The observation noise is independent of the entire original path.
For a differentiable scalar test \(\phi(t,y)\), put
\[
 D_V\phi(t,Q)=\partial_t\phi(t,Q)+V\cdot\nabla\phi(t,Q).
\]
Conditional quadratic regression gives the exact identity
\[
 E[(D_V\phi)^2\mid Q=y]
 =[\partial_t\phi+m(y)\cdot\nabla\phi]^2
       +\nabla\phi^T\Sigma(y)\nabla\phi.                \tag{QTG1}
\]
This uses the physical velocity, not a clipped velocity or a
physical-minus-copy current.

Suppose the NPE inverse-moment estimate is available:
\[
 \int\rho\,\zeta^{-q}\le C_q\ell^{-2q/(1+\sigma)},
 \qquad 0<q<1/p_*,
 \quad p_*=\frac2\beta+\frac{2}{\sigma(1+\sigma)}.
\]
Set \(r=2q/(1+q)\). Hölder's inequality applied to
\((\zeta|\nabla\phi|^2)^{r/2}\zeta^{-r/2}\), followed by QTG1, gives
\[
 \boxed{\quad
 \left(\int\rho|\nabla\phi|^r\right)^{1/r}
 \le C_q\ell^{-1/(1+\sigma)}
                  \big(E|D_V\phi(t,Q)|^2\big)^{1/2}.
 \quad}                                             \tag{QTG2}
\]
For the natural conditional observation
\(\ell=h^{1+1/\sigma}\), the loss is \(h^{-1/\sigma}\).
When \(r<1\), the left side is a quasi-norm. It is not an ordinary
\(W^{1,1}\) estimate, and no spatial embedding is inferred.

The full-tail clipped version of NPE does not justify inserting
\(\operatorname{Cov}(F_R(V)\mid Q)\) into QTG1 with the physical
transport derivative unchanged. Its missing term would involve
\((V-F_R(V))\cdot\nabla\phi\). The later weighted WPC extension can
instead supply a genuinely weighted version of QTG1--2, with its
own terminal weight retained; no such weight is discarded here.

## QTG2. Original martingale fidelity controls a cross-work, not QTG2's square

Let \(M_t=U(t,X_t,V_t)\) be the ORIGINAL square-integrable profile
martingale, and let \(I\) be the retained initial binary label.
Assume its paid terminal error and bracket are at most \(\Delta\).
Hold the independent spatial observation noise fixed in physical time.
Then \(Q_t=X_t+N_\ell\) satisfies \(dQ_t=V_tdt\).

Whenever the terms are integrable, Itô's formula for
\(e_t=M_t-\phi(t,Q_t)\) gives exactly
\[
 E e_b^2-E e_a^2
   =E([M]_b-[M]_a)-2E\int_a^b e_tD_V\phi(t,Q_t)\,dt.  \tag{QTG3}
\]
The finite-variation test has no quadratic bracket. The same formula
holds at actual bounded stopping times, with the actual stopped
endpoint values on both faces. It does not identify a source POST
value with an unrelated ordinary conditional expectation.

Thus small endpoint fidelity, small profile bracket and small
zero-order approximation pay the SIGNED cross-work on the right.
They do not themselves supply
\[
 E\int|D_V\phi|^2dt\le C\Delta.                       \tag{QTG4?}
\]
That square is the input required to use QTG2 in this manner.
The next construction disproves QTG4? for the true receiving
predictor, even while all actual stopped time faces in QTG3 are small.

## QTG3. An explicit classical profile on the unchanged full stable law

Work in dimension one with any \(0<\sigma<2\). Let \(V=L\) be a
symmetric stable process with
\[
 E e^{i\xi L_t}=e^{-c_\sigma t|\xi|^\sigma},\qquad V_0=0,
 \qquad X_t=X_0+\int_0^tV_sds.
\]
Take \(X_0\) uniform on \([0,2\pi]\), independent of the full velocity
path. This is an actual conservative whole-space law with a constant
increment-even full stable row. No cutoff dynamics is substituted.
Let \(T=1\), \(k\) be a positive integer, and \(0<\varepsilon\le1\).
For \(h=1-t\ge0\), define
\[
 A_k(h)=\exp\!\left[-\frac{c_\sigma}{1+\sigma}
                         k^\sigma h^{1+\sigma}\right],
\]
\[
 U_k(t,x,v)=\frac{\varepsilon}{2}
       \left[1+A_k(1-t)\cos(k[x+(1-t)v])\right].       \tag{QTG5}
\]
The independent-increment characteristic function shows directly that
\[
 U_k(t,X_t,V_t)
 =E\!\left[\frac{\varepsilon}{2}
                       (1+\cos(kX_1))\mid\mathcal F_t\right].
\]
Equivalently, direct differentiation gives
\((\partial_t+v\partial_x+\mathcal L_v)U_k=0\).
The function is smooth for \(t<1\) and classical at the terminal
time in the usual one-sided sense. It extends to all \(t\le1\).

With \(I=0\), the actual profile satisfies
\[
 0\le M_t\le\varepsilon,\quad
 E|M_1-I|^2\le\varepsilon^2,\quad
 E[M]_1\le\varepsilon^2.                              \tag{QTG6}
\]
Its literal physical receiving jump energy is bounded by that bracket.
Clipping to \([0,1]\) changes nothing.

The genuine unit-ball receiving average from SPR is
\[
 q_k(t,x)=\frac12\int_{-1}^1U_k(t,x,u)du
 =\frac{\varepsilon}{2}[1+a_k(1-t)\cos(kx)],
 \qquad a_k(h)=A_k(h)\operatorname{sinc}(kh),          \tag{QTG7}
\]
where \(\operatorname{sinc}(0)=1\). It is not an invented independent
predictor.

## QTG4. The live square grows on a genuine surviving core

Let \(\tau_R=\inf\{t:|V_t|>R\}\), with a fixed sufficiently large
structural \(R\). There is a constant \(c_R>0\) such that
\[
 E[V_t^2\,1_{\{t<\tau_R\}}]\ge c_R,\qquad
                        \tfrac12\le t\le1.           \tag{QTG8}
\]
One direct proof selects exactly one actual jump in a fixed positive
mark interval during \([1/8,1/4]\), suppresses the other marks above
a small fixed cutoff until time one, and requires the remaining
small-jump martingale to stay within \(1/4\). The finite-clock
probability is positive, and the small-jump maximal inequality
makes the last probability positive by choosing that fixed cutoff
small enough. On this event the velocity remains in a fixed
positive interval after time \(1/4\), and the genuine exit does
not occur. This argument works at every stable order.

Let \(N_\ell\) be any independent observation noise and set
\(Q_t=X_t+N_\ell\). Conditional on the full velocity path and this
noise, \(Q_t\) modulo \(2\pi\) is uniform. Therefore
\[
 \begin{split}
 &E\!\left[1_{\{t<\tau_R\}}
       |D_Vq_k(t,Q_t)|^2\right]\\
 &\quad=\frac{\varepsilon^2}{8}
   \left[
      |a_k'(h)|^2P(t<\tau_R)
       +k^2a_k(h)^2E[V_t^2\,1_{\{t<\tau_R\}}]
   \right].                                         \tag{QTG9}
 \end{split}
\]
The sine-cosine cross term is exactly zero. For a fixed small
\(c_0>0\), on \(0\le h\le c_0/k\), both \(A_k(h)\) and
\(\operatorname{sinc}(kh)\) have a fixed positive lower bound.
Thus, for all large \(k\),
\[
 \boxed{\quad
 E\int_{1-c_0/k}^1
      1_{\{t<\tau_R\}}|D_Vq_k(t,Q_t)|^2dt
       \ge c\varepsilon^2 k.
 \quad}                                             \tag{QTG10}
\]
The physical times have a fixed positive age. The original
full-tail row and every actual future remain intact; only a
genuine surviving subpopulation is tested.

Both \(M_t\) and \(q_k(t,Q_t)\) lie in \([0,\varepsilon]\).
Consequently every endpoint error in QTG3, including the true
exit endpoint when it occurs, is at most \(\varepsilon^2\);
the stopped profile bracket is at most \(\varepsilon^2\).
The signed cross-work in QTG3 is therefore \(O(\varepsilon^2)\),
while QTG10 diverges at fixed \(\varepsilon\).

**Observation distinction.** In QTG9--10 the ORIGINAL predictor
\(q_k\) is evaluated at a noisy coordinate \(Q_t\). It has not been
convolved or replaced by its conditional Bayes posterior.
Adding observation noise does not suppress the frequency of a
fixed test evaluated at the output. No claim is made that the
optimal posterior of \(I=0\) is nonconstant: it is identically zero.

## QTG5. Actual convolution has an explicit scale cost

For a symmetric stable spatial convolution with
\(\widehat g_\ell(\xi)=e^{-b|\ell\xi|^\sigma}\), the deterministic
convolution of the genuine receiving predictor is exactly
\[
 \phi_{k,\ell}(t,y)=g_\ell*q_k(t,\cdot)(y)
 =\frac{\varepsilon}{2}
    [1+a_k(1-t)e^{-b(\ell k)^\sigma}\cos(ky)].
\]
Repeating QTG9 gives the lower bound
\[
 E\int_{1-c_0/k}^1 1_{\{t<\tau_R\}}
              |D_V\phi_{k,\ell}(t,Q_t)|^2dt
       \ge c\varepsilon^2 k\,e^{-2b(\ell k)^\sigma}.   \tag{QTG11}
\]
At a FIXED positive \(\ell\), the multiplier damps high frequencies.
There is no fixed-convolution amplification claim.
At the legal shrinking scale \(\ell=\theta/k\), however,
QTG11 is \(c_\theta\varepsilon^2/\ell\).
Thus a uniform fine-observation quadratic residual estimate from
the profile error alone must pay at least this scale loss in this
class. Gaussian convolution gives the same conclusion with
\(e^{-b(\ell k)^2}\).

This also respects the weak sharp-family modulus by itself.
For \(0<\alpha\le1\), the same-time kinetic seminorm of QTG5 is
at most
\[
 C_\sigma\varepsilon k^{\alpha/(1+\sigma)}
\]
for the metric \(|v-w|+|x-y|^{1/(1+\sigma)}\), uniformly over
all \(t\le1\). The spatial estimate follows from the cosine
increment bound; for velocity, maximize
\(A_k(h)(kh)^\alpha\).
Taking \(\varepsilon=\alpha\) and an integer \(k\asymp e^{1/\alpha}\)
makes this seminorm at most one for small \(\alpha\), keeps the
fidelity and bracket budgets small, and still makes QTG10 large.
The missing normalized two-anchor amplitude is essential:
this remains a one-color small-amplitude calibration.

## QTG6. The exact remaining original-law interface

SPI and SPR genuinely pay replacement of the retained label by a
spatial predictor in the stated ordinary/source norms. SFT pays
the original conditional color-velocity covariance and retains the
coarse spatial commutator and every true face. ORB pays the
full-row noisy current at its critical observation-scale cost.
NPE adds actual inverse covariance and conditional renewal.

Together they still do not supply the live squared residual in
QTG2, or a favorable sign for SFT's coarse spatial commutator.
The paid original martingale identity is QTG3, whose cross-work
can have cancellations as large as QTG10 demonstrates.

A possible closing estimate must therefore exploit the actual
Bayes posterior or the normalized two-anchor geometry in a
specific way, or work directly with a signed current and all
its faces. It cannot infer QTG4? from profile fidelity, bracket,
the weak sharp modulus, and velocity covariance alone.
No claim about a posterior-specific estimate is refuted here.

Exact supporting versions read in full:

- NPE, pairing_selected_output_inverse_covariance.md,
  9005fc548032506f1174921393f8c27a690c06a6, with independent audit
  8e3b44965eda6d8393d86719648fac0a42eae1cd.
- NPF, pairing_natural_scale_observed_covariance_floor.md,
  2f3fe17c8d1cc49384ed7af5d26b5012b341344f.
- SPI, ../2026-11-02-evening/covariance_source_paid_spatial_information.md,
  672669c451e79d66766b349ce2bbd14f119d4da1.
- SPR, ../2026-11-02-evening/covariance_spatial_predictor_current.md,
  f9e84092138cfd6075a62fc90b8aabc78c9c1ea6.
- ORB, ../2026-11-02-evening/covariance_full_row_observation_risk.md,
  8ce5579356327f65352d91e95da7835688fe14a3.
- SFT, ../2026-11-02-evening/copy_spatial_flux_refitting_and_true_faces.md,
  7d7a4973148fe61a89157ea6101c4cb293aac211.
- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25.
