# Independent audit of the signed logarithmic-to-power interface

Date: 2026-10-26. Auditor: `/root/clock_hessian/general_prior_passive`.
Source read fully: `signed_log_profile_positive_exponent_20261026b.md`, frozen Git object `ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d` (LPE).
Supporting CT, VCB, SWT, MBT, CB and AB were read fully during SWI; their exact hashes are recorded in `signed_whole_remainder_classical_interface_20261026b.md`. This is a written independent reconstruction, not formal verification.

Verdict: **NO_GAP_FOUND for the stated scalar compact-angle conversion and conditional tail joining.** No global negative logarithmic profile or target resolution is certified.

## A1. Arbitrary signed joint measures and integrability

The action uses the original coordinate truncations, not a difference-jump truncation. On the set where both coordinates have size at most one, the compensation equals the difference mark h and the test remainder is quadratic in h. Since `h^2<=2(w_0^2+w_1^2)`, the marginal Levy bounds give integrability. The complementary set has finite joint mass; bounded coordinate compensation and growth exponent below sigma are integrable by the marginal tails. This checks both the logarithmic and exponential actions without any central symmetry of the joint law.

For a finite signed band, even coordinate marginals cancel the two coordinate-truncated first moments separately. For an infinite signed coupling the compensation cannot be deleted globally without justification. LPE retains it, and its later change of truncation scale uses only finite coordinate annuli and their evenness. There is no hidden drift from declaring the difference law even.

## A2. Uniform second exponential moment

The union bound on `|w_0-w_1|>r` gives exactly `D=2^(sigma+2)Lambda/sigma`. It controls the tail of the pushforward difference measure and does not assert a pointwise difference density.

On small h, the whole segment from z to z+h lies in `[-Z-1,Z+1]`, so `|Delta|<=L|h|`. Layer cake yields `integral_(|h|<=1)h^2 dN<=2D/(2-sigma)`. The missing boundary subtraction is favorable and may be omitted. For large h, the lower bound `g(z+h)>=-C0` and the upper bound for g(z) give `Delta>=-A`; the elementary logarithmic growth comparison gives the stated upper bound. Thus the absolute bound (LPE3) is valid in both signs.

On `2^n<|h|<=2^(n+1)`, the exponential is bounded by `exp(a0 A)2^((n+2)sigma/2)` and the mass by `D2^(-n sigma)`. Their product yields the factor `D exp(a0 A)2^sigma 2^(-n sigma/2)` in LPE5. The quadratic logarithmic factor is summable. Hence C_* is finite and uniform over all angles in the compact set and ALL joint measures with those marginal upper bounds, including kernel-dependent signed plans and null marks.

## A3. Exact Taylor cancellation and the margin

Normalize the action of `exp(alpha g)` by `alpha exp(alpha g(z))`. Its coordinate-compensation term is exactly `-g'(z)c`, identical to the logarithmic term. Subtraction leaves Taylor's integral remainder

    alpha integral_0^1 (1-theta) Delta^2
                                  exp(theta alpha Delta)dtheta.

It is nonnegative for either sign of Delta. Tonelli applies to this remainder, and the bound in A2 is uniform for every theta alpha<=a0. Integration of 1-theta gives the factor 1/2 in LPE7. This avoids the invalid replacement of the negative-Delta remainder by its endpoint exponential.

If the logarithmic control has margin `-eta omega(z)` and omega>=omega_*, then `alpha C_*/2<=eta omega_*/2` gives the claimed half-margin for the SAME control, without differentiating or reoptimizing its policy. The stated alpha restriction has the correct factor. This is uniform conversion only after a genuine all-kernel, all-angle compact margin is supplied.

## A4. Homogeneity, signs, and the analytic tail

At Y=1, direct differentiation of `Y^alpha exp(alpha g(W/Y^(1/m)))` gives normalized forward transport `z-z^2g'(z)/m`, as stated. For Y<0 the choice `z=sign(Y)W/|Y|^(1/m)` introduces two matching sign factors in the transport derivative and gives the same formula. Rescaling the coordinate truncation changes only finite annular first moments of the even coordinate marginals, all zero. Thus the prefactor in LPE12 is `alpha r^(m alpha-sigma)exp(alpha g(z))` with the correct transport and jump scaling. Backward transport is obtained by reflecting W in the cost, while reflecting both jump coordinates preserves the marginal class.

With `f=exp(g/m)` and `beta=m alpha`, the cost is exactly the CT profile cost with exact linear f tails. CT's cutoff must be the one computed from that fixed profile and floor; a compact proof ending before it leaves an unchecked interval. When a permanent shared stable floor is reserved for the SCI construction, the tail reset can use a smaller positive floor and synchronize the unused common intensity, with the remaining original mismatch counted once. LPE explicitly requires this budget accounting.

Near Y=0 away from W=0, exact profile tails make the cost exactly `|W|^beta`, so the sign(Y) prescription has no hidden derivative seam there. Local C1 in Y and C2 in W away from the joint origin follow. These facts permit the localized classical interface but do not justify an infinite shrinking-scale coupling by themselves.

## A5. Exact remaining obligations

The compact logarithmic upper margin, all numerical/cell/angular/exterior enclosures, and a measurable admissible control remain to be proved. LPE does not provide them. Its moment estimate is dimension-one as written, and scalar angular candidates do not cover the all-dimensional target. The separate SWI and GSC interfaces explain the actual finite-process and cutoff order requirements; their conditional nature remains unchanged.
