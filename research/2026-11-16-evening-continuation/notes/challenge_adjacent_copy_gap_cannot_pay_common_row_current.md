# An adjacent copy gap cannot replace the full hidden-information deficit

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **AIG26**, version 1.
Status: complete actual common-row initial-snapshot calibration;
independent audit requested.

RGC's posterior estimate uses the FULL latent-minus-observed information
deficit. This note proves that one cannot simply replace it by the gap
between two fixed positive copy amplitudes. A single fine physical mark
annulus transfers a very weakly observed high velocity mode into a low
mode. The physical current is linear in the tiny low mode, while the
adjacent-copy gap is quadratic in it.

The two populations evolve through the SAME smooth full original row.
There is also an exact kinetic X-only focal-observation realization:
start at \(X_0=0\) and observe \(X+\tau V+W_\tau\), with no velocity
coordinate separately observed. Kinetic transport cancels along the
true focal characteristic at this initial snapshot.
Both forward and reverse physical signs are recorded.

This is not a stationary full kinetic law, a fixed positive-age theorem,
or a native fixed-future near-bit family. It does not contradict a bound
using the full hidden-information deficit.

## 1. One uniformly balanced annular family

Fix \(0<\sigma<2\), and normalize the full even measure
\[
 \nu(dw)=c_\sigma|w|^{-1-\sigma}\,dw
\]
so the reference generator \(L_0\) on the \(2\pi\) circle satisfies
\(L_0\cos(kv)=-|k|^\sigma\cos(kv)\).

Choose two nonnegative nonzero even smooth bumps \(b_L,b_H\), with
compact supports in \(1<|z|<3/2\), such that every absolute value
in the first support is strictly smaller than every absolute value
in the second. For \(\kappa\in[1/2,1]\), let
\[
 I_j(\kappa)=\int b_j(z)(1-\cos(\kappa z))\,\nu(dz)>0,
 \qquad j=L,H.
\]
These integrals are bounded above and below by positive constants.
Choose one small \(c_b>0\), and put
\[
 b_\kappa(z)=c_b\left(\frac{b_L(z)}{I_L(\kappa)}
                    -\frac{b_H(z)}{I_H(\kappa)}\right),    \tag{AIG1}
\]
so \(\sup_\kappa\|b_\kappa\|_\infty\le1\).
The support is a fixed annulus and all fixed derivatives are uniformly
bounded. By construction,
\[
 \int b_\kappa(z)(1-\cos(\kappa z))\,\nu(dz)=0.             \tag{AIG2}
\]

There is a UNIFORM negative second moment:
\[
 \int z^2b_\kappa(z)\,\nu(dz)\le-c_2<0.                   \tag{AIG3}
\]
Indeed \(z^2/(1-\cos(\kappa z))\) is strictly increasing in
\(|z|\in(1,3/2)\), uniformly across the separated compact supports
and \(\kappa\in[1/2,1]\). To check monotonicity, write it as
\((2/\kappa^2)[s/\sin s]^2\), \(s=\kappa|z|/2\in(0,3/4)\).
The derivative of \(s/\sin s\) is positive because
\(\sin s-s\cos s>0\). The two normalized integrals in AIG3 are
weighted averages of this strictly ordered ratio. Compactness
gives the uniform gap.

For an integer \(M\ge4\), set
\[
 \kappa_M=1-1/M,\qquad b_M=b_{\kappa_M},\qquad
 \ell_M(\xi)=\int b_M(z)(\cos(\xi z)-1)\,\nu(dz).
\]
Uniform Taylor expansion on the fixed annulus gives
\[
 cM^{-2}\le\ell_M(1/M)\le CM^{-2},\qquad
 |\ell_M(1)|\le C/M,\qquad
 \ell_M(\kappa_M)=0.                                     \tag{AIG4}
\]
The first uses AIG3; the second uses the last equality and a uniform
first derivative bound in \(\xi\). No limiting nonsmooth mark profile
is used.

## 2. The same actual original row and stationary velocity base

Fix \(a_0>\delta>0\). Define the full physical row
\[
 q_M(v,w)=a_0+\delta b_M(Mw)\cos((M-1)v).                  \tag{AIG5}
\]
For every M it is even in w, smooth in the base variable and every
nonzero mark, and
\[
 a_0-\delta\le q_M(v,w)\le a_0+\delta                       \tag{AIG6}
\]
on the COMPLETE mark space. Outside one annulus of radii comparable
to \(1/M\), it is exactly \(a_0\).

Each finite stage is an actual stable process with a finite-mark
perturbation. For a direct positive construction, take a smooth
even annular cutoff \(\chi_M\ge|b_M(M\cdot)|\), with \(0\le\chi_M\le1\).
Use the state-independent baseline \(a_0-\delta\chi_M(w)\), which
retains the lower stable bound, and the nonnegative finite channel
\(\delta[\chi_M(w)+b_M(Mw)\cos((M-1)v)]\).
Its physical rate is finite for each M. This interlacing keeps every
small and large jump. The fixed-stage smooth semigroup and generator
identities follow from the same bounded finite-channel perturbation
argument as in FMP/SMT.

Let \(\mu\) be normalized Haar on the velocity circle. It is EXACTLY
stationary for this row. The only possible nonconstant adjoint action
on a constant density has frequency \(M-1\), and its coefficient is
proportional to
\[
 M^\sigma\int b_M(z)[\cos(\kappa_Mz)-1]\,\nu(dz)=0
\]
by AIG2. Bounded finite-channel Duhamel uniqueness upgrades this
direct adjoint calculation to actual stationarity of the velocity
phase law. No full kinetic stationary-law claim is made.

## 3. Two actual initial populations and a common positive blur

Fix
\[
 0<\theta_0<\theta_1,\qquad B=1/4,\qquad
 A_M=\exp(-\theta_0M^\sigma).
\]
For either sign \(\varepsilon\in\{-1,+1\}\), define the probability
\[
 \nu_M^\varepsilon=r_M^\varepsilon\mu,\qquad
 r_M^\varepsilon(v)=1+\varepsilon A_M\cos v+B\cos(Mv).
                                                                  \tag{AIG7}
\]
For all sufficiently large M, \(1/2\le r_M^\varepsilon\le3/2\).
Both \(\mu\) and \(\nu_M^\varepsilon\) evolve through the SAME row AIG5.

Use the common symmetric stable heat observation
\(K_\theta=\exp(\theta L_0)\). Its multiplier is
\(\exp(-\theta|k|^\sigma)\). The base observed density, relative to
Haar, is one. The second observed relative density is exactly
\[
 \bar r_{\theta,M}^\varepsilon
 =1+\varepsilon A_Me^{-\theta}\cos v
                   +Be^{-\theta M^\sigma}\cos(Mv).        \tag{AIG8}
\]
Its relative-square value is
\[
 H_{\theta,M}
 =1+\tfrac12 A_M^2e^{-2\theta}
                 +\tfrac12B^2e^{-2\theta M^\sigma}.        \tag{AIG9}
\]
It is independent of the sign \(\varepsilon\).

The adjacent-copy gap satisfies
\[
 \Delta_M:=H_{\theta_0,M}-H_{\theta_1,M}
 \asymp A_M^2=\exp(-2\theta_0M^\sigma).                    \tag{AIG10}
\]
For the upper bound use
\(e^{-2\theta_0M^\sigma}=A_M^2\).
For the lower bound retain the nonzero fixed difference
\(e^{-2\theta_0}-e^{-2\theta_1}\) multiplying \(A_M^2/2\).
Thus both constants are fixed independently of M.

In contrast, the FULL latent-minus-observed deficit is
\[
 H_{\rm full,M}-H_{\theta_1,M}
 =\tfrac12 A_M^2(1-e^{-2\theta_1})
       +\tfrac12 B^2(1-e^{-2\theta_1M^\sigma})
 \longrightarrow B^2/2>0.                                \tag{AIG11}
\]
AIG10 and AIG11 are different quantities. The construction does not
make the full hidden deficit small.

## 4. Exact physical collision current and both signs

At the initial physical time, let \(\mathcal C_{\theta,M}^{\rm fwd}\)
be the FORWARD collision derivative of the observed relative square,
with \(K_\theta\) held fixed. The base is stationary.
The backward generator on the two test modes gives
\[
 L_{q_M}\cos v
 =-a_0\cos v+\tfrac{\delta}{2}M^\sigma\ell_M(1/M)
          [\cos(Mv)+\cos((M-2)v)],
\]
\[
 L_{q_M}\cos(Mv)
 =-a_0M^\sigma\cos(Mv)+\tfrac{\delta}{2}M^\sigma\ell_M(1)
          [\cos v+\cos((2M-1)v)].                         \tag{AIG12}
\]
Consequently the forward derivatives of the density's initial
frequencies 1 and M are
\[
 r'_1=-a_0\varepsilon A_M
           +\tfrac{\delta}{2}M^\sigma\ell_M(1/M)B,\qquad
 r'_M=-a_0M^\sigma B
           +\tfrac{\delta}{2}M^\sigma\ell_M(1)\varepsilon A_M.
\]
Other newly created modes are orthogonal to the current observed
density in the square derivative. Thus the EXACT current is
\[
 \begin{split}
 \mathcal C_{\theta,M}^{\rm fwd}
 ={}&-a_0A_M^2e^{-2\theta}
      -a_0M^\sigma B^2e^{-2\theta M^\sigma}\\
 &+\varepsilon\,\frac{\delta}{2}M^\sigma A_MB
       [\ell_M(1/M)e^{-2\theta}
                  +\ell_M(1)e^{-2\theta M^\sigma}].
 \end{split}                                             \tag{AIG13}
\]
No covariance or generator coefficient is replaced by its sign.

At \(\theta=\theta_1\), AIG4 implies
\[
 \mathcal C_{\theta_1,M}^{\rm fwd}
       =\varepsilon\,c_M M^{\sigma-2}A_M
                    +o(M^{\sigma-2}A_M),                 \tag{AIG14}
\]
where \(0<c_*\le c_M\le C_*\).
The negative low-mode term is smaller because
\(A_M/M^{\sigma-2}\to0\).
The high-mode terms are smaller because
\[
 M^k e^{-(2\theta_1-\theta_0)M^\sigma}\to0
\]
for every fixed power k. These estimates hold for every fixed
\(0<\sigma<2\).

In particular \(\varepsilon=+1\) gives a positive forward current,
while \(\varepsilon=-1\) gives a negative forward current.
On a REVERSED physical/focal characteristic the physical term is
\(\mathcal C^{\rm rev}=-\mathcal C^{\rm fwd}\).
For the minus-sign family,
\[
 \mathcal C_{\theta_1,M}^{\rm rev}
       \ge cM^{\sigma-2}A_M>0,\qquad
 \frac{\mathcal C_{\theta_1,M}^{\rm rev}}{\Delta_M}
       \ge cM^{\sigma-2}e^{\theta_0M^\sigma}\to\infty.      \tag{AIG15}
\]
Thus a fixed constant times the adjacent-amplitude gap cannot bound
even this adverse reverse current. Choosing the plus sign gives the
corresponding failure for an upper bound on the forward current.

An unshifted observed stable square is only
\[
 \int\!\int|\Delta_w\bar r_{\theta_1,M}|^2
                          \,\nu(dw)\,\mu(dv)
 =A_M^2e^{-2\theta_1}
       +M^\sigma B^2e^{-2\theta_1M^\sigma},                \tag{AIG16}
\]
up to the fixed convention for the carré factor. Its size is
\(o(M^{\sigma-2}A_M)\). Retaining a fixed multiple of this
negative dissipation cannot repair an adjacent-gap replacement.
The actual row's analogous square is bounded by its fixed upper
bound times AIG16.

## 5. Exact kinetic X-only focal realization

This is not merely an observation of the velocity coordinate.
Take the actual real kinetic process
\[
 dX_t=V_t\,dt,\qquad V\text{ has original row }q_M,
 \qquad X_0=0.
\]
Choose a nonnegative smooth compact real density \(p_H(v)\) whose
\(2\pi\)-periodization is \(1/(2\pi)\). For example, convolve the
uniform density on one period with a compact smooth probability.
The second real initial density is \(r_M^\varepsilon(v)p_H(v)\).
It has total mass one because its periodization is AIG7.
The two actual phase populations therefore have the same point
\(X_0=0\), the same full real row, and the two specified wrapped
velocity laws. Their future X laws are not declared stationary.

Fix a positive focal age \(\tau_0\).
For auxiliary amplitude \(\theta\), let \(S^\theta\) be an independent
full symmetric stable process with generator
\[
 a_{\rm cp}(\theta)L_0,\qquad
 a_{\rm cp}(\theta)=(1+\sigma)\theta/\tau_0,
\]
and put \(W_\tau^\theta=\int_0^\tau s\,dS_s^\theta\).
At the initial snapshot observe ONLY
\[
 O_\theta=
 \left(\frac{X_0+\tau_0V_0+W_{\tau_0}^\theta}{\tau_0}\right)
                                                   \bmod 2\pi . \tag{AIG17}
\]
The copy characteristic function is
\[
 E e^{ikW_{\tau_0}^\theta/\tau_0}
 =\exp\!\left[-a_{\rm cp}(\theta)|k|^\sigma
                 \int_0^{\tau_0}(s/\tau_0)^\sigma ds\right]
 =e^{-\theta|k|^\sigma}.
\]
Thus AIG17 gives EXACTLY the same common kernel \(K_\theta\) in
AIG8--15. No velocity coordinate is additionally observed.

Along the true focal characteristic \(t+\tau=\tau_0\), keep the
normalization \(\tau_0\) fixed and use
\[
 (X_t+\tau V_t+W_\tau^\theta)/\tau_0.
\]
The physical transport \(dX_t=V_tdt\) cancels the derivative
\(d\tau/dt=-1\) of the focal term. At \(t=0,\tau=\tau_0\),
a physical velocity jump w shifts the observation by exactly w.
The isolated physical current is therefore AIG13, with the reverse
sign in AIG15.

The independent copy contributes its OWN term on the reverse
characteristic. At the snapshot its exact relative-square derivative is
\[
 -\frac{(1+\sigma)\theta}{\tau_0}
  [A_M^2e^{-2\theta}
       +M^\sigma B^2e^{-2\theta M^\sigma}].               \tag{AIG18}
\]
This term is negative and is also
\(o(M^{\sigma-2}A_M)\) at \(\theta_1\).
Hence the minus-sign adverse reverse current is not canceled by
the actual copy term. The characteristic derivative at the initial
physical boundary is understood from the available forward physical
side, with the corresponding one-sided reverse derivative.
No fixed positive-age lower bound or stationary full kinetic
realization is asserted.

## 6. An actual immutable binary tag is available, but not native fidelity

There is a same-unweighted-parent binary formulation.
Under the uncolored initial law \(\mu\), choose
\[
 P(I=1\mid V_0=v)=\frac{1+A_M\cos v+B\cos(Mv)}2 .
\]
The two initial conditional velocity laws are
\((1\pm[A_M\cos v+B\cos(Mv)])\mu\), with equal color masses.
The immutable tag does not alter the common row AIG5.
Under the X-only observation AIG17, its Brier risk is exactly
\[
 \mathcal B_{\theta,M}
  =\frac12-\frac14H_{\theta,M}
  =\frac14-\frac18[A_M^2e^{-2\theta}
                         +B^2e^{-2\theta M^\sigma}].       \tag{AIG19}
\]
Its adjacent-copy increase is \(\Delta_M/4\).

For this plus-sign color-1 density, AIG14 gives a NEGATIVE reverse
relative-square physical current, hence a POSITIVE reverse Brier
physical current of size at least \(cM^{\sigma-2}A_M\).
The Brier copy term is the opposite of one quarter of AIG18 and
is smaller. Thus the same adjacent-gap failure is present in the
binary risk, with its correct sign.

This tag has NO near-bit native future reward attached to it.
The initial conditional probabilities stay away from zero and one,
and its fine Bayes risk does not vanish. The color-specific initial
velocity laws are also not the common Student receiver required by
the genuine native first-product cohort. Consequently this
construction does not disprove a proposed estimate that additionally
uses those actual native premises.

It does show that an estimate based only on a common row, an actual
two-color prior, a positive kinetic copy floor and an adjacent
information gap is false. The full latent-bit information deficit
remains of fixed positive size, consistently with AIG11.

## 7. What remains valid and exact provenance

RGC26's sharp FULL-gap inequality and any later complete stable
bound using that full deficit are not contradicted. Here the full
deficit stays bounded below while the adjacent one is exponentially
small. The countercalibration isolates only the suggested
telescoping replacement.

All physical rows have the same fixed contrast, including arbitrarily
small but positive fixed \(\delta/a_0\). Every model is finite-head
and smooth in its base variables, with all physical tails retained.
The claim is an exact initial-snapshot current calculation on actual
laws. It is not a classical solution counterfamily for the target.

Relevant sources and distinction:

- RGC26 v1,
  \`fourier_common_kernel_posterior_renyi_gap_and_mark_cost.md\`,
  **5e4bb67488e2cd36187ecfe573ed54564cb0def0**:
  common-prior posterior gap and finite-channel current. Its full
  hidden-information deficit is the quantity distinguished here.
- SMT, **d89d9d3fd760f6ad426570d90a2baad3838e5df0**, and MPT26 v2:
  balanced annular actual rows and the different failure of a
  positive markwise coefficient-potential telescope.
  AIG uses a varying balanced frequency \(M-1\), TWO actual
  populations and a high-to-low transfer; it does not claim the
  inherited balanced-row stationarity mechanism as new.
- The stable Fourier eigenvalue, finite-channel positive construction,
  stationarity, mode transfer, copy characteristic function and
  both physical current signs are proved explicitly above.

The author derived the adjacent-information-gap test and its exact
Fourier transfer. The parent requested and supplied the X-only focal
realization and the binary interpretation; both are reconstructed here.
The full scalar tail/collision construction is unchanged by that
observation choice. A separate-agent audit is requested.

