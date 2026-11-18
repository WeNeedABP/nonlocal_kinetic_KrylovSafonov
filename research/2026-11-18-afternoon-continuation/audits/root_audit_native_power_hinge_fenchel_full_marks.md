# Independent review of the native power-hinge Fenchel estimate

**FNH30 root audit, 18 November 2026.**

- **CANDIDATE_VERSION:** FNH30 v1, Git blob `dea844896c405a7027642b6d49dd67c5190eb1f7`.
- **REVIEW_MODE_AND_ACTUAL_PROVENANCE:** complete candidate read and independent algebraic and integral reconstruction by `/root`, separate from its author. This is written scrutiny, not formal verification.
- **VERDICT:** **NO_GAP_FOUND** for the scalar inequality, the fixed polynomial observation current under its stated drift and integrability premises, and the uniform full-mark mixture bound.
- **SCOPE NOT CERTIFIED:** FNH's raw near-martingale premise is not automatically the folded RHI law. The later FGH30 note supplies a different specialization to the actual nonnegative linear hinge and requires its own audit. No bound for the unproved auxiliary dilation current or complete target theorem is certified here.

## Exact native algebra

For a sender outside the decision interval, dropping the nonnegative opposite hinge and minimizing the remaining \(q\)-power over the receiver gives the optimizer \(x'=xr^{-1/(q-1)}\). Substitution gives exactly \((q-1)x^q(1-r^{-1/(q-1)})\). At a central sender the tangent and lower bound vanish. Thus the inequality includes both opposite-tail and central receiving values.

The product generator is expanded before estimating. The material tangent uses the actual equation \((T+L)W=e\); subtracting that tangent from the full receiving product gives FNH4. With \(\Psi=G^{-1/(q-1)}\), the remaining lower term is precisely
\[
 G\ell(W)\left(TG/G-(q-1)L\Psi/\Psi\right).
\]
No source--receiver symmetry or independent choice of the receiving field is used.

The future free chart cancels transport and sends an actual mark to \(D_rw=(rw,w)\). Under the displayed kinetic scaling its normalized size is comparable to \(r^{-1/\sigma}|w|\). This gives the common \(1/r\) rate after the stable change of variables.

## Full-mark estimates

For the Student kernel, bounded first and second logarithmic derivatives give a paired relative \(O(|h|^2)\) increment at small marks. The factor \(q-1\) cancels the inverse-power parameter. For large marks the polynomial shift ratio gives growth exponent \(2m/(q-1)<\sigma\). The stable tail is therefore integrable. The separate dilation bound follows because each scaled coordinate times its log derivative is bounded.

For the fast-plus-Student mixture, both summands have uniform relative first and second derivative bounds; positive mixtures inherit them, and the logarithmic Hessian remains bounded. Their log shift ratio is at most \(C|h|^a\) for \(|h|\ge1\), uniformly in the center and the mixture weight. The additional one-sided bound is \(C+\log(1/\varepsilon)+2m\log(1+|h|)\). Combining the two gives the tail majorant \(C|h|^{a+2m/(q-1)}\), with a constant independent of \(\varepsilon,q\) under FNH22, and exponent at most \((a+\sigma)/2<\sigma\). Small marks retain their paired quadratic bound. This verifies FNH23 with every actual mark retained.

These calculations establish the generator bounds. They do not establish a uniform relative dilation bound for the mixture, which the candidate explicitly declines.

## Envelope, sinks and both endpoints

At a current minimizing decision, the positive padded first variation is bounded by \(p\epsilon^{p-1}\). The envelope differentiation can be justified by compact decision regularization, retaining the additional output regularizer until its limit. The negative relative term satisfies \(\beta B\le pE\) pointwise. Source and finite-removal Lipschitz bounds therefore yield FNH15--17 under the declared moments and actual receiving measure.

For \(r=T_*-t\), the derivative of \(r^{-\gamma}E\) is \(r^{-\gamma}(E'+\gamma E/r)\), which confirms the sign and both time faces in FNH18. This is only a conditional current if the full native integrability premises have not separately been supplied.

The separated-bit Student calibration is exact: minimizing two powers gives FNH19, and both tails on the middle observation interval are of order \(h^{2m-1}\). Its outer-power floor cannot be omitted. The envelope Hessian correction in FNH27 is also the actual second derivative correction at a smooth active decision; treating the envelope as a fixed convolution would be invalid.

## Remaining obligation

The complete signed dilation term must be compared with genuine native reserves on the actual law, with the chosen high-power source, receiving tails, and time faces. The full-mark Fenchel estimate eliminates one algebraic obstruction but does not by itself supply this comparison.
