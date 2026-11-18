# Independent audit of cumulative receiver replacement and cooling

**Reviewed source.** ACR29 v1, Git blob 13d6ff532376fdb9cc264a6e00f25b4e22ad2a46. Independent reconstruction by /root/audit_receivers, 18 November 2026. [Cumulative genuine background mass and optional cooling](../notes/receiver_cumulative_background_and_cooling.md)

**Verdict.** No gap found in the comparison, the continuous Stieltjes bound, the positive birth payment, or the cooling and horizon powers. The lower mass \(\mu\) and the upper bounds \(\eta_0,\eta_1\leq1\) apply to both channels throughout. The payment is for the positive affine functional. Its baseline subtraction and any simultaneous cooling retain the explicit costs in §§2–3.

## Whole-tuple reference and the same-time receipt

For the independent core observations, a full conservative \(k\)-tuple conditional on its immutable bit \(i\) has density \(p_i^{\otimes k}\). The conditional subpopulation surviving the order statistic is bounded by that full density as a measure before and after convolution. A fresh fair bit shared by all the coordinates of an independent reference tuple therefore gives \(C_i\leq2b\) for the displayed \(b\), without an exponential in \(k\). This uses a common auxiliary bit within a reference tuple, whereas the SFR29 reference chose its auxiliary bits independently across slots. The original physical receipts keep their own conditional laws. A deterministic birth measure \(d\eta_i\) can be realized by assigning it the full reference path law and continuing each reference path from its actual physical age at birth. The cumulative input here is the deterministic marginal receipt mass, so its time schedule has no additional pathwise selection bias.

Since \(W_i\geq\eta_i b\) and \(W_j\leq3b\), the pointwise upper bound in (1) holds for \(\eta_i>0\). For the lower bound put \(t=W_j/(3b)\in[0,1]\). Then \((W_j/W_i)^r\geq t^r\geq t\) for \(0\leq r\leq1\), with positive-floor endpoint conventions. Integration against \(b\) gives at least \(\int W_j/3\geq\mu/3\). This lower bound is for the genuinely added reference population and is paired with the upper bound on the actual removed population at that time.

## Cumulative floors and calibrated births

For \(\eta_1=\delta_1+\kappa f_1\), the true rare gradient has prefactor \(\theta\) and exponent \(r=1-\theta\). As \(f_1\) is the nonatomic cumulative true mass on the positive-time strip, substitution along \(df_1\) gives exactly
\[
3^r\theta\int_0^{f_1(s_1)}(\delta_1+\kappa x)^{-r}\,dx
=\frac{3^r}{\kappa}
   [(\delta_1+\kappa f_1(s_1))^\theta-\delta_1^\theta] .
\]
This is the value of the upper bound, with initial failures already charged at the initial face. After division by \(\theta\) its limit is \(3\log(1+\kappa f_1(s_1)/\delta_1)/\kappa\) at fixed positive floor and fixed cumulative loss. At a separately specified simultaneous atom the same scalar integral is obtained along the declared straight interpolation of the removed submeasure and increasing floor, provided (1) holds throughout. A sequential deletion and subsequent addition have their own actual secants.

For an odds exponent \(r\), the true positive debit per unit original mass is at most its Euler prefactor times \(3^r\eta_i^{-r}\). The full affine benefit per unit reference birth is at least the same prefactor times \(\mu/3\). Thus \(d\eta_i=L\eta_i^{-r}df_i\), \(L=3^{r+1}/\mu\), pays the complete original debit as a measure while both floors obey their upper bounds. The explicit solution verifies \(\eta_i^{1+r}=\delta_i^{1+r}+(1+r)Lf_i\). The additional mass is bounded by \([(1+r)Lf_i]^{1/(1+r)}\). At a fixed \(\delta_i>0\) it actually equals \(L\delta_i^{-r}f_i+o(f_i)\) as \(f_i\) tends to zero. The bound in the note allows this smaller increment. The numerical rates are independent of \(k\) for the prescribed \(\mu\), which still must be supplied for the original surviving populations.

## Signed baseline and cooling

Writing \(r=1-\theta\), the signed integrand is \(W_0^r[(C_1+\eta b)^\theta-(\eta b)^\theta]\). Its partial derivative in the floor is nonpositive, giving (3). The positive birth benefit just proved for \(A\) is accompanied in \(J\) by \(-\theta\eta^{\theta-1}B\,d\eta\). For an increasing continuous floor its magnitude before cancellation is bounded by \(B_{\max}(\eta_{\rm end}^\theta-\eta_{\rm start}^\theta)\). This term can persist as \(\theta\) and a starting floor jointly decrease.

For fixed \(T\) put \(h=T-s\), \(a=M(1+r)\), and \(v=\eta^{1+r}\). The ordinary bounded-variation chain rule with continuous receipt gives \(dv=(1+r)L\,dm_1-av\,ds/h\). Multiplying by \(h^{-a}\) and integrating yields (4), including the propagated initial term and the factor \([h/(T-u)]^a\) inside the genuine birth convolution. On every positive floor the solution is positive. The positive source and negative removal in this construction may both charge the same physical time. The negative contribution to \(A\) per \(ds\) equals \(-\theta M\int W_0^{1-\theta}W_1^{\theta-1}\eta b/h\), of magnitude at most \(\theta M A/h\). The exact signed baseline derivative can instead be retained.

For a fixed-cap receipt measure independent of \(T\), hold a receiving time \(u\) fixed and integrate over the allowed Lebesgue horizons. At \(s=T-h_f\) the scalar kernel integral is at most \(h_f^a\int_{h_f}^{H'} t^{-a}\,dt\), with \(H'\) a fixed upper horizon bound. This is \(O(h_f^a)\) for \(a<1\), \(O(h_f\log(H'/h_f))\) for \(a=1\), and \(O(h_f)\) for \(a>1\). Tonelli now gives the claimed integral of the birth term against the true mass. For \(b_0=\theta/(1+r)<1\) the integral of the \(b_0\)-th power is bounded by the \(b_0\)-th power of this estimate times the horizon-interval length to \(1-b_0\). A bound on the entire \(\eta^\theta\) must also include the propagated initial floor from (4). Neither this averaging nor the positive birth payment proves a uniform intermediate-to-fine signed comparison.

**Dependencies.** OTR29 v2, 5780e52b21a7af809adce18deb7db5d09d29389e, review d5190ba9f2d942112d2587b01f9521da192aff58. SFR29 v1, 89a1ee07736e984b9d80f422a64cb28bb9d42552, review 11d8f764924d9a1c278b08d29ad0895c24bab6f6. No reference or original physical law is renormalized after a receipt.
