# Independent audit: positive matrix Brier action

Date: 2026-11-19. Auditor: `/root`.
Reviewed source: `../notes/challenge_positive_matrix_brier_risk_log_coercivity.md`, exact blob `3c2c2d115d14b0a7ea09f0dfe0fb458bf1744cd5`. The complete source was read and its matrix, Gaussian-score, birth-current, and covariance-normalization calculations were reconstructed independently.

Verdict: **NO GAP FOUND in P1–P14, retaining the explicit factor 1/(2b) in P14.** The constant in a comparison with Psi must retain this b dependence unless b has already been fixed as a structural number. This audit is not a communication theorem.

## 1. Exact principal part and an independent shorter lower-bound proof

Gaussian differentiation gives `D beta=beta(1-beta)(s1-s0)` and `div_D m_i=n_i E[A Xi|Y,i]`. The integration-by-parts sign in P3 is positive for a common constant diffusion matrix, as it must be. Expanding `A1 s1-A0 s0` shows that the principal matrix really is `beta A0+(1-beta)A1`. The remaining term is exactly P4.

The lower estimate P8 also admits the following independent reconstruction. Decompose the ORIGINAL latent matrix as `A=lambda I+B0`, with `||B0||<=Lambda`, and let the latent population index be J in {0,1}. Define

    K_B(y)=n(y) E[(J-beta(y)) B0 Xi |Y=y].

The actual Gaussian-smoothed Brier action is then

    q lambda F + q integral K_B.D beta.

Conditional Cauchy–Schwarz gives

    |K_B|^2/n
        <=Lambda^2 n beta(1-beta) E[|Xi|^2|Y].

After integration, the multiplier `beta(1-beta)` lies in [0,1/4] and has mean B/M. The unconditional directional Gaussian score has covariance bounded by kappa I, independently of the latent prior. Its weighted exponential-moment estimate therefore gives

    integral |K_B|^2/n
        <=C_d Lambda^2 kappa B log(eM/B).

Young's inequality proves P8 directly. This proof uses the same unchanged latent coefficient and common observation as the source. In particular it does not assume the coefficient is conditionally independent of the bit or differentiate the posterior coefficient. It independently confirms both the sign and the risk-log scale of P8.

## 2. Full remainder and finite measures

The source's reverse-matrix decomposition is also correct. Its minority-weight multiplier U is between zero and one and has expectation 2B/M. A Gaussian tail estimate for arbitrary such U gives P6 without independence between U and the score. The integrated P5 estimate consequently yields P7. Total mass M is retained throughout; no division by a small individual population is used.

The logarithm is essential to this argument. The conclusion is not the stronger linear-risk completion ruled out by the cited asymmetric Gaussian countertests. The estimate is finite without a first moment of the latent centres: all derivatives come from the independent Gaussian score.

## 3. Coherent source and small Gaussian amplitude

The squared-backward-martingale product rule gives P9 with current `2q p h A grad h` and birth `q p|grad h|_A^2`. Because `A^2<=Lambda A`, its own-carrier current energy is at most `4q Lambda` times that positive birth. Common observation preserves the inequality by conditional Cauchy–Schwarz.

The exact homogeneous Brier current has the sign and factor two in P12. It can be paid by an arbitrarily small fraction of qF plus a structural multiple of the actual root bracket. Its positive direct birth can be retained or dropped in the lower inequality. For `b<=lambda/16` and `eta=lambda/8`, the favorable coefficient left from `lambda/2-2b-eta` is at least lambda/4. Thus the positive principal part in P13 is genuine. Whole-rectangle bracket payment still requires the previously established coherent target chronology.

## 4. The mirror-endpoint carrier

With heat covariance `C_s=b[Gamma+q(1-s)LL^T]` and `ell=L^T(bGamma)^(-1)L` scalar, Woodbury gives

    kappa_s=ell/[2(1+bq(1-s)ell)].

Integrating over s proves precisely

    integral_0^1 q kappa_s ds
          =(1/(2b)) log(1+bqell).

This is not the earlier min(1,qs ell)/s weight. The factor 1/(2b) must accompany any upper comparison with Psi, including when amplitudes vary. A fixed choice b=lambda/32 makes it structural, but a uniform assertion as b decreases would be false without that factor.

The frozen source correctly requires a new same-observer history estimate for this actual carrier. The delayed source theorem pays the terminal wrong-feature part after fraction integration; it does not alone pay the fraction-dependent immutable-colour risk.

## 5. Precise remaining step

P13 supplies a favorable ORIGINAL diffusion term with its full coefficient dependence retained. To prove the target, one must integrate it over a genuine kinetic characteristic rectangle, include all physical and observation faces and true exits, and show that the risk-log history and bracket costs are strictly below a certified communication margin. No such strict inequality follows merely from finiteness, small-band convergence, or a bounded auxiliary Brier potential.
