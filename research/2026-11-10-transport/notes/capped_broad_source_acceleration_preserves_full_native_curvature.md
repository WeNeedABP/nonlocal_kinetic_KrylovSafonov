# Capping broad-source acceleration preserves the full native curvature budget

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **CAC**. Status: auxiliary change-of-law theorem and exact
native-interface test; independent audit requested. Spatial UI remains open.

FCD's unrestricted Poisson likelihood transfers bounded errors by Hölder.
That is insufficient to transfer an unbounded integrated clipped-curvature
functional from only its first moment. Here acceleration is switched off after
a specified finite number of marked resets. RCA already supplied the bounded
likelihood mechanism; CAC applies it to FCD's dilated genuine source and checks
the complete native clipped-field ledger. The cap has vanishing probability
in the broad-source experiment, so the same Brownian weak limit survives.

## 1. Actual stopped likelihood and its cap probability

Use FCD's notation and one fixed physical interval \([0,T]\), \(T>0\).
After its fast-weight transform the marked reset has rate
\(a_R=a_*R^{-\sigma}\), receiving density \(\eta_R\), and desired
accelerated rate \(\lambda_R=a_*R^2\). Put
\[
 c_R=\lambda_R/a_R=R^{2+\sigma},\qquad
 K_R=\lceil2\lambda_RT\rceil,
 \tag{CAC1}
\]
for \(R\) large enough that \(\lambda_RT\ge1\). Let \(S_{K_R}\)
be the time of the \(K_R\)-th marked reset. Accelerate this channel only
before \(S_{K_R}\); afterward restore its original transformed rate
\(a_R\). The remaining physical channels never change.

Under the unaccelerated transformed law the density through time \(t\le T\)
is exactly
\[
 L_t^{\rm cap}
   =c_R^{N_{t\wedge S_{K_R}}}
     \exp[-a_R(c_R-1)(t\wedge S_{K_R})],
 \qquad 0<L_t^{\rm cap}\le A_R:=c_R^{K_R}.
 \tag{CAC2}
\]
This is the stopped counting exponential. Its bounded local martingale is a
true mean-one martingale, so it defines the indicated conservative path law.
All \(K_R\) marked events include either original or added origin; an
original event is not overlooked when deciding whether to switch off.
The law may be made Markov by adjoining the capped count. A physical-phase
posterior is not silently assigned a Markov property without that state.

The cap probability is the same under the capped and fully accelerated laws,
because they have the same dynamics until \(S_{K_R}\). Their reset clock
up to that time has constant rate \(\lambda_R\). The elementary Poisson
Chernoff bound gives
\[
 \mathbb P^{\rm cap}(S_{K_R}\le T)
 =\mathbb P^{\rm full}(S_{K_R}\le T)
 \le e^{-c_T R^2}.
 \tag{CAC3}
\]
For example \(\mathbb P(\operatorname{Pois}(\mu)\ge2\mu)
\le e^{-(2\log2-1)\mu}\). The two full path measures agree on the
complement of the cap event: their densities there have not yet been stopped.
Consequently their total-variation distance is at most \(e^{-c_TR^2}\)
in the supremum-over-events convention. No comparison of the different
postcap residual evolutions is required for this conclusion.

Thus FCD's fixed-clock tagged Brownian weak limit remains valid for the capped
family. Every finite law remains equivalent to the original fixed law; the
same fixed physical decoder, if available, is still retained.

## 2. Linear transfer of every nonnegative native functional

FCD6 bounds the preceding product-start fast-weight density by a fixed
\(C_T\), uniformly in \(R\). Hence for every specified nonnegative
measurable full-path functional \(F\), bounded or unbounded,
\[
 \boxed{\qquad
 \mathbb E^{\rm cap}F\le C_T A_R\mathbb E^{\rm old}F,
 \qquad \log A_R\le C_T R^2\log R.
 \qquad}
 \tag{CAC4}
\]
This is an expectation under the same path functional and true exit event.
It does not infer a higher moment of a curvature budget. If
\(R(D)^2\log R(D)=o(\log(1/D))\), then \(A_R=D^{-o(1)}\), so
\(A_RD\to0\) and \(A_R\sqrt D\to0\).

In particular, retain the CPB/CBRF/CFL stopped clipped field
\(F_t=f(t\wedge\tau,Z_{t\wedge\tau})\), with immutable bit \(I\),
its original continuous-variation decomposition \(dF=dM+dB^f\), and
the full receiving values in its jump and centered-curvature integrals.
Suppose its original ledger includes
\[
 \sup_{t\le T}\mathbb E|F_t-I|
 +\mathbb E\operatorname{TV}(B^f)
 +\mathbb E\int_0^{T\wedge\tau}\Gamma_q f\,dt
 +\mathbb E\int_0^{T\wedge\tau}\mathcal A_f\,dt
 +\mathbb P(\tau\le T)\le C D,
 \tag{CAC5}
\]
where
\(\Gamma_q f=\int|f(v+w)-f(v)|^2q\nu(dw)\) and
\(\mathcal A_f=\int|\delta_w^2f|\nu(dw)\).
Any separately paid \(\int|Tf|\) or raw-field work is another
nonnegative functional covered by CAC4. CAC5 is the explicit full native
input; it is not inferred from small Bayes risk alone.

The clipped-curvature term and original variation term in CAC5 transfer
linearly with factor \(C_TA_R\). The original stopped phase fidelity
transfers at every time, and the same original true exit has probability
at most \(C_TA_RD\). No cap event has been renamed as an original exit.

## 3. Full changed-field drift and jump bracket

The native ledger can also be stated for the field's actual new semimartingale.
The original weight is \(g_R(v)=R^{-\sigma}g(v/R)\). Uniformly in the
old state,
\[
 \Gamma_q g_R(v)\le C R^{-3\sigma}.
 \tag{CAC6}
\]
Indeed scale marks by \(R\); the amplitude contributes \(R^{-2\sigma}\)
and the stable measure another \(R^{-\sigma}\). The remaining integral
is bounded by \(C\int\min(|w|^2,1)\nu(dw)\).

Under the ground-state change, the added predictable drift of the stopped
clipped field is
\(\Gamma_q(g_R,f)/g_R\), before its actual exit. The formula follows
from the predictable jump covariation with the ground-state density; a
clipped field is allowed by its bounded semimartingale decomposition and
the square-integrable jump integrands. Retaining the endpoint factor
\(g_R(V_t)\) in the likelihood, Cauchy--Schwarz on the original
path/time/mark measure gives
\[
 \mathbb E^{g_R}\int_0^{T\wedge\tau}
       \frac{|\Gamma_q(g_R,f)|}{g_R(V_t)}dt
 \le\frac{C_T}{R^{-\sigma}a_0(R)}
       \left[\mathbb E^{\rm old}\int\Gamma_q g_Rdt\right]^{1/2}
       \left[\mathbb E^{\rm old}\int\Gamma_q fdt\right]^{1/2}
 \le C_T R^{-\sigma/2}\sqrt D.
 \tag{CAC7}
\]
This retains the full large-mark drift. It is not an assertion that the
transformed row is even.

The same endpoint cancellation pays the full transformed jump bracket:
\[
 \begin{aligned}
 \mathbb E^{g_R}\int\Gamma_{q^{g_R}}f\,dt
 &\le \frac{C_T\|g_R\|_\infty}{R^{-\sigma}a_0(R)}
                  \mathbb E^{\rm old}\int\Gamma_q f\,dt
 \le C_TD.
 \end{aligned}
 \tag{CAC8}
\]
The receiving factor is \(g_R(v+w)\), bounded by \(\|g_R\|_\infty\);
the initial normalizer cancels its scale. The cap's physical jump row is
at most \(c_R\) times this full transformed row, since only one genuine
subchannel is enlarged. Therefore
\[
 \mathbb E^{\rm cap}\int\Gamma_{\rm cap}f\,dt
                         \le C_T A_Rc_RD.
 \tag{CAC9}
\]
The actual exit jump is included in each bracket.

Choose the fixed amplitude of \(g\) small enough for CFL's full even
product/reflected channel too; stable homogeneity keeps that domination
uniform for \(g_R,r_R\). Define
\(m_R(t,x)=\int\eta_R(y)f(t,x,y)dy\).
The original CFL receiving-deficit identity has a uniform upper bound
\(CD\), while the initial product normalizer in the weight cancellation
is \(R^{-\sigma}a_0(R)\). Thus
\[
 \mathbb E^{g_R}\int_0^T|m_R(t,X_t)-I|dt
                  \le C_T R^\sigma D,
 \qquad
 \mathbb E^{\rm cap}\int_0^T|m_R(t,X_t)-I|dt
                  \le C_T A_RR^\sigma D.
 \tag{CAC10}
\]
The controlled exit contribution is absorbed since \(R\ge1\).
This factor \(R^\sigma\) must not be omitted when the source is dilated.

The extra accelerated finite-reset drift of \(f\) is, while active,
\((c_R-1)a_R(m_R-f)\). Its integrated absolute expectation is at most
\(C_T A_RR^{2+\sigma}D=C_T A_Rc_RD\), by CAC10 and phase fidelity.
Combining the old variation, CAC7, and this added drift gives the actual
capped-field bound
\[
 \boxed{\quad
 \mathbb E^{\rm cap}\operatorname{TV}(B^{f,\rm cap})
       \le C_T A_R\left[c_RD+R^{-\sigma/2}\sqrt D\right].
 \quad}
 \tag{CAC11}
\]
Consequently full clipped curvature, full actual jump bracket, drift
variation, and the specified spatial estimator error all vanish along any
sufficiently slow \(R(D)\to\infty\) with
\(R^2\log R=o(\log(1/D))\). This is a stronger native package than
FCD10's bounded-observable transfer. It is not spatial compactness.

## 4. Why these certificates still do not cross the archived trace scale

In a sharp-field family with \(D\asymp\alpha\), the spatial Hölder
modulus of \(m_R\) is inherited by averaging the same field against
\(\eta_R\). The nearest-level-set proof now gives only the certified
bound
\[
 R^{\rm cap}_\alpha(e^{-z})
       \le C\frac{A_RR^\sigma}{z}+Ce^{-3z/4},
       \qquad \alpha z\le1+\sigma,
 \tag{CAC12}
\]
with the prescribed native order retained. For instance a very slowly growing
\(R\), with \(R^2\log R=o(\log\log(1/\alpha))\), still permits a
vanishing fine risk at a polynomial copy \(r=\alpha^\beta\). This is a
valid amplified trace, not a scale-free trace after acceleration.

It does not close the old observed-mixing mechanism. At its polynomial
flight-scale observations \(r=R^{-k}\), one has only \(z=k\log R\).
The upper certificate in CAC12 cannot tend to zero there because its
coefficient \(A_RR^\sigma\) grows much faster than \(\log R\).
This is an incompatibility of the presently proved bounds, not a lower
bound on the true risk and not a no-go theorem for a sharper native identity.
Moreover FRF/FSD's precise quantitative comparator was proved for its own
untransformed even row and Gaussian receivers; its full estimate is not
silently assigned to the different FCD transformed law.

The extra information genuinely retained by CAC is the small full clipped
curvature and transport/variation work on a family whose weak limit mixes
on the physical clock. An actual UI theorem, or a same-prior estimate that
uses this stronger field package at the unresolved microscopic scales, is
still required. Neither velocity moment bounds nor weak Brownian convergence
alone supplies it. A varying native decoder still requires a strong limit or
uniform trace, as stated in FCD6.

## Exact source map

- FCD, `fixed_clock_dilated_source_and_fast_weight_diffusion.md`,
  frozen `f6bc228d23bce4e0fa99d8f04cefd983bed4ee21`.
- RCA, `research/legacy-root/notes/2026-10-26/reserved_channel_acceleration_20261026.md`,
  `a856f23463ec594e99d7432eb9ca954016c9c7cf`, read completely before
  reopening acceleration. Its first-event bounded likelihood is iterated
  exactly in CAC2; this mechanism is not claimed as new.
- CFL, `clipped_native_curvature_and_direct_linear_spatial_fidelity.md`,
  frozen `78b977763852b4f062973019e640907d09d831bd`, read completely,
  for the native full clipped curvature and exact even receiving identity.
  CAC6--11 rederive every change caused by scale and acceleration.
- CPB, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`, for the original fixed-strip
  stopped native ledger, with actual exit and overshoot retained.

Next executable action: audit the stopped likelihood and CAC7--11, then
test whether the paid actual full curvature gives a direct signed spatial
trace beyond CAC12. Do not replace that obligation by another weak diffusion
argument or a derivative estimate on an unrelated observation law.
