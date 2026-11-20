# Independent audit of the two-carrier colour balance and zero-source test

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE TCM34 source
`notes/mollification_two_carrier_colour_entropy_and_zero_defect_test.md`,
exact **307fc8cd6a3eb7f8a852e707097c9946581b17b1**, the complete SFG34
source **b715ed6c7c674e64fbdeef3a071d94cff10c7f6d**, and RGC34
**a47ba4fd2251f5514fc4b9310dd16af008b35851**. This review uses SFG's
stated positive finite flux and scalar Gaussian-mixture profile as
inputs; it is not a second independent audit of every SFG estimate.

**Verdict: NO_GAP_FOUND in the exact finite smooth identity and the
functional source-only obstruction.** No sign obstruction to the
complete physical action or target counterexample is inferred.

For M=int a_1-int a_1^2/a, the colour first variations are pi^2 and
(1-pi)^2. Their Hessians, combined with the one-half physical matrix
factor, give exactly `B:grad pi tensor grad pi-(B_1-pi B):D2 pi`.
Thus T4 and the decomposition T5 are algebraically exact. They require
both physical ratio pi and potential ratio theta; equality of total
masses is not the relevant cancellation premise.

The fixed Gaussian transport current is
`H_i=-Sigma_vx grad_x a_i-Sigma_vv grad_v a_i`. Its colour difference
is `H_1-pi H=-a(Sigma_vx grad_x pi+Sigma_vv grad_v pi)`.
Integration by parts against the two first variations gives exactly
the factor -2 and both terms in T7. Their mass carrier is a, whereas
the positive finite matrix is comparable to m.

Differentiating the pre-observation defect
`F_(g mu)-g F_mu` gives the compensated derivative current MINUS
`F_mu Dg`, as T8 states. Omitting the latter would create false
coercivity after an integration by parts. The source estimate for
the compensated derivative therefore cannot be used as an estimate
of the full derivative of the zeroth defect.

For the explicit pair of atoms, every velocity increment leaves q(x)
unchanged, so all native velocity Bregman/carre terms and both
receiving defects vanish exactly. The constant row gives F_i equal
to a fixed matrix multiple of rho_i. At x=0 the two spatial Gaussian
weights agree, giving precisely the two logistic ratios in T11.

The soft finite-potential profile has the asymptotic polynomial tail
claimed in T12, not just a two-sided bound: from SFG7,
`W_R(ell)~R^8 ell^(-a-4)/(a+4)`, and Gaussian scaling gives
`J_R(v)~C R^8 |v|^(-d-sigma-6)`. Convolution with a fixed Gaussian
preserves that asymptotic. On |w|<=v/2 the ratio is bounded and
converges pointwise to one; on the complement the Gaussian factor
is exponentially small and J_R is integrable. Fixed shifts +/-V
therefore have tail ratio one, while the two original Gaussians have
an exponentially diverging likelihood ratio. This proves T12 and
the strictly positive local mismatch norms T13 by continuity.

The example is a finite functional diagnostic. Its colour fields are
not claimed to be a native sharp failure family, and its phase measure
is not claimed to solve the target equation. The actual constant-row
common Gaussian action can still be favorable and nonzero. The only
excluded inference is deletion of the two-carrier mismatch or control
of its indicated norm solely by the zero velocity source and receiving
defects. TCM states that limitation accurately.
