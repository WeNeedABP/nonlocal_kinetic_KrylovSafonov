# A freely transported fixed velocity observation has a paid native fine face

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: TFV.
Status: **written exact observation and fine-face ledger; independent audit requested**.

Fixing the initial velocity observation and transporting it with the
reflected kinetic kernel removes the separate Student scale and transport
commutators. The nonzero fine observation is paid by a genuine fixed
physical source on the original common law. Its canonical-posterior risk
has an averaged \(O(D)\) fine face; no derivative of the continuous native
field is needed.

The coarse velocity noise does not give a uniform pure-velocity score at
its fixed scale after shearing. That limitation is proved in Section 6.
No upper bound for the remaining complete signed current is claimed.

## 1. One fixed source and the reflected kernel

Use one unchanged actual common Hunt family with pointwise row
\[
0<\lambda_q\le q(t,z,w)\le\Lambda_q,\qquad q(t,z,w)=q(t,z,-w),
\]
immutable initial label \(I\), and ordinary posterior \(B_t\). Put
\(\rho(t)=\mathbb E(I-B_t)^2\), and retain its native bound
\(\sup_{t\le3}\rho(t)\le C D\). Construct the family on a strictly larger
finite strip for all OPRT/OPS trace uses.

Fix a probability density \(r_H\) on velocity with a fixed scale \(H>0\),
independent of the native index and the observation age. Assume it is
even and
\[
r_H(w)\le C_rH^\sigma|w|^{-d-\sigma}.
\tag{TFV1}
\]
The Student \(p_H^+\) from OSW is an admissible choice. Choose
\[
f_H=c_rH^{-\sigma}>0,\qquad
c_rC_r\le\lambda_q/2,
\]
and mark this genuine channel inside the actual row:
\[
q=k_H+f_Hr_H/\nu,\qquad
\lambda_q/2\le k_H\le\Lambda_q,\quad
\nu(dw)=|w|^{-d-\sigma}dw.
\tag{TFV2}
\]
Here \(k_H\) is independent of the copy age. The marking changes no path,
and its physical receivers are the true states \(Z_t=Z_{t-}+(0,w)\).

Choose a fixed additive copy amplitude \(0<A<\lambda_q/2\). Let \(g_\tau\)
be SFC's genuine reflected kinetic stable kernel, with characteristic
function
\[
\widehat g_\tau(\xi,\eta)
=\exp\!\left[-A c_{d,\sigma}\int_0^\tau
                     |\eta-r\xi|^\sigma dr\right].
\]
Define \(D_{-\tau}w=(-\tau w,w)\), and use the observation kernel
\[
k_\tau^{\rm obs}
=g_\tau*(D_{-\tau})_\# r_H,\qquad \tau>0.
\tag{TFV3}
\]
It is a probability kernel, smooth and strictly positive at every positive
age. Only the terminal noisy phase is observed; the coarse velocity noise
and the stable-copy path are not revealed.

Its characteristic function is exactly
\[
\widehat k_\tau^{\rm obs}(\xi,\eta)
=\widehat g_\tau(\xi,\eta)\,
                    \widehat r_H(\eta-\tau\xi).
\tag{TFV4}
\]
Consequently
\[
(\partial_\tau-v\cdot\nabla_x)k_\tau^{\rm obs}
=A L_\nu k_\tau^{\rm obs},
\tag{TFV5}
\]
with initial law \(\delta_0(dx)r_H(v)dv\).
Indeed applying \(\partial_\tau+\xi\cdot\nabla_\eta\) to TFV4 cancels
the derivative of the coarse factor and gives
\(-A c_{d,\sigma}|\eta|^\sigma\widehat k_\tau^{\rm obs}\).
Thus the changing shear has been differentiated exactly.

## 2. Exact binary-risk equation on the unchanged law

For the ordinary colored phase measures \(\mu_t^i\), set
\[
P_i(t,\tau)=\mu_t^i*k_\tau^{\rm obs},\qquad
P=P_0+P_1,\qquad u=P_1/P,\qquad
r^I(t,\tau)=\mathbb E\operatorname{Var}(I\mid O_{t,\tau}).
\tag{TFV6}
\]
The common convolution is independent of the physical history.
At fixed \((t,\tau)\), retain the actual attached residual row in
\[
\bar k_H(o,w)=\mathbb E[k_H(t,Z_t,w)\mid O=o],\quad
c_H(o,w)=\operatorname{Cov}(I,k_H(t,Z_t,w)\mid O=o).
\]
Define its full residual current
\[
\mathcal T_H(t,\tau)
=\int P(do)\int\nu(dw)
 \left[2c_H(o,w)\Delta_wu(o)
       -(\bar k_H(o,w)-A)(\Delta_wu(o))^2\right].
\tag{TFV7}
\]
All increments here are pure velocity increments of the observed phase,
and all receiving tails remain. The linear increment term is understood
in the increment-even paired sense (or as the limit of symmetric mark
cutoffs); it is not asserted to be absolutely integrable before pairing
when \(\sigma\ge1\). Positive-floor second-score bounds make the paired
current integrable, and the quadratic term is absolutely integrable.

The colored forward equation, TFV5, and the convolution identity
\[
(v\mu)*k+\mu*(vk)=v(\mu*k)
\]
give
\[
(\partial_t-\partial_\tau+v\cdot\nabla_x)P_i
=(\text{observed actual colored collision action})-A L_\nu P_i.
\tag{TFV8}
\]
There is no additional coarse-noise transport term or scale derivative.
On the diagonal \(t=L-\tau\), the binary perspective identity therefore
gives the exact positive-floor balance
\[
d_\tau r_L^I
=\mathcal T_{H,L}\,d\tau
 -f_H\mathcal D_{r_H}(P_L)\,d\tau,
\tag{TFV9}
\]
where
\[
\mathcal D_{r_H}(P)=\int P(do)\int r_H(w)
                   |u(o+(0,w))-u(o)|^2dw.
\]
The sign is negative in backward physical time. This is the genuine
source of TFV2; it is not the oblique initial-noise law
\((D_{-\tau})_\#r_H\) declared to be a physical source.

These are the SFC positive-floor perspective calculations for a kernel
satisfying the exact same reflected equation. For spatial-flux bookkeeping,
one may conjugate the diagonal equation by the determinant-one kinetic
shear to remove \(v\cdot\nabla_x\) before integrating the perspective.
Risk is invariant under that shear. Thus no first absolute velocity
moment is introduced merely to delete a global transport boundary.
Any later physical-time/copy-time rectangle still retains all four faces.

## 3. Canonical posterior field and its exact information measure

Let
\[
r^B(t,\tau)=\mathbb E\operatorname{Var}(B_t\mid O_{t,\tau}).
\]
As in CBL, conditional orthogonality gives
\[
u=\mathbb E[B_t\mid O],\qquad r^I=r^B+\rho(t).
\tag{TFV10}
\]
The pointwise state-row premise also gives equality of the full frozen
currents for \(I\) and \(B_t\). Let \(\kappa_L\) be the positive pullback of
\(d\rho\) under \(t=L-\tau\). Subtracting TFV10 from TFV9 yields
\[
\boxed{\quad
d_\tau r_L^B
=\mathcal T_{H,L}\,d\tau
 -f_H\mathcal D_{r_H}(P_L)\,d\tau+\kappa_L.
\quad}
\tag{TFV11}
\]
This is an exact distributional BV identity. It does not assert a forward
semimartingale decomposition for \(b(t,Z_t)\).

Use the same one-sided conventions as CBL: a physical jump of \(\rho\)
becomes a positive copy-time jump of \(r^B\), and is paid by \(\kappa_L\).
On the diagonal strip,
\[
\kappa_L((0,\tau_c))\le\rho(L)-\rho(L-\tau_c)\le C D.
\tag{TFV12}
\]
The risk and current remain those of the same original law.

## 4. The nonzero fine observation is paid by an actual source

At a fixed terminal physical time \(L\), couple the independent coarse
noise by one \(W\sim r_H\). As \(\tau\downarrow0\),
\[
Z_{L-\tau}+N_\tau+D_{-\tau}W
\longrightarrow Z_L+(0,W)
\quad\hbox{in probability}.
\tag{TFV13}
\]
Here \(N_\tau\sim g_\tau\to0\), and stable bounded characteristics exclude
a jump of \(Z\) at the fixed deterministic \(L\).

Let \(\beta_{L,H}\) be the true posterior under the tagged birth measure
\(\mu_Lr_H\). Approximate it in \(L^2(\mu_Lr_H)\) by a bounded continuous
phase function, clipped to \([0,1]\), and use it as an estimator in
TFV13. This gives the needed upper bound
\[
\limsup_{\tau\downarrow0}r_L^I(\tau)
\le r(\mu_Lr_H).
\tag{TFV14}
\]
No equality or lower semicontinuity of Bayes risk under weak convergence
is asserted. A vanishing observed spatial displacement can retain
information about the coarse noise; weak convergence of observations
alone would not justify such an equality.

Since \(\rho(L-\tau)\to\rho(L-)\), TFV10 implies
\[
\limsup_{\tau\downarrow0}r_L^B(\tau)
\le D_{r_H}(\mu_L)+\rho(L)-\rho(L-),
\tag{TFV15}
\]
where \(D_{r_H}(\mu_L)=r(\mu_Lr_H)-\rho(L)\ge0\) is the physical
birth Bayes gap.

OPRT, or its true-birth-gap corollary, applies to the fixed genuine
source TFV2 on \([2,3]\):
\[
f_H\int_2^3D_{r_H}(\mu_t)\,dt
\le f_H\int_2^3E_{r_H}^{\rm phys}(t)\,dt
\le\rho(3)-\rho(2).
\tag{TFV16}
\]
Its ordinary posterior is evaluated at receivers only through the
canonical trace. Neither a birth posterior nor a copied score is
substituted for that trace.

The information jumps in TFV15 occur for at most countably many \(L\).
All binary risks are bounded. Reverse Fatou thus proves
\[
\boxed{\quad
\limsup_{\tau\downarrow0}\int_2^3r_L^B(\tau)dL
\le f_H^{-1}[\rho(3)-\rho(2)]
\le C H^\sigma D.
\quad}
\tag{TFV17}
\]
Likewise the immutable-tag fine face is at most
\(C D+C H^\sigma D\). The scale \(H\) is fixed before the native limit.

No quantitative rate in \(\tau\) follows from this estimator argument.
The fine floor is selected after the fixed native law; in particular
TFV17 supplies no polynomial lower bound for that floor.

### True-exit use of the classical prelimit

On CPB's classical prelimit common law, use the un-stopped continuation
\(Q_j\) for TFV1--17. Its physical posterior risk is bounded using the
phase estimator from CPB12, including the true exit probability.
The fixed source must remain a genuine source of this un-stopped law;
stopping its flags at the exit would make its incoming rate state
dependent and would change the independent-channel identity.

Thus \(D\) in TFV17 is replaced by CPB's explicit
\(D_j=C D_\alpha(T)+C\alpha^2+o_j(1)+P(\tau_j\le T)\).
All true exits are retained. No classical derivative is evaluated on
a copied receiver, and no derivative of the ancient limit is required.

## 5. Coarse face, source alignment and the remaining forced current

At a fixed positive \(\tau_c\), the genuine \(g_{\tau_c}\) observation
has the structural binary-risk floor from the original tag masses and
uniform phase moments. The additional independent oblique coarse noise
can only increase that risk. Subtracting \(\rho\le C D\) gives a uniform
positive coarse floor for \(r^B\) when \(D\) is small.

For \(D=O(\alpha)\), take \(\eta=\alpha^\theta\), \(0<\theta<1\), and
choose a fine floor after the law so that
\[
\int_2^3r_L^B(\tau_0)dL
\le C H^\sigma D+\eta^2.
\]
The continuous BV logarithmic chain rule and its concave positive-jump
inequality applied to TFV11 give
\[
\begin{aligned}
\int_2^3\int_{\tau_0}^{\tau_c}
 \frac{\mathcal T_{H,L}}{r_L^B+\eta}\,d\tau\,dL
\ge{}&\theta\log(1/\alpha)-C_H
 -C_H D/\eta-o(1)\\
&+f_H\int_2^3\int_{\tau_0}^{\tau_c}
 \frac{\mathcal D_{r_H}(P_L)}{r_L^B+\eta}\,d\tau\,dL.
\end{aligned}
\tag{TFV18}
\]
Here the only physical BV debit is \(\kappa_L\); the fine logarithmic
error is \(O(H^\sigma D/\eta+\eta)\). There is no separate changing
Student-scale or Pearson transport debit.

SAP applies to the genuine pure-velocity source \(r_H\) and the common
phase convolution \(k_\tau^{\rm obs}\), which commute. It therefore
aligns the ordinary copied-source refit with the retained square in
TFV18, subject to its exact coefficient budget. It does not align an
arbitrary colored analytic receiving channel with this source.

The new interface is a simpler exact source/current ledger with a paid
nonzero native fine face. TFV18 remains a forced signed-current lower
bound, not its missing upper bound.

## 6. Why the fixed coarse noise does not give fixed-scale velocity scores

The sheared coarse noise cancels under the linear projection
\[
\ell_\tau(x,v)=v+x/\tau.
\]
Indeed \(\ell_\tau D_{-\tau}w=0\). Applying this projection to the stable
Lévy measure of \(g_\tau\) gives
\[
A\int_0^\tau(1-r/\tau)^\sigma dr\,\nu
=\frac{A\tau}{\sigma+1}\nu.
\tag{TFV19}
\]
Thus the projected noise under \(k_\tau^{\rm obs}\) is exactly an
isotropic stable law of scale comparable with \(\tau^{1/\sigma}\),
independent of the fixed \(H\).

If a uniform bound
\[
|\nabla_vk_\tau^{\rm obs}|\le C H^{-1}k_\tau^{\rm obs}
\]
held as \(\tau\downarrow0\), integration in \(x\) after the substitution
\(v=y-x/\tau\) would give the same logarithmic-gradient bound for that
projected stable density \(m_\tau(y)\). Such a probability density has
\(m_\tau(0)\le C' H^{-d}\): integrate its lower bound
\(m_\tau(y)\ge m_\tau(0)e^{-CH^{-1}|y|}\).
But TFV19 gives
\(m_\tau(0)=c\tau^{-d/\sigma}\), a contradiction.

The inherited genuine-copy score bounds at scale \(\tau^{1/\sigma}\)
do survive convolution with the oblique coarse law. They still give
the critical \(C/\tau\) generic positive-current estimate, and SMC
can still pay a sufficiently small actual mark region. Section 6 is
a score obstruction only, not a proof that the complete signed
current has divergent integral.

## 7. Provenance and continuation

The freely transported coarse velocity observation already appears in
KJC, `research/2026-11-05-native-overlap/notes/krylov_jump_fixed_coarse_observation_bound.md`,
blob `d04166987096e25f7355897635a806a557d066f1`. That note proves a
summable Gaussian covariance telescope for its particular KJN family
using smooth density and exact shell amplitudes. No unrestricted
estimate from that restricted calculation is imported here.

Exact other inputs:

- SFC, `research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`: reflected stable kernel, actual directed balance and positive-floor score inputs.
- OPRT v2, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`: actual source-energy and receiving trace.
- SAP, blob `2a1240c7a9b77a5a73c8a37586c2bc178ee65ba1`: same-source prior alignment and immutable-tag fine estimator.
- CBL, blob `aba9b1e91c041af40fa15b92a496f8c5bbc3548f`: canonical posterior risk subtraction and information-jump conventions.
- CPB v2, blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`: original classical prelimit, common un-stopped continuation, and retained true-exit error.

The next executable step is a same-law signed estimate for
\(\mathcal T_H\), or a physical-time use of the oblique score structure.
The native fine face and the exact observation equation are now explicit;
the complete target is not resolved.
