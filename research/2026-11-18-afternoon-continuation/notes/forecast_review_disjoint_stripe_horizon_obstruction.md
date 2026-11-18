# Independent review of PUR30 — disjoint stripe priors and the separately minimized horizon functional

**18 November 2026. Reviewer: /root/forecast_energy.**
Source reviewed: PUR30 v1, blob **6f52f28a721a219a1f1e5dd909447e27339eb5a3**, intended path `notes/scalar_disjoint_stripe_priors_horizon_minimum_obstruction.md`.
Related frozen sources: HGO30 v2 97b90063d23d8542f66b8c94b110c6682c1208c2; HVP30 v2 13ea526615e62a32e0ded1a95a449a7b86fa2fc0; RHC30 5542ec3c38c7dcca88b003870e9fe1609bdf55b1.

**Audit outcome: NO_GAP_FOUND in the source's declared obstruction and optional local embedding.** The result remains an obstruction to the separately minimized arbitrary-prior HVP functional. It is not a counterexample to the actual common-height current or to the target.

## 1. Smooth disjoint probability priors

The two periodic bump functions can be chosen nonnegative, smooth, mean one, and supported in the two separated intervals. Multiplication by the full phase Gaussian and division by the normalization gives smooth probability densities with genuinely disjoint supports and a spatial gap proportional to the stripe period.

The Fourier normalization estimate is correct. Every nonzero spatial Fourier mode is damped by \(\exp(-c\ell^2/\epsilon^2)\), and the smooth bump coefficients are absolutely summable with arbitrary fixed polynomial weights.

## 2. Uniform relative observation estimates

For the Gaussian latent law, the conditional covariance is
\(V_r=I-M_r^{\mathsf T}\Sigma_r^{-1}M_r\).
On the fixed age band, its eigenvalues are comparable to theta, and the conditional mean has uniformly bounded output derivative.

The exact conditional Fourier series therefore proves a GLOBAL relative density error, not merely weak convergence. Differentiating it zero, one, or two times costs the stated powers of epsilon. Its Gaussian damping is uniform in the output because only the Fourier phase depends on the conditional mean.

The passage to the active geometric decisions is justified: the relative factors remain in a fixed compact positive interval, so their real powers and their first two derivatives have the same stated bounds.

Completing the square in the compressed profile is also legitimate globally. The normalized age weights have uniformly bounded exponential slopes. Their first and second logarithmic derivatives are bounded covariances of these slopes, independently of the sending phase. Consequently the normalized compression error and its Hessian have the bounds in PUR(8). No age derivative at an unbounded output is used.

## 3. Complete stable mark estimate

The simultaneous bounded-function and bounded-Hessian estimates imply
\[
 |L_i^\epsilon-L_i^G|
 \le C\eta_{\theta,\epsilon}
       \min\{|w|^2/\epsilon^2,1\}.
\]
Its full stable integral is \(C\eta_{\theta,\epsilon}\epsilon^{-\sigma}\), with no omitted mark tail.

HVP's scalar minimized function is globally Lipschitz because its derivative stays between \(q_0-2\kappa\) and \(q_0+2\kappa\). Therefore the perturbation of that function is controlled by the preceding complete integral. HGO's comparison curvature is uniform in the sending phase, so it may be integrated against the actual striped first-variation weights. Those weights have total \(\int_1^2E_r^\epsilon dr\le1\).

The nonnegative lower bound in PUR(11) uses the full-output constant-row Jensen cancellation. It does not follow from pointwise positivity of the minimized function, and the source correctly identifies the needed global argument. All signed terms are integrable here: the Gaussian comparison's large-mark bound is linear, and sigma is strictly larger than one.

## 4. Actual Gaussian copy and strict obstruction

The geometric Gaussian covariance identity in PUR(12) has the correct factor
\(\theta p(1-p)r^{2/\sigma-1}\).
The unmodulated directional score is bounded away from zero on the fixed age band. The relative observed-density perturbation is uniformly small, and its log-score perturbation is at most \(C\eta_{\theta,\epsilon}/\epsilon\). Hence the actual copy retains a fixed positive multiple of theta.

Choosing epsilon equal to theta gives an error
\(\theta^{-\sigma}e^{-c/\theta}\), negligible compared with any power of theta. The separately minimized functional is \(O(\theta^\sigma)\), whereas the copy is bounded below by \(c_p\theta\). Their ratio tends to zero for precisely the stated order range \(1<\sigma<2\).

The polynomial-small covariance versus exponentially small far allowance comparison is therefore valid. It does not certify an actual native counterexample, because the minimizing increments have not been realized by a permissible field.

## 5. Optional sharp-field embedding and its limits

The periodic field is constant on neighborhoods of the sending stripe supports and independent of velocity. Thus its sending transport derivative, all velocity second differences, and its fold jump remainder vanish exactly there.

The same-time kinetic Hölder estimate follows from the elementary interpolation
\(\min(1,Lh)\le L^\beta h^\beta\), with
\(\beta=\alpha/(1+\sigma)\).
The sufficient logarithmic stripe condition in PUR(17) has the correct sign and normalization.

The sending folded height is \(c\alpha A\). The common exponential weight is consequently \(e^{-cA/c_0}\); homogeneity scales both the current and the copy by exactly this factor. The source explicitly retains this lost absolute mass and the growing height ratio. It does not claim a bounded-range or fixed-coarse-supply construction.

The transition stripes do not satisfy the global kinetic equation. The actual increments of this illustrative field are zero in velocity, and hence are not the increments used by the separate HVP minimization. These scope restrictions are essential and are stated correctly.

## 6. Research consequence

Requiring disjoint smooth sending supports does not repair the weakened horizon inequality. RHC's actual lower-height restriction, common physical receiver consistency, and the full future equation remain genuine additional hypotheses. This review does not certify a coercive estimate under those stronger hypotheses and does not change the unresolved status of the target.
