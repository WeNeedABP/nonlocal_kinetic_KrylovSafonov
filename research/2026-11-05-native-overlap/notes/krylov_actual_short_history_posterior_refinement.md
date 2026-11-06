# Shorter-history refinement of the actual noisy-position posterior bound

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: NVR.
Status: complete actual-law refinement; independent audit requested.
It changes exponents in the posterior tail, not the natural covariance scale.

Input:
[NVP](krylov_actual_natural_observation_posterior.md), frozen
3b5b5cd83952cfdfa440f28b11b1d4858d381dce, including its exact actual-law
hypotheses, conditional PTC exponent \(\beta\), maximal estimate,
Gaussian observation conventions, and submeasure normalization.
The prior and maximal estimates themselves, rather than the weaker
posterior exponent in NVP7, are used below.

## 1. Fixed observation, shorter actual conditioning age

Fix the original observation parameter
\[
       0<h\le\min(t,1),\quad \rho=h^{1/\sigma},
                       \quad \ell=h\rho.
 \tag{NVR1}
\]
The posterior will still be conditioned on the original incoming
history \(\mathcal F_{t-h}\). For each requested small-ball ratio
\(0<\epsilon\le1\), however, choose a deterministic shorter actual age
\(0<a\le h\), prove the bound conditional on
\(\mathcal F_{t-a}\), and then forget that extra history.

For a normalized latent observation increment \(U\), let \(N\) be
the independent Gaussian observation noise with covariance eigenvalues
in a fixed positive compact range. Write \(Y=U+N\). On \(|U|\le1\),
\[
       \varphi(y-U)\le E_1(y):=\sup_{|u|\le1}\varphi(y-u),
                    \qquad \int E_1(y)\,dy\le C.
 \tag{NVR2}
\]
The constant can depend on the observation dimension, but it does
not grow with a truncation radius or with \(\epsilon\).

Conditional PTC at the shorter actual age gives
\[
 \sup_{|e|=1,b}
 P\{|e\cdot V_t-b|<\epsilon\rho\mid\mathcal F_{t-a}\}
             \le C(\epsilon\rho/a^{1/\sigma})^\beta
 \tag{NVR3}
\]
whenever \(\epsilon\rho\le a^{1/\sigma}\).
For any terminal positive submeasure of the actual law, the same
likelihood-envelope argument as NVP7 therefore gives
\[
 \int n(y){\sf Q}_{\epsilon\rho}(\pi_y)\,dy
 \le C(\epsilon\rho/a^{1/\sigma})^\beta
                    +P\{|U|>1\mid\mathcal F_{t-a}\}.
 \tag{NVR4}
\]
This is an observed-mass estimate for the submeasure; it is not
normalized by its mass. The constants are uniform in the retained
actual history.

## 2. Noised position

For the observation \(Y_x=X_t+\ell N_x\), subtract the known center
\(X_{t-a}+aV_{t-a}\) and divide by \(\ell\). Its latent increment is
\[
       U=\ell^{-1}\int_{t-a}^t(V_u-V_{t-a})\,du.
\]
The actual maximal estimate gives
\[
 P\{|U|>1\mid\mathcal F_{t-a}\}
     \le C a(\ell/a)^{-\sigma}
     =C a^{1+\sigma}\ell^{-\sigma}.
 \tag{NVR5}
\]
Indeed \(a\le h\) ensures that the velocity threshold \(\ell/a\)
is at least the natural shorter-age scale \(a^{1/\sigma}\).

Writing \(u=a/h\), NVR4 becomes
\[
        \int n{\sf Q}_{\epsilon\rho}(\pi)
                 \le C\{\epsilon^\beta u^{-\beta/\sigma}
                                  +u^{1+\sigma}\}.
 \tag{NVR6}
\]
Choose
\[
 u=\epsilon^{\beta\sigma/[\beta+\sigma(1+\sigma)]}.
\]
Then \(\epsilon\rho/a^{1/\sigma}\le1\), as required, and
\[
 \boxed{\quad
       \int n{\sf Q}_{\epsilon\rho}(\pi)
               \le C\epsilon^{\widehat\gamma_x},
 \qquad
 \widehat\gamma_x
       =\frac{\beta\sigma(1+\sigma)}
                    {\beta+\sigma(1+\sigma)}.
       \quad}
 \tag{NVR7}
\]
This exponent is strictly larger than NVP's
\(\gamma_x=\beta\sigma/(d+\sigma)\), because
\(d(1+\sigma)>\beta\).

## 3. Noised focal position and full KCR phase observation

For \(Y_f=X_t+hV_t+\ell N_x\), the original parameter \(h\) remains
in the observed focal projection. Conditional on
\(\mathcal F_{t-a}\), subtract
\(X_{t-a}+(a+h)V_{t-a}\). The normalized latent increment is
\[
  U=\ell^{-1}
       \left(\int_{t-a}^t(V_u-V_{t-a})\,du
                        +h(V_t-V_{t-a})\right).
\]
Since \(a\le h\), its norm is bounded by
\(2\sup_{[t-a,t]}|V_u-V_{t-a}|/\rho\).
Thus
\[
              P\{|U|>1\mid\mathcal F_{t-a}\}\le Ca/h.
 \tag{NVR8}
\]

For the full KCR observation
\[
 Y=(X_t,V_t)+(-hZ,Z)+G,\quad
 Z\sim N(0,R_0^2I),\quad G\sim N(0,2\theta\Sigma_h),
\]
use the same transformation to \((Y_x+hY_v,Y_v)\) as in NVP.
Subtract \((X_{t-a}+(a+h)V_{t-a},V_{t-a})\), and scale by
\(\operatorname{diag}(\ell I,R_0I)\).
The latent vector has first coordinate as above and second coordinate
\((V_t-V_{t-a})/R_0\). Since \(\rho\le1\), NVR8 still holds,
with a constant depending additionally on fixed \(R_0\).
The Gaussian covariance is exactly NVP13 and remains uniformly
positive in its fixed parameter ranges.

In either case NVR4 becomes
\[
        \int n{\sf Q}_{\epsilon\rho}(\pi)
                 \le C\{\epsilon^\beta u^{-\beta/\sigma}+u\}.
\]
Choose \(u=\epsilon^{\beta\sigma/(\beta+\sigma)}\).
The prior small-ball ratio again lies in \((0,1]\), and
\[
 \boxed{\quad
       \int n{\sf Q}_{\epsilon\rho}(\pi)
                \le C\epsilon^{\widehat\gamma_f},
       \qquad
       \widehat\gamma_f=\frac{\beta\sigma}{\beta+\sigma}.
       \quad}
 \tag{NVR9}
\]
This improves both NVP's focal exponent
\(\beta\sigma/(d+\sigma)\) and its full KCR exponent
\(\beta\sigma/(2d+\sigma)\), because \(\beta<1\le d\).

## 4. Returning to the originally retained history

The shorter age \(a=a(\epsilon)\) is only a proof device.
The observation and the requested original posterior have not
changed. The functional
\[
              \nu\longmapsto n(y){\sf Q}_{\epsilon\rho}(\pi_y)
\]
is a supremum of linear positive functionals of the unnormalized
observed joint measure, hence is convex under mixtures.
The conditional joint measure given \(\mathcal F_{t-h}\) is the
conditional mixture of those given \(\mathcal F_{t-a}\).
Integrating NVR7 or NVR9 and conditioning back on
\(\mathcal F_{t-h}\) proves the same estimate with that original
history retained. Forgetting it completely is also allowed.

Every conclusion therefore holds in all NVP forms: as an almost-sure
bound conditional on the original incoming history, after that
history is forgotten, and for arbitrary terminal positive submeasures
weighted independently of the observation noise. Approximate
minimizers and countable dense slabs have the same measurability
justification as NVP.

## 5. Consequences and scale boundary

NVP15--17 now hold with \(\gamma=\widehat\gamma_x\) for noised
position and \(\gamma=\widehat\gamma_f\) for focal/full KCR
observations. In particular the covariance scale remains
\(\rho^2\), and the determinant scale remains \(\rho^{2d}\).

In [NPI](krylov_actual_matched_scale_projected_integrability.md),
one may consequently replace \(\gamma\) by \(\widehat\gamma_x\)
in its inverse determinant exponent, its allowed range
\[
                 1<p<1+\frac{\gamma}{d(\gamma+2)},
\]
and its set-modulus power. Its exact scale factors
\(\rho^{-2d(p-1)}\) and \(2d\log(1/\rho)\) do not improve.
The transfer to fine phase in NFI still costs an additional
\(\rho^{-d(p-1)}\). Thus this refinement gives a stronger actual
conditional uncertainty statement while leaving the already
identified KCR exponent gap explicit.

