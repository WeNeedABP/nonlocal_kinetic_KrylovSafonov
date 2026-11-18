# SC-GMR30-A1 — Independent audit of the rare-label Gaussian remainder theorem

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the stated same-law occupation theorem.**

## Sources and scope

The complete frozen source reviewed is GMR30 v1, `fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447`, `root_rare_label_gaussian_remainder_occupation.md`. The underlying actual-law, Gaussian covariance, amplitude cascade and moment-free density passage are those of GHR30, `7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2`, HAO v2, `1ea2739e3064b519b0eebe5ff54d780806b3b267`, and HBP v2, `57031d3a3b7f1aea83aec39792d3c71b42963e1f`. These inputs have been independently audited in the corresponding saved reviews. The pure-jump kinetic generator has no continuous velocity martingale part or additional velocity drift.

The new theorem concerns an unconditional remainder norm evaluated on the very same actual evolving law whose occupation is estimated. It does not imply that norm uniformly after arbitrary restart or conditioning, and does not claim unrestricted communication or Holder regularity.

## 1. Deterministic-shift overlap inequality

Fix delta=h e and the rank-one Gaussian of variance 2s. Multiply the deterministic-shift integral by alpha_s(h), insert its exact overlap integral, and write the product weight as

`min(p(x),p(x+h e)) min(G_s(y-x),G_s(y-x-h e))`.

The squared triangle inequality through the actual smoothed posterior A_s(y) gives two terms. Bound the first product weight by p(x)G_s(y-x) and the second by p(x+h e)G_s(y-x-h e). A change of variable x to x+h e in the second term makes both terms equal to the same posterior variance gap. The resulting coefficient is exactly four. This proves GMR(3) without replacing the fixed displacement by a jump average. The argument takes place on each perpendicular fiber, so no dimension-dependent overlap constant is introduced. At s=h^2 the overlap is a fixed positive number; delta=0 is immediate.

The variance gap itself is the ordinary conditional-variance identity for observing a second independent Gaussian perturbation of the original output. It is nonnegative even for an arbitrary singular latent law.

## 2. Rare-label Gaussian score bound

With covariance 2Q_s, the directional score is S_s=-e^T Q_s^{-1}(Y-m)/2 and its variance is v_s=(1/2)e^T Q_s^{-1}e. This law is the same centered Gaussian under every latent center. The posterior derivative identity is partial_e A_s=Cov(f,S_s|Y). Conditional Cauchy--Schwarz gives the product E[f^2|Y] E[S_s^2|Y]; it does not authorize replacing that product by a joint second moment.

The probability tilt with density E[f^2|Y]/M relative to p_s has entropy at most log(E_0^2/M). Conditional Jensen gives

`integral p_s exp(E[S_s^2|Y]/(4v_s)) <= sqrt(2)`.

Applying the entropy variational inequality, first with truncated nonnegative integrands if necessary, yields the stated M v_s[1+log(E_0^2/M)] upper bound for the integrated posterior Fisher energy. Since Q_s is larger than Q, the inverse covariance decreases and the same leverage at Q bounds all intermediate times.

The heat variance identity has coefficient two because the rank-one Gaussian has variance 2s. Bounded labels and the initial positive covariance justify it by a cutoff argument: Gaussian derivative L1 bounds control p_s and its labeled numerator, while the just-proved integrated posterior Fisher bound controls the remaining nonnegative term. Strong L1 continuity at s=0 also gives continuity of the variance functional; on |q|<=E_0 p its partial derivatives are bounded by E_0^2 and 2E_0. No latent moment enters. Integration to s=h^2 and the overlap inequality give the leverage-logarithm branch of GMR(1). The direct conditional-Jensen estimate gives the other branch J_delta<=4M. Both M=0 and arbitrary large displacements are covered.

## 3. Actual-row insertion and the capped age norm

At every fixed physical time and full mark, the error is a bounded label of the actual latent history. Its posterior is taken under the actual Gaussian observation; the same M_t(w)=E|e_t(w)|^2 appears in the estimate. The original full posterior row remains between lambda and Lambda and supplies native coercivity. Only its endpoint difference is split into the Hilbert part and the error part.

The Gaussian maximum contributes theta^{-d(gamma-1)}r^{-kappa}; the physical mark has leverage C|w|^2/(theta r^{2/sigma}). Thus the error debit displayed in Section 4 follows with the same label moment M_t(w), not a foreign-law or restart expectation.

Set xi=sigma(1-kappa)/2, which lies strictly between zero and one. Splitting the age integral at the scale where C|w|^2 ell(M)/(theta r^{2/sigma}) equals one gives

`C M min(T^{1-kappa}, theta^{-xi} [|w|^2 ell(M)]^xi)`.

For T<=1 and theta<=1 this is at most

`C theta^{-xi} M min(1,[|w|^2 ell(M)]^xi)`.

This second inequality uses both restrictions explicitly. The cap is essential: as kappa increases, xi decreases, and min(1,b^xi) is nondecreasing for every b>=0. Therefore the chosen kappa<=kappa_0 is controlled by the exact input norm at kappa_0. There is no unproved monotonicity of an uncapped expression.

The superexponentially decreasing true-copy cascade weights sum the factor theta_n^{-d(gamma-1)-xi}. The Hilbert feature debit still meets the same fine face and is absorbed by the same structural choice of gamma-1. The actual error norm is an additive physical-time integral. The initial face has size C T^{1-kappa}. Consequently the final exponent, theta powers, and the absence of an extra factor T in front of A_{kappa_0}(T) are correct. The cutoff and density passage are exactly those justified in HAO/GHR; no error-specific initial moment or extra ellipticity hypothesis is needed.

## 4. Consequences and limits

For a small-mark actual bound M_t(w)<=L^2|w|^{2 beta}, the function M[1+log(E_0^2/M)]^xi is increasing on (0,E_0^2] because xi<1. The resulting radial integrand has the positive power 2 beta-sigma kappa_0 relative to dr/r, up to a logarithmic factor. Thus any beta>0 gives a finite norm for a suitable positive kappa_0. Subtracting the deterministic actual mean into q_0 preserves endpoint differences and replaces M by variance with the stated doubled uniform error bound.

The theorem does not show that bounded ellipticity, the folded selector, or its available height-curvature budget controls this norm. Independent nonvanishing radial fluctuations can still make it infinite. The estimate is a rigorous stronger actual-law remainder criterion, with its precise missing premise retained.
