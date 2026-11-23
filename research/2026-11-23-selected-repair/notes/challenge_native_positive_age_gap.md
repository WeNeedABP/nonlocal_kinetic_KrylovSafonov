# The actual native gauge stays positive at every fixed positive age

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **NPG37**.
Status: **proved auxiliary native-law lower bound; independent audit requested**. It locates a possible first zero but does not bound the selected current or close the target.

## 1. Purpose and precise conclusion

RBD37's rare-birth finite-state diagnostic has its adverse shifted crossing at a fixed positive observer age. That feature cannot occur on the actual native RTO family as `H/R` tends to infinity. The actual own-cohort source bounds, fixed-horizon stable phase tightness, and the prescribed Gaussian observer give the additional lower bound

\[
 \widehat{\overline F}_{H,R}(t,T)
 \ge c\exp\{-C(T-t)^{-m}\}-C'R/H,
 \qquad m=2+2/\sigma,
 \tag{N1}
\]

uniformly in the actual feedback, native classical stage, H and R in the inherited regime. All constants may depend on the fixed structural and construction parameters. The native own entrance errors are chosen bounded by one, as permitted by the original stage order.

Consequently, at a zero with age `tau_*=T-t_*`, and with `L=H/R` sufficiently large,

\[
 \tau_*\le C[\log L]^{-1/m}.
 \tag{N2}
\]

This is an **upper** bound on the age of any zero. It is not a lower bound and does not improve GRC's inverse-age debit by itself. In particular it does not establish a sublinear R loss. It isolates a genuine native/observer distinction absent from the finite-state example.

## 2. Exact fixed-law inputs

Use the complete DCC35 source and matched audit, blobs `5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6` and `971f57c4998fad5e06cdca9f182b39d5b36fb543`, and RTO35 source/audit `b892602da21bb595d11a16dc13a3cc885e57455c` / `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`. The complete PGC35 source/audit `d51f6af0382a6a33828fdc439d07c9addbe04fd8` / `80b91d9b118cb35215c0cd1029a93376a3f517d7` and CFC35 source `9b4d41fb047eb8281481c3d0de39505b6f4ad87a` were also read.

All these sources are in `research/2026-11-22-rigorous-transfer/`. The sharp native unit-anchor normalization and exact own births are STF/ZBU's inherited inputs; no stronger time modulus is used below.

Fix one RTO law after its finite choices. It has a deterministic common feedback q with full velocity kernel

\[
 a\le q(t,z,w)=q(t,z,-w)\le b,
 \qquad \nu(dw)=|w|^{-d-\sigma}dw,
 \tag{N3}
\]

and physical transport `dX=Vdt`. The law remains conservative with every receiving jump. Write its two conditional entrance-cohort laws as `mu_t^0,mu_t^1`, each of mass one, and its pooled law as `mu_t=(mu_t^0+mu_t^1)/2`.

These are conditional distributions under the **same already fixed feedback**; no new optimization or row is selected for a cohort. The initial anchors lie in one structural compact set after the common native translation/Galilean normalization.

The original caps satisfy `0<=f_i<=H`, `max(f_0,f_1)=H`, and

\[
 (Y+L_q)f_i+\delta_{\rm src}J_i\le C(t)+\eta.
 \tag{N4}
\]

On the fixed horizon `[0,S]`, the source allowance and the buffer

\[
 b(t)=\int_t^S[C(u)+2\eta]du
\]

are structurally bounded. Full Dynkin on the own cohort gives

\[
 \sup_{0\le t\le S}\int f_i(t,z)\,\mu_t^i(dz)\le M_0,
 \tag{N5}
\]

with a fixed M_0 after making each own entrance at most one. This is an **own-cohort** application; no small bound for a wrong initial height H is claimed.

## 3. Uniform phase tightness on the unchanged stable law

Choose `0<p<min(1,sigma)`. There is a fixed bound

\[
 \sup_i\mathbb E^i\sup_{0\le t\le S}
                  (|X_t|^p+|V_t|^p)\le C_p.
 \tag{N6}
\]

Here is a direct full-row justification. Split the velocity jumps at size one. The compensated small-jump martingale has expected quadratic variation at most

\[
 bS\int_{|w|\le1}|w|^2\nu(dw)<\infty.
\]

Its maximal p moment follows from the L2 martingale maximal inequality and Jensen. The large-jump path has p power of its supremum bounded by the sum of the p powers of its jumps, because `p<=1`; the expected sum is at most

\[
 bS\int_{|w|>1}|w|^p\nu(dw)<\infty.
\]

Evenness gives zero symmetric-truncation drift. This argument uses the actual predictable compensator and does not require independent increments of the state-dependent law. Finally `X_t=X_0+int_0^t V_u du` gives the position bound using the velocity path supremum. No first velocity moment is inserted when `sigma<=1`.

Thus a fixed K can be chosen so that each cohort lies in the phase ball `|z|<=K` with probability at least 3/4 at every admitted calendar time. Increasing constants only changes K, not its dependence on H,R or the stage.

## 4. Two separated feature populations at every calendar time

Choose a fixed height cutoff `M=4M_0`, and take H>M. By N5 and N6, each own cohort gives mass at least 1/2 to

\[
 E_i(t)=\{z: |z|\le K,\ f_i(t,z)\le M\}.
 \tag{N7}
\]

Hence the pooled prior gives each E_i mass at least 1/4. These sets are disjoint because the other cap must equal H whenever one cap is below H.

Set `beta=B/H`, `ell=exp(-B)` and `g_i=exp(-beta f_i)`. On E_0 the feature vector is `(t_0,ell)`, and on E_1 it is `(ell,t_1)`, where

\[
 t_i\ge e^{-BM/H}.
\]

For large H this gives the fixed contrast

\[
 \sqrt{t_0t_1}-\ell\ge(1-\ell)/2.
 \tag{N8}
\]

This conclusion concerns low own heights in both actual cohorts. It does not require their phase densities or a common receiving component.

## 5. A quantitative same-prior Gaussian gap

At one positive covariance Gamma, abbreviate

\[
 a_i=K_\Gamma*(g_i\mu),\quad p=K_\Gamma*\mu,
 \quad c_h=K_\Gamma*(\sqrt{g_0g_1}\mu).
\]

Let `I_Gamma=N_Gamma-U` denote the unpenalized JCL Jensen gap. The exact algebraic identity is

\[
 a_0a_1-c_h^2
 =\frac12\iint K_\Gamma(y-z)K_\Gamma(y-z')
 \left[\sqrt{g_0(z)g_1(z')}-\sqrt{g_1(z)g_0(z')}\right]^2
 \mu(dz)\mu(dz').
 \tag{N9}
\]

Since `sqrt(a_0a_1)+c_h<=2p`, N8 and the two orders of `E_0 x E_1` give

\[
 I_\Gamma\ge c_B\int
       \frac{[K_\Gamma*(1_{E_0}\mu)]
             [K_\Gamma*(1_{E_1}\mu)]}{p}\,dy.
 \tag{N10}
\]

This denominator is the actual pooled output density. It is not replaced by a density of a different law.

If both E_i lie in the phase ball of radius K, integrate N10 on the ellipsoid `y=Gamma^(1/2)u`, `|u|<=1`. On that ellipsoid each numerator convolution is at least its source mass times

\[
 c_n(\det\Gamma)^{-1/2}
             \exp\{-C(1+K^2/\lambda_{\min}(\Gamma))\}.
\]

Also `p<=c_n(det Gamma)^(-1/2)`. The ellipsoid Jacobian cancels this determinant factor in N10. Therefore

\[
 I_\Gamma\ge c\exp\{-C K^2/\lambda_{\min}(\Gamma)\}.
 \tag{N11}
\]

There is no source density, moment beyond the already selected compact mass, or covariance upper bound in this argument. The gap is invariant under a common invertible phase-coordinate change, so N11 may be used in the current physical chart.

## 6. The actual RTO covariance supplies the age exponent

Write `tau=T-t` and undo the common free-transport chart at calendar t. The actual future covariance has the distribution

\[
 \Gamma_{\rm phys}=D_\tau\,\widetilde\Gamma_{c_R}\,D_\tau,
 \quad
 D_\tau=\operatorname{diag}(\tau^{1+1/\sigma}I_d,
                           \tau^{1/\sigma}I_d),
 \tag{N12}
\]

where `c_R in [a/2,a]`. The law of the scaled covariance is independent of t,tau: substitute `u=t+tau v` and variance mark `r=tau^(2/sigma)r'` in RTO's own-time-capped Poisson covariance. Its stable variance intensity is unchanged, and its cap becomes `min(r',A(1-v)^(2/sigma))`.

CFC/RTO prove that the scaled covariance at the lower intensity `a/2` is positive definite almost surely. Hence some fixed `lambda_0,p_0>0` satisfy

\[
 \mathbb P(\lambda_{\min}(\widetilde\Gamma_{a/2})
                      \ge\lambda_0)\ge p_0.
\]

Coupling higher intensities by additional positive marks preserves this event uniformly in R. For `tau<=1`, N12 gives on that event

\[
 \lambda_{\min}(\Gamma_{\rm phys})
                  \ge\lambda_0\tau^{2+2/\sigma}.
 \tag{N13}
\]

A fixed larger calendar horizon changes only the constant. The physical prior and E_i are independent of this future covariance. Averaging N11 on the event proves

\[
 \overline I(t,T)\ge c\exp\{-C\tau^{-2-2/\sigma}\}.
 \tag{N14}
\]

The entropy is evaluated before covariance averaging, exactly as in RTO. No entropy of a mixed output density is introduced.

## 7. Restore the actual gray penalty and future buffer

PGC gives, for a fixed structural M_D,

\[
 \varepsilon(t)=\int(1-e^{-BD/H})d\mu_t
                 \le BM_D/H.
\]

The original signed gauge is `Fbar=Ibar-R epsilon`. Its common shifted version is

\[
 \widehat{\overline F}
 =s\overline I-sR\varepsilon-R(1+\ell)(1-s),
 \quad s=e^{-\beta b(t)}.
\]

For large H, `s>=1/2`; also `1-s<=B b(t)/H`. Combining these bounds with N14 proves N1 with the exact `R/H` penalty retained.

At a zero, N1 implies

\[
 e^{-C\tau_*^{-m}}\le C''/L.
\]

For large L, taking logarithms gives N2. In the original GRC choice `L=k log H`, this is only

\[
 \tau_*\le C[\log\log H]^{-\sigma/(2+2\sigma)}.
 \tag{N15}
\]

The known negative strip separately gives the opposite bound `tau_*>=c exp(-C L)L^(-sigma/2)`. The interval between these two guaranteed bounds remains large.

## 8. Consequence for the challenge, and remaining task

The actual native row cannot realize RBD's fixed-age crossing while retaining its own-cohort budgets, physical tightness and prescribed RTO covariance. Any native counterpart must move the adverse event towards the observer terminal as H/R grows.

This does not exclude rare height-`H/R` sectors in that shrinking layer. An upper bound on their crossing age does not control an inverse-age weighted debit, and a Gaussian gap of the form N14 is much weaker than the communication estimate that would solve the target. The selected low-height, color-preserving repair and its same-history chronology remain open.
