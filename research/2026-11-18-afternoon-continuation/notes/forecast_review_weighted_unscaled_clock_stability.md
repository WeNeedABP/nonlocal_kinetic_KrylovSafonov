# Independent review of WUC30 v1

Reviewer: /root/forecast_energy. Date: 2026-11-18.
Source: WUC30 v1, ff8fe79163503eb5ebfc57d31025ab93b8016a4f, notes/scalar_weighted_unscaled_clock_native_current_stability.md.
Verdict: **NO_GAP_FOUND in the declared weighted auxiliary scope.**

The retained histories and source labels agree with FRP. The predictable stopping trace includes the terminal original jump, and every frozen receiver has its real height and clock. The auxiliary dead row is zero; no lower-ellipticity assertion is made for it.

For the unscaled augmentation \((\alpha+C)\tau(H)\), the live truncated first moment is \(O(\alpha(1+\log A))\). The true receiving bound before division by \(\kappa\) is \(O(\alpha+\kappa p_{\rm bad})\). Because \(\kappa\le\alpha A/10\), the complete added mass is \(O(\alpha A)\), without requiring a quantitative decay rate for \(p_{\rm bad}\). This alpha-power gain is the essential difference from the scaled \(C/\kappa\) augmentation.

PSC consequently bounds each of the six risks by \(C_p\alpha^pA^p\) at every age. With the fixed small SGP covariance, the uncanceled FNH inverse factor is indeed \(\zeta^{-\sigma/2-1/(m-1)}/r\). A fixed height power can satisfy the required Student-tail inequality after the Student exponent is chosen. Every exponential loss in \(A\) from this inverse factor or the maximal age weight is dominated by \(\alpha^p\), since \(A=o(\log(1/\alpha))\).

The weighted integration has the correct sign: for \(w=(T-t)^{-\gamma}\), \(w'\ge0\), so \(-w'E_j\) is favorable in an upper estimate of the positive native current. The good dilation can legitimately be bounded by its unweighted integral times \(r_f^{-\gamma}\) in this alpha-power regime. The seed defect is separately paid by \(Bp>\sigma K\gamma\). The ordinary source follows from Euler homogeneity, with the fixed-alpha classical limit taken first.

The complete FNH current, clock immigration, and actual receiving births are linear in the held first variations. Thus the six-term signed current identity is exact. For fixed alpha and positive fine age, the same estimates without smallness give finite base and augmented native budgets, so no unrelated infinite currents are subtracted. Common positive mixing and pointwise derivative convergence on active Gaussian outputs, with Fatou for the nonnegative currents, justify the raw limit.

The final total-variation stability is therefore supported. Its stated limitations are essential: the unscaled immigration has no \(1/g\) amplification; rescaling it would destroy the alpha-power mass bound. Nor does the result restore lower ellipticity to frozen records or remove a main native death term.
