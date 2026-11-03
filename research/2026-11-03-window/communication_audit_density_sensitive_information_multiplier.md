# Independent audit of the density-sensitive information multiplier payment

Date: 3 November 2026. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND in the combined conditional scope.**

Read completely:

- DMP, `pairing_density_sensitive_multiplier_payment.md`,
  `0cbcbb56ffc6e7fc728ed42a46f85c3e258007d8`.
- Required range companion,
  `pairing_multiplier_copy_range_scope.md`,
  `d63501d781da671fcba4480a1727bbc7444aeb3e`.
- CIG, `pairing_colored_cdf_information_gauge_and_multiplier.md`,
  `41e433c88a08cf0c184bf3f521703b0fc880d488`,
  together with CIS,
  `pairing_information_calibration_current_and_compact_scope.md`,
  `332df23aa044844b605e5bd3d0b8b9e1ff1ba6ea`.
- The relative kernel hypotheses are PSD1 at
  `04fdc67572e5be662960468a7ecfe35b4db82a0d`.
  RVC's actual stopped population was independently reconstructed
  in the communication audit
  `f41a014d29392217588a93f3756950e469645d9b`.

## ADM1. The determinant is the actual source-corrected work

At fixed positive spatial copy, the physical continuity equations
give
\[
 \partial_t\int p_1^2/p
       =2\int b_y(j_1-bj)+\Phi_b(s).
\]
The exact total-CDF/color-one current work is
\((Gp_1+d)/J\), with \(d=pj_1-jp_1\).
Subtracting the true cumulative source product in the SAME
observation and changing variables therefore leaves exactly
\(d\,dt\,dy\). DMP's \(\Delta_\ell(Q)\) is its actual total
variation on the indicated physical output region, equivalently
on that region's own-chart image. No old chart or detached
source representative is inserted.

The copied source may have a singular time component; the
definition through the common observation/continuous positive-copy
limit is retained. The estimate below uses the resulting ordinary
physical determinant density, not a product guessed from a
zero-observation weak limit.

## ADM2. Compact low-density outputs are paid without dividing by a lower bound

The exact posterior identity is
\[
 d=p_0p_1(\bar v_1-\bar v_0),\qquad
 |d|\le2R_*p_0p_1\le(R_*/2)p^2.
\]
It implies
\[
               |d|/p\le\sqrt{(R_*/2)|d|}.
\]
The observed color scores are posterior averages of the same
kernel score. Its relative derivative bound gives
\(|b_y|\le C/\ell\), including the zero-color cases by continuity
or the direct constant-posterior convention.

Thus the integrand \(2b_y d/p\) is bounded by
\(C\sqrt{R_*}|d|^{1/2}/\ell\).
Cauchy--Schwarz on the actual time/output compact gives exactly
DMP5, with its factor \(\sqrt{|J|Q}\).
This argument uses the TWO density factors in the actual
determinant. It would not apply to an arbitrary finite unrelated
current. It assumes neither a positive density lower bound nor
an inverse covariance estimate.

## ADM3. Far-output score cancellation and the range companion

PSD1 implies, in the heavy tail,
\[
 |\partial_y^2\log k_\ell(y)|\le C/|y|^2.
\]
For \(|y|>Q\ge2X_*+2\) and \(\ell\le1\), the whole segment from
\(y\) to \(y-X\) remains in that tail and at distance comparable
to \(|y|\). The score difference is therefore at most
\(CX_*/|y|^2\). Averaging under each genuine color posterior and
subtracting the SAME unshifted score gives the stated bound on
\(b_y\).

The bounded latent positions also give
\(p(t,y)\le CM\ell^\beta|y|^{-1-\beta}\), while
\(|j_1-bj|\le2R_*p\). Direct integration proves the full absolute
tail \(C\ell^\beta Q^{-\beta-2}\), with the true time, mass,
velocity and position constants. This retains the output tail
rather than discarding a boundary term.

The required companion correctly imposes
\(\ell_{H_0}\le1\) for the integrated-copy formulas, or instead
takes \(Q\ge2X_*+2\max(1,\ell_{H_0})\).
The compact estimate itself needs no such restriction.
This fixes exactly the range used in the tail calculation.

## ADM4. Copy-scale exponents and remaining premise

For \(\ell_z=c_\sigma A^{1/\sigma}z^{1+1/\sigma}\), an EXTRA
bound \(\Delta_{\ell_z}(Q)\le\varepsilon^2\ell_z^{2q}\)
makes the compact current at most
\(C\varepsilon\ell_z^{q-1}\).
It is integrable at zero precisely under the stated sufficient
condition
\((1+1/\sigma)(q-1)>-1\), namely
\(q>1/(1+\sigma)\).
The displayed primitive and the factor
\(A^{(q-1)/\sigma}\) reconstruct. The matched far tail is
\(O(Az^{1+\sigma})\), giving the claimed
\(AH_0^{\sigma+2}\) term.
With only a finite-floor constant error, integrating
\(z^{-1-1/\sigma}\) gives the exact inverse price
\(A^{-1/\sigma}z_0^{-1/\sigma}\).

DMP does not prove the needed smallness of
\(\Delta_{\ell_z}(Q)\). RVC gives normality/transfer and WPD
gives posterior covariance information; neither supplies this
rate. The actual cumulative source correction is still needed,
and the nonnegative copy term
\(-\partial_z E\) remains in EWR. The criterion is a valid
positive way to pay one precise multiplier IF its additional
quantitative work hypothesis is established. No favorable
complete-current sign or unrestricted Hölder conclusion follows
from the criterion alone.

