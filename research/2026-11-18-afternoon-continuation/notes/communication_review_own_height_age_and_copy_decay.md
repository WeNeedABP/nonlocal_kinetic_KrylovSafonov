# C-OAC30-A1 — Independent review of own-height age decay and actual Gaussian-copy decay

**18 November 2026. Reviewer: /root/communication.**

Frozen source: OAC30 `0cc83971bd68d383e4a5af2fba6ef5ba9265dc20`,
`notes/scalar_own_height_age_decay_and_gaussian_copy.md`.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** This review does not supply the substantial-section native coercivity estimate.

I reconstructed the positive-subchannel Gaussian estimate, the sharp same-time exclusion, and every age exponent in the final-strip and fine-face conclusions. I had already reconstructed OHE and TLS in full.

## 1. A flag is kept inside its actual observation subchannel

For the same actual Gaussian-plus-seed observation, augment the latent record by its genuine seed. The flag \(e_i\) may depend on that record, the output, and the Gaussian noise. Its flagged density is \(Q_i^E\), not a posterior-independent event.

The elementary bound
\[
 |\xi|^2G_\Gamma\le {C_n\over\varepsilon}
                  G_\Gamma^{1-\varepsilon}G_{2\Gamma}^{\varepsilon}
\]
followed by Hölder with the three factors
\((G\nu)^{1-\eta-\varepsilon}\),
\((Ge_i\nu)^\eta\),
\((G_{2\Gamma}\nu)^\varepsilon\)
proves OAC(8), since \(e_i^\eta\ge e_i\).
For a score from the opposite color, the conditional flag probability and that color's Gaussian score bound are combined before output Hölder. This supplies the cross term in the pair estimate; no independence of posterior quantities is assumed.

Taking \(\eta_i=\omega_i/4\) and the indicated score allocation gives the exact homogeneous mass bound in (9). The factor \(p(1-p)\) cancels the possible \(1/p\) and \(1/(1-p)\) score constants. The actual seed requires no second moment, since it remains an augmented latent mean and the differentiated noise is the Gaussian part.

The Gaussian score identity and
\(\|\Gamma_r^{-1/2}D_r\|^2\le C/(\theta r^{2/\sigma})\)
then give the actual covariance-copy estimate with \(1/r\). This cancels the Gaussian amplitude correctly; it is not an estimate for a different broadened observation. The broader Gaussian appears only inside Hölder as a comparison density with the same total mass.

## 2. The sharp geometric margin is sufficient

Two good opposite-color records at one output have
\[
 |\Delta v|\le Cr^{1/\sigma}\sqrt{K_{\rm n}L},\qquad
 |\Delta x|\le Cr^{1+1/\sigma}\sqrt{K_{\rm n}L}.
\]
Thus their sharp kinetic distance is bounded by
\(Cr^{1/\sigma}\sqrt{K_{\rm n}L}\), after increasing the structural constant. For \(L\ge L_0\), its alpha-power is at most
\(e^{-\alpha L/(2\sigma)}\).

Under \(\alpha L\le\sigma\), the loss from one is at least
\(\alpha L/(4\sigma)\). Good raw own heights instead require a field gap at least
\(1-\alpha L/(8\sigma)\). The displayed classical approximation error is smaller than the remaining strict margin, uniformly over the entire declared age interval. All inputs are true live points in the approximation box. No transport derivative or receiver replacement is used.

It follows that every actual opposite-color posterior pair has at least one bad flag. This is exactly the hypothesis needed to invoke the score-subchannel bound.

## 3. Mass powers and all stated schedules

The high-own-height flag costs at most
\(e^{E_j/(c\alpha)}r^{1/(16\sigma c)}\).
This uses the actual nonnegative barrier and therefore does not need a shifted-height tail event. The independent Gaussian and seed noise flags cost
\(Cr^{K_{\rm n}/4}\) and \(C\zeta\).
The true weighted masses have the stated polynomial physical-horizon factor \(M_*\).

For the raw geometric risk, disjoint good-color profiles give the two-term positive-population bound in OAC(15). For the copy, the minimum flag exponent is \(p/4\). With
\[
 K_{\rm n}\ge1/(4\sigma c),\qquad
 \kappa=p/(64\sigma c),
\]
these are exactly the exponents \(4\kappa\) for the risk and \(\kappa\) for the Gaussian-copy estimate in (17).

On a final section of age length at most \(r_f\), TLS contributes one inverse-age factor, and the physical-time strip contributes one factor \(r_f\). The resulting native bound is therefore
\[
 C M_*\theta^{-\sigma/2}L_A^{1-\sigma/2}
     r_f^{1-\gamma}(r_f^{4\kappa}+\zeta^p),
\]
with the corresponding copy and seed bounds exactly as in (19)--(20).

Choosing the fixed \(c\) so that \(\kappa>\gamma+1\), and then
\(Bp>4\sigma K_{\rm f}(\gamma+1)\), makes every exponent strictly favorable. The factor \(L_A^{1-\sigma/2}\) grows only polynomially in \(A\), while the age and seed terms decay exponentially in \(A\). The same choices pay the weighted fine face and the full integrated auxiliary seed current.

The order of choices is legitimate: \(p,c,\gamma\), the kernel constants and the physical strip are fixed before alpha; the fixed-alpha classical limit is first; \(\alpha A\to0\) then guarantees the required \(\alpha\log(1/r_f)\) restriction.

## 4. Retained limitations

The new estimate pays Gaussian copy at small ages, the fine face, and the final short section for every FIXED adverse age exponent after a fixed choice of \(c\). It does not permit an age exponent growing with the fine or seed parameters. It does not control the signed native row contrast or establish the missing integrated native inequality on substantial age sections.

All constants retain their fixed-scale and polynomial physical-horizon dependence. No latent density, latent high moment, posterior independence, or changed physical law was inserted.
